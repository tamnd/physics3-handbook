# bootstrap

The errors of Monte Carlo averages, and a test of each method. The program measures the autocorrelation of a chain, its integrated time with the window of Sokal, the error of its mean from blocks, and the bootstrap error of a mean, a median and a ratio, the jackknife, the block bootstrap and three failures of resampling, and the simulated readings of a phone that swings as a pendulum, with the functions of `examples/F6/mcerr`. It is the simulation `bootstrap` of F6, Chapter 6.

The runs:

- An AR(1) chain of 2^20 steps with phi = 0.9, whose integrated time is 9.5 exactly: its autocorrelation up to lag 400, the integrated time with the window of Sokal for c = 5, and the error of its mean from blocks of 1 to 65536 steps against the exact error.
- Two Metropolis chains of a million steps on the posterior of a Poisson mean from 12 counts with a flat prior, one with the step 8 and one with the step 0.35, from 12: the same numbers for each, and the running mean.
- The 15 periods of a pendulum 1.00 m long (simulated readings): 10 000 bootstrap samples for the error of the mean and of the median, with the percentile interval of the median.
- The 15 periods of that pendulum and 15 of a pendulum 0.25 m long: 10 000 bootstrap samples, each pendulum resampled from its own readings, for the error and the percentile interval of the ratio of the mean periods, against the propagated error.
- The jackknife of the 15 periods: the error of the mean, the bias of the variance with 1/N, of g = 4 pi^2 L/T^2 and of the median, and the error of the ratio from the 15 pairs.
- The bootstrap of the largest of 50 readings drawn evenly between 0 and 1, with 10 000 samples, against the true density 50 x^49.
- The block bootstrap of an AR(1) chain of 16 384 steps with phi = 0.9, with 2000 samples for each block length from 1 to 1024, against the error from blocks and the exact error.
- The coverage of the 95 percent intervals for the mean of 3, 5, 10, 15 and 30 normal readings, over 4000 samples each: the percentile interval with 1000 bootstrap samples, the normal interval and the interval of Student's t.
- Every k-th point of the AR(1) chain of 2^20 steps, for k = 1, 10 and 100: the integrated time and the error of the mean.
- The lab: the gyroscope of a phone that swings as a pendulum 0.800 m long, 100 readings a second for 200 s, with the amplitude 0.15 rad that dies away with the time 400 s, the noise 0.002 rad/s and the offset 0.003 rad/s (simulated readings). The upward crossings of the mean give 110 periods, whose mean has the naive, the bootstrap and the block errors and the error from the first and the last crossing; 400 more recordings with other seeds give the true spread of the mean.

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
- `jack-values.csv`: the 15 periods and their jackknife means.
- `uniform.csv` and `boot-max.csv`: the 50 readings between 0 and 1, and the counts of the bootstrap maxima in bins of 0.002 from 0.9.
- `block-boot.csv`: the block bootstrap error, the error from blocks and the exact error of the AR(1) chain of 16 384 steps for b = 1 to 1024.
- `coverage.csv`: the coverage of the percentile, the normal and the Student intervals.
- `thin.csv`: the points, the integrated time, the error of the mean and its exact value of the thinned chains.
- `lab-trace.csv`, `lab-periods.csv` and `lab-blocks.csv`: the first 6 s of the readings of the lab, each crossing with the period and the amplitude of its swing, and the error of the mean period from blocks of b periods.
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
| Jackknife of 15 periods | error of the mean 0.013656 (s/sqrt(N)); variance with 1/N 0.0026107, corrected 0.0027971 (s^2); g 9.6369, bias 0.00132, error 0.1299 (propagated 0.13); median corrected 2.142, error 0.028 |
| Jackknife of the ratio | corrected 2.0305, bias 0.00022, error 0.02531 |
| Largest of 50 readings | 0.9996, taken by 6321 of 10 000 bootstrap samples; bootstrap sd 0.017 (true 0.0192, true mean 0.9804) |
| Block bootstrap, phi = 0.9 | 0.03455 at b = 256 (blocks 0.03353, exact 0.03342); exact error of the mean 0.034 |
| Coverage for n = 3 | percentile 0.7412, normal 0.8133, Student 0.9460 |
| Thinning by 10 and 100 | tau 1.020 and 0.512; error 0.00440 and 0.00991 (exact 0.00444 and 0.00977) |
| Lab, 110 periods | mean 1.795879 s, sd 0.00185, rho(1) -0.484; errors: naive 0.000176, bootstrap 0.000177, ends 0.0000168, 400 runs 0.0000167; g 9.8102 (9.7925 without the amplitude) |

## Tests

- A run with 200000 steps and 2000 bootstrap samples writes all nineteen CSV files and gives the integrated time 9.278, the window 47 and the error 0.0042 of the AR(1) chain, the median 2.03, the ratio 2.0308 and its propagated error 0.0253 of the pendulums, the jackknife error 0.02531 of the ratio, and the mean period 1.795879, the error 0.0000168 from the ends and g = 9.8102 of the lab; the command refuses 100 steps.
- For AR(1) chains of 2^19 steps with phi = 0.5, 0.9 and 0.98, the integrated time agrees with (1 + phi)/(2 (1 - phi)) within four times the error of Madras and Sokal, and the error from blocks of 4096 steps agrees with the exact error within four times its own uncertainty.
- Over 1000 samples of 25 normal readings, the mean bootstrap variance of a mean, and of a ratio of two means, is (n - 1)/n of sigma^2/N and of the propagated variance, within 0.05.
