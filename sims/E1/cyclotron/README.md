# cyclotron

A charge q of mass m in uniform fields E and B obeys m dv/dt = q (E + v x B). The program moves it by the Boris push, the standard method of plasma codes: the velocity lives at the half steps, and each step gives half the electric kick, turns the velocity about B, gives the other half of the kick, and then moves the position by h v. The turn keeps the speed, so in a magnetic field with no E the speed stays constant to round-off for any step. The turn is by the angle 2 atan(omega h/2) in place of omega h, with omega = qB/m, so the computed circle has the radius (m v/(qB)) sqrt(1 + (omega h/2)^2) and the period 2 pi h/(2 atan(omega h/2)): both errors are of order h^2 and the program checks them against these Boris values to round-off. In crossed fields the velocity turns about the drift velocity E x B/B^2 exactly, so the drift has no error. It is the simulation `cyclotron` of E1, Chapter 7, for the circle and the helix in a magnetic field, the cyclotron frequency, the E x B drift, the cycloid and the velocity selector.

The program measures each path: the radius from the circle through each three successive positions (with the drift taken out and the part along B removed), the angle by which the velocity turns in each step (so the period), and the centre of the circle of the velocities (so the drift velocity).

## Run

```sh
cd sims
go run ./E1/cyclotron -out E1/cyclotron/out
```

Flags: `-b` (the field along z, 1 T), `-e` (the electric field along y in the crossed runs, 1e5 V/m), `-v` (the speed across B, 1e6 m/s), `-vpar` (the speed along B of the helix, 2e5 m/s), `-electron` (move an electron in place of a proton), `-steps` (the steps in each turn, 1000), `-turns` (the turns in each path, 3), `-every` (keep one point in this many steps, 5) and `-out` (the output folder). The default particle is a proton (CODATA 2018 values).

## Output

- `circle.csv` and `helix.csv`: `t,x,y,z,vx,vy,vz` for three turns, the velocity across B and with 2e5 m/s along B.
- `crossed.csv`: the same columns after `v0_over_drift`, for E = 1e5 V/m along y and B = 1 T along z, from the origin with the start velocity v0 along x equal to 0 (the cycloid), 0.5, 1 (the velocity selector) and -1 times E/B.
- `steps.csv`: for 10 to 1000 steps in each turn, the error of the radius against m v/(qB) and against the Boris value, the error of the period against 2 pi m/(qB) and against the Boris value, and the largest change of the speed.
- `summary.json`: all the numbers below.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above:

- The proton at 1e6 m/s in 1 T: r = m v/(qB) = 10.4397 mm and T = 2 pi m/(qB) = 65.5945 ns, f = qB/(2 pi m) = 15.2452 MHz, omega = 9.5788e7 rad/s. At 1000 steps in each turn the program gives 10.43974 mm and 65.5947 ns, 4.9e-6 and 3.3e-6 above, the Boris values to 2e-15; the radius stays within 1.6e-13 m along the path and the speed is constant to 2.3e-15.
- The helix with v along B of 2e5 m/s: the pitch is 13.1189 mm, v_par T.
- The step: the radius error is (omega h)^2/8 and the period error (omega h)^2/12, from 4.8e-2 and 3.2e-2 at 10 steps in each turn to 4.9e-6 and 3.3e-6 at 1000; the order is 2.000.
- Crossed fields: the drift is E/B = 1e5 m/s for each start, from the velocity circle to 1e-14 and from the mean motion over whole turns to 1e-10. From rest the path is a cycloid of the height 2 m E/(qB^2) = 2.0879 mm; with v0 = E/B/2 it is a trochoid of the height 1.0440 mm; with v0 = E/B the electric and the magnetic forces cancel and the path is a straight line (|y| < 4e-17 m), as in a velocity selector; with v0 = -E/B the path has loops and the height 4.1759 mm. The height is 2 m |v0 - E/B|/(qB) in each case. The energy (1/2) m v^2 - q E . r changes by less than 8e-5 of (1/2) m (E/B)^2.
- The electron in 1 T: f = qB/(2 pi m_e) = 27.9925 GHz (the program gives 27.9924 GHz at 1000 steps in each turn).

## Tests

- The radius and the period agree with the Boris values to 1e-9, and with m v/(qB) and 2 pi m/(qB) to within (omega h)^2/8 and (omega h)^2/12, for 20, 100 and 1000 steps in each turn; the proton at 1e6 m/s in 1 T has r = 10.439 mm and T = 65.59 ns.
- The speed and the velocity along B stay constant to 1e-13 in a magnetic field with no E.
- In crossed fields the drift is E/B to 1e-9 with the start speeds 0, E/(2B) and -E/B, the radius about the moving centre agrees with the Boris value, the start speed E/B gives a straight line, and the cycloid has the height 2 m E/(qB^2) to 1e-4.
- The command writes the files and refuses fewer than 8 steps in each turn.
