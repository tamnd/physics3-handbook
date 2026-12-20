# fieldlines

A field line of point charges follows the direction of E: dr/ds = E/|E|. The program starts the lines on a small circle round each positive charge, with the number of lines in proportion to the charge, and follows each line by RK4 until it reaches another charge or leaves the box. It also follows the equipotentials, gives the exact field of a dipole against the far field, and computes the flux of the field through spheres and cubes by Gauss-Legendre quadrature. It is the simulation `fieldlines` of E1, Chapter 2 (the field lines and the dipole) and Chapter 3 (the count of lines through a closed curve, and the flux through a cube).

The units are those of the drawings of the chapters: charges in units of q, distances in units of d, and k = 1. The flux divided by 4 pi is then the charge inside; in SI units the flux is q/epsilon0. The charges are in the plane z = 0, and the lines and the equipotentials are in that plane. The flux uses the field in three dimensions.

The program checks the lines in four ways:

- Where the lines end. A line that leaves +2q ends on -q or goes far away, and with 12 lines for each unit of charge, 12 of the 24 lines from +2q end on -q. The program counts the lines that end on each charge, the lines that go out of the box and the lines that stop short (at a point where E = 0, or after too many steps).
- The stream function. For charges on the x axis, the sum of Q (x - xi)/ri over the charges is constant along each line (it is the flux through a circle about the axis, divided by 2 pi). The program gives the largest change along any line.
- Crossings. Two field lines never cross. The program counts the pairs of lines that cross in the square |x|, |y| < 4, away from the charges and from the points where E = 0.
- The count of fig:gau-lines-count. With 8 lines for each unit of charge, the lines that go out of a closed curve minus the lines that come in are 8 times the charge inside the curve, for the four curves of the figure.

When the net charge is negative, some lines of the negative charges come from far away. The program then traces those lines back from the negative charges, in the directions that are farthest from the lines that arrived.

## Run

```sh
cd sims
go run ./E1/fieldlines -out E1/fieldlines/out
```

Flags: `-charges` (the charges of `lines.csv` and `equipotentials.csv`, as Q@x,y separated by spaces, "2@-1,0 -1@1,0"), `-per-unit` (the lines for each unit of charge, 12; times each charge it must be a whole number), `-step` (the RK4 step near the charges, 0.015 d; the step grows with the distance from the nearest charge), `-r0` (the radius of the circle where the lines start, 0.13 d), `-box` (the half width of the box, 12 d), `-quad` (the Gauss-Legendre points in each direction, 64) and `-out` (the output folder).

## Output

- `maps.csv`: for each map, the lines that leave and that reach each charge, the lines that go far away, the lines that stop short, the pairs that cross and the change of the stream function. The maps are one charge, +q and -q (in a box of 300 d, so that all the lines come back), +q and +q, +2q and -q with 12 and 8 lines for each unit, four equal charges on a square, four alternate charges on a square, and the map of the flags.
- `lines.csv` (`line,from,to,x,y`): the lines of the map of the flags, with points at least 0.04 d apart. In `from` and `to`, a charge is its index in `-charges`, -1 is far away and -2 is a line that stopped short.
- `curves.csv` (`curve,out,in,net,enclosed_charge,lines_per_unit_times_enclosed`): the count for the four curves S1 to S4 of fig:gau-lines-count.
- `equipotentials.csv` (`curve,v,closed,largest_dv,x,y`): equipotentials of the map of the flags, three round each charge, with the largest change of V along each curve.
- `dipole.csv` (`r_over_d,axis_exact,axis_far,axis_ratio,bisector_exact,bisector_far,bisector_ratio,axis_slope`): the exact field of a dipole (charges +q and -q, d apart) on the axis and on the bisector, against the far field 2p/r^3 and p/r^3, for r from d to 100 d, and the slope of log E against log r on the axis.
- `flux.csv` (`surface,enclosed_charge,flux_over_4pi,expected,error`): the flux through spheres and cubes.
- `summary.json`: all the numbers below.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above:

- The maps: +2q and -q with 12 lines for each unit gives 24 lines from +2q; 12 end on -q and 12 go far away. With 8 lines for each unit, 8 of 16 end on -q. All 16 lines of +q and -q end on -q, and all 32 lines of +q and +q go far away. On the square, the 48 lines of four equal charges go far away, and the 24 lines of the alternate charges end 12 on each negative charge. No line stops short and no two lines cross. The stream function changes by at most 1.2e-7 along a line.
- fig:gau-lines-count: S1 round +2q, 16 out and 0 in; S2 round -q, 0 out and 8 in; S3 round both, 10 out and 2 in, a net of 8; S4 round no charge, 1 out and 1 in. Each net is 8 times the charge inside.
- E = 0 on the axis of +2q and -q at x = 5.8284271247 d (3 + 2 sqrt 2 from the middle), and at the midpoint of two equal charges. The V = 0 curve of +2q and -q is the circle about (5/3, 0) of radius 4/3, to 1.3e-10. Along each equipotential V changes by at most 4.5e-7 of V.
- The dipole: at 5 d the exact field divided by the far field is 1.0203 on the axis (0.99^-2) and 0.9852 on the bisector (1.01^-3/2), as in E1 section 2.3. The slope of log E is -3.0001 at 100 d and -2.0002 at 0.01 d from a charge.
- The flux, divided by 4 pi, is the charge inside to 5e-15: 1 for a charge off the centre of a sphere, 0 for a charge outside, 1 for a sphere round +2q and -q, 2 round +2q only, and 0 round a dipole. For a charge at the centre of a cube each face gets 1/6. For a charge at a corner of a cube the three far faces get 1/24 each and the three near faces get 0; as in the example of E1 section 3.2, where eight cubes share the charge.

## Tests

- E against -grad V by central differences, Coulomb's law, and the Gauss-Legendre weights (exact for polynomials of degree 2n - 1).
- The maps of +2q and -q, of +q and -q and of +q and +q: where the lines end, no crossings, and a constant stream function to 1e-6. A map with a negative net charge (+q and -2q): 8 lines from +q to -2q and 8 from far away.
- The four curves of fig:gau-lines-count: out minus in is 16, -8, 8 and 0, which is 8 times the charge inside, and S4 has lines that cross it.
- The V = 0 circle of +2q and -q to 1e-6, and E = 0 at 3 + 2 sqrt 2 to 1e-12.
- The flux through five spheres and through the faces of two cubes, to 1e-9.
- The dipole ratios 0.99^-2 and 1.01^-3/2 at 5 d to 1e-12.
- The command writes the files, each CSV file can be read, the summary has the bounds above, and the command refuses bad flags (a charge without a position, two charges at the same point, -per-unit 0 or 2.5, too large a step, and fewer than 8 quadrature points).
