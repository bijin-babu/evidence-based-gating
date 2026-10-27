# Evidence-based gate for LLMSecConfig: implementation kit

## NEW (week 4): iterative multi-scanner remediation (supervisor's approach)

`run_iterative.py` repairs each resource with LLMSecConfig, re-scans the result with
each scanner separately (no matching between scanners), feeds all remaining findings
back, and repeats until the configuration stops changing or 3 iterations are reached.

- ACCEPT: the loop converged, the configuration actually changed, and no scanner ends with more findings than it started with. The repaired configuration is used.
- DEFER: it did not converge, the LLM made no change, or some scanner got worse. The original configuration is kept.

It writes two folders: `<out>/loop` (everything the loop produced) and `<out>/gated`
(what would actually be deployed). Each case has `iterations.json` with the findings
per scanner at every iteration.

```bash
cd ~/research/gate_kit
export KICS_HOME=~/research/LLM_SecConFig_submission/kics
export SCANNERS=checkov,kics,kubescape     # or checkov,kics if Kubescape is not installed
P=~/research/LLM_SecConFig_submission
python run_iterative.py --pkg $P --cases pilot_cases.json --model gemini-flash --max-iter 3 --out runs/pilot_iterative
python evaluate.py $P/baseline_control_results_10_v3 --chart-root $P --out runs/baseline_v3_eval
python evaluate.py runs/pilot_iterative/gated --chart-root $P
python compare.py runs/baseline_v3_eval_cases.csv runs/pilot_iterative/gated/eval_cases.csv --out runs/pilot_iterative_comparison
```

**Chained feedback (use case suggested on 16 Oct):** each scanner's findings drive their own repair, and the repaired file is passed to the next scanner (Checkov -> repair -> KICS -> repair -> Kubescape -> repair), up to 3 rounds. Same stop rule and gate.

```bash
python run_iterative.py --pkg $P --cases pilot_cases.json --model gemini-flash --max-iter 3 --feedback chain --out runs/pilot_chain 2>&1 | tee runs/pilot_chain_log.txt
python evaluate.py runs/pilot_chain/gated --chart-root $P
python compare.py runs/baseline_v3_eval_cases.csv runs/pilot_chain/gated/eval_cases.csv --out runs/pilot_chain_comparison
```
`iterations.json` then also shows `chain_steps`: how many findings each scanner saw at its turn.
Note: only Checkov's step gets LLMSecConfig's rule code and documentation; KICS and Kubescape steps get the finding titles only.

Test without an API key: `--fake-llm echo` (real prompt, model returns the input) or `--fake-llm simulate`.

---

(Earlier pre-repair gate, kept as a comparison condition:)

This folder implements the remediation concept: an evidence-based gate that sits
in front of LLMSecConfig and decides, for every failed Checkov check, whether the
LLM may fix it automatically (AUTO) or whether it should be deferred (DEFER).
Outcomes are judged by majority vote across scanners, not by Checkov alone.

## Files

| File | What it does |
|---|---|
| `categories.py` | Maps each scanner's rule IDs/titles to shared categories (e.g. CKV_K8S_21, C-0061 and KSV110 are all `default_namespace`). Needed for majority voting. |
| `scanners.py` | Runs Checkov, Kubescape, Trivy and (optionally) KICS on a YAML file and returns findings in one format. Missing scanners are skipped and reported. |
| `gate.py` | The gate (version 1, rule-based). Uses only pre-remediation evidence. |
| `run_remediation.py` | Runs LLMSecConfig on a list of cases, `--condition baseline` (ungated) or `--condition gated`. |
| `evaluate.py` | Scores a results folder on reliability, safety and automation. |
| `compare.py` | Paired comparison of baseline vs gated, for all cases and for the focus subset (cases where the Checkov-guided baseline repair failed). |
| `make_sample.py` | Reproducible random sample from the LLMSecConfig test set. |
| `setup_scanners.sh` | Installs Kubescape, Trivy and kubeconform on Ubuntu/WSL. |

## The gate rules

A Checkov finding is **DEFERRED** if any rule applies, otherwise it is **AUTO**:

- **R1 cross-resource:** the fix needs another Kubernetes object (e.g. CKV2_K8S_6, NetworkPolicy).
- **R2 risky change:** the usual fix changes namespace, image reference or credentials.
- **R3 low agreement:** the finding is not confirmed by a majority of the scanners that ran (2 of 3 with Checkov, Kubescape and Trivy).
- **R4 incomplete context:** the fix would disable the service-account token, but the account has RBAC bindings in the chart, so the workload probably needs it.

