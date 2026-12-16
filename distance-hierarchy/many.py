"""Exponential ambiguity in a single observed graph, with no extra automorphisms."""

from collections import Counter
from itertools import combinations
from math import comb

from hierarchy import Field, matrix, power_data


def family(r, p):
    assert r >= 2 and p >= 11 and power_data(p) == (p, 1)
    C = 2 + r * (r - 1) // 2
    m = (p - C) // (2 * r + 1)
    assert m >= 1

    def orbit(x):
        return {
            x,
            1 - x,
            pow(x, -1, p),
            pow(1 - x, -1, p),
            1 - pow(x, -1, p),
            x * pow(x - 1, -1, p),
        }

    O = {i % p for i in orbit(3)}
    assert len(O) == 6 and 2 not in O
    T = [3] + [t for t in range(2, p) if t not in O][: 2 * m - 1]
    assert len(T) == 2 * m
    fixed = {0: 1, p: 1, 1: 1}
    remaining = (i for i in range(2, p) if i not in T)
    for j in range(2, r):
        fixed[next(remaining)] = j

    def generate():
        for L in combinations(T, m):
            yield {**fixed, **{t: (r if t in L else r + 1) for t in T}}

    return m, generate


def check(r, p):
    m, gen = family(r, p)
    A = next(gen())
    F = Field(p)
    n = len(matrix(F, r, A))
    d = n - r - 1
    assert p + 1 - len(A) >= 2 and d == p * n // (p + 1)
    print("r", r, "q", p, "n", n, "d", d, "m", m, "classes", comb(2 * m, m))
    if m > 6:
        return
    seen = set()
    for L in gen():
        G = matrix(F, r, L)
        # Evaluate directly once per message direction.
        lengths = tuple(
            sum((u * x + v * y) % p != 0 for u, v in G)
            for x, y in ([(1, t) for t in range(p)] + [(0, 1)])
        )
        assert lengths == tuple(d + L.get(t, 0) for t in range(p + 1))
        assert Counter(L.values()) == Counter(A.values())
        assert all(min(r, L.get(t, 0)) == min(r, A.get(t, 0)) for t in range(p + 1))
        seen.add(lengths)
    assert len(seen) == comb(2 * m, m)
    print("  distinct directional metrics checked", len(seen))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for args in [(2, 11), (2, 31), (2, 101), (3, 47), (5, 73)]:
        check(*args)
