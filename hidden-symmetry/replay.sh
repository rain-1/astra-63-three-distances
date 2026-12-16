#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
src=$PWD
if [[ -f SHA256SUMS ]]; then sha256sum --quiet -c SHA256SUMS; fi
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
cp G*.txt symmetry.py census.py metric.py intrinsic.py lines.py parents.py repairs.cpp pairs.cpp make.py example.py "$tmp"
cd "$tmp"
for job in parents example census metric lines; do
  echo "Running $job"
  python3 "$job.py" > "$job.log"
  diff -u "$src/$job.log" "$job.log"
done
for csv in "$src"/classes-*.csv; do
  cmp "$csv" "$(basename "$csv")"
done
echo "Running completion search"
g++ -std=c++17 -O3 repairs.cpp -o repairs
for n in 29 39 44; do ./repairs "$n"; done > repairs.log
diff -u "$src/repairs.log" repairs.log
python3 make.py 39 1 | cmp G39.txt -
echo "Checking nearest-neighbor graphs"
g++ -std=c++17 -O3 pairs.cpp -o pairs
./pairs > pairs.log
diff -u "$src/pairs.log" pairs.log
echo "All enumerations, matrix checks and logs agree."
