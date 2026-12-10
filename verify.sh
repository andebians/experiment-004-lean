#!/bin/sh
set -eu
cd "$(dirname "$0")"

lean --version
lake --version
shasum -a 256 -c checks/lean-source.sha256
python3 tools/scan_forbidden.py PowerMaps.lean PowerMaps/*.lean
if [ "${SKIP_CACHE:-0}" != 1 ]; then
  # Cache Mathlib imports and their dependencies. The local modules are built below.
  imports=$(sed -n 's/^import \(Mathlib[^ ]*\).*$/\1/p' PowerMaps/*.lean | LC_ALL=C sort -u)
  # Word splitting is intentional: Lake expects one module per argument.
  lake exe cache get $imports
fi
lake build

axioms=$(mktemp)
trap 'rm -f "$axioms"' EXIT
lake env lean PowerMaps/Audit.lean > "$axioms"
cat "$axioms"
python3 tools/check_axioms.py "$axioms" 31
lake env leanchecker PowerMaps.Defs PowerMaps.Q32 PowerMaps.Family PowerMaps.Presentation \
  PowerMaps.NotRelTwo PowerMaps.RelFive PowerMaps.Main
echo "Lean kernel replay: PASS"
