#!/bin/bash
# Builds the anonymous supplementary archive. Raw data, per-post arrays and the virtual
# environment are excluded: the supplement ships code, aggregate results and documentation only.
set -e
cd "$(dirname "$0")"
out=../supplement.zip
rm -f "$out"
zip -qr "$out" README.md DATA.md PROOFS.md package_supplement.sh code results \
    -x "*.pyc" "*/__pycache__/*" "results/log_*" ".venv/*" "data/*"
echo "wrote $out"; unzip -l "$out" | tail -1
