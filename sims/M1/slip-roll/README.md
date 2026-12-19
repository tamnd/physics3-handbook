# slip-roll

A solid sphere (I = 2/5 m R^2) starts down a slope of angle theta with the speed v0 and no spin, like a bowling ball put down on a ramp. While v > omega R the contact point slides down the slope, so kinetic friction mu_k m g cos(theta) acts up the slope:

```text
dv/dt         = g (sin(theta) - mu_k cos(theta))
d(omega)/dt   = 5 mu_k g cos(theta) / (2R)
```

The gap v - omega R shrinks at the rate g (3.5 mu_k cos(theta) - sin(theta)), so the slip stops at t* = v0 / (g (3.5 mu_k cos(theta) - sin(theta))), if mu_k > (2/7) tan(theta). From then on the sphere rolls with dv/dt = (5/7) g sin(theta), and static friction holds it if mu_s >= (2/7) tan(theta). The program steps the motion in time. It is the simulation `slip-roll` of M1, Chapter 8, and the figure `figs/M1/m1-08-slip-then-roll.py` reads its output.

In each phase the accelerations are constant, so each step is exact: x += v h + a h^2/2 and v += a h. In the step where the gap v - omega R would change sign, the program stops the step at the zero of the gap and does the rest of the step as rolling. Friction does the work -mu_k m g cos(theta) times the distance that the contact point slides, v0 t*/2, not times the distance of the centre. So the energy lost is mu_k m g cos(theta) v0 t*/2, and K + U + the loss stays at its value at the start.

## Run

```sh
cd sims
go run ./M1/slip-roll -out M1/slip-roll/out      # m = 7 kg, R = 0.11 m, theta = 10 degrees, mu_k = 0.10, v0 = 3 m/s
```

Flags: `-m` (the mass, 7 kg), `-r` (the radius, 0.11 m), `-theta` (the angle of the slope, 10 degrees), `-mu` (the coefficient of kinetic friction, 0.10), `-g` (9.81 m/s^2), `-v0` (the speed at the start, 3 m/s), `-tend` (the end of the run, 3 s), `-h` (the step, 0.001 s), `-every` (keep one row in this many steps, 10) and `-out` (the output folder).

## Output

- `motion.csv`: 301 rows, one in each 0.01 s: the time `t`, the distance `x` of the centre down the slope, the speed `v`, `wr` = omega R, the distance `slide` that the contact point has slid, the kinetic energies `kt` of translation and `kr` of rotation, the potential energy `u` from the start, and the energy `loss` to friction (SI units).
- `summary.json`: the parameters; the end of the slip from the run (`t_star`, `v_star`, `x_star`, `slide`) and from the formulas (`exact_t`, `exact_v`, `exact_x`, `exact_slide`); the energy lost (`loss`); the least static friction for rolling, (2/7) tan(theta) (`mu_roll`); the rolling acceleration (`a_roll`); and the largest error of K + U + the loss (`max_energy`, in J).

The first line of `motion.csv` is a comment with the command that wrote it. `out/` has the output of the command above: the slip stops at t* = 1.788 s with v* = 4.318 m/s, after 6.543 m; the contact point slid 2.682 m and friction took 18.14 J. After t* the ball rolls with 1.217 m/s^2. The energy is kept to 1e-11 J.

## Tests

- The end of the slip agrees with the formulas for t*, v*, x* and the slide to 1 part in 10^9, for the example and for two other slopes and balls; at t* the gap v - omega R is zero to 1e-12 m/s.
- After t* the ball rolls: dv/dt = (5/7) g sin(theta), v = omega R, and the slide does not grow.
- K + U + the loss stays at its value at the start to 1e-9 J, and the slide is much less than the distance of the centre.
- The command writes the two files with their headers and 301 rows, and refuses a slope of 30 degrees with mu_k = 0.1, where the slip does not stop.
