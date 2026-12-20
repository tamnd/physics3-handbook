# damped

A mass on a spring with a linear drag: x'' + gamma x' + omega0^2 x = 0, with the quality factor Q = omega0/gamma. The program integrates it by the classical fourth-order Runge-Kutta method (RK4), with 1000 steps in each natural period T0, and compares the motion with the exact solution in the three regimes: weak damping (gamma < 2 omega0), x = e^{-gamma t/2} (A cos(omega_d t) + B sin(omega_d t)) with omega_d = sqrt(omega0^2 - gamma^2/4); critical damping (gamma = 2 omega0), x = (C + D t) e^{-omega0 t}; strong damping (gamma > 2 omega0), a sum of two decaying exponentials. It also moves the mass with dry friction (a force of constant size against the motion, which also holds the mass at rest when the spring force is not larger) and with a quadratic drag -c v|v|. It is the simulation `damped` of M2, Chapter 2.

The oscillator has f0 = 1 Hz (T0 = 1 s, omega0 = 2 pi rad/s) and starts at rest at x0 = 1, so that times are in periods and positions in units of the start. The program also carries the work W done against the drag, so that it can check the energy balance E + W = E0, with E = v^2/2 + omega0^2 x^2/2 (per unit mass). A step in which v changes sign is cut at the turning point, found by bisection, so that the dry friction changes sign there and the turning points are exact to round-off.

## Run

```sh
cd sims
go run ./M2/damped -out M2/damped/out
```

Flags: `-f0` (the natural frequency, 1 Hz), `-x0` (the start, 1), `-steps` (the RK4 steps in each period, 1000), `-regimes` (gamma/omega0 of the weak, the critical and the strong curve, 0.5,2,4), `-q` (the Q of the family of decays, 2,5,20,100), `-qtable` (the Q of the table of the log decrement, 1,2,5,10,20,100), `-tol` (the band of the time to settle, 0.01 of x0), `-mu` (the dry friction, 0.03 in units of omega0^2 x0), `-c` (the quadratic drag, 0.1 in units of 1/x0) and `-out` (the output folder).

## Output

- `regimes.csv`: x and v for gamma/omega0 = 0.5 (Q = 2), 2 (critical) and 4 (Q = 0.25) from the same start over 5 periods, with the exact x. The pairs (x, v) give the phase plane: a spiral for weak damping, a curve into the origin without a turn for strong damping.
- `decays.csv`: x for Q = 2, 5, 20 and 100 over 20 periods, with the envelope x0 (omega0/omega_d) e^{-gamma t/2}.
- `energy.csv`: E/E0 for the same Q, with e^{-gamma t}, for a plot on a log scale. E falls in steps: fast when the mass moves fast, not at all at the turning points.
- `roots.csv`: the two roots of s^2 + gamma s + omega0^2 = 0 in units of omega0, for gamma/omega0 from 0 to 4 (the root locus): on a circle of radius omega0 for weak damping, they meet at -omega0 at critical damping and then move apart along the real axis.
- `return.csv`: for gamma/omega0 from 0.1 to 4, the time after which |x| stays below 0.01 x0, and the decay time 1/rate of the slowest part of the motion (2/gamma for weak damping, 1/(gamma/2 - sqrt(gamma^2/4 - omega0^2)) for strong damping).
- `friction.csv`: x over 12 periods with a linear drag (Q = 10), with dry friction and with the quadratic drag, from the same start; `turns.csv`: their turning points, `kind,n,t,x,x_model`, with x_model = (-1)^n x0 e^{-n delta/2} for the linear drag, (-1)^n (x0 - 2 n a) for dry friction and (-1)^n/(1/x0 + 4 c n/3) for the quadratic drag (a formula for small c x).
- `summary.json`: all the numbers below.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above:

