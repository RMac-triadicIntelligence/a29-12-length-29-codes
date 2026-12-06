# Two length-29 codes you can check yourself: a one-page demo

**Rusty Williams McMurray · Soulshine · December 6, 2026**

`index.html` is a single, self-contained page. Open it in any browser, online or off, and press **Verify both codes**. It checks the two codes in this repository in front of you.

For the 88-word code, A(29,12,11) ≥ 88 (`codes/A29_12_11_88_McMurray.txt`), it checks that:

- every word has weight 11 and fits in 29 places,
- no word appears twice,
- all 3,828 pairs differ in at least 12 places (with live progress),
- the distance counts come out at 2,203 / 89 / 1,384 / 18 / 134 for distances 12 through 20,
- the file's SHA-256 is `b30fd5512eee7584eebc436dd6ba9a092bef23bb0e56ea93888d96c51abecf96`, and the sorted word list's SHA-256 is `4421c91c99d85d2b27be8992123631993546a0e220cdb6f2155ca6a985436c04` (the same as `codes/n29w11_88_5d6094bccc36.hex`).

For the 124-word code, A(29,12,12) ≥ 124 (`codes/A29_12_12_124_McMurray.txt`), it checks that:

- every word has weight 12 and fits in 29 places,
- no word appears twice,
- all 7,626 pairs differ in at least 12 places,
- the distance counts come out at 3,965 / 65 / 3,117 / 27 / 452 for distances 12 through 20,
- the file's SHA-256 is `d858bb1e1f63242313626cf7b5e94d4d5d461666b45ef417869700ca7c579a66`, and the sorted word list's SHA-256 is `6d8ad1350b918c5342d942cf5edd369bb4f33ce02586f909d2868238abf0b24a` (the same as `codes/n29w12_124_f6c10fb82c6a.hex`).

The page also draws each code as a grid (one column per word, one row per position). It has a "try to break it" box for either code: flip a bit, swap two bits, repeat a word, delete a word or paste your own list, and the same checker accepts or rejects it and says why.

The page has no outside scripts, fonts or images and never contacts a server. It works from GitHub Pages or straight from disk.

## Files

| File | What it is |
|---|---|
| `index.html` | The demo page. Both codes are embedded in it. |
| `data/A29_12_11_88_McMurray.txt` | The 88-word code, byte-identical to `codes/A29_12_11_88_McMurray.txt`. |
| `data/A29_12_12_124_McMurray.txt` | The 124-word code, byte-identical to `codes/A29_12_12_124_McMurray.txt`. |
| `tests/node_test.js` | Runs the page's own checking logic under node (35 checks). |
| `tests/browser_test.py` | Drives the real page in headless Chrome and clicks the buttons (37 checks). |
| `tests/test_results.txt` | The output of both test scripts. |
| `screenshot.png` | The page after both checks, with one bit flipped in the break box. |
| `LICENSE` | Business Source License 1.1, copied unchanged from the repository. |
| `SHA256SUMS` | Hashes of everything above. |

## Run the tests

```sh
node tests/node_test.js
python3 tests/browser_test.py        # needs Google Chrome; set CHROME=/path/to/chrome if needed
```

## Where this stands

Professor Andries Brouwer listed both codes in his table of bounds on A(n,12,w) ([table](https://aeb.win.tue.nl/codes/Andw.html)) on December 6, 2026, with the credit line "Mur: Rusty McMurray, email 2026-12-06". Before that the table read A(29,12,11) ≥ 87 (credited c) and A(29,12,12) ≥ 121 (credited Hu). No priority is claimed. See the repository README for the full account.

A related code, a 441-word list for A(32,12,13), has its own page: [A 441-word code you can check yourself](https://rmac-triadicintelligence.github.io/a32-12-13-441/).

## License

Business Source License 1.1, the same as the repository. Licensor: Soulshine. Change Date: 2030-12-05. Change License: Apache License, Version 2.0. Additional Use Grant: None. The full text is in `LICENSE`.
