# transit

The light curve of a dark disk, the planet, in front of a star whose brightness falls toward its edge by the linear law I = 1 - u (1 - mu), and the fit of that model to the TESS light curve of HD 209458. A planet of radius k (in units of the radius of the star) at the distance z from the centre of the star hides the fraction 1 - F of the light, with

1 - F = [(1 - u) Overlap(z, k) + u M(z, k)] / (1 - u/3),

where Overlap is the exact area of the lens where the two disks meet, divided by pi, and M is the integral of mu over that area, divided by pi. The rings of the star that lie wholly behind the planet give M in closed form; the rings cut by its edge are summed by the midpoint rule. For the comparison with published fits the package also has the quadratic law, I = 1 - u1 (1 - mu) - u2 (1 - mu)^2 = (1 - u1 - 2 u2) + (u1 + 2 u2) mu + u2 r^2, with the integral of r^2 over the lens done in the same way. On a circular orbit, z = (a/R) sqrt(sin^2 phi + cos^2 i cos^2 phi), with phi = 2 pi (t - T0)/P and b = (a/R) cos i. It is the simulation `transit` of A1, Chapter 13, for the lab of that chapter (sec:exo-transit-lab).

The data are `data/A1/tess-hot-jupiter/extract/hd209458-s56.csv`, the light curve PDCSAP of TESS, sector 56, every 2 minutes. The program keeps the points with the quality flag 0, cuts a window of 0.35 days around each transit and divides it by a straight line fitted to the points more than 0.1 days from the middle. Then, three times over: it folds the windows on the period, takes the mean in bins of 5 minutes, fits k, b, a/R and u to the bins, finds the middle of each transit by the same model, and fits the line t_n = T0 + n P to the middles. The model is averaged over each bin. The error of each bin is the scatter of the bins outside the transit. The fit is the downhill simplex of Nelder and Mead, started again until it gains nothing. The error of k comes from the curvature of chi^2 along k, with b, a/R and u fitted again at each k. The radius of the star is 1.155 +- 0.015 solar radii (Torres, Winn and Holman 2008).

The model is in the package `model/`, with its tests; `main.go` is the command.

## Run

```sh
cd sims
go run ./A1/transit -out A1/transit/out
```

Flags: `-data` (the extract, from the folder `sims`), `-t0` and `-p` (the first guesses of the middle of the first transit, BTJD, and of the period in days; defaults 2826.78 and 3.5247; the period must lie between 0.5 and 14 days), `-bin` (the width of a bin in minutes, at least 1 and at most 30; default 5) and `-out` (the output folder). With no `-out`, the program prints the summary.

## Output

- `fold.csv`: the folded bins, with the time from the middle in minutes, the mean flux, the number of points, the fit, the best uniform disk (u = 0) and the residual of the fit in parts per million.
- `times.csv`: the number of each transit, its middle (BTJD), the error and the residual from the line, in minutes.
- `profile.csv`: chi^2 for nine values of k around the best, with b, a/R and u fitted again.
- `curves.csv`: model curves from -150 to 150 minutes: the fit, the fit with u = 0, the fit with b = 0 and the fit with b = 0.8.
- `summary.json`: all the numbers below, with the fits held at the b and a/R of Torres et al. (2008) and the fits with the quadratic law.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above:

- The extract has 18792 rows with a flux, 18791 of them with the flag 0, and eight transits.
- P = 3.524734 +- 0.000011 days, T0 = 2826.78099 +- 0.00004 BTJD. The eight middles lie within 0.14 minutes of the line (rms 0.09 minutes), each uncertain by about 0.09 minutes.
- 203 bins of 5 minutes; the scatter of a bin outside the transit is 83 parts per million. The mean depth within 15 minutes of the middle is 0.01606, so k = sqrt(depth) = 0.1267.
- The fit: k = 0.1219 +- 0.0002, b = 0.533, a/R = 8.705, u = 0.415, chi^2 = 199.8 for 199 degrees of freedom. The model is 0.01612 deep at the middle and lasts 3.07 hours from the first to the fourth contact.
- The best uniform disk: k = 0.1245, b = 0.687, a/R = 7.781, chi^2 = 1606.4.
- R_p = 9.80e7 m = 1.371 +- 0.018 Jupiter radii (the error of k and of the radius of the star); the density of the star from a/R and P is 1004 kg/m^3.
- The error of k, 0.00018, is that of the profile: b, a/R and u are fitted again at each k.
- Torres, Winn and Holman (2008) give k = 0.12086 +- 0.00010, b = 0.507 +- 0.005, a/R = 8.76 +- 0.04 and 1024 kg/m^3. The fit here has k larger by 0.9 percent, six times its error. Held at their b and a/R, the linear law gives k = 0.12092 and u = 0.481, with chi^2 = 302.7 (102.9 more than the free fit).
- The quadratic law I = 1 - u1 (1 - mu) - u2 (1 - mu)^2 with all five free: k = 0.12139, b = 0.522, a/R = 8.736, u1 = 0.336, u2 = 0.135, chi^2 = 197.4. Held at the b and a/R of Torres: k = 0.12040, u1 = 0.215, u2 = 0.364, chi^2 = 206.0 (8.5 more). The law moves k by about 0.0005, more than its error from the noise.

## Tests

- With u = 0 the flux is 1 - Overlap to 1e-15; Overlap is k^2 inside the disk, 0 outside it, and the exact lens at the second contact and for two equal disks; the contacts fall at z = 1 - k and 1 + k; a planet larger than the star at the centre hides all the light.
- With u = 0.42 and 0.6 the flux agrees with a sum over a polar grid of 1500 by 3000 cells on the disk of the planet to 2e-6, inside the disk and across its edge.
- For k = 0.01 the depth is k^2 (I + (k^2/8) laplacian I)/(1 - u/3), the brightness under the planet with its curvature, to 1e-5, from the centre to r = 0.95.
- The flux rises without a step through the ingress, to 1e-12.
- The quadratic law with u2 = 0 is the linear law; the integral of r^2 over a planet inside the disk is pi k^2 (z^2 + k^2/2) to 1e-5; the polar grid agrees to 2e-6.
- On the orbit z = b at the middle and z = 1 + k at the first contact; the duration matches it; the Sun, seen with a/R = 215 and P = 1 year, has the density 1410 kg/m^3.
- A synthetic light curve with noise gives back k, b, a/R and u, the period and T0, and a shift of 1.5 minutes in the middle; the curvature of a parabola gives its error.
- The extract has 18792 rows, 18791 good, eight windows, the deepest bin between 0.0155 and 0.0168 and a scatter of 50 to 120 parts per million.
- The command writes the files with the numbers above: P within 10 s of 3.524746 days, k within 2 percent of 0.12086, a/R within 2 percent of 8.76, b within 0.06 of 0.507, chi^2 per degree of freedom from 0.7 to 1.4, the uniform disk at least five times worse, R_p = 1.37 +- 0.02 Jupiter radii, the lowest chi^2 of the profile at the fit; with the b and a/R of Torres, k within 0.0005 of theirs and chi^2 at least 50 higher for the linear law, and k within 0.001 of theirs and chi^2 at most 20 higher for the quadratic law; the free quadratic fit no worse than the linear one, with a smaller k. It refuses bins of 0.5 and 60 minutes, a period of 20 days and a missing file. (Skipped with `-short`.)
