#!/bin/bash
# Re-run UC5 (security-only patch) for both samples after the pod-template metadata fix
# in secpatch.py (22 Nov 2026), then re-run gate v2 and the full verification. No LLM calls.
source ~/miniconda3/etc/profile.d/conda.sh; cd ~/research/gate_kit && source env.sh
for R in px_large px_large2; do for c in baseline together checkov_only chain; do
  rm -rf runs/${R}_${c}_secpatch
  python secpatch.py runs/${R}_$c --chart-root $P > runs/${R}_${c}_secpatch_log.txt || exit 1
  python evaluate.py runs/${R}_${c}_secpatch --chart-root $P --out runs/${R}_${c}_secpatch_eval > runs/${R}_${c}_secpatch_eval_log.txt
  python compare.py runs/${R}_baseline_eval_cases.csv runs/${R}_${c}_secpatch_eval_cases.csv --out runs/${R}_${c}_secpatch_comparison > runs/${R}_${c}_secpatch_comparison.txt
  python change_report.py runs/${R}_${c}_secpatch --chart-root $P > /dev/null
  echo "$R $c done $(date)"
done; done
python gate_v2.py --chart-root $P --prefix px_large2 > runs/gatev2_px_large2_log.txt
./verify/run_verification.sh
python verify/verify_results.py --prefix px_large2 --other px_large
git add runs reports && git commit -qm "Re-run UC5 after metadata fix; verification" && git push -q
echo "REDO FINISHED $(date)"
