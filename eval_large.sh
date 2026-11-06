#!/bin/bash
source ~/miniconda3/etc/profile.d/conda.sh
cd ~/research/gate_kit && source env.sh
echo "EVAL START $(date)"
python timing_report.py runs/px_large_checkov_only runs/px_large_together runs/px_large_chain | tee runs/px_large_timing.txt
python evaluate.py runs/px_large_baseline --chart-root $P --out runs/px_large_baseline_eval > runs/px_large_baseline_eval_log.txt
echo "baseline scored $(date)"
for c in checkov_only together chain; do
  python evaluate.py runs/px_large_$c/gated --chart-root $P --out runs/px_large_${c}_eval > runs/px_large_${c}_eval_log.txt
  python compare.py runs/px_large_baseline_eval_cases.csv runs/px_large_${c}_eval_cases.csv --out runs/px_large_${c}_comparison > runs/px_large_${c}_comparison.txt
  echo "$c scored $(date)"
done
for c in checkov_only together chain; do
  python evaluate_rounds.py runs/px_large_$c/loop --chart-root $P --max-round 3 --out runs/px_large_${c}_rounds > runs/px_large_${c}_rounds_log.txt
  echo "$c rounds scored $(date)"
done
git add runs/px_large_* && git commit -m "Add evaluation results for the 150-resource run" && git push
echo "EVAL FINISHED $(date)"
