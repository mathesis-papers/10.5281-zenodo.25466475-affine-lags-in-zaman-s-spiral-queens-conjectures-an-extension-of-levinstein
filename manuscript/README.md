# Affine lags in Zaman's spiral-queens conjectures: an extension of Levinstein's theorem

`note.tex` is self-contained. Build it with Tectonic 0.17.0:

```sh
tectonic note.tex
```

Alternatively, run `pdflatex note.tex` twice with Latin Modern, AMS-LaTeX,
booktabs, geometry, hyperref and xurl installed.

Theorem 1 classifies affine differences of linear combinations of the
Black and Red labels. Corollary 3 gives a shell proof of Zaman's recurrences
and checks the two exceptional Black indices. Theorem 1 and the Red
recurrence have written proofs. The Lean declaration
[SpiralQueens.a395348_four_lag](https://github.com/the-omega-institute/trureturing/blob/e2e59092b9d71a0aa393d705d496fed023c48f58/D5/S3/Combinatorics/Polyomino/OeisA395348FourLag.lean#L938)
proves existence and uniqueness of the greedy play and the Black
recurrence for every index at least two.

Run `python3 check.py` (Python 3.8 or newer) to enumerate turns 0–511 and
check the schedule and label formulas. For the optional comparison through
index 19999 with the two tables linked by OEIS, run:

```sh
curl -fsSL https://oeis.org/A395348/b395348.txt -o b395348.txt
curl -fsSL https://oeis.org/A395349/b395349.txt -o b395349.txt
python3 check.py --black-b-file b395348.txt --red-b-file b395349.txt
```

`check-output.txt` records the finite comparisons, including the periodic remainders and the two-step difference of 3a+b.

License: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
