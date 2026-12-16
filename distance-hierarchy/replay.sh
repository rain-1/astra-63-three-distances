#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if [[ $# -gt 1 || ( $# -gt 0 && "$*" != "--nauty" ) ]]; then
    echo 'Usage: bash replay.sh [--nauty]' >&2
    exit 2
fi
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c SHA256SUMS
work=$(mktemp -d)
trap 'rm -- "$work"/* && rmdir "$work"' EXIT
for job in tiny hierarchy many symmetry binary; do
    python3 "$job.py" > "$work/$job.log"
    diff -u "$job.log" "$work/$job.log"
    echo "$job passed"
done
python3 make.py 3 > "$work/matrices.txt"
python3 pairs.py > "$work/pairs.csv"
diff -u matrices.txt "$work/matrices.txt"
diff -u pairs.csv "$work/pairs.csv"
echo "Matrices and 2,016 pair distances verified"
if [[ "$*" == "--nauty" ]]; then
    uv run --with pynauty==2.8.8.1 python aut.py > "$work/aut.log"
    diff -u aut.log "$work/aut.log"
    echo "Colored graph checks passed"
fi
