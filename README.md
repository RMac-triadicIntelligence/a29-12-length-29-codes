# Two length-29 codes for Brouwer's table

**Rusty Williams McMurray · Soulshine · Tulsa, Oklahoma · December 6, 2026**

This repository holds two binary constant-weight codes. Professor
Andries Brouwer listed both in [his table](https://aeb.win.tue.nl/codes/Andw.html)
on December 6, 2026, with the credit line "Mur: Rusty McMurray, email
2026-12-06, shows A(29,12,11) ≥ 88 and A(29,12,12) ≥ 124."
No priority is claimed.

A related earlier code, a 441-word list for A(32,12,13), is in
[a32-12-13-441](https://github.com/RMac-triadicIntelligence/a32-12-13-441),
with a browser demo at
[A 441-word code you can check yourself](https://rmac-triadicintelligence.github.io/a32-12-13-441/).

- `codes/A29_12_11_88_McMurray.txt` is 88 words of length 29. Each
  word has exactly eleven ones, and any two words differ in at least
  twelve positions. That proves A(29,12,11) ≥ 88.
- `codes/A29_12_12_124_McMurray.txt` is 124 words of length 29. Each
  word has exactly twelve ones, and any two words differ in at least
  twelve positions. That proves A(29,12,12) ≥ 124.

Both files use the table's own `$BASE=16` layout: a header line, then
one eight-digit hexadecimal word per line, in ascending order.

## The claim, exactly

[Brouwer's table](https://aeb.win.tue.nl/codes/Andw.html), fetched at
11:07:51 AM CST (America/Chicago) on December 6, 2026, still showed:

- A(29,12,11) ≥ 87, credited c (circulant), with upper bound 197
- A(29,12,12) ≥ 121, credited Hu (Huang, 30 November 2026), with
  upper bound 298

The raw n=29 row from that fetch is quoted in `VERIFICATION.md`. The
codes here are larger than those lower bounds and smaller than those
upper bounds. No priority is claimed; if either list is already known,
please say so.

## Check it yourself

With Python 3.10 or later, from the root of this folder:

```sh
python3 verify/check.py 29 12 11 codes/A29_12_11_88_McMurray.txt
python3 verify/check.py 29 12 12 codes/A29_12_12_124_McMurray.txt
python3 verify/independent_verify.py 29 12 11 codes/A29_12_11_88_McMurray.txt
python3 verify/independent_verify.py 29 12 12 codes/A29_12_12_124_McMurray.txt
```

Both programs use only the Python standard library. On this package
they reported VALID, with minimum distance 12 in every case.

| Code | Words | Pairs | 12 | 14 | 16 | 18 | 20 |
|---|---:|---:|---:|---:|---:|---:|---:|
| A(29,12,11) ≥ 88 | 88 | 3,828 | 2,203 | 89 | 1,384 | 18 | 134 |
| A(29,12,12) ≥ 124 | 124 | 7,626 | 3,965 | 65 | 3,117 | 27 | 452 |

SHA-256 of the two `$BASE=16` files:

- A(29,12,11) 88: `b30fd5512eee7584eebc436dd6ba9a092bef23bb0e56ea93888d96c51abecf96`
- A(29,12,12) 124: `d858bb1e1f63242313626cf7b5e94d4d5d461666b45ef417869700ca7c579a66`

## How they were found

A computer search on December 6, 2026, starting from known
constructions for length 29, then a local search. Details and the
live-table quote are in `VERIFICATION.md`.

## In this repository

| File | What it is |
|---|---|
| `codes/A29_12_11_88_McMurray.txt` | The 88-word code, in the table's file layout |
| `codes/A29_12_12_124_McMurray.txt` | The 124-word code, in the table's file layout |
| `codes/n29w11_88_5d6094bccc36.hex` | The same 88 words, as first written by the search |
| `codes/n29w12_124_f6c10fb82c6a.hex` | The same 124 words, as first written by the search |
| `verify/check.py` | The search's standalone checker |
| `verify/independent_verify.py` | A second checker; prints the distance distribution |
| `VERIFICATION.md` | Commands, outputs, hashes, and the live table row |
| `LICENSE` | Business Source License 1.1, Licensor Soulshine |
| `SHA256SUMS` | SHA-256 of every file in this repository |

## Credit

Andries Brouwer keeps the table. The previous lower bounds quoted
above are the ones his page listed on December 6, 2026, credited c
and Hu.
