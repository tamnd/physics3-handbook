# mcmc

Markov chains on posteriors, and a test of each sampler. The program runs the Metropolis algorithm with a Gaussian step on each coordinate, a Metropolis-Hastings chain with a step in the log of a Poisson mean, and the stretch move of Goodman and Weare on an ensemble of 32 walkers, and Hamiltonian Monte Carlo with leapfrog steps, as in `examples/F6/mcmc`. It is the simulation `mcmc` of F6, Chapter 5.

The runs:

- The posterior of a Poisson mean from 12 counts with a flat prior: the Metropolis algorithm with the step 4 from 12, and the step of width 0.5 in ln mu with and without the Hastings factor mu'/mu.
- The posterior of the offset delta and the deceleration q0 of the 955 supernovae of DES-SN5YR below z = 0.5, from the data set `des-sn5yr` of the handbook, as in F6 Chapter 4. The step is 2.38/sqrt(2) times the standard deviations (0.0082, 0.027), times 1, 0.05 and 20, from the mean (0.0317, -0.449). The chain with the factor 1 has all the steps, and the other two a fifth of them.
- The burn-in: 1000 steps from (0.3, 0.5) and from (-0.2, -1.5), with the first step at which a chain is within two standard deviations of the mean in both parameters.
- The acceptance rate on a standard normal target, against (2/pi) arctan(2/s) for nine step widths s from 0.1 to 30, with twice the steps, and in 2 to 100 dimensions with the step 2.38/sqrt(d).
- The offsets of 20 bins of 47 or 48 supernovae in redshift, about the curve of the mean, sampled all at once and compared with the weighted mean of each bin.
- The valley of q0 and the jerk j0: the ensemble for 2000 sweeps from a small cloud near (0.03, -0.45, 1), with the first 250 sweeps discarded, and the Metropolis algorithm along the axes from the mean of the ensemble, with 64 000 steps and 2.38/sqrt(3) times the standard deviations times 0.05, 0.1, 0.2, 0.4 and 1.
- A normal target in two dimensions with the correlation 0.9, sampled by both, with the error of each moment by batch means.
- Hamiltonian Monte Carlo on the same target: 20000 trajectories for each of twelve leapfrog steps from 0.1 to 0.7, with L near 3/eps, and four trajectories of 15 steps of 0.2 from (-1.5, -1.2), each from the end of the one before.
- The damped sine of F6 Chapter 3, A exp(-t) cos(2 pi f t) on 61 readings: the chi-square with the best A for f from 0.5 to 6.5 Hz in steps of 0.005, and four Metropolis chains of 20000 steps from f = 1.5, 2.5, 3.5 and 4.5 Hz, with R-hat after the first 2000 steps.
- The lab: flat Lambda-CDM with Omega_m, H0 and M from the 20 nodes of the Hubble diagram with their full covariance and the prior on M of SH0ES, four ensembles of 32 walkers for 2000 sweeps from four clouds apart, without the first 500 sweeps; and the same fit to the 1829 supernovae with their uncertainties alone.

Each run has its own stream, rand.NewPCG(seed, k).

## Run

```sh
cd sims
go run ./F6/mcmc -out F6/mcmc/out
```

Flags: `-data` (the extract of the supernovae, `../data/F6/des-sn5yr/extract/hd.csv`), `-nodes` and `-nodescov` (the nodes of the Hubble diagram and their covariance, `nodes.csv` and `nodes-cov.csv` in the same folder), `-steps` (the steps of the main chains, 100000, at least 10000), `-seed` (2026) and `-out` (the output folder).

## Output

- `poisson.csv`: the counts of the three Poisson chains in bins of 0.5 from 0 to 40.
- `poisson-trace.csv`: the first 200 steps of the Metropolis chain of the Poisson mean.
- `traces.csv`: the first 2000 steps of the three chains on the supernovae.
- `sn-points.csv`: every 20th point of the chain with the factor 1.
- `burnin.csv`: the first 300 steps from the two starts, with ln p less its value at the mean.
- `accept.csv` and `dims.csv`: the acceptance rate, the formula and the mean squared jump in one dimension, and the rate in d.
- `bins.csv`: the exact mean and standard deviation of each bin against the chain, after the first 5 percent of the steps.
- `jerk-points.csv`, `jerk-mh.csv` and `jerk-path.csv`: the walkers in every 10th sweep after the burn-in, the rate and the mean squared jump of j0 for each step, and the first 2000 steps of the chain with the factor 0.4 beside the walker 0.
- `hmc-eps.csv` and `hmc-path.csv`: the acceptance rate and the mean of |dH| for each leapfrog step, and the four trajectories.
- `ring-profile.csv` and `ring-traces.csv`: the profile chi-square with its best A, and every tenth step of f in the four chains.
- `lab-points.csv`: Omega_m and H0 of the walkers of the first ensemble in every 20th sweep after the burn-in.
- `summary.json`: the numbers of each run.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above:

| Run | Result |
| --- | --- |
| Poisson mean | acceptance 0.667, mean 12.93, standard deviation 3.56, median 12.64 (exact 13, 3.61, 12.67) |
| Step in ln mu | mean 13.00 with the Hastings factor, 12.03 without |
| Supernovae, factor 1 | delta 0.03174 +- 0.00824, q0 -0.4488 +- 0.0269, correlation 0.837, acceptance 0.214 |
| Supernovae, factors 0.05 and 20 | acceptance 0.927 and 0.0008 |
| Burn-in | steps 94 and 66 |
| 20 bins | acceptance 0.248, every bin within 0.06 standard deviations of the exact mean |
| Ensemble on the valley | delta 0.0507 +- 0.0114, q0 -0.149 +- 0.129, j0 -1.08 +- 0.78, correlation of q0 and j0 -0.960, acceptance 0.638 |
| Normal target, covariance 0.9 | Metropolis 0.9014 +- 0.0088, ensemble 0.9143 +- 0.0163 |
| Hamiltonian Monte Carlo, step 0.3 | acceptance 0.9649, mean of abs(dH) 0.0734 |
| Damped sine | from 1.5 and 2.5 Hz f = 2.0073 and 2.0074; from 3.5 and 4.5 Hz f = 3.4713 and 4.1825; R-hat 24.11 for A and 33.05 for f |
| Lab, 20 nodes | Omega_m 0.3529 +- 0.0168, H0 71.63 +- 0.96, M -19.2518 +- 0.0271, correlation of Omega_m and H0 -0.346, chi-square 24.86, R-hat at most 1.0004 |
| Lab, uncertainties alone | 1829 supernovae, Omega_m 0.3635 +- 0.0114, H0 71.357 +- 0.928 |

## Tests

- On the normal target with the correlation 0.9, both samplers give the means 0, the variances 1 and the covariance 0.9 within four times their batch errors, in a run of 20000 steps; the run writes all sixteen CSV files, reads 955 supernovae, and gives the acceptance of Hamiltonian Monte Carlo at the step 0.3, the frequency of the chain from 3.5 Hz, R-hat of f, and Omega_m, H0 and R-hat of the lab, as above.
- The chain on the supernovae with the seed (2026, 4) has the mean of `examples/F6/mcmc` and accepts 21358 of 100000 steps.
- The kernel of three states keeps its target to 1e-15, the formula gives 1/2 at s = 2, and a chain with s = 1 accepts within 0.005 of the formula.
- The batch error of 100000 independent normal draws is within 25 percent of 1/sqrt(n), and the command refuses 100 steps.
