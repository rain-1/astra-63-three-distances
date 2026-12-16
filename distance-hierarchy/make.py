"""Print one pair of length-minimal generator matrices."""

from argparse import ArgumentParser

from hierarchy import Field, labels, matrix, params, rows

if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "levels",
        type=int,
        help="number of attained distance labels needed, at least two",
    )
    a = parser.parse_args()
    if a.levels < 2:
        parser.error("at least two levels are needed")
    r = a.levels - 1
    q, n, d = params(r)
    F = Field(q)
    print(f"[{n},2,{d}] over GF({q})")
    print(
        f"Elements are base-{F.p} digits in ascending polynomial degree, with the constant digit least significant."
    )
    if F.m > 1:
        print(f"Modulus is X^{F.m} plus the polynomial encoded by {F.modulus}.")
    for name, L in zip("AB", labels(r, F)):
        print(name)
        print(rows(matrix(F, r, L)))
