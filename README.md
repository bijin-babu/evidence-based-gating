# Evidence-based gating for LLM repair of Kubernetes misconfigurations

Code, data samples and results for the MSc Cloud Computing research project
**"A Novel Multi-Scanner Feedback and Gating Mechanism for LLM Repair of Kubernetes Misconfigurations"**
(Bijin Babu, National College of Ireland, 2026; supervisor Dr Giovani Estrada).

The project extends **LLMSecConfig** (Ye et al., 2025), which repairs Kubernetes misconfigurations with an LLM
and checks the result with Checkov only. Here, each repair is re-scanned by three scanners (Checkov, KICS and
Kubescape) over up to three rounds. A gate then accepts the repair or defers it to a human, and a security-only
patch keeps only the security settings of the model's proposal. Harm rules, a preservation check and change
reports show what each repair would break.

The step-by-step set-up (AWS, Bedrock, LiteLLM, scanners, kind) is in the **Configuration Manual** submitted with the report.

## Use cases

| Use case | What it is | Command (inside the run scripts) |
|---|---|---|
| UC1 Baseline | LLMSecConfig as published: one repair, no gate | `run_remediation.py --condition baseline --retry 1` |
| UC2 Checkov-only | Repair loop with Checkov feedback only, then gate v1 | `SCANNERS=checkov python run_iterative.py` |
| UC3 Together | Findings of all three scanners in one prompt, then gate v1 | `run_iterative.py` |
| UC4 Chained | One repair per scanner in each round, then gate v1 | `run_iterative.py --feedback chain` |
| UC5 Security-only patch | Only the security settings of a proposal are applied to the original file; no extra LLM calls | `secpatch.py` |

Model: Pixtral Large (`eu.mistral.pixtral-large-2502-v1:0`) on Amazon Bedrock, reached through a LiteLLM proxy,
temperature 0.5. Two independent samples of 150 resources (seeds 42 and 43) and a 10-resource pilot with three models.

## Main results (first sample, 150 resources)

| | Fixed findings | Harmful repairs | Deferred | Safely automated |
|---|---|---|---|---|
| UC1 Baseline | 78.7% | 61 | 0 | 82 |
| UC2 Checkov-only | 67.2% | 55 | 33 | 60 |
| UC3 Together | 31.9% | 29 | 84 | 36 |
| UC4 Chained | 29.9% | 26 | 88 | 34 |
| UC5 Security-only (together) | 65.5% | 0 (static) | 19 | 131 |

The second sample confirms the pattern (UC1 66 harmful; UC3 and UC4 35 each; UC5 0). UC2–UC5 are compared with
UC1 using paired Wilcoxon signed-rank tests (`verify/wilcoxon_tests.py`). In the deployment check on kind,
2 of 10 accepted repairs and 3 of 10 security-only patches behaved worse than the original.

## Repository layout

| Path | Purpose |
|---|---|
| `env.sh` | Loads the conda env, `$P` (LLMSecConfig package), `KICS_HOME`, `SCANNERS`, frozen Kubescape rules |
| `setup_scanners.sh` | Installs Kubescape and kubeconform (and Trivy, which is not used in the final runs) |
| `litellm_bedrock.yaml` | LiteLLM proxy configuration (no credentials; the VM uses an IAM role) |
| `make_sample.py`, `prepare_sample2.py` | Draw the samples, exclude used resources, split into batches, check overlap |
| `pilot_cases.json`, `cases_150*.json`, `cases_150_r2*.json` | Pilot (10), first sample (150), second sample (150) |
| `scanners.py`, `categories.py` | Run the scanners; map rule IDs to shared categories; majority vote (2 of 3) |
| `run_remediation.py` | UC1 baseline (also the early pre-repair-gate condition, `--condition gated`) |
| `run_iterative.py` | UC2–UC4 repair loop and gate v1 (ACCEPT/DEFER) |
| `gate.py` | First design: pre-repair gate (rules R1–R4), used only in the early pilot |
| `run_px_pilot.sh`, `run_px_large.sh`, `run_px_large2.sh` | Run all conditions in batches with quota waits and Git commits |
| `evaluate.py`, `compare.py` | Per-resource scores (fixed findings, harm rules, kubeconform, size change); comparison with UC1 |
| `evaluate_rounds.py`, `timing_report.py` | Scores per round; LLM call times |
| `make_round4.py`, `run_round4.sh`, `round4_merge.py` | Fourth round for non-converged resources (first sample) |
| `preserve.py`, `gate_v2.py` | Preservation check (P1–P4) at strict, standard and lenient levels |
| `secpatch.py`, `run_secpatch.sh`, `redo_uc5.sh` | UC5 security-only patch |
| `change_report.py` | Markdown change report per resource (`reports/`) |
| `hello_world_test.py` | Gutted-workload test of gate v1 and gate v2 |
| `deploy_check.py` | Original against repaired resource on a kind cluster |
| `eval_large.sh`, `eval_large2.sh` | All scoring steps for each sample |
| `verify/` | 93 unit tests, independent recount, re-score check, Wilcoxon tests |
| `baseline/` | The 10-case pilot scripts and results run at the start of the project |
| `runs/` | Per-resource outputs, scores and logs of every run |
| `reports/` | Change reports |

