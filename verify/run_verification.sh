#!/bin/bash
# Verification kit: unit tests + independent recount + reproducibility spot check.
# Run on the VM (it has the scanners and the results):   ./verify/run_verification.sh
cd ~/research/gate_kit && source ~/miniconda3/etc/profile.d/conda.sh && source env.sh
pip install -q pytest scipy 2>/dev/null
mkdir -p runs
{
echo "=== 1. Unit tests $(date)"
python -m pytest verify/tests -v
echo; echo "=== 2. Recount + consistency: first 150"
python verify/verify_results.py --prefix px_large
echo; echo "=== 3. Re-score 10 random resources from scratch"
python verify/rescore_sample.py --prefix px_large --cond baseline --k 10
python verify/rescore_sample.py --prefix px_large --cond together --k 10
echo "=== DONE $(date)"
} 2>&1 | tee runs/verification_log.txt
