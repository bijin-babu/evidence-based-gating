#!/bin/bash
# Round 4 for Giovani's "show that 3 rounds is enough" plot.
# Runs ONE more repair round only for resources that had not converged after round 3,
# scores rounds 1-4 for those resources, and merges with the existing 150-resource scores.
source ~/miniconda3/etc/profile.d/conda.sh
cd ~/research/gate_kit && source env.sh
echo "ROUND4 START $(date)"
python make_round4.py

for c in checkov_only together chain; do
  if [ $c = checkov_only ]; then SC=checkov; FB=together; else SC=checkov,kics,kubescape; fi
  [ $c = chain ] && FB=chain
  [ $c = together ] && FB=together
  n=$(python -c "import json; print(len(json.load(open('runs/round4_$c.json'))))")
  for attempt in 1 2 3 4 5 6; do
    SCANNERS=$SC python -u run_iterative.py --pkg $P --cases runs/round4_$c.json --model pixtral-large \
      --max-iter 1 --feedback $FB --sleep 60 --out runs/px_r4_$c
    done_n=$(ls runs/px_r4_$c/gated/case_*/case_result.json 2>/dev/null | wc -l)
    echo "$c: $done_n / $n done (attempt $attempt) $(date)"
    [ "$done_n" -ge "$n" ] && break
    echo "waiting 1h (quota or API errors)"; sleep 3600
  done
  # put each new repair in place as round_4 of the original 150-resource run
  rm -rf runs/px_r4_eval_$c; mkdir -p runs/px_r4_eval_$c
  for d in runs/px_r4_$c/loop/case_*; do
    k=$(basename $d)
    [ -f $d/rounds/round_1.yaml ] && cp $d/rounds/round_1.yaml runs/px_large_$c/loop/$k/rounds/round_4.yaml
    ln -s ../px_large_$c/loop/$k runs/px_r4_eval_$c/$k
  done
  python -u evaluate_rounds.py runs/px_r4_eval_$c --chart-root $P --max-round 4 \
    --out runs/px_large_${c}_rounds4 > runs/px_large_${c}_rounds4_log.txt 2>&1
  echo "$c round 4 scored $(date)"
done

python round4_merge.py | tee runs/px_large_rounds_1to4.txt
git add make_round4.py round4_merge.py run_round4.sh runs/round4_*.json runs/px_r4_* runs/px_large_*_rounds4* \
        runs/px_large_rounds_1to4.* runs/px_large_*/loop/case_*/rounds/round_4.yaml
git commit -m "Add round 4 for resources not converged after 3 rounds" && git push
echo "ROUND4 FINISHED $(date)"
