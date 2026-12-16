"""Verify binary simplex concatenations by exact character sums over all messages."""

from collections import Counter

from hierarchy import Field, matrix


def griesmer(k, d):
    return sum((d + (1 << i) - 1) >> i for i in range(k))


def data(r, m=None):
    if r < 2:
        raise ValueError("Use r >= 2")
    h = r + 1
    S = h * (h + 1) // 2 + (2 if r == 2 else 0)
    if m is None:
        m = max(3, S - S.bit_count() - (S & -S).bit_length() + 2)
    q = 2**m
    k = 2 * m
    assert q > S and q + 1 - (r + 1 + (2 if r == 2 else 0)) >= 2
    n = h * (q + 1) - S
    d = n - h
    N = n * (q - 1)
    D = d * (q // 2)
    assert N < griesmer(k, D + 1)
    assert N - griesmer(k, D) == S - S.bit_count()
    print("r", r, "m", m, "binary", N, k, D, "Griesmer(D+1)", griesmer(k, D + 1))
    return q, N, D


def columns(F, r):
    # A nonzero binary functional on each field-valued coordinate.
    q = F.q
    g = F.primitive
    if r == 2:
        a, b = g, F.mul(g, g)
        A = {0: 1, 1: 1, q: 1, a: 2, b: 3}
    else:
        a, b = 1, g
        A = {0: 1, q: 2, a: r, b: r + 1}
        free = (i for i in range(q) if i not in A)
        for z in range(3, r):
            A[next(free)] = z
    B = {**A, a: r + 1, b: r}
    for L in (A, B):
        yield matrix(F, r, L)


def weights(q, cols):
    # Each nonzero binary linear functional on the field occurs exactly once.
    # Build the masks using the images of the 2m basis vectors.
    m = q.bit_length() - 1
    hist = [0] * (q * q)
    F = Field(q)
    for (a, b), count in Counter(cols).items():
        vals = [F.mul(1 << i, v) for v in (a, b) for i in range(m)]
        for l in range(1, q):
            v = sum((((z & l).bit_count() & 1) << j) for j, z in enumerate(vals))
            hist[v] += count
    assert hist[0] == 0
    length = sum(hist)
    step = 1
    while step < len(hist):
        for i in range(0, len(hist), step * 2):
            for j in range(i, i + step):
                a, b = hist[j], hist[j + step]
                hist[j], hist[j + step] = a + b, a - b
        step *= 2
    return [(length - t) // 2 for t in hist]


def check(r):
    q, N, D = data(r)
    A, B = columns(Field(q), r)
    assert len(A) * (q - 1) == len(B) * (q - 1) == N
    x, y = weights(q, A), weights(q, B)
    assert Counter(x) == Counter(y)
    assert set(x) == {0} | {D + j * (q // 2) for j in range(r + 2)}
    assert all(a == b or min(a, b) >= D + r * q // 2 for a, b in zip(x, y))
    assert x != y
    print("binary weights", sorted(Counter(x).items()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check(2)
    check(3)
    for r in range(4, 9):
        data(r)
