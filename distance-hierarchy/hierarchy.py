"""Length-minimal optimal two-dimensional pairs. GF(p^a) elements are base-p digits, constant first."""

from collections import Counter
from itertools import combinations, count, product
from math import isqrt


def power_data(q):
    if q < 2:
        return None
    p = next((i for i in range(2, isqrt(q) + 1) if q % i == 0), q)
    n = q
    a = 0
    while n % p == 0:
        a += 1
        n //= p
    return (p, a) if n == 1 else None


def minimal_q(r):
    if r < 1:
        raise ValueError("r must be positive")
    if r == 1:
        return 7
    if r == 2:
        return 8
    return next(i for i in count((r + 1) * (r + 2) // 2) if power_data(i))


class Field:
    """Find a primitive monic polynomial by testing the orbit of its residue X."""

    def __init__(self, q):
        self.q = q
        self.p, self.m = power_data(q)
        p = self.p
        self.neg = [self.map_digits(0, x, -1) for x in range(q)]
        for modulus in range(1, q):
            if modulus % p == 0:
                continue
            x = 1
            powers = []
            for _ in range(q - 1):
                powers.append(x)
                x = self.map_digits(x * p % q, modulus, -(x * p // q))
                if x == 1:
                    break
            if x == 1 and len(powers) == q - 1:
                break
        else:
            raise RuntimeError("no primitive polynomial")
        self.modulus = modulus
        self.primitive = powers[1 % (q - 1)]
        self.exp = powers * 2
        self.log = {x: i for i, x in enumerate(powers)}
        assert len(self.log) == q - 1 and 0 not in self.log

    def map_digits(self, x, y, scale):
        # x + scale*y coefficientwise modulo p
        p = self.p
        if self.m == 1:
            return (x + y * scale) % p
        if p == 2:
            return x ^ y if scale % 2 else x
        return sum(
            ((x // p**i + scale * (y // p**i)) % p) * p**i for i in range(self.m)
        )

    def add(self, x, y):
        return self.map_digits(x, y, 1)

    def mul(self, x, y):
        return self.exp[self.log[x] + self.log[y]] if x and y else 0

    def inv(self, x):
        return self.exp[self.q - 1 - self.log[x]]


def labels(r, F):
    q = F.q
    assert q == minimal_q(r)
    if r == 1:
        A = {t: 1 for t in (2, 3, 4, 5, 6)}
        B = A.copy()
        A.update({2: 2, 4: 2})
        B.update({2: 2, 3: 2})
    elif r == 2:
        A = {q: 1, 0: 1, 1: 1, 2: 2, 4: 3}
        B = {**A, 2: 3, 4: 2}
    elif r == 3:
        A = {q: 1, 0: 1, 1: 2, 2: 3, 3: 4}
        B = {**A, 2: 4, 3: 3}
    else:
        g = F.primitive
        A = {0: 2, q: 3, 1: r, g: r + 1}
        remaining = (t for t in range(q) if t not in A)
        for j in range(4, r):
            A[next(remaining)] = j
        for _ in range(1 + q - (r + 1) * (r + 2) // 2):
            A[next(remaining)] = 1
        B = {**A, 1: r + 1, g: r}
    return A, B


def matrix(F, r, D):
    """Expand the direction multiplicities. Use the page 1 column order over GF(8)."""
    q = F.q
    order = [q] + list(range(q))
    if r == 2 and q == 8:
        order = [8, 0, 1, 3, 5, 6, 7, 2, 4]
    return [
        ((1, 0) if t == q else (F.neg[t], 1))
        for t in order
        for _ in range(r + 1 - D.get(t, 0))
    ]


def rows(G):
    return "\n".join(" ".join(map(str, row)) for row in zip(*G))


def full_table(F, G):
    words = [
        tuple(F.add(F.mul(x, u), F.mul(y, v)) for u, v in G)
        for x, y in product(range(F.q), repeat=2)
    ]
    assert len(set(words)) == F.q**2
    return [[sum(s != t for s, t in zip(a, b)) for b in words] for a in words]


def connected(D, d):
    seen = {0}
    stack = [0]
    while stack:
        x = stack.pop()
        for y, a in enumerate(D[x]):
            if a == d and y not in seen:
                seen.add(y)
                stack.append(y)
    return len(seen) == len(D)


def triangle_counts(D):
    # GF(8) test anchored at zero. For triangles with sides 17,17,18
    # count the common neighbors of all three vertices in the distance-16 graph.
    near = [{j for j, a in enumerate(row) if a == 16} for row in D]
    return Counter(
        len(near[0] & near[u] & near[v])
        for u, v in combinations([j for j, a in enumerate(D[0]) if a == 17], 2)
        if D[u][v] == 18
    )


def params(r):
    q = minimal_q(r)
    return q, r * (q + 1) + 1, r * q


def test():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for r in range(1, 31):
        q, n, d = params(r)
        F = Field(q)
        A, B = labels(r, F)
        assert sum(A.values()) == sum(B.values()) == q
        assert set(A.values()) == set(range(1, r + 2)) and Counter(
            A.values()
        ) == Counter(B.values())
        assert q + 1 - len(A) >= 2
        assert d == q * n // (q + 1)
        assert all(
            u == v or min(u, v) >= r
            for u, v in zip(
                [A.get(i, 0) for i in range(q + 1)], [B.get(i, 0) for i in range(q + 1)]
            )
        )
        assert A != B and len(matrix(F, r, A)) == len(matrix(F, r, B)) == n
        if r >= 4:
            assert all((1 + F.p**j) % (q - 1) for j in range(F.m))
        if r <= 6 or r in [10, 20, 30]:
            print("required levels", r + 1, "q", q, "n", n, "d", d)
        if r > 4:
            continue
        X, Y = [full_table(F, matrix(F, r, L)) for L in (A, B)]
        assert all(
            (x if x < d + r else n) == (y if y < d + r else n)
            for row, col in zip(X, Y)
            for x, y in zip(row, col)
        )
        assert all(Counter(row) == Counter(X[0]) for row in X + Y)
        assert all(connected(D, d) and min(D[0][1:]) == d for D in (X, Y))
        for D in (X, Y):
            assert all(a == n if a > d + r else True for row in D for a in row)
        print("distances from zero", sorted(Counter(X[0]).items()))
        print(
            "changed pairs",
            sum(a != b for row, col in zip(X, Y) for a, b in zip(row, col)) // 2,
        )
        if r == 2:
            print("GF(8) modulus low digits", F.modulus)
            assert F.modulus == 3 and F.mul(2, 2) == 4
            for L in (A, B):
                print(rows(matrix(F, r, L)))
            print("two triangle tests", triangle_counts(X), triangle_counts(Y))
            assert triangle_counts(X) == {4: 21} and triangle_counts(Y) == {6: 21}


if __name__ == "__main__":
    test()
