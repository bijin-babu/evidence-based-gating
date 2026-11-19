#!/bin/bash
# Second large run (confirmation sample): 150 NEW resources, Pixtral Large.
# Order: UC1 baseline -> UC3 together -> UC2 checkov-only -> UC4 chain.
# Each condition finishes all 150 resources before the next one starts.
# Safe to re-run: finished resources are skipped, errors are retried.
cd ~/research/gate_kit && source ~/miniconda3/etc/profile.d/conda.sh && source env.sh
M=pixtral-large
done_iter() { ls $1/gated/case_*/case_result.json 2>/dev/null | wc -l; }
done_base() { grep -L '"status": "error"' $1/case_*/case_result.json 2>/dev/null | wc -l; }
save() { git add runs/px_large2_* cases_150_r2*.json exclude_run2.json && git commit -qm "$1" && git push -q || true; }
echo "RUN2 START $(date)"

for cond in baseline together checkov_only chain; do
  OUT=runs/px_large2_$cond
  for b in 1 2 3; do
    C=cases_150_r2_b$b.json
    if [ $cond = baseline ]; then
      until [ "$(done_base $OUT)" -ge $((b*50)) ]; do
        grep -l '"status": "error"' $OUT/case_*/case_result.json 2>/dev/null | xargs -r -n1 dirname | xargs -r rm -rf
        python run_remediation.py --pkg $P --cases $C --condition baseline --model $M --retry 1 --out $OUT
        [ "$(done_base $OUT)" -ge $((b*50)) ] || { echo "waiting 1h (quota) $(date)"; sleep 3600; }
      done
    else
      EXTRA=""; ENV=""
      [ $cond = chain ] && EXTRA="--feedback chain"
      [ $cond = checkov_only ] && ENV="SCANNERS=checkov"
      until [ "$(done_iter $OUT)" -ge $((b*50)) ]; do
        env $ENV python run_iterative.py --pkg $P --cases $C --model $M --max-iter 3 --sleep 60 $EXTRA --out $OUT
        [ "$(done_iter $OUT)" -ge $((b*50)) ] || { echo "waiting 1h (quota) $(date)"; sleep 3600; }
      done
    fi
    echo "$cond batch $b done $(date)"
    save "Second sample: $cond batch $b"
  done
  echo "CONDITION $cond FINISHED $(date)"
done
echo "RUN2 FINISHED $(date)"
