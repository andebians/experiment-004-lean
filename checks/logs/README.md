# Transcripts

`2026-12-21/` holds the transcripts of the present version. The files directly in this directory are historical
(10 December 2026) and unaltered.

| file in `2026-12-21/` | command | result |
|---|---|---|
| `lean-build-and-replay.log` | `./verify.sh` | build, source scan, 31 axiom reports, `Lean kernel replay: PASS` |
| `gap-replay.log` | `./verify-gap.sh` | checksums OK, `FINAL RESULT: PASS`, identifiers, `PAIR RESULT: PASS` |
| `check_pair.log` | `gap -q -A -b pair-288/check_pair.g` | `PAIR RESULT: PASS` |
| `family_a_ids.log` | `gap -q -A -b code/family_a_ids.g` | identifiers of the presentations for m = 3 |
| `family_a.log` | `python3 code/family_a.py 3 5 7 9` | individual power maps, family A |
| `explicit_bijections.log` | `python3 code/explicit_bijections.py 3 5 7 9 15` | the bijections of the written proof |
| `family_a_b.log` | `python3 code/family_a_b.py` with 3, 5, 7, 9, `3 3`, 15 | the two-exponent obstruction |
| `family_b_3_2_and_5_2.log`, `family_b_7_3.log` | `python3 code/family_b.py r q` | family B |
| `zgroups_check_400.log` | `python3 code/zgroups_check.py 400` | bijections of the theorem on coprime extensions |
| `zgroups_isotypes.log` | `gap -q -A -b code/zgroups_isotypes.g` | isomorphism types in that check |
| `classA_crosscheck.log` | `python3 code/classA_crosscheck.py minimality/cert gap` | the same theorem against the certificate |
| `pairs_to_500_certificates.log`, `two_exponents.log`, `elab_iso_check.log`, `elab_orbits_3_3_24.log` | see `../../exploratory/README.md` | exploratory part |

All runs were made by the author's software on one machine (GAP 4.16.1, SmallGrp 1.7.0, Python 3.15, Lean 4.33.1).
None is an independent replay by another party.
