"""Page 8, directly counting without eigenvalues or any other script."""

from collections import Counter
from pathlib import Path


def multiply(a, b):
    # Polynomial basis of GF(8) modulo w^3 + w + 1
    result = 0
    while b:
        if b & 1:
            result ^= a
        b >>= 1
        a <<= 1
        if a & 8:
            a ^= 0b1011
    return result


rows = Path(__file__).with_name("G39.txt").read_text().split()
columns = list(zip(*(map(int, row) for row in rows)))


def symbol(message, column):
    result = 0
    for i, coefficient in enumerate(column):
        result ^= multiply((message >> (3 * i)) & 7, coefficient)
    return result


for deletion in [1, 14]:
    kept = columns[: deletion - 1] + columns[deletion:]
    weights = [sum(symbol(x, s) != 0 for s in kept) for x in range(4096)]
    print("Deleted", deletion, "weight counts", sorted(Counter(weights).items()))
    # For a linear code d(x,y) is the weight of the word for the message x+y.
    # In characteristic 2 that sum is bitwise XOR in this representation.
    d = min(weights[1:])
    neighbors = {x for x, w in enumerate(weights) if w == d}
    counts = Counter(sum((y ^ z) in neighbors for z in neighbors) for y in neighbors)
    print("Shared nearest neighbors and multiplicities", sorted(counts.items()))
