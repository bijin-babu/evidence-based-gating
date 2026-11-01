#!/bin/bash
# Pixtral Large pilot: 10 resources x 4 conditions. Safe to re-run: finished cases are skipped.
cd ~/research/gate_kit && source ~/miniconda3/etc/profile.d/conda.sh && source env.sh
M=pixtral-large
python run_remediation.py --pkg $P --cases pilot_cases.json --condition baseline --model $M --retry 1 --out runs/px_pilot_baseline
# baseline cases that failed with an API error are re-done once
grep -l '"status": "error' runs/px_pilot_baseline/case_*/case_result.json 2>/dev/null | xargs -r -n1 dirname | xargs -r rm -rf
python run_remediation.py --pkg $P --cases pilot_cases.json --condition baseline --model $M --retry 1 --out runs/px_pilot_baseline
SCANNERS=checkov python run_iterative.py --pkg $P --cases pilot_cases.json --model $M --max-iter 3 --sleep 60 --out runs/px_pilot_checkov_only
python run_iterative.py --pkg $P --cases pilot_cases.json --model $M --max-iter 3 --sleep 60 --out runs/px_pilot_together
python run_iterative.py --pkg $P --cases pilot_cases.json --model $M --max-iter 3 --sleep 60 --feedback chain --out runs/px_pilot_chain
echo "PILOT FINISHED $(date)"
