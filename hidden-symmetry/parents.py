"""Quasi-cyclic constructions recorded in Grassl's tables for lengths 26,35,43."""

from collections import Counter
from itertools import product
from pathlib import Path

from symmetry import V, code, dot


def mul(a, b):
    z = 0
    while b:
        if b & 1:
            z ^= a
        b >>= 1
        a = (a << 1) ^ (11 if a & 4 else 0)
    return z


W = [1]
for _ in range(6):
    W.append(mul(W[-1], 2))
W.append(0)
blocks = {
    26: ["4504140", "6100065", "4455605", "1410254"],
    34: ["362611333-200", "6220-2--541-3", "633-1-4526063"],
    43: [
        "0061",
        "01--",
        "0-1-",
        "0023",
        "000-",
        "030-",
        "026-",
        "0003",
        "034-",
        "0165",
        "0026",
    ],
}


def weights(rows):
    hist = Counter()
    columns = list(zip(*(map(int, r) for r in rows)))
    for m in product(range(8), repeat=4):
        if any(m):
            hist[
                sum(
                    bool(mul(m[0], a) ^ mul(m[1], b) ^ mul(m[2], c) ^ mul(m[3], d))
                    for a, b, c, d in columns
                )
            ] += 1
    return hist


if not __debug__:
    raise RuntimeError("Keep assertions enabled")
for n, polys in blocks.items():
    r = len(polys[0])
    assert all(len(p) == r for p in polys)
    rows = [
        "".join(
            str(W[7 if c == "-" else int(c)]) for p in polys for c in p[-i:] + p[:-i]
        )
        for i in range(4)
    ]
    length = len(rows[0])
    assert Path(f"G{length}.txt").read_text().split() == rows
    print(length, sorted(weights(rows).items()))


S = code(28)
tight = [t for t in V if sum(not dot(t, x) for x in S) == 6]
choices = [x for x in V if all(dot(t, x) for t in tight)]
assert choices == [(1, 5, 7, 6)]
assert code(29) == S + choices
print("Unique extension at plane bound six", choices)
for n in (26, 27, 29, 34, 35, 43):
    print(n, sorted(weights(Path(f"G{n}.txt").read_text().split()).items()))
