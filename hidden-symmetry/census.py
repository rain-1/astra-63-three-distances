"""Enumerate all puncturing orbits, cross-check with Burnside, and write class lists."""

import csv
from collections import Counter
from itertools import combinations
from math import comb

from symmetry import Path, V, code, dot, group


def cycles(p):
    left = set(range(len(p)))
    ret = []
    while left:
        j = min(left)
        i = 0
        while j in left:
            left.remove(j)
            j = p[j]
            i += 1
        ret.append(i)
    return tuple(sorted(ret))


def compose(p, q):
    return tuple(p[i] for i in q)


def expected_orbits(G, r):
    total = 0
    for p in G:
        a = [1] + [0] * r
        for l in cycles(p):
            for j in range(r, l - 1, -1):
                a[j] += a[j - l]
        total += a[r]
    assert total % len(G) == 0
    return total // len(G)


def mask(indices):
    return sum(1 << j for j in indices)


def unpack(m):
    return tuple(j for j in range(m.bit_length()) if m >> j & 1)


def spectrum(X, removed, h):
    a = [0] * (h + 1)
    for b in X:
        a[(b & ~removed).bit_count()] += 1
    return tuple(a)


def classes(N, r, G, X, h):
    seen = set()
    sizes = Counter()
    specs = Counter()
    rep_example = None
    n = N - r
    orig = mask(range(n, N))
    with open(f"classes-{n}.csv", "w") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(
            [
                "remove_1_based",
                "orbit_size",
                "projective_group_order",
                "original_matrix_class",
            ]
            + ["A" + str(n - j) for j in range(h + 1)]
        )
        for J in combinations(range(N), r):
            E = mask(J)
            if E in seen:
                continue
            orbit = {mask(p[j] for j in J) for p in G}
            assert E in orbit and len(G) % len(orbit) == 0
            seen.update(orbit)
            stab = len(G) // len(orbit)
            sizes[stab] += 1
            spec = spectrum(X, E, h)
            assert spec[h] and sum(spec) == 585
            specs[spec] += 1
            out.writerow(
                [" ".join(str(j + 1) for j in J), len(orbit), stab, int(orig in orbit)]
                + [7 * x for x in spec]
            )
            if orig in orbit:
                rep_example = (J, stab, spec)
    assert len(seen) == comb(N, r)
    assert sum(sizes.values()) == expected_orbits(G, r)
    if Path(f"G{n}.txt").exists():
        assert code(n) == code(N)[:n]
        assert rep_example[2] == spectrum(X, orig, h)
        H = group(code(n))
        assert len(H) == rep_example[1]
    print(
        n,
        "d",
        n - h,
        "classes",
        sum(sizes.values()),
        "spectra",
        len(specs),
        "largest",
        max(specs.values()),
        "groups",
        sorted(sizes.items()),
        "prefix stab",
        rep_example[1],
        flush=True,
    )


def run(N, h, R):
    S = code(N)
    assert len(set(S)) == N
    X = [mask(i for i, v in enumerate(S) if not dot(v, t)) for t in V]
    assert max(x.bit_count() for x in X) == h
    Graw = group(S)
    G = {p for k, p in Graw}
    assert len(G) == len(Graw) and all(k == 0 for k, p in Graw)
    assert all(compose(p, q) in G for p in G for q in G)
    G = sorted(G)
    print("parent", N, "planes", spectrum(X, 0, h), "group", len(G))
    for key, v in sorted(Counter(cycles(p) for p in G).items()):
        print(v, "elements", sorted(Counter(key).items()))
    if N == 39:
        a = next(p for p in G if cycles(p) == (13, 13, 13))
        b = next(p for p in G if max(cycles(p)) == 4)
        z = list(range(N))
        powers = [tuple(z)]
        for _ in range(12):
            powers.append(compose(a, powers[-1]))
        print(
            "conjugation exponent",
            next(j for j, p in enumerate(powers) if compose(b, a) == compose(p, b)),
        )
    for r in range(R + 1):
        classes(N, r, G, X, h)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for args in [(29, 6, 3), (39, 7, 5), (44, 8, 1)]:
        run(*args)