Result files follow the pattern `runs/<sample>_<condition>...`: `px_large` is the first sample, `px_large2` the
second, `px_pilot` the Pixtral pilot, `pilot_*` the Gemini pilot and `ol_pilot_*` the ministral (Ollama) pilot.

## Requirements

- Ubuntu 24.04 (or WSL 2), Miniconda with Python 3.10
- Checkov 3.3.20, KICS v2.2.0 (built from source in the LLMSecConfig package), Kubescape v4.0.16, kubeconform v0.8.0
- LiteLLM proxy and an AWS account with Bedrock access to Pixtral Large (eu-north-1)
- Docker, kind v0.24.0 and kubectl for the deployment check only
- The LLMSecConfig reproducing package (figshare, CC BY 4.0), unzipped to `~/research/LLM_SecConFig_submission`

```bash
conda create -n llmsecconfig python=3.10 -y && conda activate llmsecconfig
pip install -r requirements.txt
pip install checkov==3.3.20
bash setup_scanners.sh
```

## Quick start

```bash
cd ~/research/gate_kit && source env.sh
# start the model proxy (see the Configuration Manual for Bedrock and IAM set-up)
tmux new -d -s proxy "litellm --config litellm_bedrock.yaml --port 4000"

# one resource, all three scanners
python run_iterative.py --pkg $P --cases one_case.json --model pixtral-large --max-iter 3 --sleep 60 --out runs/test_one

# plumbing test without any model calls (never report these results)
python run_iterative.py --pkg $P --cases one_case.json --fake-llm echo --out runs/test_echo
```

## Reproducing the results

```bash
./run_px_large2.sh                 # UC1, UC3, UC2, UC4 on the second sample (about 2.5 days, 2,176 calls)
./eval_large2.sh                   # scores, rounds, timing, UC5, change reports, gate v2, recount
python verify/wilcoxon_tests.py    # paired Wilcoxon tests against UC1, both samples
./verify/run_verification.sh       # unit tests, recount, re-score of 10 resources
python verify/verify_results.py --prefix px_large2 --other px_large
```

The first sample uses `run_px_large.sh`, `eval_large.sh` and `run_secpatch.sh` in the same way.
All scripts skip resources that are already finished, so they can be stopped and restarted.
LLM output is not deterministic: a new run gives close but not identical numbers, while re-scoring the
stored results in `runs/` gives identical numbers.

## Data and licence

The Kubernetes resources come from the LLMSecConfig reproducing package (Ye et al., 2025), which is licensed
under CC BY 4.0; the Helm charts in it are public Artifact Hub projects. The files under `runs/` and `reports/`
contain these resources and the model's repairs of them. Any passwords or keys inside those manifests are the
charts' own public defaults or values invented by the model; no real credentials are stored in this repository.

Ye, Z., Le, T. H. M. and Babar, M. A. (2025). LLMSecConfig: An LLM-based approach for fixing software container
misconfigurations. *IEEE/ACM 22nd International Conference on Mining Software Repositories (MSR)*, pp. 629–641.
https://doi.org/10.1109/MSR66628.2025.00099
