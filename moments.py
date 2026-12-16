"""Small integer calculations for the three projection arguments."""

from fractions import Fraction as Q
from math import comb
from itertools import product


def spectra(m, r):
    # Solve for the final three counts using the three incidence moments.
    # Loop over all possibilities for a0,...,a_(r-3).
    for a in product(range(74), repeat=r - 2):
        u = r - 2
        lines = 73 - sum(a)
        incidence = 9 * m - sum(i * x for i, x in enumerate(a))
        pairs = comb(m, 2) - sum(comb(i, 2) * x for i, x in enumerate(a))
        top = pairs - u * incidence + comb(u + 1, 2) * lines
        mid = incidence - u * lines - 2 * top
        low = lines - top - mid
        if min(top, mid, low) >= 0:
            yield a + (low, mid, top)


def charge(a):
    return sum(Q(x, i + 1) for i, x in enumerate(a))


def moments(a, m):
    assert sum(a) == 73
    assert sum(i * z for i, z in enumerate(a)) == 9 * m
    assert sum(comb(i, 2) * z for i, z in enumerate(a)) == comb(m, 2)


if not __debug__:
    raise RuntimeError("Keep assertions enabled")

# Spectra in Betten et al., Table 1, cases 72, 88, 95, 108.
a42 = [
    (2, 0, 3, 0, 18, 0, 50),
    (3, 0, 0, 0, 21, 0, 49),
    (3, 0, 0, 7, 0, 21, 42),
    (4, 0, 0, 0, 6, 24, 39),
]
for a in a42:
    moments(a, 42)
    print("42", a, charge(a))
assert min(map(charge, a42)) == Q(481, 35)
assert 43 * Q(481, 35) > 585

remaining = []
for a in spectra(25, 4):
    moments(a, 25)
    if a[1] + 2 * a[2] <= 25 and a[0] + a[1] <= 17 and 26 * charge(a) <= 585:
        remaining.append(a)
print("25", remaining)
assert sorted((sum(a[:2]), a[1]) for a in remaining) == [
    (14, 9),
    (15, 11),
    (16, 12),
    (16, 13),
    (17, 13),
    (17, 14),
]

without = []
for a in spectra(33, 5):
    moments(a, 33)
    if 2 * a[2] > 4 * a[4]:
        continue
    assert a[0] + a[1] >= 2
    if not a[1]:
        without.append(charge(a))
T = min(without)
A = charge((4, 5, 0, 0, 28, 36))
B = charge((0, 9, 0, 16, 0, 48))
print("33", T, A, B)
assert T == Q(17629, 1020) and A > T > B
assert 34 * T > 585 and 6 * B + 4 * A + 24 * T > 585
print("At most six exceptional points would give at least", 6 * B + 4 * A + 24 * T)
