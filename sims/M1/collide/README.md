# collide

Collisions of two bodies on a line and in a plane, and a gas of smooth hard discs. It is the simulation `collide` of M1, Chapter 7 (docs/plan/volumes/M1.md), and it also computes the carts of Chapter 5.

On a line, two bodies with the coefficient of restitution e leave with the velocities of eq:collision-e: e = 1 is elastic and e = 0 is sticky. In the centre-of-mass frame the velocities are v - v_cm, the kinetic energy splits as K = M v_cm^2 / 2 + mu v_rel^2 / 2, and a collision takes (1 - e^2) mu v_rel^2 / 2. In the plane, two smooth discs push on each other only along the line of their centres: the component of the relative velocity along that line reverses and is multiplied by e, and the component across it does not change. For a hit on a body at rest with the impact parameter b and the sum of the radii d, the line of centres makes the angle alpha with sin(alpha) = b/d with the first direction.

The gas is N equal discs of mass 1 in a square box of side 1 whose edges wrap around, so no wall pushes on them. The motion is event-driven: the program finds the first contact of a pair, from the quadratic |r + v_rel t| = 2R for the nearest image of the pair and its eight neighbours, moves all the discs in straight lines to that time, and makes the collision. There is no time step, so the only errors are rounding errors.

## Run

```sh
cd sims
go run ./M1/collide -out M1/collide/out                 # 30 discs of radius 0.04, e = 0.9, 200 collisions
go run ./M1/collide -n 60 -radius 0.03 -e 0.8 -collisions 1000 -out /tmp/collide
```

Flags: `-n` (the number of discs, 30), `-radius` (the radius in units of the side of the box, 0.04), `-e` (the coefficient of restitution of the inelastic run, 0.9), `-collisions` (200), `-seed` (6) and `-out` (the output folder). The discs start at random places that do not overlap, all with the speed 1 in random directions. The seed is for the generator of Go, so the start is not the start of the figures of the chapter, which come from NumPy.

## Output

- `line.csv`: the velocities after a collision with body 2 at rest, over v1, against q = m2/m1 from 0.01 to 100, for e = 1, 0.5 and 0.
- `frames.csv`: the carts of ex:elastic-two-carts (2.0 kg at 3.0 m/s on 1.0 kg at rest) seen from frames that move at u from 0 to v_cm = 2.0 m/s, for e = 1 and 0.5: the velocities, the momentum, the kinetic energy and the relative velocity before and after.
- `discs2.csv`: smooth discs, body 2 at rest, for m1/m2 = 0.5, 1, 2 and 4 and b/d from 0 to 1: the angle in the centre-of-mass frame, the lab angles of both bodies (and the lab angle of eq:lab-scattering-angle) and the speeds.
- `gas.csv`: the gas run with e < 1 for the given collisions, then the run with e = 1 from the same start up to the same time: the time of each collision, the total momentum per disc and K/K0.
- `snapshots.csv`: the places and velocities of the discs at the start and at the end of both runs.
- `summary.json`: the parameters, the errors, the gas values and the examples below.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the first command above.

## Values

The examples of the text, computed with the functions of the program:

- ex:sticky-cars: 1200 kg at 15.0 m/s on 1500 kg at rest gives 6.67 m/s; the kinetic energy falls from 135 kJ to 60.0 kJ, and 75.0 kJ (5/9) goes into other forms.
- ex:elastic-two-carts: 1.0 m/s and 4.0 m/s; K = 9.0 J is 6.0 J of the centre of mass and 3.0 J of the relative motion.
- ex:head-on-vs-wall: each car loses its own kinetic energy at 50 km/h; a car into a wall at 100 km/h loses 4 times as much.
- Two balls of 2.0 kg at 3.0 m/s toward each other with e = 0.60 lose 11.52 J.
- ex:half-ball-hit: ball 1 leaves at 60 degrees with 1.0 m/s, ball 2 at 30 degrees with 1.73 m/s.
- ex:alpha-electron: a search over b/d gives the largest angle 1.371e-4 rad (0.0079 degrees), equal to asin(m_e/m_alpha) to 1e-15 rad.
- exr:stacked-balls: a tennis ball of 58 g on a basketball of 600 g leaves at 2.65 times the speed of the fall and rises to 7.0 h.
- M1 Chapter 5, the opening: car A of 0.152 kg at 0.80 m/s sticks to car B of 0.148 kg; they move on at 0.405 m/s and keep 51 % of the kinetic energy.

The gas of 30 discs of radius 0.04 (15 % of the area): with e = 0.9 the kinetic energy falls to half at t = 1.35 and to 0.318 of its start value after 200 collisions, at t = 2.24, in units of the side of the box over the first speed. With e = 1 the same time has 249 collisions, and the speeds spread from 0.14 to 2.31. The total momentum stays to 1.3e-16 per disc, and the kinetic energy of the elastic run to 2e-15 of its value.

## Tests

- On a line: the momentum, the relative velocity times e, the energy loss (1 - e^2) mu v_rel^2 / 2 and the split of K, for several masses, velocities and e, to 1e-12; eq:elastic-1d, eq:elastic-cm and the sticky case; (1 - q)/(1 + q) and 2/(1 + q) for a body at rest.
- In the plane: the momentum for e = 1 and 0.5 and the energy for e = 1, to 1e-12; equal masses leave at a right angle for each b/d; body 2 leaves along the line of centres; the angle in the centre-of-mass frame is 180 - 2 alpha and the lab angle follows eq:lab-scattering-angle, to 1e-9 degrees; the largest lab angle of a heavy body is asin(m2/m1) to 1e-3 degrees; the half-ball hit.
- The gas, for e = 1, 0.9 and 0.5 over 400 collisions: the momentum to 1e-12, no two discs closer than the diameter, the energy constant for e = 1 and falling at each collision for e < 1, and K0 minus the sum of the losses equal to K. At a collision the pair touches, the normal relative velocity reverses times e and the tangent one does not change.
- The run writes all the files, the examples agree with the values above, and bad flags give an error.
