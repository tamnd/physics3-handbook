# maxwell1d

For a plane wave with Ex and By that depend only on z and t, the two curl equations of Maxwell are dEx/dt = -(1/eps) d(By/mu)/dz and dBy/dt = -dEx/dz. The program steps them on a line of cells by the method of Yee: Ex at the ends of the cells and By at their middles, a half step apart in time. In each step it changes each Ex by the difference of the two By beside it, and then each By by the difference of the two Ex beside it. It is the simulation `maxwell1d` of E1, Chapter 13, for fig:emw-fdtd: a pulse in vacuum moves at 1/sqrt(eps0 mu0), and meets a slab with eps = 4 eps0, where part of it goes back and part goes on at c/2. eps0 and mu0 are the CODATA 2018 values, 8.8541878128e-12 F/m and 1.25663706212e-6 N/A^2, and 1/sqrt(eps0 mu0) = 299 792 458 m/s to the digits of the two values.

The default run is the run of the figure: 1600 cells of 1 mm, c0 dt = dz/2, a pulse Ex = exp(-(z/w)^2) V/m with w = 30 cells that starts at the cell 300 and moves along +z, and a slab with eps = 4 eps0 from the cell 900 to the end. The ends are perfect conductors (Ex = 0).

The program checks the method in six ways:

- The energy. With conducting ends, the sum of eps Ex^2/2 and of By(t + dt/2) By(t - dt/2)/(2 mu) over the cells does not change from step to step, when c0 dt <= dz. This is the energy of Yee's method. The energy with the mean of the two values of By differs from it by at most 4e-5 of the energy in the run of the figure.
- The speed. The centroid of the pulse moves at c0/sqrt(eps_r mu_r) in vacuum and in four uniform materials.
- The slab. At the face of a material with the impedance Z = sqrt(mu/eps), the pulse that goes back has the height r = (Z2 - Z1)/(Z2 + Z1) and the pulse that goes on has the height t = 2 Z2/(Z2 + Z1). Inside, the pulse is shorter by the ratio of the speeds. The energy that goes back is r^2 of the energy that came in.
- Sine waves. On the grid a sine wave with k is slower than c: sin(omega dt/2) = (c dt/dz) sin(k dz/2). The program starts a sine wave at rest in a box of 200 cells, records its amplitude for 20 periods, and finds omega from a(n + 1) + a(n - 1) = 2 cos(omega dt) a(n).
- The step. With c0 dt > dz the shortest waves grow in each step by (s + sqrt(s^2 - 1))^2, with s = (c0 dt/dz) sin(k dz/2). The program starts a spike of 1 V/m in a box of 40 cells and steps it 400 times.
- Open ends. With the condition of Mur at the ends in place of the conductors, the pulse leaves the grid.

## Run

```sh
cd sims
go run ./E1/maxwell1d -out E1/maxwell1d/out
```

Flags: `-n` (the cells, 1600), `-dz` (the length of a cell, 0.001 m), `-courant` (c0 dt/dz, 0.5; at most 1), `-slab` (the first node of the slab, 900), `-eps` and `-mu` (eps_r and mu_r of the slab, 4 and 1), `-z0` (the start of the pulse, the cell 300), `-width` (w, 30 cells), `-snap` (the steps of the snapshots, "600,1260,2400"; the last one ends the run) and `-out` (the output folder). The program refuses a run in which a pulse reaches an end before the last snapshot.

## Output

- `snapshots.csv` (`i,z,eps_r,ex_step_600,ex_step_1260,ex_step_2400`): Ex at each node at the snapshots of the figure.
- `energy.csv` (`step,t,invariant,energy,energy_left_of_slab,energy_in_slab`): the energy for each square metre of the wave front every 20 steps of the run of the figure, in J/m^2.
- `media.csv`: the speed of the pulse in vacuum and in four uniform materials (eps_r, mu_r) = (4, 1), (1, 4), (2, 2) and (9, 1).
- `slabs.csv`: r, t, the width ratio, the two parts of the energy and the speed in the slab, for the four materials as slabs.
- `dispersion.csv`: the phase speed of sine waves with 5, 10, 20 and 40 cells to the wavelength for c0 dt/dz = 0.5, 0.9 and 1, against the formula.
- `stability.csv`: the largest |Ex| and the growth in each step from the step 300 to the step 400, for c0 dt/dz from 0.5 to 1.1.
- `summary.json`: all the numbers below.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above:

