# string

The wave equation y_tt = c^2 y_xx on a uniform string, solved by the leapfrog finite-difference scheme

y_j^{n+1} = 2 y_j^n - y_j^{n-1} + r^2 (y_{j+1}^n - 2 y_j^n + y_{j-1}^n),

with the cell h, the time step k and the Courant number r = c k/h. A fixed end has y = 0. A free end has no vertical force (dy/dx = 0): its node has half a cell of mass and one spring, so its update has 2 r^2 (y_1 - y_0). The first step comes from the Taylor series with the initial velocity. The program checks the scheme against d'Alembert's solution, shows that the energy stays constant for r <= 1 and that the scheme blows up for r > 1, follows a pulse through a reflection at a free end and at a fixed end, and compares a plucked string with its Fourier series. It is the simulation `string` of M2, Chapters 6 and 8.

The string has the length L = 1, the tension T = 1 and the mass per length mu = 1, so c = 1 and one trip along the string takes the time 1. The default grid has 200 cells.

## Run

```sh
cd sims
go run ./M2/string -out M2/string/out
```

Flags: `-n` (the cells, a multiple of 20, 200), `-width` (the width sigma of the Gaussian pulse e^{-(x - x0)^2/(2 sigma^2)}, 0.04), `-r` (the Courant numbers of the pulse, "1,0.8,0.5"), `-courant` (the Courant numbers of the energy run, "0.5,1,1.02"), `-pluck` (the pluck point of the motion, 0.2), `-points` (the pluck points of the mode energies, "0.5,0.25,0.2"), `-terms` (the terms of the Fourier series, 200), `-disp-n` (the cells for the periods of the modes, 20) and `-out` (the output folder). A pluck point must be a node of the grid.

## Output

- `pulse.csv`: a pulse at rest at the middle, at t = 0.3, after it splits into two halves that move apart, for each Courant number of `-r`, with d'Alembert's solution (F(x - c t) + F(x + c t))/2.
- `converge.csv`: the largest error of the pulse at t = 0.3 and r = 0.5 for 50, 100, 200, 400 and 800 cells.
- `courant.csv`: the largest |y| and the energy of the pulse for 400 steps at each Courant number of `-courant`.
- `ends.csv`: a pulse that starts at x = 0.3 and moves to the right, with the left end fixed and the right end free, at t = 0, 0.3, 0.6, 0.7, 0.8, 1.2, 1.7 and 2.0, with the exact motion.
- `pluck.csv`: the string plucked at x = 0.2 with the height 1 and let go, at nine times over one period 2L/c, with d'Alembert's solution and the Fourier series of `-terms` terms.
- `pluck_modes.csv`: the fraction of the energy in each of the modes 1 to 12 for each pluck point, with the exact fraction 2 sin^2(n pi p)/(n^2 pi^2 p (1 - p)) for the pluck at x = p L.
- `modes.csv`: the period of each mode of the scheme on 20 cells for r = 1, 0.9 and 0.5, with the exact period 2L/(n c).
- `summary.json`: all the numbers below.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above:

- At r = 1 the scheme gives d'Alembert's solution to round-off: the error of the pulse is 1.1e-15. At r = 0.8 and 0.5 the error is 1.2e-3 and 2.5e-3 of the height. At r = 0.5 the error is 0.0422, 0.0103, 0.00254, 0.000633 and 0.000158 for 50 to 800 cells, so it falls as h^2 (order 2.002).
- The energy of the scheme stays constant to 5e-15 at r = 0.5 and 1e-15 at r = 1. At r = 1.02 the highest mode grows by the factor 1.4884 in each step (1.4904 from the formula), and after 400 steps |y| is 9e51.
- The pulse that moves to the right agrees with the exact motion to 6e-15 at r = 1. At the free end (t = 0.7) the end node rises to 2.000000, twice the height of the pulse, and the pulse comes back upright. At the fixed end (t = 1.7) the incoming pulse and its reflection cancel, so y = 0 along the whole string and all the energy is kinetic. At t = 2 the pulse is back at x = 0.3 with the height -1.000000, upside down. The energy stays constant to 1e-15. The ratio of the kinetic to the potential energy of the pulse is 1.012 on the grid, against 1 for a travelling wave on the continuous string.
- The plucked string agrees with d'Alembert's solution to 2.8e-15 over one period. The corner of the pluck splits into two corners that move apart at the speed c, and between them the string is straight. The Fourier series of 200 terms is within 3.2e-3 of the exact shape, with the largest error at the corners.
- The fraction of the energy in the fundamental:

  | Pluck point | grid | exact |
  | --- | --- | --- |
  | 0.5 | 0.810603 | 0.810569 (8/pi^2) |
  | 0.25 | 0.540402 | 0.540380 |
  | 0.2 | 0.437588 | 0.437570 |

  For the modes 1 to 12 the fractions on the grid agree with the exact fractions to 5e-5. A pluck at the middle puts no energy in the even modes, and a pluck at 0.2 puts none in modes 5 and 10.
- On 20 cells, the period of mode 10 is exact at r = 1, and 2.5 and 8.7 per cent too long at r = 0.9 and 0.5. For r < 1 the short waves of the scheme move too slowly, and a sharp pulse leaves a train of small waves behind it.

## Tests

- At r = 1 the pulse agrees with d'Alembert's solution to 1e-13, and at r = 0.5 the error falls by a factor of about 4 when h is halved.
- The energy of the scheme stays constant to 1e-12 for r = 0.3, 0.9 and 1, with fixed, free and mixed ends, from a start with a velocity.
- A sine mode with fixed ends moves as cos(omega t) with the omega of the scheme, and omega = n pi c/L at r = 1.
- At r = 1.05 the highest mode grows by the factor of the formula in each step.
- The pulse agrees with the exact motion through the reflections at a free and a fixed end to 1e-10, the free end rises to 2, and the pulse comes back with the height -1.
- The Fourier coefficients of the pluck agree with a numerical integral, the energy of a pluck of height 1 at the middle is 2, its fundamental has 8/pi^2 of the energy to 1e-4, and its even modes have none.
- The command writes the files and refuses 30 cells, a pluck point that is not a node, and a bad Courant number.
