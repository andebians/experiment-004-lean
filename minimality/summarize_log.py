#!/usr/bin/env python3
"""Summarise a transcript of verify_minimality.g by ranges of orders.

usage: python3 summarize_log.py logs/2026-12-21/verify.log
Reads the lines "order n: ..." and "SEP n i j t=.." of part 1; checks nothing mathematically.
Accepts transcripts of the earlier verifier text ("~2-classes") and of the present one ("blocks").
"""
import re
import sys
from collections import Counter

ORDER = re.compile(r"order (\d+): (\d+) groups in the library, (\d+) non-nilpotent, (\d+) order-multiset classes "
                   r"with >= 2 groups \((\d+) groups\); certificate: (\d+) (?:~2-classes|blocks), (\d+) bijections "
                   r"verified, (\d+) representative pairs separated, (\d+) NOT separated")
SEP = re.compile(r"\s+SEP (\d+) \d+ \d+ t=(\d+)")
RANGES = [(2, 128), (129, 192), (193, 287)]

rows, wit, final = {}, Counter(), ""
for line in open(sys.argv[1]):
    if line.startswith("PART 2"):
        break
    m = ORDER.match(line)
    if m:
        v = list(map(int, m.groups()))
        rows[v[0]] = v[1:]
    m = SEP.match(line)
    if m:
        wit[(int(m.group(1)), int(m.group(2)))] += 1
for line in open(sys.argv[1]):
    if line.startswith("FINAL RESULT"):
        final = line.strip()

print("| orders | non-prime-power orders | groups | non-nilpotent | classes | groups in classes | blocks | bijections "
      "| pairs separated | smallest t = 2 / 3 / 6 | not separated |")
print("|---|" + "---:|" * 10)
for lo, hi in RANGES + [(2, 287)]:
    sel = [n for n in rows if lo <= n <= hi]
    tot = [sum(rows[n][k] for n in sel) for k in range(8)]
    w = [sum(c for (n, t), c in wit.items() if lo <= n <= hi and t == s) for s in (2, 3, 6)]
    assert sum(w) == tot[6], "SEP lines disagree with the order lines"
    print("| %d-%d | %d | %s | %s | %d |" % (lo, hi, len(sel), " | ".join(map(str, tot[:7])),
                                          " / ".join(map(str, w)), tot[7]))
print()
print(final or "NO FINAL RESULT LINE")
