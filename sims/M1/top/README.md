# top

A heavy symmetric top turns on a fixed pivot. The program integrates its motion in the Euler angles by RK4: theta is the tilt of the axle from the upward vertical, phi the turn of the axle about the vertical (the precession) and psi the turn of the body about the axle (the spin). It is the simulation `top` of M1, Chapter 9. The default top is the bicycle wheel of `ex:bicycle-wheel-precession`: the mass M = 2.0 kg, the radius of gyration k = 0.30 m about the axle, the centre d = 0.20 m from the pivot, g = 9.81 m/s^2. The axle is level at the release (theta0 = 90 degrees).

The moments of inertia about the pivot are I3 = M k^2 = 0.18 kg m^2 about the axle and I1 = M (k^2/2 + d^2) = 0.17 kg m^2 about a line at right angles to it (a ring-like wheel, with the parallel-axis term). The chapter uses I = M k^2 in the slow-precession rate Omega = M g d/(I3 omega3), and so does this program.

## Method

The Lagrangian is L = (1/2) I1 (theta'^2 + phi'^2 sin^2 theta) + (1/2) I3 omega3^2 - M g d cos(theta), with the spin omega3 = psi' + phi' cos(theta). The program integrates the three second-order Lagrange equations for theta, phi and psi. It does not put the conserved quantities (the energy E, p_phi = I1 phi' sin^2 theta + I3 omega3 cos(theta) and p_psi = I3 omega3) into the equations, so the tests can check that the integration keeps them.

For a top let go at rest in phi (phi' = 0, theta' = 0) at theta0, put u = cos(theta), a = I3 omega3/I1 and alpha = 2 M g d/I1. Then u'^2 = alpha (u0 - u) (u - u1) (u2 - u), where u1 and u2 are the roots of alpha u^2 - a^2 u + a^2 u0 - alpha = 0. The axle nods between u0 (the start, where the path has a cusp) and u1. With u = u1 + (u0 - u1) sin^2(chi), the period of the nodding and the turn of phi in one period become integrals with smooth integrands over chi in [0, pi/2]. The program computes them by Simpson's rule (4000 intervals). These are the exact values that the integration is checked against.

The integration uses 2000 RK4 steps for each period of the nodding. It finds the cusps as the steps where theta' changes from negative to positive, with a linear interpolation in the step. The mean precession rate is the turn of phi up to the last cusp over its time.

## Run

```sh
cd sims
go run ./M1/top -out M1/top/out
```

Flags: `-m` (2.0), `-k` (0.30), `-d` (0.20), `-g` (9.81), `-theta0` (degrees, 90), `-fast` (the spin of `path-fast.csv` in turns each second, 10), `-slow` (the spin of `path-slow.csv` and `path-push.csv` in rad/s, 20), `-push` (phi' at the release of `path-push.csv`, in units of M g d/(I3 omega3), -1), `-wmin`, `-wmax`, `-wstep` (the spins of `rate.csv`, 5 to 80 by 2.5 rad/s), `-periods` (the periods for each rate, 20), `-steps` (the steps for each period, 2000), `-turns` (the periods in each path, 4), `-every` (keep one point of a path in this many steps, 10) and `-out`.

## Output

- `rate.csv`: one row for each spin `omega3` (rad/s, and `f_hz`): the slow-precession rate `slow` = M g d/(I3 omega3), the mean rate `mean` from the integration and `mean_exact` from the integrals, `mean_over_slow`, the period of the nodding `period` and `period_exact`, the fast-top period `fast_period` = 2 pi I1/(I3 omega3), the largest tilt `theta_max_deg` and `bound_deg` from the root u1.
- `path-fast.csv` (10 turns each second, omega3 = 62.83 rad/s), `path-slow.csv` (omega3 = 20 rad/s) and `path-push.csv` (omega3 = 20 rad/s, with phi' = -1.09 rad/s at the release, back against the precession): 4 periods of the nodding, 801 points each: the time `t`, `theta_deg`, `phi_deg`, `dphi` (phi', rad/s) and the unit vector `x`, `y`, `z` along the axle (z up).
- `summary.json`: the parameters, I1 and I3, the values of each path, and the largest differences of the rate table from the integrals.

The first lines of each CSV file are comments with the command that wrote it. `out/` has the output of the command above.

## Values

- At 10 turns each second (omega3 = 62.83 rad/s): Omega = M g d/(I3 omega3) = 0.3470 rad/s, and the mean rate of the integration is 0.3469 rad/s. The axle drops by 0.598 degrees and comes back, with the period 0.0944 s (the fast-top value 2 pi I1/(I3 omega3) is also 0.0944 s). The axle turns 1.9 degrees about the vertical in each nod.
- At omega3 = 20 rad/s: Omega = 1.090 rad/s, the mean rate 1.084 rad/s, the dip 5.85 degrees and the period 0.294 s. The cusps are clear in the path.
- With the push back (phi' = -1.09 rad/s at the release, omega3 = 20 rad/s): phi' changes sign in each period, so the path makes loops. The dip is 11.6 degrees and the mean rate 1.073 rad/s.
- The mean rate over Omega is 0.686 at omega3 = 5 rad/s, 0.934 at 10, 0.991 at 17.5, 0.995 at 20 and 0.99998 at 80. It is within 1 per cent of Omega from 17.5 rad/s and within 10 per cent from 10 rad/s. The chapter's fast-spin region (Omega < omega/10) starts at 14.8 rad/s; the ratio is 0.984 at 15 rad/s.
- Over the 31 spins of the table, the integration agrees with the integrals to 1e-12 in the mean rate and 2e-12 in the period. The energy drifts by less than 6e-12 of (1/2) I3 omega3^2.

## Tests

- The energy, p_phi and p_psi stay constant to 1e-9 over 5 periods for three starts, one with a push and one at another tilt.
- The largest tilt, the period and the mean rate agree with the root u1 and the integrals to 1e-7 for omega3 = 5, 12, 30 and 62.8 rad/s.
- As the spin grows, |mean/slow - 1| falls; from 80 rad/s up the mean rate is within 1 per cent of M g d/(I3 omega3), the period within 1 per cent of 2 pi I1/(I3 omega3), and the dip in cos(theta) within 1 per cent of 2 M g d I1/(I3 omega3)^2.
- The error of RK4 falls as h^4 (the observed order is between 3.7 and 4.3).
- With the push back, phi' takes both signs and phi still grows.
- The command writes the five files, gives I1 = 0.17 and I3 = 0.18 and Omega = 0.347 rad/s at 10 turns each second, and refuses theta0 = 180.
