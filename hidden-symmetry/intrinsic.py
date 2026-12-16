"""Certify that every isometry of each representative is affine semilinear.
For the unpunctured length-39 code use lines.py instead.
"""

from collections import defaultdict
from itertools import combinations

from symmetry import axes, matvec, reduce


def stabilize(nbr):
    colors = {j: len(nbr[j]) for j in nbr}
    while True:
        d = {}
        new = {
            j: d.setdefault(
                (colors[j], tuple(sorted(colors[t] for t in nbr[j]))), len(d)
            )
            for j in nbr
        }
        if len(set(colors.values())) == len(d):
            return colors
        colors = new


def certify(S, colors, to_planes):
    # For each color with every subset of up to four points independent,
    # Boolean functions in its space depend on a single column.
    groups = defaultdict(list)
    for j, v in colors.items():
        groups[v].append(j)
    safe = []
    for L in groups.values():
        if len(L) > 9:
            continue  # optional conservative skip
        if any(
            (to_planes[j] & to_planes[k] & to_planes[l]).bit_count() != 1
            for j, k, l in combinations(L, 3)
        ):
            continue
        if any(
            to_planes[j] & to_planes[k] & to_planes[l] & to_planes[m]
            for j, k, l, m in combinations(L, 4)
        ):
            continue
        safe.extend(L)
    # Verify an explicit five-point frame with a sixth point outside its F2 subgeometry.
    for L in combinations(sorted(safe), 5):
        t = axes([S[j] for j in L])
        if t is None:
            continue
        eye = [tuple(int(j == i) for j in range(4)) for i in range(4)]
        R = reduce([x + y for x, y in zip(zip(*t), eye)])
        assert any(len(set(matvec(R, S[j])) - {0}) >= 2 for j in safe)
        return len(safe)
    raise AssertionError("missing frame")
