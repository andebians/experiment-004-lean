# Transcripts of the minimality certificate

| file | what it is |
|---|---|
| `2026-12-21/verify.log` | complete output of the current `verify_minimality.g`; last line `FINAL RESULT: PASS` |
| `2026-12-21/mutation_tests.log` | negative tests of the current verifier: the unchanged certificate passes, 15 damaged copies are rejected |
| `2026-12-21/direct_check.log` | second, differently written check of all stored bijections |
| `2026-12-21/compare_previous_audit.log` | comparison of the blocks with the audit of the first version |
| `2026-12-21/count_block_pairs.log` | pairs of groups in a common block, by ranges of orders |
| `verify.log`, `mutation_tests.log`, `direct_check.log`, `compare_previous_audit.log` | historical transcripts of 9 December 2026, unaltered; `verify.log` uses the earlier wording "~2-classes" for blocks |
| `export_*.log`, `generator.log`, `generator_sep.txt`, `sha256_first_generation.txt` | historical records of the untrusted generator |

The author's software produced all of them; none is an independent replay by another party.

## How to read `verify.log`

1. `PART 0`: self-test of the canonical form of functional graphs.
2. `PART 1`: one line `order n: ...` for each of the 209 non-prime-power orders below 288, and one line
   `SEP n i j t=k` for each pair of block representatives. It says that the graphs of x -> x^k on
   SmallGroup(n,i) and SmallGroup(n,j) are not isomorphic, k being the smallest such exponent.
   The block `SUMMARY OF PART 1` has the totals. A line containing `NOT SEPARATED` in part 1 would be a failure.
3. `PART 2`: the control class at order 288. One `NOT SEPARATED` line, for (610, 621), is expected.
4. `PART 3`: the invariant that separates this last pair.
5. `SUMMARY` and `FINAL RESULT`.

`python3 ../summarize_log.py 2026-12-21/verify.log` prints the totals by ranges of orders. The table is in
`../README.md`.