- The three regimes agree with the exact solution to 7e-11 of x0 over 5 periods. Q = 2 settles within 1 per cent of x0 at 2.748 s, critical damping at 1.0565 s, the root of (1 + omega0 t) e^{-omega0 t} = 0.01, and gamma/omega0 = 4 at 2.780 s.
- The log decrement delta = ln(x_n/x_{n+1}) of successive maxima, and pi/delta, the number of cycles in which the amplitude falls by e^{-pi}:

  | Q | delta | pi/delta | sqrt(Q^2 - 1/4) | period (s) | 1 - omega_d/omega0 |
  | --- | --- | --- | --- | --- | --- |
  | 1 | 3.627599 | 0.866025 | 0.866025 | 1.154701 | 0.1340 |
  | 2 | 1.622311 | 1.936492 | 1.936492 | 1.032796 | 0.03175 |
  | 5 | 0.631484 | 4.974937 | 4.974937 | 1.005038 | 5.01e-3 |
  | 10 | 0.314553 | 9.987492 | 9.987492 | 1.001252 | 1.25e-3 |
  | 20 | 0.157129 | 19.993749 | 19.993749 | 1.000313 | 3.13e-4 |
  | 100 | 0.031416 | 99.998750 | 99.998750 | 1.000013 | 1.25e-5 |

  The number of cycles to fall by e^{-pi} is sqrt(Q^2 - 1/4), so it is Q to 1 part in 8 Q^2. The period is longer than T0 by 1/(8 Q^2) for large Q: 3.3 per cent at Q = 2, 0.03 per cent at Q = 20. Each value agrees with pi gamma/omega_d, sqrt(Q^2 - 1/4), 2 pi/omega_d and 1 - omega_d/omega0 to 1e-10. x agrees with the exact motion to 1e-9 of x0 and E + W = E0 holds to 7e-11 of E0 in each run.
- The energy at one maximum over the energy lost in the next cycle, times 2 pi, is 2 pi/(1 - e^{-2 delta}): 8.761 at Q = 5, 23.300 at Q = 20 and 103.173 at Q = 100, about Q + pi. With the logarithmic loss ln(E_n/E_{n+1}) = 2 delta in the place of the loss over E, 2 pi/(2 delta) = pi/delta is sqrt(Q^2 - 1/4). The two agree only for large Q, where the loss in one cycle is small.
- The decay time 1/rate is shortest at critical damping, 1/omega0 = 0.159155 s; the rate is gamma/2 below and less than omega0 above. The time to settle within 1 per cent from rest is not shortest at critical damping: it is 0.6672 s at gamma/omega0 = 1.652 (Q = 0.605), where the first overshoot is 1 per cent of x0, against 1.0565 s at critical damping. A meter or a door closer that may overshoot a little comes to rest sooner.
- Dry friction a = mu/omega0^2 = 0.03 x0: each turning point is 2a = 0.06 x0 closer to the centre (the error is 2e-12), half a period apart, so the envelope is a straight line and the period does not change. After 17 turning points the mass stops at x = +0.02 x0 at t = 8.5 s, where the spring force is less than the friction.
- Quadratic drag c = 0.1/x0: 1/|x_n| grows by 0.13338 for each half period, against 4c/3 = 0.13333 for small c x, so the envelope falls as 1/t and not as an exponential. The linear drag with Q = 10 has its turning points at x0 e^{-n delta/2} to 2e-11.

## Tests

- The exact solution starts at x0, v0 and solves the equation in the three regimes (finite differences), and it is continuous through critical damping.
- RK4 agrees with the exact solution to 1e-9 of x0 for gamma/omega0 = 0.05, 0.5, 2 and 4 over 5 periods, and E + W = E0 holds to 1e-9.
- For Q = 1, 5 and 20 the log decrement, pi/delta, the period and 2 pi E/(lost energy) agree with pi gamma/omega_d, sqrt(Q^2 - 1/4), 2 pi/omega_d and 2 pi/(1 - e^{-2 delta}) to 1e-8; at Q = 20 the amplitude falls by e^{-pi} in 20 cycles to 0.01.
- The decay rate of the slowest part is omega0 at critical damping and less on both sides; the time to settle at critical damping solves (1 + u) e^{-u} = 0.01; gamma/omega0 = 1.6 settles sooner than critical damping.
- Dry friction: the turning points are (-1)^n (x0 - 2 n a) at t = n T0/2 to 1e-9, their number is the first n with |x_n| <= a, and the mass stops there.
- Quadratic drag with c x0 = 0.01: the slope of 1/|x_n| against n is 4c/3 to 1 per cent.
- The command writes the files and refuses a wrong number of regimes and a Q below 1 in the table.
