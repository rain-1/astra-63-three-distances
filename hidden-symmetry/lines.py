"""Recover all affine lines of the length-39 code from the metric alone."""

from collections import Counter
from itertools import product

from symmetry import V, code, dot, times


def enc(v):
    a, b, c, d = v
    return a * 512 + b * 64 + c * 8 + d


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    S = code(39)
    # A neighbor is a word at distance 32. XOR implements message addition.
    E = {
        enc(v)
        for v in product(range(8), repeat=4)
        if sum(not dot(v, x) for x in S) == 7
    }
    assert len(E) == 1911
    P = [sum(1 << (x ^ y) for x in E) for y in range(4096)]
    H = [0] * 4096
    d = {}
    for v in V:
        u = enc(v)
        a = P[0] & P[u]
        hist = Counter(
            (j in E, (j ^ u) in E, (P[j] & a).bit_count())
            for j in range(1, 4096)
            if j != u
        )
        col = d.setdefault((u in E, tuple(sorted(hist.items()))), len(d) + 1)
        for j in range(1, 8):
            H[enc(times(j, v))] = col
    assert len(d) == 14 and H.count(0) == 1
    print("Pair colors with multiplicities", sorted(Counter(H[1:]).values()))
    bins = {c: [i for i, x in enumerate(H) if x == c] for c in d.values()}
    Q = [sum(1 << (i ^ j) for i in bins.get(x, [])) for j, x in enumerate(H)]
    good = Counter()
    bad = Counter()
    # Translations and simultaneous nonzero scalings reduce ordered pairs
    # to (0,u), one u per projective direction. Color equality is intrinsic.
    for v in V:
        u = enc(v)
        a = P[0] & P[u]
        z = {enc(times(k, v)) for k in range(2, 8)}
        c = H[u]
        b = Q[u] & sum(1 << i for i in bins[c])
        # Each true line has five further points for an ordered triple.
        cand = {j for j in bins[c] if H[j ^ u] == c and (Q[j] & b).bit_count() >= 5}
        assert z <= cand
        for j in cand:
            key = (c, (P[j] & a).bit_count())
            (good if j in z else bad)[key] += 1
    assert not (set(good) & set(bad)) and sum(good.values()) == 585 * 6
    print(
        "Candidate triples after normalization", sum(good.values()) + sum(bad.values())
    )
    print("Collinear", sorted(good.items()))
    print("Noncollinear", sorted(bad.items()))
    print("The two sets of (color, common neighbor count) are disjoint.")


if __name__ == "__main__":
    main()
