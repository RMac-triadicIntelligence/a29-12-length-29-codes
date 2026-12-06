#!/usr/bin/env python3
"""Independent verifier for a binary constant-weight code.

usage: python3 independent_verify.py n d w list.txt

Reads $BASE=16 or plain one-word-per-line hexadecimal. Uses only the
Python standard library. Checks:

  * every word fits in n bits
  * every word has weight exactly w
  * all words are distinct
  * every pair has Hamming distance at least d

Then prints the distance distribution of all unordered pairs and exits
0 if the code is valid, 1 otherwise.
"""
from __future__ import annotations

import sys
from collections import Counter
from itertools import combinations


def load_words(path: str) -> list[int]:
    words: list[int] = []
    with open(path, encoding="ascii") as fh:
        for raw in fh:
            line = raw.strip()
            if not line or line[0] in "#$":
                continue
            words.append(int(line.split()[0], 16))
    return words


def main() -> int:
    if len(sys.argv) != 5:
        print("usage: python3 independent_verify.py n d w list.txt", file=sys.stderr)
        return 2
    n, d, w = (int(x) for x in sys.argv[1:4])
    path = sys.argv[4]
    words = load_words(path)
    lines = len(words)
    distinct = sorted(set(words))

    problems: list[str] = []
    if len(distinct) != lines:
        problems.append(f"duplicate words: {lines} lines, {len(distinct)} distinct")
    over = [x for x in distinct if x >> n]
    if over:
        problems.append(f"{len(over)} word(s) use bits at or above position {n}")
    weights = sorted({x.bit_count() for x in distinct})
    bad_wt = [x for x in distinct if x.bit_count() != w]
    if bad_wt:
        problems.append(f"{len(bad_wt)} word(s) have weight other than {w}; weights seen={weights}")

    dist = Counter()
    dmin = None
    for a, b in combinations(distinct, 2):
        dist_ab = (a ^ b).bit_count()
        dist[dist_ab] += 1
        if dmin is None or dist_ab < dmin:
            dmin = dist_ab
    pairs = len(distinct) * (len(distinct) - 1) // 2
    if pairs and dmin is not None and dmin < d:
        problems.append(f"minimum distance {dmin} is below required {d}")
    if pairs == 0:
        problems.append("fewer than two distinct words, so no pairwise distance")

    ok = not problems
    print(f"file: {path}")
    print(f"parameters: n={n} d={d} w={w}")
    print(f"lines={lines} distinct={len(distinct)} pairs={pairs}")
    print(f"weights={weights}")
    print(f"min_distance={dmin}")
    if dist:
        print("distance_distribution:")
        for k in sorted(dist):
            print(f"  d={k}: {dist[k]}")
    if problems:
        print("result: NOT VALID")
        for p in problems:
            print(f"  - {p}")
    else:
        print("result: VALID")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