- dt = 1.6678e-12 s. In vacuum the pulse moves at 2.997612e8 m/s, 0.99990 of c0, and in the four materials at 0.99987 of c0/sqrt(eps_r mu_r): 1.4988e8 m/s for eps_r = 4 (c0/2) and 9.9917e7 m/s for eps_r = 9 (c0/3). The pulse is a little slower than c0 because of the grid: its energy moves at the mean group speed, about 1 - (1 - s^2)/(8 w^2) of c0 with s = c0 dt/dz and w the width in cells, 1.0e-4 less than c0 here.
- The figure, at the step 2400: the pulse that goes back has the height -0.3337 (-1/3 for eps = 4 eps0, upside down), and the pulse in the slab has the height 0.6662 (2/3) and 0.5003 of the width in vacuum (1/2). The energy that goes back is 0.11124 (1/9) and the energy in the slab is 0.88877 (8/9). The two peaks are at z = 0.299 m and 1.199 m; a pulse at c0 and at c0/2 would be at 0.300 m and 1.200 m. In the slab the pulse moves at 0.49974 c0, the speed of a pulse of 15 cells. The energy of the method stays the same to 3e-15 over the 2400 steps.
- The slabs: (1, 4) gives r = +0.3337 (+1/3), with the same speed c0/2 as eps_r = 4, and t = 1.3323 (4/3). (9, 1) gives r = -0.5008 (-1/2), t = 0.4993 (1/2) and a width ratio of 0.3342 (1/3), with 0.2504 of the energy going back (1/4). (2, 2) has the impedance of vacuum, and only 0.007 goes back (7e-5 of the energy): Ex and By are half a cell apart on the grid, so the faces of eps and of mu are not at the same place.
- Sine waves: for c0 dt/dz = 0.5 the phase speed is 0.94951 of c with 5 cells to the wavelength, 0.98759 with 10, 0.99691 with 20 and 0.99923 with 40, the same as the formula to 1e-9. For c0 dt/dz = 1 it is c for all wavelengths: then the method moves a pulse in vacuum by one cell in each step, with no error.
- The step: for c0 dt/dz = 0.5, 0.9 and 1 the spike never grows above 1 V/m. For 1.001 it grows by 1.04366 in each step and reaches 3.0e7 V/m in 400 steps; for 1.01, 1.05 and 1.1 the growth is 1.3118, 1.8678 and 2.4192 in each step, the same as the formula to 2e-6 of the growth. On a box of 40 cells the shortest wave has sin(k dz/2) = cos(pi/80), so the limit is c0 dt <= 1.00077 dz. At 1.0005 the spike stays bounded, but reaches 3.9 V/m.
- Open ends: when the pulse has gone out, 2.5e-28 of its energy stays on the grid with c0 dt = dz and 8.1e-9 with c0 dt = dz/2.

## Tests

- 1/sqrt(eps0 mu0) = 299 792 458 m/s to 0.01 m/s.
- With c0 dt = dz the pulse after 150 steps is the start moved by 150 cells, to 1e-12 V/m.
- The energy of the method is constant to 1e-12 over 3000 steps with a slab of eps and mu, for c0 dt/dz = 0.5 and 0.99.
- The speed in vacuum and in four materials is c0/sqrt(eps_r mu_r) to 2e-4.
- For four slabs: r, t and the width ratio to 0.01, the energy that goes back r^2 to 0.005, the two parts of the energy add to 1 to 1e-3, and the speed in the slab against 1 - (1 - s^2)/(8 w^2) of c0/sqrt(eps_r mu_r) to 1e-4.
- The phase speed of sine waves against the formula to 1e-6.
- The spike does not grow for c0 dt/dz <= 1, and grows at the rate of the formula to 2e-3 for 1.001, 1.01 and 1.1.
- The ends of Mur keep less than 1e-20 of the energy with c0 dt = dz and less than 1e-5 with c0 dt = dz/2.
- The command writes the files, each CSV file can be read, the figure has -1/3, 2/3 and 1/2 to 0.01, and the command refuses bad flags.
