# hubblefit

The fit of the Hubble law v = H d to galaxies, with the uncertainty of the slope and the residuals. It is the simulation `hubblefit` of A1, Chapter 11, for sections 04 and 05 and the lab of that chapter (lab:hub-sdss).

The plain fit is the least-squares line through the origin: H = sum(d v)/sum(d^2), with the error s/sqrt(sum(d^2)) from the scatter s of the residuals. The weighted fit gives each galaxy the variance sigma_v^2 + pec^2 + H^2 sigma_d^2, the error of the velocity, the spread `-pec` of the peculiar velocities and the error of the distance carried into velocity; since the weights hold H, the fit repeats until H changes by less than 1 part in 10^12. Its error is 1/sqrt(sum(w d^2)), and the error from the scatter is that times sqrt(chi^2/dof). The corrected fit multiplies each velocity by 1 + (1 - q0) z/2, the first term of the distance at redshift z in an expanding universe with the deceleration parameter q0.

Hubble (1929) did not fit the plain line. He fitted v = K d + X cos(alpha) cos(delta) + Y sin(alpha) cos(delta) + Z sin(delta), where the last three terms are the motion (X, Y, Z) of the Sun along the line to the galaxy at right ascension alpha and declination delta. The program makes the same fit of four parameters, by least squares with the error s^2 = RSS/(n - 4), for his distances and for the distances of Cosmicflows-4.

The data are in `data/A1`:

- `hubble1929/extract/hubble1929.csv`: the 24 objects of Table 1 of Hubble (1929), with his distances and velocities;
- `cf4-hubble/extract/hubble1929-cf4.csv`: the same objects in Cosmicflows-4 (Tully et al. 2023), with the distance, its error and the position (J2000);
- `cf4-hubble/extract/cf4-snia.csv`: the 988 galaxies of Cosmicflows-4 with a distance from a type Ia supernova, within 400 Mpc, with cz in the frame of the cosmic background;
- `sdss-galaxies/extract/galaxies.csv`: the 11 galaxies of the lab, with the heliocentric redshift of SDSS DR18 and the SN Ia distance of Cosmicflows-4.

The model is in the package `model/`, with its tests; `main.go` is the command.

## Run

```sh
cd sims
go run ./A1/hubblefit -out A1/hubblefit/out
```

Flags: `-hubble1929`, `-hubblecf4`, `-cf4` and `-lab` (the four extracts, from the folder `sims`), `-pec` (the spread of the peculiar velocities in the weights, at least 0; default 300 km/s), `-q0` (default -0.55) and `-out` (the output folder). With no `-out`, the program prints the fits. With `-in` it fits one table of your own, with the columns name, d_mpc and v_kms and, if present, e_d_mpc and e_v_kms.

## Output

- `fits.csv`: for each set and method, the number of galaxies, H, its error, its error from the scatter, chi^2, the degrees of freedom, the rms residual, the spread of the peculiar velocities in the weights and the Hubble time 1/H in Gyr.
- `residuals-<set>.csv`: for each galaxy, d, v, their errors, the fitted velocity, the residual and the pull (the residual over its sigma), about the first fit of the set.
- `summary.json`: all the fits and the two fits with the motion of the Sun.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above:

- Hubble's numbers, plain fit: H = 423.9 +- 42.2 km/s/Mpc, rms 224 km/s, Hubble time 2.31 Gyr. The residuals run from -412 to +496 km/s.
- Hubble's numbers with the motion of the Sun: K = 465 +- 56 km/s/Mpc, X = -69 +- 79, Y = 235 +- 152, Z = -200 +- 82 km/s, a speed of 317 km/s and an rms of 187 km/s. Hubble gave 465 +- 50, -65, 226 and -195.
- Hubble's velocities against the distances of Cosmicflows-4: 51.1 +- 4.0 km/s/Mpc plain and 51.0 +- 6.5 weighted (chi^2 8.8 for 23 degrees of freedom); with the motion of the Sun, K = 53 +- 5. His distances were short by a factor of about 8. At these distances the peculiar velocities are a large part of each velocity.
- The 988 SN Ia galaxies: 73.39 +- 0.17 km/s/Mpc weighted (chi^2 1106 for 987), 72.88 +- 0.19 plain, 75.77 +- 0.18 corrected with q0 = -0.55, and 73.83 +- 0.22 for the 771 galaxies within 200 Mpc. These errors hold the scatter only; the zero point of the distances is worth about 4 percent.
- The lab: 69.68 +- 1.24 km/s/Mpc weighted (chi^2 6.9 for 10), 70.21 +- 0.93 plain, rms 487 km/s. The residuals run from -729 to +1004 km/s; the largest, +1004 km/s for PGC 4401478 at 225.2 Mpc, has the largest error of the distance (13.5 Mpc) and a pull of only 1.02. In the residual file a galaxy with no name is named by its PGC number.

## Tests

- The Hubble time is 13.968 Gyr at 70 km/s/Mpc, 1.9556 Gyr at 500 and 977.79 Gyr at 1.
- The plain fit of the points (1, 2) and (2, 3) gives H = 1.6 and the error 0.2, as by hand, to 1e-12; points on the line v = 70 d give 70 with no error.
- With equal errors of the velocity, the weighted fit is the plain fit, with the error 50/sqrt(sum(d^2)). With only relative errors of the distance, H is the mean of v/d. The effective variance of one point against its formula.
- 1000 synthetic galaxies with H = 70 give H within three errors of 70. Over 300 synthetic sets of 200 galaxies the pulls (H - 70)/sigma_H have a mean within 0.25 and a spread from 0.85 to 1.15: the error is the right size.
- The fitted velocity and the residual add up to v, and the pulls are r/sigma. The correction is 1.0775 at z = 0.1 with q0 = -0.55, and nothing at z = 0.
- The solar fit of 24 synthetic points made with K = 465, X = -65, Y = 226 and Z = -195 gives them back to 1e-8, and refuses four points.
- The fits refuse one point, a zero distance, a negative spread and points with no error when the spread is 0. A table reads its comment, skips a row with an empty distance, turns redshifts into cz and refuses a missing column.
- The command writes the files: H of Hubble's plain fit from 400 to 550, his K within 465 +- 50 with 24 objects, the fit with Cosmicflows-4 distances from 40 to 80, the SN Ia galaxies from 65 to 80 with an error at most 1, and the lab from 60 to 80 with an error at most 5; the residuals of the lab name NGC4332 and PGC4401478. A table given with `-in` prints its fit, and the command refuses a negative `-pec` and a missing file.
