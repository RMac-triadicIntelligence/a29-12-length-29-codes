# Verification

These notes record how the two length-29 codes were checked, how they
compare with Brouwer's table at the time of packaging, and how they
were found. The codes were sent to Professor Brouwer on December 6, 2026, for review, with no priority claim.

**Rusty Williams McMurray · Soulshine · Tulsa, Oklahoma · December 6, 2026**

## The two codes

| File | Parameters | Words | SHA-256 |
|---|---|---:|---|
| `codes/A29_12_11_88_McMurray.txt` | A(29,12,11) | 88 | `b30fd5512eee7584eebc436dd6ba9a092bef23bb0e56ea93888d96c51abecf96` |
| `codes/A29_12_12_124_McMurray.txt` | A(29,12,12) | 124 | `d858bb1e1f63242313626cf7b5e94d4d5d461666b45ef417869700ca7c579a66` |

Each `$BASE=16` file is the corresponding original `.hex` list with a
`$BASE=16` header line added, in the same layout used for the
A(32,12,13) ≥ 441 submission. The original lists, copied and not moved
from the search that found them, hash to:

- `codes/n29w11_88_5d6094bccc36.hex` — `4421c91c99d85d2b27be8992123631993546a0e220cdb6f2155ca6a985436c04`
- `codes/n29w12_124_f6c10fb82c6a.hex` — `6d8ad1350b918c5342d942cf5edd369bb4f33ce02586f909d2868238abf0b24a`

## Live table, fetched 11:07:51 AM CST (America/Chicago), December 6, 2026

Source: https://aeb.win.tue.nl/codes/Andw.html  
HTTP 200, 131,381 bytes. The page's Last-Modified header was
`Sun, 06 Dec 2026 10:58:03 GMT`, which is 4:58:03 AM CST
(America/Chicago) the same day.

The raw HTML for the n=29 row of the “Bounds on A(n,12,w)” table is:

```
<th>29</th><td>8</td>
<td>22<sup>s</sup>-26</td>
<td><a href="cwc/d12/i29.9">42</a><sup>g</sup>-59<sup>Po</sup></td>
<td><a href="cwc/d12/a29.12.10.70">70</a><sup>E</sup>-126<sup>Po</sup></td>
<td><a href="cwc/d12/i29.11">87</a><sup>c</sup>-197<sup>L</sup></td>
<td><a href="cwc/d12/a29.12.12.121">121</a><sup>Hu</sup>-298<sup>L</sup></td>
<td><a href="cwc/d12/a29.12.13.154">154</a><sup>Mea</sup>-441</td>
<td><a href="cwc/d12/a29.12.14.174">174</a><sup>E</sup>-492<sup>Po</sup></td>
</tr>
```

From that row, the cells that matter here are still:

- A(29,12,11): lower bound 87, credit c (circulant); upper bound 197 (L)
- A(29,12,12): lower bound 121, credit Hu (Huang, 30 November 2026); upper bound 298 (L)

The codes in this package (88 and 124) are strictly larger than those
lower bounds and strictly smaller than those upper bounds. The table
had not been updated past 87 and 121 at the time of this fetch. A
copy of the fetch metadata and the raw row is in
`verify/TABLE_FETCH.txt`.

## Commands

From the root of this folder, with Python 3:

```sh
python3 verify/check.py 29 12 11 codes/A29_12_11_88_McMurray.txt
python3 verify/check.py 29 12 12 codes/A29_12_12_124_McMurray.txt
python3 verify/independent_verify.py 29 12 11 codes/A29_12_11_88_McMurray.txt
python3 verify/independent_verify.py 29 12 12 codes/A29_12_12_124_McMurray.txt
```

`verify/check.py` is the standalone checker that accompanied the search
(standard library only). It confirms that every word fits in 29 bits,
has the stated weight, is distinct, and that every pair differs in at
least 12 positions.

`verify/independent_verify.py` was written separately for this package.
It repeats those checks and also prints the distance distribution of
every unordered pair.

Exact outputs, also saved in `verify/CHECK_OUTPUT.txt`:

```
codes/A29_12_11_88_McMurray.txt: 88 words, n=29 d=12 w=11: VALID
codes/A29_12_12_124_McMurray.txt: 124 words, n=29 d=12 w=12: VALID
```

```
file: codes/A29_12_11_88_McMurray.txt
parameters: n=29 d=12 w=11
lines=88 distinct=88 pairs=3828
weights=[11]
min_distance=12
distance_distribution:
  d=12: 2203
  d=14: 89
  d=16: 1384
  d=18: 18
  d=20: 134
result: VALID
```

```
file: codes/A29_12_12_124_McMurray.txt
parameters: n=29 d=12 w=12
lines=124 distinct=124 pairs=7626
weights=[12]
min_distance=12
distance_distribution:
  d=12: 3965
  d=14: 65
  d=16: 3117
  d=18: 27
  d=20: 452
result: VALID
```

The same results were obtained on the original `.hex` files. Both
programs exited 0. Pair counts match the formula M(M−1)/2:
88×87/2 = 3,828 and 124×123/2 = 7,626. The distance-bin counts sum
to those pair counts.

## How the codes were found

They were found on December 6, 2026, during a computer search over
the length-29 to length-32, distance-12, weight-9 to weight-16 cells
of the table. The search was started at 7:28:34 AM CST
(America/Chicago) with seed 1, from known constructions already on
disk, and then a local search that adds and exchanges words.

The 88-word code was written at about 7:34 AM CST. The path recorded
in the run log was: bundled constructions, then a carrier step, then
a climber (local search) step.

The 124-word code was written at about 7:37 AM CST. The path recorded
was the same, with one further dweller (local improvement) step.

This package copies those two lists only. The search itself was left
running and was not modified for this packaging.
