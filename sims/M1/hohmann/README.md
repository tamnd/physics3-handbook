# hohmann

A satellite goes from a low circular orbit about the Earth to the geostationary orbit by a Hohmann transfer: one burn along the velocity puts it on an ellipse whose perigee is on the first orbit and whose apogee is on the last, and a second burn at the apogee makes the orbit circular. The program computes the burns by the vis-viva equation v^2 = GM (2/r - 1/a), then flies them by velocity Verlet in the plane of the orbit, in SI units. It is the simulation `hohmann` of M1, Chapter 12 (the example of the transfer to the geostationary orbit), and the figure `figs/M1/m1-12-hohmann-geo.py` reads its output.

The plan: the speeds on the circular orbits are v_1 = sqrt(GM/r_1) and v_2 = sqrt(GM/r_2); the transfer ellipse has a = (r_1 + r_2)/2, the speed v_P at its perigee and v_A at its apogee; the burns are dv_1 = v_P - v_1 and dv_2 = v_2 - v_A; the transfer takes half the period of the ellipse, t = pi sqrt(a^3/GM).

The flight: one turn of the first circular orbit from (r_1, 0); the first burn there; the transfer until r.v changes sign from positive to negative, which is the apogee; the second burn, computed from the speed that the integration gives at the apogee; one turn of the last orbit. Each part has the same number of steps. The program finds the apogee inside the last step by a linear interpolation of r.v, and integrates once more from the state before the step over that part of the step.

## Run

```sh
cd sims
go run ./M1/hohmann -out M1/hohmann/out      # GM = 3.986e14, r1 = 6678 km (300 km up), r2 = 42164 km, 100000 steps
```

Flags: `-gm` (GM of the Earth, 3.986e14 m^3/s^2), `-r1` (6678e3 m), `-r2` (42164e3 m), `-steps` (the steps for each part of the flight, 100000), `-every` (keep one point of the path in this many steps, 250) and `-out` (the output folder).

## Output

- `path.csv`: the path, 1203 points: the `phase` (1 the first orbit, 2 the transfer, 3 the last orbit), the time `t` in s from the start of the phase, and `x`, `y` in km.
- `summary.json`: the parameters, the plan (`v1`, `v2`, `a`, `vp`, `va`, `dv1`, `dv2`, `t`, in m, m/s and s), the flight (`sim_t`, `sim_ra`, `sim_va`, `sim_dv2`) and the largest errors (`max_energy`, the relative error of the energy on the transfer, and `max_round`, (r_max - r_min)/r on the last orbit).

The first line of `path.csv` is a comment with the command that wrote it. `out/` has the output of the command above: dv_1 = 2425.77 m/s, dv_2 = 1466.84 m/s, 3892.61 m/s in all, and t = 18990.06 s = 5.27 h. The flight reaches the apogee at 42164.002 km after 18990.063 s; the energy on the transfer stays within 4 parts in 10^8, and the last orbit is round to 2 parts in 10^9.

## Tests

- The plan gives the numbers of the example in the chapter: v_c = 7.726 and 3.075 km/s, a = 24421 km, v_P = 10.1516 km/s, v_A = 1.608 km/s, dv_1 = 2.426 km/s, dv_2 = 1.467 km/s, 3.893 km/s in all, and t = 18990 s = 5.3 h.
- The flight follows the plan: the apogee is at r_2, the transfer time is t and the speed at the apogee is v_A, each to 1 part in 10^6; the second burn of the flight is dv_2 to 1 part in 10^5; the energy on the transfer stays within 1 part in 10^7; and the last orbit is round to 1 part in 10^6.
- The path has the three phases, and the transfer ends at (-r_2, 0) on the far side of the Earth.
- The command writes the two files with their headers, and refuses r_2 < r_1.
