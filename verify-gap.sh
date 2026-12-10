#!/bin/sh
set -eu
cd "$(dirname "$0")"
gap_bin=${GAP:-gap}
transcript=$(mktemp)
trap 'rm -f "$transcript"' EXIT
(
  cd minimality
  shasum -a 256 -c SHA256SUMS
  "$gap_bin" -q -A -b verify_minimality.g
) > "$transcript" 2>&1 || { cat "$transcript"; exit 1; }
cat "$transcript"
test "$(tail -n 1 "$transcript")" = "FINAL RESULT: PASS"
"$gap_bin" -q -A -b code/family_a_ids.g
