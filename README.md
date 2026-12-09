# Experiment 004 — Lean 4 formalization

Standalone Lake project for the certXiv replay. Run lake build using Lean 4.33.1 and the pinned Mathlib dependency. PowerMaps.main formalizes the cyclic case of the first family, and PowerMaps.problem_6_1 gives an explicit separating pair of order 288. See the original experiment for the other mathematical arguments, the GAP minimality certificate, and the verification logs.

Source: https://github.com/andebians/math-experiments/tree/main/experiments/004/lean
Source revision: 0fa68d6e1923998b9ceea402be69581bb25a891e2b9e91d68c8d35d8f2126a14

PowerMaps/Defs.lean includes adapted definitions from Google DeepMind's formalization of arXiv:2609.20516. The file retains the attribution and change notice, and LICENSE-APACHE-2.0 accompanies the file.
