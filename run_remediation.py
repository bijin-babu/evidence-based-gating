"""Run LLMSecConfig on a set of cases, either ungated (baseline) or gated.

    baseline : every failed Checkov check is passed to the LLM (original LLMSecConfig)
    gated    : the gate runs first; only AUTO checks are passed to the LLM, and the
               repair loop stops once those checks pass. A resource with no AUTO
               checks is left unchanged (no LLM call).

The model is reached through the same local LiteLLM proxy as the pilot.

Example (run from anywhere, inside the llmsecconfig conda env):
    python run_remediation.py --pkg ~/research/LLM_SecConFig_submission \
        --cases cases.json --condition gated --model gemini-flash --out results_gated
"""
import argparse
import copy
import json
import os
import sys
import time

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gate import gate_file  # noqa: E402


def load_cases(path):
    data = json.load(open(path))
    cases = []
    for i, c in enumerate(data, 1):
        cases.append(dict(case=c.get("case", i), dataset_file=c["dataset_file"],
                          configuration_index=c.get("configuration_index", c.get("index", 0))))
    return cases


def make_gated_class(Checkov):
    class GatedCheckov(Checkov):
        """LLMSecConfig's Checkov vendor, but it only 'sees' the AUTO checks.
        Filtering the scan result means the prompt, the retrieved context and the
        stop condition all apply to AUTO checks only. Nothing else changes."""

        def __init__(self, allowed_ids, mode="all"):
            super().__init__(mode=mode)
            self.allowed = set(allowed_ids)

        def _filter(self, res):
            if isinstance(res, list):
                return [self._filter(r) for r in res]
            res = copy.deepcopy(res)
            if "results" in res:
                kept = [f for f in res["results"].get("failed_checks", []) if f["check_id"] in self.allowed]
                res["results"]["failed_checks"] = kept
                res.setdefault("summary", {})["failed"] = len(kept)
            return res

        def _scan(self, config):
            self.cur_result = self._filter(super()._scan(config))
            return self.cur_result
    return GatedCheckov


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pkg", required=True, help="path to LLM_SecConFig_submission")
    ap.add_argument("--cases", required=True, help="JSON list with dataset_file and configuration_index")
    ap.add_argument("--condition", choices=["baseline", "gated"], required=True)
    ap.add_argument("--model", default="gemini-flash")
    ap.add_argument("--api-base", default="http://127.0.0.1:4000/v1")
    ap.add_argument("--api-key", default="sk-1234")
    ap.add_argument("--temperature", type=float, default=0.5)
    ap.add_argument("--retry", type=int, default=1, help="repair attempts (pilot used 1; paper used 10)")
    ap.add_argument("--parse-retry", type=int, default=5)
    ap.add_argument("--mode", default="all", choices=["all", "raw", "code", "prisma"],
                    help="LLMSecConfig context mode (paper default: all)")
    ap.add_argument("--fake-llm", action="store_true",
                    help="testing only: return the input YAML unchanged instead of calling a model")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    out_root = os.path.abspath(a.out)
    cases = load_cases(os.path.abspath(a.cases))
    pkg = os.path.abspath(os.path.expanduser(a.pkg))
    os.chdir(pkg)                      # LLMSecConfig uses paths relative to its own folder
    sys.path.insert(0, pkg)
    from langchain_openai import ChatOpenAI
    from vendors import Checkov, YAMLTextOutputParser
    GatedCheckov = make_gated_class(Checkov)

    if a.fake_llm:
        from langchain_core.runnables import RunnableLambda
        model = None
    else:
        model = ChatOpenAI(model=a.model, temperature=a.temperature, openai_api_base=a.api_base, api_key=a.api_key)
    full = Checkov(mode=a.mode)         # used only for the before/after scans that are saved
    os.makedirs(out_root, exist_ok=True)
    summary = []

    for c in cases:
        cdir = os.path.join(out_root, f"case_{int(c['case']):03d}")
        os.makedirs(cdir, exist_ok=True)
        if os.path.exists(os.path.join(cdir, "case_result.json")):
            print(f"skip {cdir} (done)"); continue
        docs = list(yaml.safe_load_all(open(c["dataset_file"])))
        doc = docs[c["configuration_index"]]
        orig_path = os.path.join(cdir, "original.yaml")
        yaml.safe_dump(doc, open(orig_path, "w"), sort_keys=False)
        initial = full._scan([doc])
        json.dump(initial, open(os.path.join(cdir, "initial_checkov.json"), "w"), indent=2)

        rec = dict(case=c["case"], condition=a.condition, dataset_file=c["dataset_file"],
                   configuration_index=c["configuration_index"],
                   resource=dict(kind=doc.get("kind"), name=(doc.get("metadata") or {}).get("name")),
                   model="fake" if a.fake_llm else a.model, mode=a.mode, temperature=a.temperature, retry=a.retry)
        t0 = time.time()
        generated, step, passed, status = doc, None, None, "completed"
        try:
            if a.condition == "gated":
                g = gate_file(orig_path, c["dataset_file"])
                json.dump(g, open(os.path.join(cdir, "gate_decision.json"), "w"), indent=2)
                rec.update(n_findings=g["n_findings"], n_auto=g["n_auto"], n_defer=g["n_defer"],
                           resource_decision=g["resource_decision"])
                if g["n_auto"] == 0:
                    status = "deferred"
                    sat = None
                else:
                    sat = GatedCheckov(g["auto_check_ids"], mode=a.mode)
            else:
                sat = Checkov(mode=a.mode)
            if sat is not None:
                if a.fake_llm:
                    chain = RunnableLambda(lambda x: "```yaml\n" + x["input_config"] + "\n```") | YAMLTextOutputParser()
                else:
                    chain = sat.template | model | YAMLTextOutputParser()
                fixed, _res, step, passed = sat.fix([doc], chain, a.retry, a.parse_retry)
                if fixed:
                    generated = fixed[0] if isinstance(fixed, list) else fixed
        except Exception as e:
            status = f"error: {type(e).__name__}: {e}"
        yaml.safe_dump(generated, open(os.path.join(cdir, "generated.yaml"), "w"), sort_keys=False)
        final = full._scan([generated])
        json.dump(final, open(os.path.join(cdir, "final_checkov.json"), "w"), indent=2)
        rec.update(step=step, passed_targeted=passed, status=status, seconds=round(time.time() - t0, 1),
                   initial_failed=initial.get("summary", {}).get("failed"),
                   final_failed=final.get("summary", {}).get("failed"))
        json.dump(rec, open(os.path.join(cdir, "case_result.json"), "w"), indent=2)
        summary.append(rec)
        print(f"{cdir}: {rec['resource']} status={status} failed {rec['initial_failed']} -> {rec['final_failed']}")

    json.dump(summary, open(os.path.join(out_root, "run_summary.json"), "w"), indent=2)


if __name__ == "__main__":
    main()
