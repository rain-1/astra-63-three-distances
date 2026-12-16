"""Examples with extra symmetries of the partial metric as well as multiple completions."""

from collections import Counter
from itertools import count

from hierarchy import Field, full_table, matrix, power_data


def example(r):
    if r < 2:
        raise ValueError("Use r >= 2")
    S = (r + 1) ** 2 + 2
    p = next(i for i in count(S) if power_data(i) == (i, 1))
    F = Field(p)
    inv = lambda t: 0 if t == p else p if t == 0 else F.inv(t)
    A = {p: 1, 0: 1, 1: 1, 3: r, p - 1: r + 1, inv(3): r + 1}
    unused = (t for t in range(2, p - 1) if t not in A and t < inv(t))
    for j in range(2, r):
        t = next(unused)
        A[t] = A[inv(t)] = j
    B = {**A, 3: r + 1, p - 1: r}
    assert sum(A.values()) == S and Counter(A.values()) == Counter(B.values())
    assert min(A[3], A[inv(3)]) == r and A[3] != A[inv(3)]
    for t in range(p + 1):
        assert min(r, A.get(t, 0)) == min(r, A.get(inv(t), 0)) == min(r, B.get(t, 0))
    return F, A, B


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for r in range(2, 19):
        example(r)
    F, A, B = example(2)
    x, y = [full_table(F, matrix(F, 2, L)) for L in (A, B)]
    swap = [11 * (i % 11) + i // 11 for i in range(121)]
    assert all(
        min(24, x[i][j]) == min(24, y[i][j]) == min(24, x[swap[i]][swap[j]])
        for i in range(121)
        for j in range(121)
    )
    print("A weights", sorted(Counter(x[0]).items()))
    print("B weights", sorted(Counter(y[0]).items()))
    print("Weight of (1,3) before and after exchanging axes in A", x[0][14], x[0][34])
    assert (x[0][14], x[0][34]) == (24, 25)
