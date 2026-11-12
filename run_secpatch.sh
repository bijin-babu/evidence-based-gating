#!/bin/bash
source ~/miniconda3/etc/profile.d/conda.sh
cd ~/research/gate_kit && source env.sh
echo "SECPATCH START $(date)"
for c in baseline together chain checkov_only; do
  python secpatch.py runs/px_large_$c --chart-root $P > runs/px_large_${c}_secpatch_log.txt || { echo "FAILED secpatch $c"; exit 1; }
  python evaluate.py runs/px_large_${c}_secpatch --chart-root $P --out runs/px_large_${c}_secpatch_eval > runs/px_large_${c}_secpatch_eval_log.txt
  python compare.py runs/px_large_baseline_eval_cases.csv runs/px_large_${c}_secpatch_eval_cases.csv --out runs/px_large_${c}_secpatch_comparison > runs/px_large_${c}_secpatch_comparison.txt
  python change_report.py runs/px_large_${c}_secpatch --chart-root $P
  echo "$c secpatch done $(date)"
done
echo "SECPATCH FINISHED $(date)"
