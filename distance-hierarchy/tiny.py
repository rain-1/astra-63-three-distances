"""Check the 64-word pair directly from page 1 using Python alone."""

from collections import Counter
from itertools import combinations


def mul(x, y):
    # Polynomial multiplication mod w^3+w+1 over GF(2).
    z = 0
    while y:
        if y & 1:
            z ^= x
        y >>= 1
        x = (x << 1) ^ (11 if x & 4 else 0)
    return z


def distances(last):
    R = "110011333555666777" + last
    S = "0011111111111111111"
    assert len(R) == len(S) == 19
    columns = list(zip(map(int, R), map(int, S)))
    words = [
        tuple(mul(x, a) ^ mul(y, b) for a, b in columns)
        for x in range(8)
        for y in range(8)
    ]
    assert len(set(words)) == 64
    return [[sum(i != j for i, j in zip(x, y)) for y in words] for x in words]


def triangles(D):
    hist = Counter()
    for o in range(64):
        friends = [x for x in range(64) if D[o][x] == 17]
        for u, v in combinations(friends, 2):
            if D[u][v] == 18:
                hist[sum(D[o][x] == D[u][x] == D[v][x] == 16 for x in range(64))] += 1
    return hist


def run():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    A, B = distances("2"), distances("4")
    pairs = list(combinations(range(64), 2))
    assert all(Counter(row) == {0: 1, 16: 28, 17: 21, 18: 7, 19: 7} for row in A + B)
    assert all(min(A[i][j], 18) == min(B[i][j], 18) for i, j in pairs)
    print(
        "Number of pairs",
        len(pairs),
        "per label",
        sorted(Counter(A[i][j] for i, j in pairs).items()),
    )
    assert sum(A[i][j] != B[i][j] for i, j in pairs) == 448
    for D, expected, v, visible in (
        (A, 4, 40, [(1, 7), (2, 6), (3, 4), (6, 2)]),
        (B, 6, 56, [(2, 6), (2, 7), (3, 5), (5, 6), (5, 7), (6, 3)]),
    ):
        hist = triangles(D)
        print("Common neighbors, occurrences for all centers", sorted(hist.items()))
        assert hist == {expected: 1344}
        assert D[0][1] == D[0][v] == 17 and D[1][v] == 18
        # Page 8. Fix the earlier direction among infinity, zero and one
        # by scaling, then vary the point on the second direction.
        cases = [(1, v), (1, 54 if D is A else 18), (8, 63 if D is A else 27)]
        for (i, j), step in zip(cases, (8, 9, 9)):
            assert D[0][i] == D[0][j] == 17
            assert [s * step for s in range(1, 8) if D[i][s * step] == 18] == [j]
            assert (
                sum(D[0][t] == D[i][t] == D[j][t] == 16 for t in range(64)) == expected
            )
        assert [
            divmod(x, 8) for x in range(64) if D[0][x] == D[1][x] == D[v][x] == 16
        ] == visible
        seen = {0}
        for _ in range(2):
            seen.update({j for i in seen for j in range(64) if D[i][j] == 16})
        assert len(seen) == 64
    assert 19 * 8 // 9 == 16
    print("The two length-19 distance metrics cannot be isometric.")


if __name__ == "__main__":
    run()
