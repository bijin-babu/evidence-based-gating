"""Iterative multi-scanner remediation (the approach suggested by the supervisor).

For each resource, up to --max-iter times:
    1. scan the current configuration with EACH scanner separately
       (Checkov, KICS, Kubescape; no matching between scanners)
    2. stop if no scanner reports anything, or if the configuration did not change
       in the last repair (the loop has converged)
    3. otherwise send ALL remaining findings, labelled by scanner, to the LLM using
       LLMSecConfig's own prompt and context, and take the repaired configuration

Two ways to feed the findings back (--feedback):
    together : one repair per round with ALL scanners' findings in the same prompt (default)
    chain    : within each round, Checkov's findings -> repair -> KICS scans the repaired file
               -> repair -> Kubescape scans that -> repair (one scanner's feedback at a time,
               each repair passed on to the next scanner), as suggested by the supervisor

Gate decision (after the loop):
    ACCEPT  the loop converged within --max-iter AND no scanner ends with more
            findings than it started with  -> the repaired configuration is used
    DEFER   otherwise                       -> the original configuration is kept

Two result folders are written so the existing evaluate.py / compare.py can score them:
    <out>/loop   : what the loop produced for every case (as if everything were accepted)
    <out>/gated  : what is actually deployed (accepted -> repaired, deferred -> original)
Each case folder also has iterations.json with the per-iteration trace.

Example (inside the llmsecconfig env, LiteLLM proxy running):
    export KICS_HOME=~/research/LLM_SecConFig_submission/kics
    export SCANNERS=checkov,kics,kubescape
    python run_iterative.py --pkg ~/research/LLM_SecConFig_submission \
        --cases pilot_cases.json --model gemini-flash --max-iter 3 --out runs/pilot_iterative
"""
import argparse
import copy
import json
import os
import shutil
import sys
import tempfile
import time

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from scanners import available, scan_all  # noqa: E402


def canon(doc):
    return yaml.safe_dump(doc, sort_keys=True)


def scan_doc(doc, scanners):
    with tempfile.NamedTemporaryFile("w", suffix=".yaml", delete=False) as f:
        yaml.safe_dump(doc, f, sort_keys=False)
        path = f.name
    try:
        return scan_all(path, scanners)
    finally:
        os.remove(path)


def counts(results):
    return {s: len(v) for s, v in results.items()}


def other_findings_blocks(results):
    """Non-Checkov findings in the same JSON-block style LLMSecConfig uses for Checkov."""
    blocks = []
    for s, fs in results.items():
        if s == "checkov":
            continue
        seen = set()
        for f in fs:
            key = (f["rule_id"], f["title"])
            if key in seen:
                continue
            seen.add(key)
            blocks.append("```json\n" + json.dumps(
                {"scanner": s, "rule_id": f["rule_id"], "issue": f["title"], "severity": f.get("severity")},
                indent=4) + "\n```")
    return blocks


def blocks_for(results, scanner):
    """Findings of one non-Checkov scanner as prompt blocks."""
    return other_findings_blocks({scanner: results.get(scanner, [])})


