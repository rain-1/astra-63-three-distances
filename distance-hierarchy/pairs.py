"""Output the two distances of every distinct unordered message pair."""

import csv
import sys
from itertools import combinations

from tiny import distances

if __name__ == "__main__":
    A, B = distances("2"), distances("4")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("x1", "y1", "x2", "y2", "distance_a", "distance_b"))
    for u, v in combinations(range(64), 2):
        writer.writerow((*divmod(u, 8), *divmod(v, 8), A[u][v], B[u][v]))
