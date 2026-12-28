# mlfit

Two ways to fit a peak, and a test of each. The program fits by nonlinear least squares with the Levenberg-Marquardt method (LM) and with Gauss-Newton, as in `examples/F6/nlfit`: the derivatives by central differences with the step 6e-6 of each parameter, lambda starting at 1e-3 and changed tenfold, a stop when a step would move no parameter by more than 1e-8 of its size. It also fits by maximum likelihood: Newton's method on -ln L of a Cauchy (Lorentzian) density of known half width, which finds the centre of a peak from the events themselves. It is the simulation `mlfit` of F6, Chapters 2 and 3.

The least-squares fit is tested on three problems of the NIST Statistical Reference Datasets, from the data set `nist-strd-nonlinear` of the handbook: Misra1a (2 parameters, 14 readings, a problem of lower difficulty for NIST), Thurber (7 parameters, 37 readings, higher) and MGH09 (4 parameters, 11 readings, higher). Each is fitted from both starts of NIST, and the digits that agree with the certified values are counted as the log relative error -log10(|v - c|/|c|) of NIST, from 0 to 11.

The pulls test the uncertainties. A toy of the likelihood fit is 100 events from a Cauchy density with the centre 880 Hz and the half width 2 Hz; Newton's method starts from their median, and the uncertainty is 1/sqrt of the second derivative of -ln L at the end. A toy of the least-squares fit is the simulated resonance of F6 Chapter 3: H = 1, f0 = 880 Hz, Gamma = 4 Hz, read every 1 Hz from 860 to 900 Hz with u = 0.02, fitted by LM from (0.8, 879, 6), with the uncertainty from (J^T J)^-1. The pull is (fitted centre - 880)/uncertainty.

## Run

```sh
cd sims
go run ./F6/mlfit -out F6/mlfit/out
```

Flags: `-data` (the extract of the NIST problems, `../data/F6/nist-strd-nonlinear/extract`), `-toys` (the toys of each kind, 10000), `-events` (the events of a toy of the likelihood fit, 100), `-seed` (2026) and `-out` (the output folder).

## Output

- `nist.csv`: one row for each problem, start and method, with `converged`, `steps` and `refused` (the steps of LM that were tried and refused), `digits` (the least over the parameters), `rss_digits` (of the residual sum of squares) and `sd_digits` (the least over the standard deviations of LM, from the covariance scaled by chi2/(n - m)).
- `pulls.csv`: the counts of the two kinds of pulls in bins of 0.2 from -4 to 4.
- `summary.json`: the runs and the mean and the width of the pulls.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above:

| Problem | Start | LM steps (refused) | LM digits | Gauss-Newton |
| --- | --- | --- | --- | --- |
| Misra1a | 1 | 37 (32) | 9.63 | 10.48 digits in 8 steps |
| Misra1a | 2 | 5 (0) | 9.59 | 11 digits in 5 steps |
| Thurber | 1 | 40 (42) | 7.42 | no convergence in 1000 steps |
| Thurber | 2 | 30 (31) | 7.56 | 8.47 digits in 40 steps |
| MGH09 | 1 | 192 (193) | 8.08 | stops after 50 steps, the sum of squares past 10^6 |
| MGH09 | 2 | 33 (35) | 7.30 | converges in 97 steps to a false minimum, sum of squares 4.24e-4 against 3.08e-4 |

LM agrees with the residual sums of squares to at least 10.45 digits and with the standard deviations to at least 6.78. The pulls of 10 000 toys have the mean 0.024 and the width 1.010 for the likelihood fit, and -0.004 and 1.004 for LM.

## Tests

- LM converges on the three problems from both starts, with at least 7 digits of every parameter, 10 of the residual sum of squares and 6 of the scaled standard deviations; its steps and refusals are those of `examples/F6/nlfit`.
- Gauss-Newton reaches Misra1a from both starts and Thurber from the second, fails from the first start of Thurber and MGH09, and converges to a false minimum from the second start of MGH09.
- Digits gives 11 for an exact value, 0 for a value twice too large and 4 for an error of 1e-4.
- Newton's method finds the centre 5 of seven events placed evenly about 5, and its uncertainty agrees with the second derivative of -ln L by differences to 1e-6.
- The pulls of 10 000 toys of each kind have a mean within 0.04 of 0 and a width within 0.03 of 1.
- The command writes the three files and refuses fewer than two toys.
