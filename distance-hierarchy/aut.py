"""Independent graph checks with nauty. Each color has a separate linked copy of the vertices."""

import pynauty as pn

from hierarchy import Field, full_table, labels, matrix, params
from symmetry import example


def graph(D, levels):
    n = len(D)
    m = min(D[0][1:])
    cells = []
    adj = {}
    for a in range(levels):
        cells.append(set(range(a * n, (a + 1) * n)))
        for i in range(n):
            adj[a * n + i] = [a * n + j for j in range(n) if D[i][j] == m + a] + [
                b * n + i for b in range(levels) if a != b
            ]
    return pn.Graph(n * levels, adjacency_dict=adj, vertex_coloring=cells)


def order(G):
    _, f, e, _, _ = pn.autgrp(G)
    return round(f * 10**e)


def check(r):
    q, _, _ = params(r)
    F = Field(q)
    A, B = labels(r, F)
    X, Y = [full_table(F, matrix(F, r, D)) for D in [A, B]]
    for t in range(1, r + 2):
        G, H = [graph(D, t) for D in (X, Y)]
        yes = pn.isomorphic(G, H)
        orders = [order(L) for L in (G, H)]
        print("r", r, "levels", t, "isomorphic", yes, "orders", *orders, flush=True)
        assert yes == (t <= r)
        if r == 2 and t >= r:
            assert orders == [1344, 1344]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check(1)
    check(2)
    check(3)
    check(4)
    F, A, B = example(2)
    for t in (2, 3):
        X, Y = [graph(full_table(F, matrix(F, 2, L)), t) for L in (A, B)]
        print("extra symmetry", t, pn.isomorphic(X, Y), order(X), order(Y))
        assert pn.isomorphic(X, Y) == (t == 2)
        assert order(X) == (2420 if t == 2 else 1210) and order(Y) == 2420
