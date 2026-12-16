"""Emit the four rows of a representative matrix. Example: python3 make.py 34 1"""

import argparse
import csv
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument(
    "length", type=int, choices=[26, 27, 28, 29, 34, 35, 36, 37, 38, 39, 43, 44]
)
parser.add_argument(
    "index", type=int, help="1-based data row in classes-N.csv, excluding the header"
)
args = parser.parse_args()
k = args.length
base = Path(__file__).resolve().parent
n = 29 if k <= 29 else (39 if k <= 39 else 44)
with (base / f"classes-{k}.csv").open() as f:
    row = next(
        (row for i, row in enumerate(csv.DictReader(f), 1) if i == args.index), None
    )
if row is None:
    parser.error("No such data row")
removed = set(map(int, row["remove_1_based"].split()))
for line in (base / f"G{n}.txt").read_text().split():
    print("".join(a for i, a in enumerate(line, 1) if i not in removed))