Only AUTO findings are sent to the LLM. In the gated condition, LLMSecConfig's own
prompt, retrieved context and stop condition all apply to the AUTO findings only
(see `GatedCheckov` in `run_remediation.py`); nothing else in LLMSecConfig changes.

## How outcomes are measured (evaluate.py)

- **Resolved (majority):** Checkov no longer reports the check AND a majority of scanners no longer flag its category.
- **Residual:** original findings not resolved (deferred findings count as residual).
- **Validation:** kubeconform (strict) on the generated YAML.
- **Harmful change (definite):** invalid image digest, image repository changed, environment variable / volume / volume mount removed, command / args / ports changed, containers added or removed, selector changed, or service-account token disabled although the account has RBAC bindings.
- **Risky change (needs review):** namespace changed, image tag or unverified digest, replicas changed.
- **New misconfiguration:** a category flagged by a majority after repair but by no scanner before.
- **Unnecessary change:** a changed field unrelated to the findings that were targeted.
- **Configuration preservation:** no definite harm to protected properties.
- **Automation coverage / deferral rate:** share of findings AUTO / DEFER.
- **Safe automation coverage:** cases repaired automatically, valid and without definite harm, out of all cases.

## Step by step (Ubuntu / WSL, inside `conda activate llmsecconfig`)

Put this folder at `~/research/gate_kit`. LLMSecConfig is at `~/research/LLM_SecConFig_submission`, with `github/checkov` and `github/prisma-cloud-docs` cloned (step A from before).

```bash
cd ~/research/gate_kit
pip install pyyaml              # usually already installed
bash setup_scanners.sh          # once; then open a new terminal or: source ~/.bashrc
```

**1. Check the gate on one pilot case (no LLM, no cost)**
```bash
python gate.py ../pilot/baseline_results_10/case_005/original.yaml \
  --chart ~/research/LLM_SecConFig_submission/fetch_artifacthub/assets/grafana_grafana.yaml
```

**2. Re-run the pilot cases in both conditions with the same code and model**

Start the LiteLLM proxy in another terminal as before, then:
```bash
P=~/research/LLM_SecConFig_submission
python run_remediation.py --pkg $P --cases pilot_cases.json --condition baseline --model gemini-flash --retry 1 --out runs/pilot_baseline
python run_remediation.py --pkg $P --cases pilot_cases.json --condition gated    --model gemini-flash --retry 1 --out runs/pilot_gated
python evaluate.py runs/pilot_baseline --chart-root $P
python evaluate.py runs/pilot_gated    --chart-root $P
python compare.py runs/pilot_baseline/eval_cases.csv runs/pilot_gated/eval_cases.csv --out runs/pilot_comparison
```
Use the model name your LiteLLM config uses. Both conditions must use the same model, temperature and `--retry`.

**3. The 50-case sample (same commands, different case list)**
```bash
python make_sample.py --pkg $P --n 50 --seed 42 --exclude pilot_cases.json --out cases_50.json
python run_remediation.py --pkg $P --cases cases_50.json --condition baseline --model gemini-flash --retry 1 --out runs/s50_baseline
python run_remediation.py --pkg $P --cases cases_50.json --condition gated    --model gemini-flash --retry 1 --out runs/s50_gated
python evaluate.py runs/s50_baseline --chart-root $P
python evaluate.py runs/s50_gated    --chart-root $P
python compare.py runs/s50_baseline/eval_cases.csv runs/s50_gated/eval_cases.csv --out runs/s50_comparison
```
`run_remediation.py` skips cases that already finished, so you can stop and restart it.

## Using KICS built from source

If you use KICS (built from source in `~/research/LLM_SecConFig_submission/kics`), tell the kit where it is and fix the scanner set so every run uses the same three scanners:
```bash
export KICS_HOME=~/research/LLM_SecConFig_submission/kics
export SCANNERS=checkov,kics,kubescape
```

## Notes for the report

- Record the versions printed by `setup_scanners.sh`, the model name, temperature and retry setting.
- Majority voting needs at least three scanners to avoid ties; with only Checkov and Kubescape, "majority" means both agree.
- `--fake-llm` exists only to test the plumbing without an API key; never report results from it.
