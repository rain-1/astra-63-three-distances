# Three exact minimum lengths for four-dimensional codes over GF(8)

Research draft, 16 December 2026. Start with [the six-page note](output/pdf/three-distances.pdf).
No symmetry assumption on the codes is needed.

| Maximum minimum distance | Equivalent minimum length | Upper-bound proof |
|---|---|---|
| d₈(26,4) = 20 | n₈(4,21) = 27 | Projection and exhaustive dual search |
| d₈(34,4) = 27 | n₈(4,28) = 35 | Projection, parity and matching search |
| d₈(43,4) = 35 | n₈(4,36) = 44 | Projection and the published (42,6)₈ classification |

The proposed contribution is the three nonexistence proofs. The constructions are previously known. I found no earlier proof in the sources checked. Neither priority nor external review is claimed. For [45,5,36] this gives a necessary condition only. Such a code must have nonzero, pairwise nonproportional generator columns.

## Follow-up paper

[Hidden symmetry in optimal codes over GF(8)](hidden-symmetry/output/pdf/hidden-symmetry.pdf) studies the geometry of three families containing these six examples. Within each length studied, the degrees in a single nearest-neighbor neighborhood distinguish all the classes in the family. The [proofs and reproducibility guide](hidden-symmetry/README.md) include the 13,645 representatives as deletion lists, a short worked example and the independent replay command `bash hidden-symmetry/replay.sh`.

## Reproduce

In this directory run the following with Bash, GNU C++17 (including 128-bit unsigned integers), Python 3.10+ and standard Unix utilities. Keep assertions enabled. No third-party libraries or network are required for the proof checks.

    sha256sum -c SHA256SUMS
    bash replay.sh

The script compiles into a temporary directory, checks each exit code and compares stdout with the included logs. The original replay took about 73 seconds. The searches are deterministic. Intermediate counts include equivalent configurations.

- **moments.py** checks the four classification spectra used at length 43 and computes the restrictions on spectra for the other two cases from integer moments. It does not prove the classification theorem in reference [3].
- **dual.cpp** represents point and line sets by 73-bit masks. Each output row gives the number of selected lines, partial sets visited, sets passing the two size checks and completions. At sizes 14 and 15 the last number is zero. No 16-set was reached. The projective normalization and the reason only those sizes require testing are on page 3.
- **affine.cpp** first reports counts by row depth for a second line of size t = 0 or 1. The exceptional count is cumulative. Subsequent lines give the number of grids, then cumulative projection pairs, assignments passing all 448 parity tests and surviving assignments. The last row must read `pairs 504 even 10681260 solutions 0`. Grid rows are numbered 0 through 7 using the same field convention as the matrices. The compressed key is only a necessary condition. Every matching key is checked against all bits, retaining duplicates.
- **witness.py** rebuilds the six matrices and checks all 4,095 nonzero messages each time. The G files contain four rows, one digit per column. In the field with w³ = w + 1, digit b₀ + 2b₁ + 4b₂ means b₀ + b₁w + b₂w². In the polynomial strings inside the generator script digits instead denote exponents of w in increasing coefficient order and a hyphen denotes a zero coefficient.

## Sources and status

1. [T. Maruta's table for dimension four over GF(8)](https://mars39.lomo.jp/opu/bound8_4.htm), rows 21, 28 and 36, consulted on 16 December 2026. The recorded intervals were 26–27, 34–35 and 43–44 respectively.
2. [M. Grassl’s CodeTables](https://www.codetables.de/BKLC/). The polynomial data are from the entries for [length 26](https://www.codetables.de/BKLC/BKLC.php?q=8&n=26&k=4), [length 35](https://www.codetables.de/BKLC/BKLC.php?q=8&n=35&k=4), and [length 43](https://www.codetables.de/BKLC/BKLC.php?q=8&n=43&k=4). We puncture the respective parent codes of lengths 28, 39 and 44. The [length 34 entry](https://www.codetables.de/BKLC/BKLC.php?q=8&n=34&k=4) gives a different construction.
3. A. Betten, E. J. Cheon, S. J. Kim and T. Maruta, [The classification of (42,6)₈ arcs](https://doi.org/10.3934/amc.2011.5.209), Advances in Mathematics of Communications (2011). See [authors' manuscript](https://www.math.colostate.edu/~betten/pub/Arcs5.pdf), Theorem 1 and Table 1 (cases 72, 88, 95, 108).
4. R. Kanazawa and T. Maruta, [On optimal linear codes over F₈](https://doi.org/10.37236/521), Electronic Journal of Combinatorics 18 (2011), P34, Table 2 on page 9. The first spectrum given for [33,3,28] indexes the first count by 0. The moment identity and our enumeration give index 1. The length-34 proof does not rely on this entry. The four spectra listed for [42,3,36] agree with [3].

The literature check included these tables, searches by code parameters, finite-geometric equivalents and relevant papers on nonexistence of four-dimensional Griesmer codes. It may miss equivalent results stated in other terms and unpublished work.

## Editing the note

The text is in note.txt. The optional layout script uses ReportLab and the system DejaVu fonts. To regenerate the PDF with the Python package installed, run `python3 paper.py`. Regeneration is unnecessary for proof replay and may change the PDF checksum.

## An infinite hierarchy of distance reconstruction

[Research draft](distance-hierarchy/hierarchy.pdf) · [Matrices and checks](distance-hierarchy/README.md) · [Related work and novelty assessment](distance-hierarchy/literature.md)

Two optimal 64-word codes agree on every pair at distances 16 and 17. Distance 18 separates them under every relabeling. The draft constructs such pairs at arbitrary depth and gives sharp minimum lengths in dimension two.
