# series

The Fourier sine series f(x) = sum b_n sin(n pi x) of shapes on a string of length 1 with fixed ends, with b_n = 2 times the integral of f(x) sin(n pi x) from 0 to 1. The program computes the partial sums of three series and compares them with the shapes:

- the square wave, 1 on 0 < x < 1 and continued as an odd function, so it jumps by 2 at each end: b_n = 4/(n pi) for odd n and 0 for even n;
- the pluck, a triangle of height 1 with its corner at x = p: b_n = 2 sin(n pi p)/(n^2 pi^2 p (1 - p));
- the strike, a string at rest that a flat hammer of width w at x = p gives the speed 1: the velocity has the coefficients c_n = (4/(n pi)) sin(n pi p) sin(n pi w/2).

It shows the Gibbs overshoot of the square wave, which tends to (2 Si(pi)/pi - 1)/2 = 0.0894899 of the jump and does not shrink when terms are added, the rates of convergence, Parseval's identity, and the energy in each mode of a pluck and a strike. It is the simulation `series` of M2, Chapter 8. The motion of the plucked string in time is in the simulation `string`.

## Run

```sh
cd sims
go run ./M2/series -out M2/series/out
```

Flags: `-square` (the highest harmonics of the partial sums of the square wave, odd, "1,3,9,49"), `-pluck-terms` (the highest harmonics of the partial sums of the pluck, "1,2,3,5,10,50"), `-p` (the pluck and strike point, 0.2), `-hammer` (the width of the hammer, 0.02), `-points` (the intervals of the grid, 2000), `-parseval` (the harmonics in the sums of Parseval's identity, 1000000) and `-out` (the output folder). The point p must be on the grid.

## Output

- `square.csv`: the square wave and its partial sums up to the harmonics 1, 3, 9 and 49, on 2001 points.
- `gibbs.csv`: for the highest harmonic n from 1 to 999, the position 1/(n + 1) and the value of the first maximum of the partial sum, the overshoot as a fraction of the jump, and the rms error.
- `converge.csv`: for n from 10 to 1000, the largest error of the square wave on 0.1 <= x <= 0.9 (away from the jumps), and the largest error of the pluck.
- `pluck.csv`: the pluck at p = 0.2 and its partial sums up to the harmonics 1, 2, 3, 5, 10 and 50.
- `spectrum.csv`: for the modes 1 to 40, the coefficients and the fraction of the energy in each mode for the pluck and the strike at p = 0.2. With T = mu = 1, mode n of the pluck has the energy (n pi b_n)^2/4 of the total 1/(2 p (1 - p)), and mode n of the strike has c_n^2/4 of the total w/2.
- `summary.json`: all the numbers below.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above:

- The first maximum of the partial sum of the square wave moves to the jump as 1/(n + 1), but its height does not go to 1:

  | highest harmonic | peak at x | overshoot of the jump | rms error |
  | --- | --- | --- | --- |
  | 1 | 0.5 | 0.13662 | 0.4352 |
  | 9 | 0.1 | 0.09116 | 0.2010 |
  | 49 | 0.02 | 0.08956 | 0.0900 |
  | 199 | 0.005 | 0.08949 | 0.0450 |
  | 999 | 0.001 | 0.08949 | 0.0201 |

  The overshoot tends to 0.0894899 of the jump, about 9 per cent. The rms error goes to zero as n^{-1/2} (order 0.500), so the series converges in the mean but not uniformly near a jump.
- Away from the jumps the error of the square wave falls as 1/n: 0.0989 at n = 20 and 0.00206 at n = 1000 (order 1.000). The series of the pluck has coefficients that fall as 1/n^2, and its largest error, at the corner, falls as 1/n: 0.0316 at n = 20 and 0.000633 at n = 1000 (order 1.000).
- Parseval's identity: with 10^6 harmonics, the sum of b_n^2 is 1.999999189 for the square wave (2 times the integral of f^2 is 2; the rest is the tail, about 8/(pi^2 n)) and 0.666666666667 for the pluck (2/3).
- A pluck at p = 0.2 has 0.4376 of its energy in the fundamental and 0.0626 above the mode 10. A strike at the same point with a hammer of width 0.02 has 0.0138 in the fundamental and 0.802 above the mode 10: its spectrum is almost flat up to n of about 1/w, while the energy of the pluck falls as 1/n^2. Both have no energy in the modes 5, 10, 15 and 20, which have a node at the point p = 1/5.

## Tests

- The coefficients of the square wave, the pluck and the strike agree with numerical integrals to 1e-10.
- Si(pi) = 1.851937052 and the limit of the overshoot 0.0894899 are right, the first maximum is at 1/(n + 1) for n = 9, 99 and 999, and the overshoot stays above 0.089.
- The sum of b_n^2 of the square wave with 10^6 harmonics agrees with 2 minus the tail to 1e-11, and that of the pluck at 0.5 and 0.2 with 2/3 to 1e-12. The rms error of the square wave from a numerical integral agrees with the tail of the sum.
- The mode energies of the pluck and of the strike add up to their energies, and a pluck at the middle has 8/pi^2 of the energy in the fundamental.
- The command writes the files, gives the rates 0.5 and 1 and the missing harmonics 5, 10, 15 and 20, and refuses an even harmonic for the square wave, a point outside the string or off the grid, and a hammer wider than the string allows.
