# precession

A body moves about a fixed centre under the force F = -k/r^2 - c/r^3 for each unit of mass. The program integrates the motion in the plane by velocity Verlet, in units where k = 1 and the angular momentum L = 1 for each unit of mass. It is the simulation `precession` of M1, Chapter 12, and the figure `figs/M1/m1-12-precession.py` reads its output.

With u = 1/r, the Binet equation of this force is d2u/dtheta2 + gamma^2 u = 1 with gamma^2 = 1 - c. Its solution is the exact orbit r = p / (1 + e cos(gamma theta)) with p = gamma^2. The radius comes back to its least value when gamma theta grows by 2 pi, so the perihelion turns by 2 pi (1/gamma - 1) in each orbit, and the orbit does not close. For c = 0 the force is Newton's, gamma = 1 and the ellipse closes. The time from one perihelion to the next is T = 2 pi a^(3/2), with a = p / (1 - e^2).

The body starts at the perihelion p / (1 + e) on the x axis with the speed L / r along y. The program finds each perihelion as the step where r.v changes sign from negative to positive, and gets its angle and its time by a linear interpolation over the step.

## Run

```sh
cd sims
go run ./M1/precession -out M1/precession/out      # e = 0.5, c = 0.05, 12 orbits, 40000 steps for each orbit
```

Flags: `-e` (the eccentricity, 0.5), `-c` (the strength of the 1/r^3 term, 0.05), `-orbits` (12), `-steps` (the steps for each orbit, 40000), `-every` (keep one point of the path in this many steps, 80) and `-out` (the output folder).

## Output

- `path.csv`: the path, 6001 points: the time `t`, the angle `theta_deg` from the start (in degrees, not reduced to one turn), and `x`, `y`.
- `perihelia.csv`: for each perihelion `n` after the start, the time `t`, the angle `theta_deg` from the integration, the angle `exact_deg` = 360 n / gamma of the exact orbit, and the turn `advance_deg` = `theta_deg` - 360 n.
- `summary.json`: the parameters, gamma, the period, the turn in each orbit `advance_deg` and the largest errors.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above. For c = 0.05, gamma = 0.97468 and the perihelion turns by 9.3522 degrees in each orbit, 112.2 degrees in 12 orbits.

## Tests

- The path lies on the exact orbit r = p / (1 + e cos(gamma theta)) to 1 part in 10^5 over 10 orbits, for three pairs of e and c. The energy v^2/2 - 1/r - c/2r^2 stays within 1 part in 10^6 and the angular momentum to rounding error.
- Each of 12 perihelia is at the angle 2 pi n / gamma to 1e-5 rad and at the time n T to 1e-5 T.
- For c = 0 the ellipse closes: each perihelion is at 2 pi n to 1e-5 rad.
- The command writes the three files with their headers, and refuses c >= 1.

Verlet turns the orbit by a small angle of its own, about 5e-7 rad in each orbit with 20000 steps; it goes as the square of the step. That is about 3e-6 of the turn that the 1/r^3 term gives for c = 0.05.
