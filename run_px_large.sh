#!/bin/bash
# Large run: 150 resources in 3 batches x 4 conditions, Pixtral Large. Safe to re-run.
cd ~/research/gate_kit && source ~/miniconda3/etc/profile.d/conda.sh && source env.sh
M=pixtral-large
done_iter() { ls $1/gated/case_*/case_result.json 2>/dev/null | wc -l; }
done_base() { grep -L '"status": "error' $1/case_*/case_result.json 2>/dev/null | wc -l; }
for b in 1 2 3; do
  C=cases_150_b$b.json
  # baseline
  until [ "$(done_base runs/px_large_baseline)" -ge $((b*50)) ]; do
    grep -l '"status": "error' runs/px_large_baseline/case_*/case_result.json 2>/dev/null | xargs -r -n1 dirname | xargs -r rm -rf
    python run_remediation.py --pkg $P --cases $C --condition baseline --model $M --retry 1 --out runs/px_large_baseline
    [ "$(done_base runs/px_large_baseline)" -ge $((b*50)) ] || { echo "waiting 1h (quota) $(date)"; sleep 3600; }
  done
  for cond in checkov_only together chain; do
    OUT=runs/px_large_$cond; EXTRA=""; ENV=""
    [ $cond = chain ] && EXTRA="--feedback chain"
    [ $cond = checkov_only ] && ENV="SCANNERS=checkov"
    until [ "$(done_iter $OUT)" -ge $((b*50)) ]; do
      env $ENV python run_iterative.py --pkg $P --cases $C --model $M --max-iter 3 --sleep 60 $EXTRA --out $OUT
      [ "$(done_iter $OUT)" -ge $((b*50)) ] || { echo "waiting 1h (quota) $(date)"; sleep 3600; }
    done
  done
  echo "BATCH $b FINISHED $(date)"
  git add runs/px_large_* && git commit -qm "Large run batch $b" && git push -q || true
done
echo "LARGE RUN FINISHED $(date)"
