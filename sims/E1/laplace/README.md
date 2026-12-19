# laplace

The potential phi between conductors at fixed potentials obeys Laplace's equation, d2phi/dx2 + d2phi/dy2 = 0, in the space with no charge. The program solves it on a square grid with the step h. At each free node the five-point formula sets phi to the mean of its four neighbours; the nodes on and in a conductor, and the edge of the box (grounded), keep their values. Successive over-relaxation (SOR) sweeps the nodes in two colours, like the squares of a chessboard, and moves each node past the mean by the factor omega = 2/(1 + sqrt(1 - rho^2)), with rho the rate of the plain Jacobi sweep for the box. It stops when no node changes by more than 1e-11 in a sweep. It is the simulation `laplace` of E1, Chapters 4 and 5, and the figures `figs/E1/e1-04-sharp-point.py` and `figs/E1/e1-05-capacitor-fringe.py` read its output.

The charge comes from Gauss's law on the grid: at a node of a conductor, 4 phi minus the four neighbours is the flux of E out of its cell, so Q/eps0 is the sum over the nodes of the conductor (for each unit of length along the third axis), and C = Q/V. The equipotentials come from marching squares on the cells. The field lines follow E = -grad phi of the bilinear potential in each cell by RK4, and they start at equal steps of the flux, so that their density shows the size of the field.

The program solves four problems:

- The exact case: coaxial cylinders, r = a = 0.25 at the potential 1 and r = b = 0.9 at 0, in the box [-1, 1]^2, where phi = ln(b/r)/ln(b/a) and C = 2 pi eps0/ln(b/a). With the exact phi on the nodes inside r = a and outside r = b, the error of the five-point formula falls as h^2. With staircase conductors (the nodes inside at 1 and outside at 0) the shape of the staircase gives an error of order h, and C comes from the charge on the inner conductor.
- Two thin strips of width w, a distance d apart, at +-V/2, in free space: C d/(eps0 w) against w/d. The grid solves a quarter of the plane (phi = 0 on the middle line, no field across the axis), in growing grounded boxes and with smaller steps, and takes each set of three to its limit by Richardson's rule. The method of moments solves the same problem in a second way: a constant charge density on each of 800 panels of the strip (closer at the edges), with the potential set to V/2 at the middle of each panel.
- The capacitor of the figure: strips of width 3 d at +-V/2 in a grounded box of side 12 d, step 0.025 d. The program gives the charge density on the inner and the outer face of the positive plate, the equipotentials and 26 field lines.
- A conductor with a sharp point: a circle of radius R with two straight flanks that meet at a tip 2.6 R from the centre (a tip of 45 degrees), at the potential V in a grounded box of side 12 R, step 0.025 R. The program gives the size of E along the equipotential 0.95 V, close to the surface, the equipotentials and 26 field lines.

## Run

```sh
cd sims
go run ./E1/laplace -out E1/laplace/out
```

Flags: `-h` (the step of the two figure grids, 0.025, with 0.5/h a whole number), `-free` (the widths w/d of the grid study, 1,2,3,5,10), `-panels` (the panels on each strip for the method of moments, 800), `-coax` (the finest coaxial grid, 320 cells on a side), `-lines` (the field lines of each figure, 26) and `-out` (the output folder). The run takes about 50 s of processor time.

## Output

- `coax.csv`: for n = 20 to 320 cells on a side, the step `h`, the largest error of phi with the exact nodes (`err_exact`) and with staircase conductors (`err_stair`), and C over the exact C (`c_stair`).
- `strips.csv`: C d/(eps0 w) in free space by the method of moments, with 800 and 400 panels, and the large w/d form 1 + (d/(pi w)) (1 + ln(2 pi w/d)) (Palmer), for w/d = 1, 2, 3, 5, 10, 20, 50, 100.
- `free.csv`: the grid study for w/d = 1, 2, 3, 5, 10: the ratio at the steps 0.1, 0.05 and 0.025 (box w + 2), its order in h, the ratio in the boxes w + 2, 2 (w + 2) and 4 (w + 2) (step 0.1), its order in 1/L, the limit `grid` and the method of moments.
- `compare.csv`: the ratios 2.12, 1.17 and 1.02 for w/d = 1, 10 and 100 from a method-of-moments solve for the figure e1-05-fringe-ratio, against this program.
- `cap-equi.csv` (`level,line,x,y`), `cap-lines.csv` (`line,x,y`) and `cap-faces.csv` (`x,inner,outer`, in units of eps0 V/d): the capacitor, in units of d.
- `sharp-equi.csv`, `sharp-lines.csv` and `sharp-surface.csv` (`s,x,y,e`: the arc length from the tip, the point, and |E| in units of V/R): the sharp point, in units of R.
- `summary.json`: all the numbers below, with the sweeps of each solve.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above:

- Coaxial cylinders: with the exact nodes the error falls from 4.2e-3 at n = 20 to 1.0e-5 at n = 320, of order 2.04 at the end. With staircase conductors it is 1.4e-2 at n = 320, and C is 0.991 of the exact value.
- Strips in free space: C d/(eps0 w) = 2.116 (w = d), 1.632 (2 d), 1.453 (3 d), 1.298 (5 d), 1.168 (10 d), 1.094 (20 d), 1.043 (50 d), 1.024 (100 d). The grid gives 2.111, 1.630, 1.452, 1.298 and 1.168 for w/d = 1 to 10, within 0.25 per cent; its error is of order h (the thin edges) and of order 1/L^2 (the box). The values 2.12, 1.17 and 1.02 agree with the method of moments to 0.4 per cent, the size of their rounding. Palmer's form is good for wide plates (1.0237 at 100 d) but gives 1.90 at w = d.
- The capacitor: C = 1.484 eps0 w/d in its box, 1.452 (grid) and 1.453 (moments) in free space. The charge density on the inner face is 1.000 eps0 V/d at the middle and 2.48 at the edge node, on the outer face 0.190 and 1.89; the outer face carries 24 per cent of the charge, and 6 of the 26 field lines start on it.
- The sharp point: |E| = 1.74 V/R at the tip and 0.49 V/R at the round back, 3.6 times less; the mean is 0.43 V/R, and the field on the flanks is less than at the back. The flux through the equipotential, 3.914 eps0 V, agrees with the charge from the grid, 3.921 eps0 V. 14 of the 26 field lines start on the flanks and the tip. At a true point the field has no upper bound, so the value at the tip grows as h gets smaller (1.14 V/R at h = 0.05 R).

## Tests

- Coaxial cylinders: with the exact nodes the error falls as h^2 (order 1.7 to 2.8 from n = 20 to 80) and is less than 3e-4 at n = 80; with staircase conductors the error is less than 0.06 and C is within 5 per cent of 2 pi eps0/ln(b/a).
- Marching squares on phi = x^2 + y^2 gives one closed line on the circle r = 1, to 1e-3.
- The field lines of phi = -ln r are radial: they end on the ray they start on, to 2e-3 rad.
- The method of moments gives 2.10 to 2.13 for w = d, agrees with Palmer's form to 1e-3 for w = 100 d, and changes by less than 1e-3 from 200 to 400 panels.
- The grid in growing boxes agrees with the method of moments to 0.5 per cent for w = d.
- Gauss's law: the two plates carry +Q and -Q, and the flux through the equipotential round the sharp conductor is its charge to 3 per cent (h = 0.05); the field at the tip is at least 1.5 times the field at the back.
- The command writes the files with their headers and refuses a step that puts the plates off the grid.
