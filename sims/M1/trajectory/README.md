# trajectory

A ball flies through still air. The program integrates its motion in a vertical plane by RK4, with no drag, with linear drag or with quadratic drag. It is the simulation `trajectory` of M1, Chapters 2 and 4 (docs/plan/volumes/M1.md): the projectiles in air of Chapter 2 and the falling coffee filters of Chapter 4.

The acceleration is (-k vx, -g - k vy). For linear drag k = g/vt, and for quadratic drag k = g |v| / vt^2, where vt is the terminal speed. A sphere of mass m and diameter d has vt = sqrt(2 m g / (rho C_D A)), with A = pi d^2 / 4. The program finds the top of the path where vy changes sign, and the landing where y changes sign, by a straight line inside that step. The best angle comes from a golden-section search on the range.

## Run

```sh
cd sims
go run ./M1/trajectory -out M1/trajectory/out          # 20 m/s at 45 degrees, step 1 ms
go run ./M1/trajectory -v0 30 -angle 30 -out /tmp/traj
```

Flags: `-v0` (the launch speed, 20 m/s), `-angle` (45 degrees), `-cd` (the drag coefficient of the balls, 0.5), `-rho` (the air density for the balls, 1.2 kg/m^3), `-g` (9.81 m/s^2), `-dt` (the step, 1e-3 s), `-vt-mid` (the terminal speed of the middle path, 16 m/s), `-cda` (C_D A of one coffee filter, 0.0135 m^2), `-filter-mass` (one filter, 1 g), `-filter-rho` (the air density for the filters, 1.204 kg/m^3), `-height` (the drop of the filters, 2 m) and `-out` (the output folder).

Chapter 2 uses air of 1.2 kg/m^3 and Chapter 4 uses 1.204 kg/m^3, so the program has a density for each. With 1.2 kg/m^3, two filters give vt = 1.556 m/s, not the 1.55 m/s of Chapter 4.

## Output

- `paths.csv`: the paths at 20 m/s and 45 degrees, one point each 10 ms (`path`, `vt`, `t`, `x`, `y`, `vx`, `vy`): the golf ball, the middle path (vt = 16 m/s), the table tennis ball, no drag, and linear drag with vt = 100, 40, 20 and 10 m/s.
- `linear.csv`: the range with linear drag by RK4, by the exact solution and to first order in 1/vt.
- `best.csv`: the best angle against v0/vt from 0 to 3, for quadratic drag, for linear drag and for the first-order line 45 - 13.5 v0/vt degrees.
- `fall.csv`: one to five coffee filters dropped from rest: the terminal speed, the fall time from 2 m by RK4 and by the exact formula (vt/g) acosh(exp(g h / vt^2)), the speed after 1 m as a fraction of vt, the landing speed and the fall time with no drag.
- `fall_speed.csv`: the speed of each stack of filters against time, one point each 10 ms, and the speed with no drag.
- `summary.json`: the parameters and the values below.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the first command above.

## Values

At 20 m/s and 45 degrees, with C_D = 0.5, air of 1.2 kg/m^3 and a step of 1 ms:

| Ball | vt (m/s) | Range (m) | Time (s) | Range lost | Rise, fall (s) | Top x / range | Landing | Best angle |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| no drag | | 40.775 | 2.883 | | 1.442, 1.442 | 0.5 | 45.0 degrees, 20.0 m/s | 45 degrees |
| golf, 45.93 g, 42.67 mm | 32.41 | 31.787 | 2.685 | 22.0 % | 1.304, 1.381 | 0.526 | 51.2 degrees, 15.9 m/s | 43.08 degrees |
| vt = 16 m/s | 16 | 19.929 | | | | 0.567 | | |
| table tennis, 2.7 g, 40 mm | 8.382 | 9.593 | 1.752 | 76.5 % | 0.747, 1.005 | 0.617 (5.92 m) | 70.6 degrees, 7.01 m/s | 34.81 degrees |

With linear drag at 20 m/s and 45 degrees, the range is 34.18, 27.24, 20.02 and 12.70 m for vt = 100, 40, 20 and 10 m/s. The first-order formula gives 33.09 m for vt = 100 m/s and fails for the smaller vt. For small v0/vt the best angle with linear drag falls as 45 - 13.5 v0/vt degrees.

The coffee filters have vt = 1.099, 1.554, 1.903, 2.197 and 2.457 m/s for one to five filters. One filter falls 2 m in 1.898 s and four filters in 1.065 s. After 1 m, five filters move at 98.0 % of vt.

## Tests

- With no drag, the points inside the flight are on the parabola to 1e-9 m (the run gives 9.8e-13 m). The range is v0^2 sin(2 theta)/g to 1e-5 m at 20, 45 and 70 degrees, and to 8.1e-7 m at 45 degrees with a step of 1 ms.
- With linear drag, RK4 agrees with the exact solution to 1e-10 m (the run gives 3.3e-12 m), and the ranges and the first-order range are those above.
- The golf and table tennis values above, the best angles, and a range that changes by less than 1e-6 m (2.0e-7 m) when the step is halved. For v0/vt = 0.01 with linear drag, the best angle is 45 - 0.135 degrees.
- The terminal speeds and fall times of the filters, the speed against the exact vt tanh(g t / vt) to 1e-9 m/s (the run gives 1.0e-10 m/s), and 98 % of vt after 1 m for five filters.
- The run writes all the files, and bad flags give an error.

The landing is a straight line inside the last step, so its error is of order g dt^2. With a step of 1 ms that is 8e-7 m. The points inside the flight are on the exact path to rounding error.
