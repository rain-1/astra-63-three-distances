# An infinite hierarchy of distance reconstruction

Research draft, 16 December 2026. The proofs are in **hierarchy.pdf**. This package contains the source, the exact small examples, and checks of the constructions. No external review or priority claim is implied.

## The 64-word example

Each code sends a pair of field elements to a word of length 19. Both have the largest possible minimum distance for 64 words over eight symbols. Each row of **pairs.csv** gives two distinct messages and their distances in both codes, with each unordered pair appearing once.

- Filter either distance column to 16 or 17. The selected pairs and their individual labels agree.
- In the other 448 rows the labels 18 and 19 are exchanged.
- To exclude a relabeling of the words, look for a triangle of side lengths 17, 17, 18. Count words at distance 16 from all three vertices. Across all 1,344 such triangles per code, A always gives four and B always gives six.

The digits 0 through 7 denote the coefficients of 1, w, w² in increasing bit order, with w³ = w + 1. The two rows under A or B in **matrices.txt** form its generator matrix. For message (x, y), multiply the first row by x, the second by y and add over this field.

## Reproduce

Use Python 3.10 or newer with assertions enabled. Run these commands in the unpacked directory.

```sh
python3 tiny.py
python3 make.py 3
bash replay.sh
bash replay.sh --nauty
```

The first command checks the opening example independently from the printed coefficients, using only Python's standard library. The second prints matrices for a requested number of levels **needed**. In the paper, r counts the levels that **agree**, so the argument is r + 1. The matrices grow quickly.

The default replay uses Bash, Python, sha256sum and diff. It checks the files against the manifest, then compares fresh outputs with the supplied results. The optional final command also uses uv to supply pynauty 2.8.8.1. A first run may require a network connection and compiler.

## Scope of the checks

- **hierarchy.py** generates the length-minimal pairs. It checks the direction assignments for r = 1 through 30 and constructs both full distance tables for r = 1 through 4.
- **aut.py** tests the successive colored graphs independently with nauty, including the extra symmetry example.
- **many.py** checks the directional metrics for small families. The large count at 101 uses the binomial coefficient, without enumerating the family.
- **binary.py** verifies both binary weight functions by an exact Walsh transform at r = 2 and 3. Larger examples check the parameters and the Griesmer inequality only. The binary claim concerns linear competitors and consecutive attained distances, which have gaps.
- **symmetry.py** checks the extra partial symmetry. **pairs.py** regenerates the CSV from the two printed matrices.

The proof for all r does not depend on finite testing. The main construction allows the field size to grow and repeats coordinates. The minimum-length claim is for distance-optimal linear codes of dimension two over a common field with equal weight distribution.

To rebuild the paper in a working copy, use `uv run --with typst==0.15.2 python build.py`. Install Noto Sans and DejaVu Sans Mono for the same layout. The manifest covers the supplied PDF, whose bytes may depend on local fonts.
