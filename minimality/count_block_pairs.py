#!/usr/bin/env python3
"""Count the pairs of groups lying in a common block of the certificate, by ranges of orders.

usage (from this directory): python3 count_block_pairs.py
The first two ranges are those of an earlier search by the-omega-institute (issue 8578), which reports 69 and
1031 pairs. This program only counts entries of the certificate; it verifies nothing.
"""
import glob
import os
import re

here = os.path.dirname(os.path.abspath(__file__))
ranges = [(2, 128), (129, 192), (193, 287)]
pairs = {r: 0 for r in ranges}
for path in glob.glob(os.path.join(here, "cert", "o*.txt")):
    n = int(re.search(r"o(\d+)\.txt$", path).group(1))
    sizes = []
    for line in open(path):
        if line.startswith("REP "):
            sizes.append(1)
        elif line.startswith("BIJ "):
            sizes[-1] += 1
    for lo, hi in ranges:
        if lo <= n <= hi:
            pairs[lo, hi] += sum(s * (s - 1) // 2 for s in sizes)
for (lo, hi), k in pairs.items():
    print(f"orders {lo}-{hi}: {k} pairs of groups in a common block")
print("total:", sum(pairs.values()))
