# Exploratory computations

Nothing in this directory is part of a theorem. These are bounded searches. Their programs were written by the
AI systems named in the paper, and the completeness of a search rests on those programs alone. Appendix B of
the paper describes them.

## pairs-to-500

A search of all groups of order at most 500 (first version of the work, 8 December 2026).

| step | files | status |
|---|---|---|
| export of power sequences by GAP, orders 2-200 and 201-500 | `run1.g`, `run2.g`, `export.g`, `logs/gap_201_500.log` | historical, not rerun |
| comparison of the individual power graphs; nauty certificates for simultaneous equivalence | `analyze.py`, `analyze2.py`, `logs/run_2_200.log`, `logs/run_201_500.log` | historical, not rerun |
| **certificates for the pairs found**: a bijection f_t for each t modulo the exponent | `certificates/`, `verify_cert.g` | rechecked 21 December 2026, all six valid: `../checks/logs/2026-12-21/pairs_to_500_certificates.log` |
| two exponents without a common bijection | `two_exponents_export.g`, `two_exponents.py`, `two_exponents_sets.py` | rerun 21 December 2026, same output: `../checks/logs/2026-12-21/two_exponents.log` |

The certificates prove that the listed pairs are equivalent for each individual power map, and the two-exponent
computation proves that they are not simultaneously equivalent (for the listed pairs; both are finite
computations). They do **not** prove that the list is complete. Completeness between 288 and 500 rests on the
search. The certified lower bound below 288 is in `../minimality/` and does not use this search.

Check one certificate from the root of the repository:

    echo 'Read("exploratory/pairs-to-500/certificates/cert_432_95_96.g"); Read("exploratory/pairs-to-500/verify_cert.g"); QUIT;' | gap -q -A -b

## elementary-abelian

Searches among the groups F_p^n : C_2^k. No separating pair was found in the ranges listed. A negative search
result is not a theorem beyond its range.

| program | method | logs |
|---|---|---|
| `elab_orbits.py p k nmax` | orbits of GL(k,2) on multiplicity functions, comparison of the two multisets of Appendix A | `logs/elab_orbits_*.log` (historical); only the case `3 3 24` was rerun completely on 21 December 2026, with the same output |
| `elab_search.py p k nmax` | all multiplicity functions, exact test for simultaneous equivalence | `logs/elab_search*.log` (historical) |
| `elab_iso_check.py p k nmax` | small cases of "isomorphic = simultaneously equivalent" | `logs/elab_iso_check.log`; rerun on 21 December 2026 with the same output (`../checks/logs/2026-12-21/`) |
| `elab_consistency.py` | the criteria against brute force | `logs/elab_consistency.log` (historical) |
| `agroup_search.py p nmax orders...` | other abelian complements; one-sided: stable colourings can only refute simultaneous equivalence | `logs/agroup*.log` (historical); needs `../../code/family_a.py` on `PYTHONPATH` |

Run the programs from this directory.
