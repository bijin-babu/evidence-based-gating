# Usage: source env.sh
conda activate llmsecconfig
export P=~/research/LLM_SecConFig_submission
export KICS_HOME=$P/kics
export SCANNERS=checkov,kics,kubescape
export KUBESCAPE_ARTIFACTS=~/research/kubescape_rules_2026-10-22
export PATH=$HOME/.local/bin:$PATH
echo "Project environment ready: scanners=$SCANNERS"