def simulated_fix(doc):
    """--fake-llm only: a deterministic stand-in that adds resource limits, so the
    loop's control flow can be tested without an API key. Never report it."""
    d = copy.deepcopy(doc)
    spec = (d.get("spec") or {})
    ps = (spec.get("template") or {}).get("spec") if "template" in spec else (spec if d.get("kind") == "Pod" else None)
    for c in (ps or {}).get("containers") or []:
        if not c.get("resources"):
            c["resources"] = {}
        c["resources"].setdefault("limits", {"cpu": "200m", "memory": "256Mi"})
        c["resources"].setdefault("requests", {"cpu": "100m", "memory": "128Mi"})
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pkg", required=True)
    ap.add_argument("--cases", required=True)
    ap.add_argument("--model", default="gemini-flash")
    ap.add_argument("--api-base", default="http://127.0.0.1:4000/v1")
    ap.add_argument("--api-key", default="sk-1234")
    ap.add_argument("--temperature", type=float, default=0.5)
    ap.add_argument("--max-iter", type=int, default=3)
    ap.add_argument("--parse-retry", type=int, default=3)
    ap.add_argument("--mode", default="all", choices=["all", "raw", "code", "prisma"])
    ap.add_argument("--feedback", choices=["together", "chain"], default="together",
                    help="together: all findings in one prompt per round; chain: one scanner at a time, repairs passed on")
    ap.add_argument("--fake-llm", choices=["simulate", "echo"], help="testing only: simulate = built-in fix without the prompt; echo = real prompt path, model returns the input unchanged")
    ap.add_argument("--sleep", type=float, default=0,
                    help="seconds to wait after each LLM call (helps with low API rate limits)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    out_root = os.path.abspath(a.out)
    cases = json.load(open(os.path.abspath(a.cases)))
    pkg = os.path.abspath(os.path.expanduser(a.pkg))
    os.chdir(pkg)
    sys.path.insert(0, pkg)
    from vendors import Checkov, YAMLTextOutputParser

    scanners = available()
    if "checkov" not in scanners:
        sys.exit("checkov not found: activate the llmsecconfig environment")
    print("scanners:", scanners, "| feedback:", a.feedback)

    prompts_seen = []
    if a.fake_llm == "echo":
        from langchain_core.runnables import RunnableLambda

        def _echo(prompt_value):
            text = prompt_value.to_string() if hasattr(prompt_value, "to_string") else str(prompt_value)
            prompts_seen.append(text)
            cfg = text.split("```yaml", 1)[1].split("```", 1)[0] if "```yaml" in text else ""
            return "```yaml\n" + cfg.strip() + "\n```"
        model = RunnableLambda(_echo)
    elif not a.fake_llm:
        from langchain_openai import ChatOpenAI
        model = ChatOpenAI(model=a.model, temperature=a.temperature, openai_api_base=a.api_base, api_key=a.api_key)
    full = Checkov(mode=a.mode)
    summary = []
    errors_seen = 0

    llm_times = []   # seconds spent waiting for the model, per call (excludes scanners and --sleep)

    def llm_repair(doc, use_checkov, extra_blocks):
        t_call = time.perf_counter()
        try:
            return _llm_repair(doc, use_checkov, extra_blocks)
        finally:
            llm_times.append(round(time.perf_counter() - t_call, 1))

    def _llm_repair(doc, use_checkov, extra_blocks):
        """One LLMSecConfig repair call. use_checkov: include Checkov findings with their
        policy code and docs; extra_blocks: other scanners' findings to add to the prompt."""
        if a.fake_llm == "simulate":
            return simulated_fix(doc)
        sat = Checkov(mode=a.mode)
        r = sat.process_scan_result(sat.scan([doc])) if use_checkov else {}
        if not r.get("error_info"):
            r = dict(error_info=[], python_code=[], prisma=[])
        r.update(sat.prepare_result_data(r))
        extra = "\n".join(extra_blocks)   # LLMSecConfig joins blocks into one string
        r["composed_error_info"] = "\n".join(x for x in (r.get("composed_error_info") or "", extra) if x)
        chain = sat.template | model | YAMLTextOutputParser()
        raw = sat.get_fixed_config_from_llm(chain, sat.dump_yaml([doc]), r, a.parse_retry)
        return list(sat.read_yaml_from_str(raw))[0]

    for i, c in enumerate(cases, 1):
        case_no = int(c.get("case", i))
        name = f"case_{case_no:03d}"
        loop_dir, gated_dir = os.path.join(out_root, "loop", name), os.path.join(out_root, "gated", name)
        if os.path.exists(os.path.join(gated_dir, "case_result.json")):
            prev = json.load(open(os.path.join(gated_dir, "case_result.json")))
            prev.pop("folder", None); summary.append(prev)   # keep finished cases in the summary
            print(f"skip {name} (done)"); continue
        os.makedirs(loop_dir, exist_ok=True); os.makedirs(gated_dir, exist_ok=True)

        original = list(yaml.safe_load_all(open(c["dataset_file"])))[c["configuration_index"]]
        current = original
        trace, llm_calls, status = [], 0, None
        llm_times.clear()
        t0 = time.time()
        first_counts = None
        try:
            for it in range(a.max_iter + 1):
                results, errors = scan_doc(current, scanners)
                cnt = counts(results)
                if first_counts is None:
                    first_counts = cnt
                changed = it > 0 and canon(current) != canon(trace[-1]["config"])
                trace.append(dict(iteration=it, findings=cnt, total=sum(cnt.values()), changed=changed,
                                  scanner_errors=errors, config=current))
                if sum(cnt.values()) == 0:
                    status = "converged_clean"; break
                if it > 0 and not changed:
                    status = "converged_stable"; break
                if it == a.max_iter:
                    status = "not_converged"; break
                if a.feedback == "together":
                    # ---- one repair with all scanners' findings in the same prompt ----
                    current = llm_repair(current, "checkov" in results, other_findings_blocks(results))
                    llm_calls += 1
                    time.sleep(a.sleep)
                else:
                    # ---- chain: each scanner scans the latest version, its findings drive one repair ----
                    steps = []
                    for s in scanners:
                        res_s, _err = (results, None) if not steps and s == scanners[0] else scan_doc(current, [s])
                        n_s = len(res_s.get(s, []))
                        steps.append(dict(scanner=s, findings=n_s))
                        if n_s == 0:
                            continue
                        current = llm_repair(current, s == "checkov", [] if s == "checkov" else blocks_for(res_s, s))
                        llm_calls += 1
                        time.sleep(a.sleep)
                    trace[-1]["chain_steps"] = steps
        except Exception as e:
            # An API/infrastructure error (rate limit, timeout, ...) is NOT a gate decision:
            # save nothing for this case, so re-running the same command retries it.
            print(f"{name} ERROR (not saved, will be retried on the next run): {type(e).__name__}: {str(e)[:200]}")
            shutil.rmtree(loop_dir, ignore_errors=True); shutil.rmtree(gated_dir, ignore_errors=True)
            errors_seen += 1
            continue

        final_counts = trace[-1]["findings"] if trace else {}
        no_worse = all(final_counts.get(s, 0) <= first_counts.get(s, 0) for s in (first_counts or {}))
        converged = status in ("converged_clean", "converged_stable")
        unchanged = canon(current) == canon(original)
        decision = "ACCEPT" if converged and no_worse and llm_calls > 0 and not unchanged else "DEFER"
        if status == "converged_clean" and llm_calls == 0:
            decision = "ACCEPT"   # nothing to fix

        rec = dict(case=case_no, condition="iterative", dataset_file=c["dataset_file"],
                   configuration_index=c["configuration_index"],
                   resource=dict(kind=original.get("kind"), name=(original.get("metadata") or {}).get("name")),
                   feedback=a.feedback, model="fake" if a.fake_llm else a.model, temperature=a.temperature, max_iter=a.max_iter,
                   scanners=scanners, status=status, iterations=len(trace) - 1, llm_calls=llm_calls,
                   decision=decision, output_unchanged=unchanged, findings_start=first_counts, findings_end=final_counts,
                   no_scanner_worse=no_worse, seconds=round(time.time() - t0, 1),
                   llm_seconds=list(llm_times), llm_seconds_total=round(sum(llm_times), 1))

        for d, out_doc in ((loop_dir, current), (gated_dir, current if decision == "ACCEPT" else original)):
            yaml.safe_dump(original, open(os.path.join(d, "original.yaml"), "w"), sort_keys=False)
            yaml.safe_dump(out_doc, open(os.path.join(d, "generated.yaml"), "w"), sort_keys=False)
            json.dump(full._scan([original]), open(os.path.join(d, "initial_checkov.json"), "w"), indent=2)
            json.dump(full._scan([out_doc]), open(os.path.join(d, "final_checkov.json"), "w"), indent=2)
            json.dump([{k: v for k, v in t.items() if k != "config"} for t in trace],
                      open(os.path.join(d, "iterations.json"), "w"), indent=2)
            json.dump(dict(rec, folder=os.path.basename(os.path.dirname(d))),
                      open(os.path.join(d, "case_result.json"), "w"), indent=2)
        # save the YAML after every round (round_0 = original), for per-round evaluation
        rdir = os.path.join(loop_dir, "rounds"); os.makedirs(rdir, exist_ok=True)
        for t in trace:
            yaml.safe_dump(t["config"], open(os.path.join(rdir, f"round_{t['iteration']}.yaml"), "w"), sort_keys=False)
        # tell evaluate.py which Checkov findings were automated (all if accepted, none if deferred)
        ck_ids = [f["check_id"] for f in (full._scan([original]).get("results") or {}).get("failed_checks", [])]
        json.dump(dict(auto_check_ids=ck_ids if decision == "ACCEPT" else []),
                  open(os.path.join(gated_dir, "gate_decision.json"), "w"), indent=2)
        summary.append(rec)
        steps = " -> ".join(str(t["total"]) for t in trace)
        print(f"{name} {rec['resource']['kind']:<12} findings {steps}  {status}  {decision}  ({llm_calls} LLM calls)")

    json.dump(summary, open(os.path.join(out_root, "iterative_summary.json"), "w"), indent=2)
    if errors_seen:
        print(f"\nNOTE: {errors_seen} case(s) failed with an API error and were not saved. Run the same command again to retry them.")
    if prompts_seen:
        open(os.path.join(out_root, "debug_last_prompt.txt"), "w").write(prompts_seen[-1])
    acc = sum(r["decision"] == "ACCEPT" for r in summary)
    print(f"\n{acc}/{len(summary)} accepted, {len(summary) - acc} deferred; "
          f"mean iterations {sum(r['iterations'] for r in summary) / max(len(summary), 1):.1f}")


if __name__ == "__main__":
    main()
