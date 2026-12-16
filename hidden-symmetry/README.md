# Hidden symmetry in optimal codes over GF(8)

Research draft, 16 December 2026. Read [the illustrated note](output/pdf/hidden-symmetry.pdf), especially pages 2 and 8 for the two length-38 examples. This package enumerates 13,645 metric isometry classes across twelve lengths. Within each length, the degree list inside one neighborhood of the minimum-distance graph distinguishes the classes.

## Start with one calculation

Run `python3 example.py`. It builds the codes obtained by deleting columns 1 and 14 separately from G39. Both codes have 1,568 nearest neighbors per word. In the second, 14 of these neighbors share exactly 608 nearest neighbors with the chosen word. In the first, none do. Thus even an arbitrary permutation of the words cannot make their nearest-neighbor graphs agree.

## Inspect or rebuild a code

Run `python3 make.py 34 1` for the first length-34 representative. The index is a one-based data row, excluding the header. For example, data row one removes columns 1 through 5. Each G*.txt file contains four rows of digits. The digit whose binary bits are b0, b1, b2 denotes b0 + b1 w + b2 w² with w³ = w + 1.

| Parent | Lengths, in order | Isometry classes, in order |
|---|---|---|
| G29 | 26, 27, 28, 29 | 522, 58, 5, 1 |
| G39 | 34, 35, 36, 37, 38, 39 | 11,196 / 1,638 / 190 / 20 / 2 / 1 |
| G44 | 43, 44 | 11, 1 |

Each classes-N.csv gives one representative per class. The columns give deleted parent positions, orbit size, projective stabilizer order, whether the orbit contains the length-N prefix, and counts of codewords at the indicated positive weights. The prefix may be a different member of the orbit from its representative. Each code has size 4,096. The full isometry group order is 28,672 times the projective order. The six original generator matrices G26, G27, G34, G35, G43 and G44 are supplied separately.

## Reproduce the finite checks

Use Bash, Python 3.10 or newer, GNU C++17 with libstdc++, and GNU coreutils. No numerical or algebra libraries are required. Run `bash replay.sh` from the unpacked directory. This verifies the SHA-256 manifest, copies the inputs into a temporary directory, regenerates the CSV files and logs, and compares them byte for byte. Keep assertions enabled.

| Program | Check |
|---|---|
| parents.py | Build the quasi-cyclic matrices, test the unique extension of G28 and enumerate all word weights for the inputs. |
| symmetry.py and census.py | Exhaust the semilinear frame images. Enumerate the subset orbits and check the orbit counts by Burnside averaging. |
| metric.py and intrinsic.py | Check weights, separate representatives using the invariants of page 3 and certify the frames of page 6. |
| lines.py | Recover affine lines of the unpunctured G39 from the distance graph via common-neighbor counts. |
| repairs.cpp | Test all 585 projective directions and exhaust minimal deletion sets through the stated thresholds. |
| pairs.cpp | Starting from the representative deletions, evaluate all messages with separate field arithmetic. Distinguish the classes by one neighborhood and certify the joint eigenvalue separation on page 8. |
| example.py | Count the length-38 example directly by looping through pairs of neighbors. |

The alternatives in repairs.log concern a single added column. No alternative collection restores the whole parent within the tested thresholds. These results concern extending codes, a separate question from decoding noisy words.

The optional PDF build uses ReportLab and DejaVu fonts. In a working copy run `uv run --with reportlab python paper.py`. The chart uses metric.log. The manifest refers to the distributed PDF and a different renderer or fonts can change its checksum.

## Scope and provenance

The census is exact for these particular deletion families. Other families may exist. Minimum-distance optimality among dimension-four linear codes uses the upper bounds of [Three exact minimum lengths for four-dimensional codes over GF(8)](https://github.com/rain-1/astra-63-three-distances/releases/tag/v1.0). The replay verifies the new analysis and achieved distances. Replaying the upper bounds requires the earlier release.

The input constructions are based on Grassl's CodeTables entries for [26](https://www.codetables.de/BKLC/BKLC.php?q=8&n=26&k=4), [35](https://www.codetables.de/BKLC/BKLC.php?q=8&n=35&k=4) and [43](https://www.codetables.de/BKLC/BKLC.php?q=8&n=43&k=4). G29 extends the 28-column construction by the uniquely admissible projective point 1576 at plane bound six.

This draft has not been externally reviewed. No claim of priority is made.
