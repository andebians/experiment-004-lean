# Two groups of order 288 with isomorphic power-map digraphs but no simultaneous power-preserving bijection

Proof and verification package for the article [certxiv:2612.00056](https://certxiv.org/abs/certxiv:2612.00056).
The certXiv record names the commit that belongs to each version. The article is in [`paper/`](paper/).

Two finite groups are compared through their power maps x -> x^t. **Individually equivalent** (~5): for each integer
t there is a bijection that commutes with x -> x^t. **Simultaneously equivalent** (~2): one bijection commutes with
all of them. A pair that is ~5 and not ~2 is called *separating*.

## Results and their evidence

Four kinds of evidence occur. None inherits the status of another.

| | statement | evidence | where | result |
|---|---|---|---|---|
| 1 | For all odd m >= 3 the groups G(m), H(m) of order 32m² are separating; m = 3 gives a pair of order 288 | **Lean 4 theorem** (also a written proof) | [`PowerMaps/Main.lean`](PowerMaps/Main.lean): `PowerMaps.main`, `PowerMaps.problem_6_1` | builds; axioms `propext`, `Classical.choice`, `Quot.sound`; kernel replay PASS |
| 2 | No separating pair has order below 288 | written lemmas plus a **GAP computation** over the SmallGroups library, orders 2 to 287 | [`minimality/`](minimality/README.md) | 4429 groups, 683 bijections, 3517 separations, 0 open pairs, `FINAL RESULT: PASS` |
| 3 | The pair of order 288 is SmallGroup(288,610), SmallGroup(288,621) | **GAP identification** | [`code/family_a_ids.g`](code/family_a_ids.g), [`pair-288/`](pair-288/check_pair.g) | `[288,610]`, `[288,621]`, `PAIR RESULT: PASS` |
| 4 | Further pairs up to order 500; searches among F_p^n : C_2^k | **exploratory searches**, no theorem | [`exploratory/`](exploratory/README.md) | certificates for the listed pairs valid; completeness of the list not certified |

The other theorems of the article (all abelian B of odd order, two exponents, the second family, classes without
separating pairs) have written proofs only, with finite checks in [`code/`](code/). No human expert has refereed them.

## Commands

| purpose | command | time | expected last line |
|---|---|---|---|
| the pair of order 288 | `gap -q -A -b pair-288/check_pair.g` | 1 s | `PAIR RESULT: PASS` |
| the pairs of orders 288 and 800 without GAP | `python3 pair-288/check_pair.py` | 1 s | `PAIR CHECK: PASS` |
| the lower bound, orders 2 to 287, and the control at 288 | `cd minimality && gap -q -A -b verify_minimality.g` | 15 s | `FINAL RESULT: PASS` |
| both, with checksums and identifiers | `./verify-gap.sh` (set `GAP` to choose the executable) | 20 s | `GAP checks: PASS` |
| the Lean theorem | `./verify.sh` (`SKIP_CACHE=1` if the dependencies are present) | minutes, plus the Mathlib download | `Lean kernel replay: PASS` |

Versions: Lean 4.33.1 and Mathlib v4.33.1 (pinned in `lean-toolchain` and `lake-manifest.json`), GAP 4.16.1 with
SmallGrp 1.7.0, Python 3.15. Complete transcripts with an index: [`checks/logs/`](checks/logs/README.md) and
[`minimality/logs/`](minimality/logs/README.md).

## The lower bound by ranges of orders

| orders | groups | non-nilpotent | classes | groups in classes | blocks | bijections | pairs separated | not separated |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2-128 | 864 | 618 | 67 | 207 | 149 | 58 | 149 | 0 |
| 129-192 | 2374 | 1914 | 244 | 1434 | 901 | 533 | 3158 | 0 |
| 193-287 | 1191 | 943 | 127 | 346 | 254 | 92 | 210 | 0 |
| total | 4429 | 3475 | 438 | 1987 | 1304 | 683 | 3517 | 0 |

Only orders that are not prime powers are listed (nilpotent groups are covered by a written proof). A *class* consists
of at least two non-nilpotent groups of one order with equal multisets of element orders. A *block* consists of groups
joined by stored bijections.

**Control at order 288.** The seven groups with the order multiset of SmallGroup(288,610) form 6 blocks, so 15 pairs
of representatives. An individual power map separates 14 of them. The last pair, (610, 621), agrees for every
individual power map and is separated by an independent invariant of simultaneous bijections. The other groups of order
288 are not examined.

The computation assumes that GAP and the verifier compute correctly and that the SmallGroups library is complete for
the orders used.

## What the Lean theorem says

`PowerMaps.main : Odd m -> 3 <= m -> Rel₅ (G m) (H m) ∧ ¬ Rel₂ (G m) (H m)`, for B = Z/m. `PowerMaps.problem_6_1`
states that two groups with 288 elements satisfy `Rel₅` and not `Rel₂`. `PowerMaps/Presentation.lean` connects the
concrete groups to the generators and relations of the article. **Not formalised:** non-cyclic B, the statement about
two exponents, the second family, the classes without separating pairs, minimality, and the catalogue identifiers.

The Lean files are unchanged since the first certXiv version ([checksums](checks/lean-source.sha256)). Comments
in `PowerMaps/Family.lean` and `PowerMaps/Presentation.lean` mention `gap/family_a_ids.g`; the script is
`code/family_a_ids.g`.

## Origin of the definitions and earlier work

`PowerMaps/Defs.lean` adapts definitions from Google DeepMind's
[formal-papers-2026](https://github.com/google-deepmind/formal-papers-2026) (Apache License 2.0, see
[LICENSE-APACHE-2.0](LICENSE-APACHE-2.0) and the header of the file). The first separating pair, of order 4374, and its
Lean proof are due to the-omega-institute, which also completed a search through order 192. The article gives
the references. The history of the work is archived in
[math-experiments, experiment 004](https://github.com/andebians/math-experiments/tree/main/experiments/004).
