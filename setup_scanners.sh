#!/usr/bin/env bash
# Install the extra scanners and kubeconform into ~/.local/bin (Ubuntu / WSL).
# Checkov is already installed in the llmsecconfig conda environment.
set -e
mkdir -p "$HOME/.local/bin"
export PATH="$HOME/.local/bin:$PATH"
grep -q 'HOME/.local/bin' "$HOME/.bashrc" || echo 'export PATH="$HOME/.local/bin:$PATH"' >> "$HOME/.bashrc"

echo "== Kubescape"
curl -sSL https://raw.githubusercontent.com/kubescape/kubescape/master/install.sh | /bin/bash
# the installer puts kubescape in ~/.kubescape/bin; link it next to the others
[ -x "$HOME/.kubescape/bin/kubescape" ] && ln -sf "$HOME/.kubescape/bin/kubescape" "$HOME/.local/bin/kubescape"

echo "== Trivy"
curl -sSfL https://raw.githubusercontent.com/aquasecurity/trivy/main/contrib/install.sh | sh -s -- -b "$HOME/.local/bin"

echo "== kubeconform"
curl -sSL https://github.com/yannh/kubeconform/releases/latest/download/kubeconform-linux-amd64.tar.gz \
  | tar xz -C "$HOME/.local/bin" kubeconform

echo
echo "Installed versions (record these in your report):"
checkov --version || echo "checkov: activate the llmsecconfig env first"
kubescape version 2>/dev/null | head -1
trivy --version | head -1
kubeconform -v
echo
echo "KICS is optional. With three scanners a majority is 2 of 3, which avoids ties."
