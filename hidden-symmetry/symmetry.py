"""Exact projective semilinear stabilizers by images of one frame."""

from itertools import product
from pathlib import Path


def mul(a, b):
    s = 0
    while b:
        if b & 1:
            s ^= a
        a = (a << 1) ^ (11 if a >= 4 else 0)
        b >>= 1
    return s


M = [[mul(a, b) for b in range(8)] for a in range(8)]
inv = [0] + [M[i].index(1) for i in range(1, 8)]


def times(a, x):
    return tuple(M[a][i] for i in x)


def add(x, y):
    return tuple(i ^ j for i, j in zip(x, y))


def norm(x):
    return times(inv[next(t for t in x if t)], x)


def dot(x, y):
    return M[x[0]][y[0]] ^ M[x[1]][y[1]] ^ M[x[2]][y[2]] ^ M[x[3]][y[3]]


def frob(x):
    return tuple(M[t][t] for t in x)


V = [x for x in product(range(8), repeat=4) if next((t for t in x if t), 0) == 1]


def code(n):
    return [
        norm(tuple(map(int, x))) for x in zip(*Path(f"G{n}.txt").read_text().split())
    ]


def reduce(rows):
    rows = list(rows)
    for j in range(len(rows)):
        r = next((k for k in range(j, len(rows)) if rows[k][j]), None)
        if r is None:
            return
        rows[j], rows[r] = rows[r], rows[j]
        rows[j] = times(inv[rows[j][j]], rows[j])
        for k in range(len(rows)):
            if k != j:
                rows[k] = add(rows[k], times(rows[k][j], rows[j]))
    return [x[4:] for x in rows]


def axes(frame):
    # Rescale four independent columns so their sum represents the fifth point.
    a = reduce(zip(*frame))
    if a is None or any(not x[0] for x in a):
        return
    return [times(x[0], p) for x, p in zip(a, frame)]


def matvec(A, x):
    return tuple(dot(r, x) for r in A)


def group(S):
    n = len(S)
    idx = {x: j for j, x in enumerate(S)}
    cuts = [{j for j, x in enumerate(S) if not dot(h, x)} for h in V]

    def colors(pairs):
        d = {}
        return [[d.setdefault(pairs(i, j), len(d)) for j in range(n)] for i in range(n)]

    a = colors(lambda i, j: tuple(sorted(len(c) for c in cuts if i in c and j in c)))
    for _ in range(2):
        a = colors(
            lambda i, j, prev=a: (
                prev[i][j],
                tuple(sorted((prev[i][k], prev[k][j]) for k in range(n))),
            )
        )

    # Order the search by rare colors. Backtrack if the next choice fails to extend to a frame.
    def find(L, images):
        if len(L) == 5:
            if axes([S[i] for i in L]):
                return L, images
            return
        scores = []
        for j in range(n):
            if j not in L:
                opts = [
                    U + [t]
                    for U in images
                    for t in range(n)
                    if a[t][t] == a[j][j]
                    and all(a[t][v] == a[j][u] for u, v in zip(L, U))
                ]
                scores.append((len(opts), j, opts))
        for _, j, opts in sorted(scores):
            new = L + [j]
            if len(new) == 4 and reduce(zip(*(S[i] for i in new))) is None:
                continue
            found = find(new, opts)
            if found:
                return found

    L, images = find([], [[]])
    A = axes([S[i] for i in L])
    eye = [tuple(int(j == i) for j in range(4)) for i in range(4)]
    R = reduce([x + y for x, y in zip(zip(*A), eye)])
    coords = [matvec(R, x) for x in S]
    G = []
    for U in images:
        Y = axes([S[i] for i in U])
        if Y is None:
            continue
        B = list(zip(*Y))
        xs = coords
        for k in range(3):
            perm = [idx.get(norm(matvec(B, x))) for x in xs]
            if None not in perm:
                assert [perm[i] for i in L] == U
                G.append((k, tuple(perm)))
            xs = [frob(x) for x in xs]
    return G
