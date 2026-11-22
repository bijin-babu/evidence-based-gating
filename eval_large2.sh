#!/bin/bash
# Scoring for the second sample (px_large2). Same steps as eval_large.sh + run_secpatch.sh.
# Scores only the conditions that have all 150 results, so it can be run part-way
# (e.g. after UC1 and UC3) and again at the end. Safe to re-run.
source ~/miniconda3/etc/profile.d/conda.sh
cd ~/research/gate_kit && source env.sh
R=px_large2
complete() { [ "$(ls runs/${R}_$1/$2case_*/case_result.json 2>/dev/null | wc -l)" -ge 150 ]; }
echo "EVAL2 START $(date)"

complete baseline "" || { echo "UC1 baseline not complete yet - nothing to compare against"; exit 1; }
python evaluate.py runs/${R}_baseline --chart-root $P --out runs/${R}_baseline_eval > runs/${R}_baseline_eval_log.txt
echo "baseline scored $(date)"

DONE=""
for c in together checkov_only chain; do
  complete $c gated/ || { echo "$c not complete yet - skipped"; continue; }
  DONE="$DONE runs/${R}_$c"
  python evaluate.py runs/${R}_$c/gated --chart-root $P --out runs/${R}_${c}_eval > runs/${R}_${c}_eval_log.txt
  python compare.py runs/${R}_baseline_eval_cases.csv runs/${R}_${c}_eval_cases.csv --out runs/${R}_${c}_comparison > runs/${R}_${c}_comparison.txt
  python evaluate_rounds.py runs/${R}_$c/loop --chart-root $P --max-round 3 --out runs/${R}_${c}_rounds > runs/${R}_${c}_rounds_log.txt
  echo "$c scored (final + rounds) $(date)"
done
[ -n "$DONE" ] && python timing_report.py $DONE | tee runs/${R}_timing.txt

# UC5 security-only patch on every finished condition's proposals
for c in baseline together checkov_only chain; do
  [ -d runs/${R}_$c ] && { [ $c = baseline ] || complete $c gated/; } || continue
  rm -rf runs/${R}_${c}_secpatch
  python secpatch.py runs/${R}_$c --chart-root $P > runs/${R}_${c}_secpatch_log.txt || { echo "FAILED secpatch $c"; exit 1; }
  python evaluate.py runs/${R}_${c}_secpatch --chart-root $P --out runs/${R}_${c}_secpatch_eval > runs/${R}_${c}_secpatch_eval_log.txt
  python compare.py runs/${R}_baseline_eval_cases.csv runs/${R}_${c}_secpatch_eval_cases.csv --out runs/${R}_${c}_secpatch_comparison > runs/${R}_${c}_secpatch_comparison.txt
  python change_report.py runs/${R}_${c}_secpatch --chart-root $P > /dev/null
  echo "$c secpatch done $(date)"
done

# gate v2 robustness check and the independent recount
python gate_v2.py --chart-root $P --prefix $R > runs/gatev2_${R}_log.txt
python verify/verify_results.py --prefix $R --other px_large > /dev/null; echo "verification: see runs/verification_${R}.md"

git add runs/${R}_* runs/gatev2_${R}_* runs/verification_${R}.md reports 2>/dev/null
git commit -qm "Scores for the second sample" && git push -q || true
echo "EVAL2 FINISHED $(date)"
