# bootstrap

The errors of Monte Carlo averages, and a test of each method. The program measures the autocorrelation of a chain, its integrated time with the window of Sokal, the error of its mean from blocks, and the bootstrap error of a mean, a median and a ratio, with the functions of `examples/F6/mcerr`. It is the simulation `bootstrap` of F6, Chapter 6.

The runs:

- An AR(1) chain of 2^20 steps with phi = 0.9, whose integrated time is 9.5 exactly: its autocorrelation up to lag 400, the integrated time with the window of Sokal for c = 5, and the error of its mean from blocks of 1 to 65536 steps against the exact error.
- Two Metropolis chains of a million steps on the posterior of a Poisson mean from 12 counts with a flat prior, one with the step 8 and one with the step 0.35, from 12: the same numbers for each, and the running mean.
- The 15 periods of a pendulum 1.00 m long (simulated readings): 10 000 bootstrap samples for the error of the mean and of the median, with the percentile interval of the median.
- The 15 periods of that pendulum and 15 of a pendulum 0.25 m long: 10 000 bootstrap samples, each pendulum resampled from its own readings, for the error and the percentile interval of the ratio of the mean periods, against the propagated error.

Each run has its own stream, rand.NewPCG(seed, k), with the k of `examples/F6/mcerr`.

## Run

```sh
cd sims
go run ./F6/bootstrap -out F6/bootstrap/out
```

Flags: `-steps` (the steps of the two chains on the Poisson mean, 1000000, at least 100000), `-boot` (the bootstrap samples, 10000, at least 1000), `-seed` (2026) and `-out` (the output folder).

## Output

- `ar1-acf.csv` and `ar1-window.csv`: the autocorrelation of the AR(1) chain against 0.9^k, and the sum of the autocorrelation up to each window W against its exact value.
- `ar1-traces.csv`: the first 500 steps of AR(1) chains with phi = 0, 0.9 and 0.99.
- `opening.csv` and `running.csv`: the first 2000 steps of the two chains on the Poisson mean, and their running means at steps spaced evenly in log n.
- `poisson-acf.csv`: the autocorrelation of the two chains at 43 lags from 0 to 4642, spaced evenly in log k.
- `blocks.csv`: the error of the mean from blocks of 2^k steps for the AR(1) chain, its exact value, and the two chains.
- `boot-median.csv` and `boot-hist.csv`: the counts of the bootstrap medians in bins of 0.005 s, and of the bootstrap ratios and means in bins of 0.004.
- `resample.csv`: the drawn index and period of the first three bootstrap samples.
- `summary.json`: the numbers of each run.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above:

| Run | Result |
| --- | --- |
| AR(1), phi = 0.9 | tau 9.278 +- 0.125 with the window 47 (exact 9.5); error of the mean 0.0042 (exact 0.00426), naive 0.000974 |
| Poisson mean, step 8 | acceptance 0.4574, mean 13.0067, tau 2.392, window 12, error 0.00789, 209055 effective draws |
| Poisson mean, step 0.35 | acceptance 0.9683, mean 12.9895, tau 240.941, window 1205, error 0.0786, 2075 effective draws |
| Mean of 15 periods | 2.024 s, bootstrap error 0.0134 (s/sqrt(N) = 0.0137) |
| Median of 15 periods | 2.03 s, bootstrap error 0.0238 (normal formula 0.0171), interval 1.99 to 2.07 s |
| Ratio of the mean periods | 2.0308, bootstrap error 0.0247 (propagated 0.0253), interval 1.9838 to 2.0796 |

## Tests

- A run with 200000 steps and 2000 bootstrap samples writes all ten CSV files and gives the integrated time 9.278, the window 47 and the error 0.0042 of the AR(1) chain, and the median 2.03, the ratio 2.0308 and its propagated error 0.0253 of the pendulums; the command refuses 100 steps.
- For AR(1) chains of 2^19 steps with phi = 0.5, 0.9 and 0.98, the integrated time agrees with (1 + phi)/(2 (1 - phi)) within four times the error of Madras and Sokal, and the error from blocks of 4096 steps agrees with the exact error within four times its own uncertainty.
- Over 1000 samples of 25 normal readings, the mean bootstrap variance of a mean, and of a ratio of two means, is (n - 1)/n of sigma^2/N and of the propagated variance, within 0.05.
