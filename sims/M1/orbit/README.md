# orbit

Two bodies attract by Newton's law of gravitation. The program integrates their motion in the plane by velocity Verlet, in units where G = 1. It is the simulation `orbit` of M1, Chapter 12 (docs/plan/volumes/M1.md).

The bodies start at periapsis with their centre of mass at rest at the origin. The relative orbit has the semi-major axis `a` and the eccentricity `e`, so the period is T = 2 pi sqrt(a^3 / G(m1 + m2)) by Kepler's third law. One step of velocity Verlet is a half kick, a drift and a half kick. The method is symplectic and time reversible, so the energy error stays bounded and does not grow, and it keeps the angular momentum of a central force to rounding error. The explicit Euler method is there for comparison: its energy grows at each orbit.

The model and the two integrators are in the package `model/`, with their tests; `main.go` is the command. The WebAssembly bundle of M1, `sims/web/M1`, runs the same package in the moving figures of the site (docs/plan/52-webassembly.md).

## Run

```sh
cd sims
go run ./M1/orbit -out M1/orbit/out                  # 1000 orbits, e = 0.2, 40000 steps for each orbit
go run ./M1/orbit -method euler -orbits 10 -out /tmp/euler
```

Flags: `-m1` and `-m2` (the masses, 1 and 0.1), `-a` (1), `-e` (0.2), `-orbits` (1000), `-steps` (the steps for each orbit, 40000), `-method` (`verlet` or `euler`) and `-out` (the output folder).

## Output

- `drift.csv`: for each orbit, the least and the largest relative error of the energy in the orbit (`de_min`, `de_max`) and the largest relative error of the angular momentum (`dl_max`). The errors are relative to the values at the start.
- `track.csv`: one orbit of the two bodies, 201 points: the time as a fraction of the period, and `x1`, `y1`, `x2`, `y2`.
- `summary.json`: the parameters, the period and the largest errors.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the first command above, which the figure `figs/Z0/z0-orbit-drift.py` reads.

## Tests

- Over 1000 orbits of eccentricity 0.2 with 40000 steps for each orbit, the energy and the angular momentum stay within 1 part in 10^8 of their values at the start (the energy to about 6e-9, the angular momentum to about 5e-13). The energy error of the last orbit is no larger than that of the tenth, and the total momentum stays zero.
- The relative position turns through one full turn in the period of Kepler's third law, to 1 part in 10^6, for three sets of masses, axes and eccentricities.
- The start has the periapsis a(1 - e), the energy -G m1 m2 / 2a and the angular momentum of the relative orbit.
- Euler gains energy: its error after ten orbits is more than five times its error after one.
- One period of the track comes back to its start.
- The command writes the three files, with the comment line and the header, and refuses an unknown method.

The energy error of Verlet goes as the square of the step and is largest at periapsis. For e = 0.5, 20000 steps for each orbit give 2.7e-7, and 1 part in 10^8 needs about 150000 steps.
