# Experiment 004 — certXiv revision 2 artifacts

[certXiv article](https://certxiv.org/abs/certxiv:2612.00056) · [original experiment and manuscript](https://github.com/andebians/math-experiments/tree/0fa68d6e1923998b9ceea402be69581bb25a891e2b9e91d68c8d35d8f2126a14/experiments/004)

This package preserves the Lean source and dependency pins of [certXiv v1 commit `9db31f902c7d9dfc97625fa0dbcfb2bc9215dac3`](https://github.com/andebians/experiment-004-lean/tree/9db31f902c7d9dfc97625fa0dbcfb2bc9215dac3). [File checksums](checks/lean-source.sha256) identify the checked Lean inputs.

## Lean claims

| Declaration | Scope |
| --- | --- |
| [`PowerMaps.main`](PowerMaps/Main.lean#L32) | Separation for the cyclic family with odd m ≥ 3. |
| [`PowerMaps.problem_6_1`](PowerMaps/Main.lean#L48) | Existence of a separating pair of finite groups of order 288. |

Run `./verify.sh` with Elan, Git and Python 3 on your path. This builds the package, prints the actual axiom dependencies of the audited declarations, and replays the seven proof modules. The toolchain and dependency revisions are pinned. [Upstream author clean-build and kernel transcript](https://github.com/andebians/math-experiments/blob/0fa68d6e1923998b9ceea402be69581bb25a891e2b9e91d68c8d35d8f2126a14/experiments/004/lean/logs/verify_technical_correction_2026-12-09.log). The [fresh standalone replay](checks/logs/lean-clean-replay.log) ran from a clean checkout of the certXiv v1 commit and records the successful build, the axiom output for both named theorems, and a successful kernel check. Mathlib caches are optional. For an existing checkout with its dependencies available, run `SKIP_CACHE=1 ./verify.sh` to skip fetching prebuilt artifacts.

The order-288 Lean theorem establishes existence. Minimality, the catalogue identifiers and the assertion about squares and cubes use separate evidence.

## GAP minimality certificate

[Certificate documentation](minimality/README.md) · [certificate data](minimality/cert/) · [control](minimality/control/) · [GAP verifier](minimality/verify_minimality.g)

Run `./verify-gap.sh` with GAP 4.16.1 and SmallGrp 1.7.0. The script verifies the certificate checksums, requires the verifier's exact final PASS line, and runs the SmallGroup identification script for the family presentations. Set `GAP` to the executable path to select a specific GAP installation.

The fresh run on 10 December 2026 checked 683 bijections, 3,555,130 power equalities, and 3,517 distinctions between representatives below order 288. The separate identification run returned `[288, 610]` and `[288, 621]` for the presentations at m = 3. [GAP environment](checks/logs/gap-environment.txt) · [Verifier output](checks/logs/gap-replay.log) · [Identification script](code/family_a_ids.g) · [Identifier output](checks/logs/gap-identifications.log)

The computation assumes the completeness and correctness of GAP's SmallGroups library for the relevant orders. The certificate covers the lower bound below 288. The list through 500 in the manuscript is a separate earlier computation. certXiv's runner checks supported artifact types and does not execute GAP files.

## Earlier sources

- Fernandes, Qureshi, Reis and Ribas. [Theorems 1.7–1.8](https://arxiv.org/html/2609.20516v1#S1), [nilpotent-group proof](https://arxiv.org/html/2609.20516v1#S4), [Problem 6.1](https://arxiv.org/html/2609.20516v1#S6).
- The order-4374 example. [Power-map calculation and joint obstruction](https://github.com/the-omega-institute/trureturing/blob/1eca2c1398808673d9cea89aa0833e81de4e12d9/docs/develop/theory/FINITE_GROUP_POWER_MAP_SEPARATION.md#L205-L298) and [Lean theorem](https://github.com/the-omega-institute/trureturing/blob/2023f8f9c15c1fc682c7cc8ed48e7e48b2fc8f26/D5/S3/FiniteGroups/PowerMaps/PowerMapSeparation.lean#L600-L614).
- Earlier computation through order 192. [Issue 8578, final bounded result and final residual pair](https://github.com/the-omega-institute/trureturing/issues/8578).

`PowerMaps/Defs.lean` retains attribution and the list of changes for the reused definitions. The accompanying [Apache 2.0 licence](LICENSE-APACHE-2.0) applies to the material so marked.
