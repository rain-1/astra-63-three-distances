"""Check coordinate-free metric invariants of the representatives in the CSV files."""

import csv
import json
from collections import Counter
from itertools import combinations
from math import comb
from pathlib import Path

from intrinsic import certify, stabilize
from symmetry import V, add, code, dot, norm, times


def check(n, levels):
    S = code(n)
    planes = [sum(1 << j for j, x in enumerate(S) if not dot(h, x)) for h in V]
    cap = max(p.bit_count() for p in planes)
    assert cap == {29: 6, 39: 7, 44: 8}[n]
    for k in levels:
        assert (
            [r[:k] for r in Path(f"G{n}.txt").read_text().split()]
            == Path(f"G{k}.txt").read_text().split()
            if Path(f"G{k}.txt").exists()
            else True
        )
    toPlanes = [
        sum(1 << i for i, c in enumerate(planes) if c >> j & 1) for j in range(n)
    ]
    lines = []
    for i, j in combinations(range(n), 2):
        others = [
            S.index(z)
            for a in range(1, 8)
            if (z := norm(add(S[i], times(a, S[j])))) in S
        ]
        if n == 39:
            assert len(others) <= 1
        for q in others:
            if q > j:
                lines.append((i, j, q))
    if n == 39:
        assert len(lines) == 91
        assert Counter(p.bit_count() for p in planes) == {3: 312, 7: 273}
        # Count ordered representations of nonzero field vectors as differences.
        directions = [times(a, x) for x in S for a in range(1, 8)]
        freq = Counter(add(x, y) for x in directions for y in directions)
        assert len(freq) == 4096 and len(set(directions)) == 273
        for x in directions:
            assert freq[x] == 20
        assert Counter(freq.values()) == {273: 1, 20: 273, 18: 3822}
        print("Difference counts", sorted(Counter(freq.values()).items()))
    figures = {}
    for k in levels:
        sizes = []
        weights = Counter()
        initial = Counter()
        refined = Counter()
        with open(f"classes-{k}.csv") as f:
            rows = list(csv.DictReader(f))
        for r in rows:
            removed = {int(t) - 1 for t in r["remove_1_based"].split()}
            J = set(range(n)) - removed
            assert len(J) == k
            E = sum(1 << j for j in removed)
            masks = [0] * (cap + 1)
            for i, c in enumerate(planes):
                masks[(c & ~E).bit_count()] |= 1 << i
            w = tuple(7 * x.bit_count() for x in masks)
            assert w[-1] > 0 and w == tuple(
                int(r["A" + str(k - i)]) for i in range(cap + 1)
            )
            weights[w] += 1
            if n == 39:
                nbr = {j: set() for j in J}
                for l in lines:
                    if removed.isdisjoint(l):
                        for j in l:
                            nbr[j].update(set(l) - {j})
                deg = {j: len(nbr[j]) for j in J}
                raw = tuple(sorted(deg.values()))
                sig = tuple(
                    sorted((deg[j], tuple(sorted(deg[t] for t in nbr[j]))) for j in J)
                )
                if k < 39:
                    sizes.append(certify(S, stabilize(nbr), toPlanes))
                if k == 38:
                    m = next(iter(removed)) + 1
                    selected = {j for j in J if deg[j] == 12}
                    g = {
                        j + 1: sorted(t + 1 for t in nbr[j] & selected)
                        for j in selected
                    }
                    triangles = (
                        sum(len(nbr[j] & nbr[t]) for j in J for t in nbr[j]) // 6
                    )
                    print(
                        "remove",
                        m,
                        "triangles",
                        triangles,
                        "degree-12 induced degrees",
                        sorted(map(len, g.values())),
                    )
                    figures[m] = g
            else:
                colors = {
                    j: tuple((toPlanes[j] & b).bit_count() for b in masks) for j in J
                }
                raw = sig = tuple(sorted(colors.values()))
                sizes.append(certify(S, colors, toPlanes))
            initial[raw] += 1
            refined[sig] += 1
        assert len(refined) == len(rows)
        assert sum(int(r["orbit_size"]) for r in rows) == comb(n, k)
        print(
            k,
            "spectra",
            len(weights),
            "first invariant",
            len(initial),
            "final",
            len(refined),
            "most frequent",
            weights.most_common(1)[0],
        )
        if k != 39:
            assert len(sizes) == len(rows)
            print(k, "resolved columns min and max", min(sizes), max(sizes))
        if k == 34:
            print(
                "prefix shares spectrum with",
                weights[
                    tuple(
                        7 * sum((p & ((1 << k) - 1)).bit_count() == j for p in planes)
                        for j in range(cap + 1)
                    )
                ]
                - 1,
                "others",
            )
    if n == 39:
        print(json.dumps(figures, sort_keys=True))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check(29, range(26, 30))
    check(39, range(34, 40))
    check(44, range(43, 45))
