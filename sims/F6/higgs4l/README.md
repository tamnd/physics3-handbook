# higgs4l

Tests of the hypothesis of the background only on the four-lepton events of the CMS open data (`data/F6/cms-higgs4l`). The program counts the events in a window of 9 GeV and takes the background from two sidebands, as in F6, Chapter 1. It computes the p-value and the significance of the count, scans the window across the masses, draws toys, and writes the power of the count test. Its functions are a copy of `examples/F6/hyptest`, because `sims/` is a module of its own. It is the simulation `higgs4l` of F6, Chapter 7.

The runs:

- The window from 121 to 130 GeV: its count, the count in its sidebands from 7.5 to 22.5 GeV on each side, the background (the sideband count times 9/30), the p-value, the significance and the naive significance.
- The scan: the same for windows centred from 105 to 160 GeV in steps of 0.5 GeV.
- The toys: counts drawn on the background 4.2, with the fraction that reaches 12 and its error, and the histogram of the counts from 0 to 20 against the Poisson probabilities.
- The spread of the p-values: 200 000 counts on 4.2 and 200 000 Gaussian values, with the fraction whose p-value is at most alpha, for alpha from 0 to 1 in steps of 0.005.
- The power: the critical counts of the tests at the level 0.05, at three sigma and at five sigma on the background 4.2, their sizes, and their power against the signal s from 0 to 25 in steps of 0.25.

The toys use the stream rand.NewPCG(seed, 7), the counts of the spread rand.NewPCG(seed, 8) and the Gaussian values rand.NewPCG(seed, 9).

## Run

```sh
cd sims
go run ./F6/higgs4l -out F6/higgs4l/out
```

Flags: `-toys` (the toys of the count in the window, 1000000, at least 10000), `-seed` (2026), `-data` (the events, `../data/F6/cms-higgs4l/extract/events.csv`) and `-out` (the output folder).

## Output

- `scan.csv`: for each window centre m, the count n, the sideband count nsb, the background b, the p-value p and the significance z.
- `toys.csv`: for each count k from 0 to 20, the number of toys and the number that the Poisson distribution expects.
- `p-cdf.csv`: for each alpha, the number of the 200 000 counts and of the 200 000 Gaussian values whose p-value is at most alpha.
- `power.csv`: for each signal s, the power of the tests at the level 0.05, at three sigma and at five sigma.
- `summary.json`: the numbers of each run.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above:

| Run | Result |
| --- | --- |
| Window 121 to 130 GeV | 12 events, 14 in the sidebands, b = 4.2, p = 0.0013739, Z = 2.9946 (naive 3.806) |
| Scan | smallest p = 0.0002156 at 123 GeV, 13 events on 3.9, Z = 3.52 |
| Toys | 1341 of 1000000 reach 12: p = 0.001341 +- 0.000037 |
| Level 0.05 | c = 9, size 0.02793, power 0.8576 against s = 8 |
| Three sigma | c = 13, size 0.0004306, power 0.4469 |
| Five sigma | c = 19, size 1.08e-7, power 0.0428 |

## Tests

- A run on the events writes the four CSV files and gives the counts 12 and 14, the p-value 0.0013739 and the significance 2.9946 of the window, the smallest p-value 0.0002156 at 123 GeV with Z = 3.52, the 1341 hits of the toys, and the critical counts 9, 13 and 19 with the powers 0.8576, 0.4469 and 0.0428. The command refuses 100 toys.
