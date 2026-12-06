#!/usr/bin/env python3
"""Standalone checker (standard library only).
usage: python3 check.py n d w list.hex
Checks: every word fits in n bits, has weight w, is distinct, and every pair differs in at least d places."""
import sys
from itertools import combinations
n, d, w = (int(x) for x in sys.argv[1:4])
words = [int(l.split()[0], 16) for l in open(sys.argv[4]) if l.strip() and l[0] not in "#$"]
ok = (len(set(words)) == len(words) and all(x >> n == 0 and x.bit_count() == w for x in words)
      and all((a ^ b).bit_count() >= d for a, b in combinations(words, 2)))
print(f"{sys.argv[4]}: {len(words)} words, n={n} d={d} w={w}: {'VALID' if ok else 'NOT VALID'}")
sys.exit(0 if ok else 1)
