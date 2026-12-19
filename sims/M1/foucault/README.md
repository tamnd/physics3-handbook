# foucault

A Foucault pendulum swings in the frame of the ground at the latitude phi. For small swings the bob moves in the horizontal plane, with x east and y north, and only the vertical part of the rotation of the Earth, Omega_z = Omega sin(phi), acts on that motion:

```text
x'' = -w0^2 x + 2 Omega_z y'
y'' = -w0^2 y - 2 Omega_z x'
```

with w0 = sqrt(g/L). The program integrates these equations by the classical Runge-Kutta method of order 4. It is the simulation `foucault` of M1, Chapter 13, and the figure `figs/M1/m1-13-foucault-path.py` reads its output. The numbers are those of the pendulum of the Pantheon in Paris: L = 67 m, a swing of 3 m, the latitude 48.85 degrees, and the sidereal day of 86164.1 s, so Omega = 2 pi / 86164.1 s.

With z = x + iy and z = exp(-i Omega_z t) u, the equation for u is that of an oscillator of frequency w = sqrt(w0^2 + Omega_z^2). For the bob let go from rest at (A, 0) the exact solution is z = exp(-i Omega_z t) (A cos(wt) + i (Omega_z A / w) sin(wt)): a very thin ellipse that turns clockwise at the rate Omega_z, 15.04 degrees per hour at the pole, 11.33 in Paris and 0 at the equator. The bob stops at each turning point, so the path has cusps there and no loops.

The program finds each turning point as the step where r.v changes sign from positive to negative. It gets the fraction f of the step by a linear interpolation of r.v, then makes one step of RK4 of length f h from the state before the step. The angle of the plane of the swing is the angle of the turning point, measured clockwise from east, reduced to half a turn and then made continuous.

## Run

```sh
cd sims
go run ./M1/foucault -out M1/foucault/out      # the Pantheon: L = 67 m, a swing of 3 m, latitude 48.85 degrees
```

Flags: `-length` (67 m), `-g` (9.81 m/s^2), `-amp` (the amplitude, 3 m), `-lat` (the latitude, 48.85 degrees), `-factor` (for `path.csv`, make the rotation of the Earth this many times larger, 200), `-swings` (for `path.csv`, the number of periods, 8), `-hours` (for `turn.csv`, 24), `-every` (for `turn.csv`, one row in this many hours, 0.25), `-steps` (the steps for each period, 200) and `-out` (the output folder).

## Output

- `path.csv`: the path of the bob over 8 periods (131 s), with the rotation of the Earth made 200 times larger so that the turn shows in a few swings: the time `t` in s and `x`, `y` in m, 1601 points.
- `turn.csv`: the angle of the plane of the swing over 24 hours with the true rotation, one turning point in each quarter of an hour: the time `t_h` in hours, the angle `angle_deg` from the integration and the angle `exact_deg` = Omega_z t, in degrees, 96 rows.
- `summary.json`: the parameters, the period, the rate Omega_z in degrees per hour (`rate`), the rate at the pole (`pole`), the rate of a least-squares line through all the turning points of the 24 hours (`sim_rate`), and the largest errors: of the angle in degrees (`max_angle`), of the path against the exact solution as a part of the amplitude (`max_path`), and of the speed at the turning points as a part of the largest speed (`max_speed`).

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above: the period is 16.420 s, and the plane turns by 11.3258 degrees per hour (the fit gives 11.3258), 271.8 degrees in 24 hours. The angle stays within 1.1e-5 degrees of Omega_z t over the 24 hours, and the path within 2.7e-4 of the amplitude.

## Tests

- RK4 follows the exact solution: to 1e-3 of the amplitude over one hour, and to 1e-4 over 8 periods with the rotation 200 times larger.
- The plane turns clockwise at Omega sin(phi): 11.326 degrees per hour in Paris, 15.041 at the pole, 0 at the equator, and -8.389 (counterclockwise) at 33.9 degrees south, each to 1e-3 degrees per hour over 6 hours; the angle at each turning point is Omega_z t to 1e-6 rad.
- The path has cusps: 16 turning points in 8 periods, each at the amplitude to 1e-4 m, with a speed less than 1e-3 of the largest speed.
- The command writes the three files with their headers and the right number of rows, and refuses an amplitude of more than L/10.
