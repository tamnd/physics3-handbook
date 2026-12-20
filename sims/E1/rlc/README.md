# rlc

A resistor R, an inductor L and a capacitor C in series with a source v(t) = V0 sin(omega t). The charge q on the capacitor and the current i obey dq/dt = i and L di/dt = v - R i - q/C. The program integrates them by the classical fourth-order Runge-Kutta method (RK4), with at least 200 steps in each period of the source and of the circuit. It is the simulation `rlc` of E1, Chapter 11, for the resonance curve, the phase, the quality factor Q and the free decay of the circuit.

In the steady state the current is i = I0 sin(omega t - phi), with I0 = V0/|Z|, |Z| = sqrt(R^2 + (omega L - 1/(omega C))^2), and the lag phi = atan((omega L - 1/(omega C))/R). For each frequency the circuit starts at rest and runs for 25 decay times 2L/R (a whole number of periods), so that the transient has fallen by e^{-25}; the program then projects i on sin(omega t) and cos(omega t) over two more periods to get I0 and phi. The mean power (1/2) I0^2 R has its peak at omega0 = 1/sqrt(LC) and half of it at sqrt(omega0^2 + gamma^2) -+ gamma, gamma = R/(2L); the width between these two points is R/L, and Q = omega0 L/R = omega0/width. The program finds the two half-power points on the computed curve by bisection.

## Run

```sh
cd sims
go run ./E1/rlc -out E1/rlc/out
```

Flags: `-l` (the inductance, 10e-3 H), `-c` (the capacitance, 1e-6 F), `-r` (the resistances of the curves, 10,50,2 Ohm; the first one is also used for the build-up and the free decay), `-v0` (the amplitude of the source, 1 V), `-steps` (the steps in each period, 200), `-points` (the points on each curve from omega0/4 to 4 omega0, 121) and `-out` (the output folder). The default circuit has omega0 = 1e4 rad/s (f0 = 1591.5 Hz) and Q = 10, 2 and 50.

## Output

- `resonance.csv`: for each Q and omega/omega0 from 0.25 to 4 (evenly spaced in ln omega), the frequency, I0 and V0/|Z|, the lag and its exact value in degrees, the mean power and its exact value, and the amplitude of the capacitor voltage.
- `transient.csv`: the build-up at omega0 for Q = 10 from rest, `t,v,i,envelope_exact`, with the envelope I0 (1 - e^{-Rt/(2L)}).
- `ring.csv`: the free decay from q = C V0 and i = 0 for Q = 10, `t,q,i,q_exact,energy`, with q = C V0 e^{-gamma t} (cos(omega_d t) + (gamma/omega_d) sin(omega_d t)).
- `lc.csv`: the energy of the circuit with R = 0 over 1000 periods, over its start value.
- `summary.json`: all the numbers below.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above:

- Q = 10 (R = 10 Ohm): I0 = 0.1 A = V0/R at omega0; the half-power points are 9512.492 and 10512.492 rad/s, the width is 1000.000 rad/s = R/L, and the width gives Q = 10.0000. The lag is -45.000 and +45.000 degrees at the two points: the current leads the source below omega0 (the capacitor takes most of the voltage) and lags above it (the inductor). At omega0 the capacitor voltage is 10.000 V0, Q times the source.
- Q = 2 (R = 50 Ohm): the half-power points 7807.764 and 12807.764 rad/s, the width 5000.000 rad/s, Q = 2.0000, the capacitor voltage 2.000 V0 at omega0.
- Q = 50 (R = 2 Ohm): the half-power points 9900.500 and 10100.500 rad/s, the width 200.000 rad/s, Q = 50.0000, the capacitor voltage 50.000 V0 at omega0.
- On the three curves I0 agrees with V0/|Z| to 3e-7 and the lag with atan((omega L - 1/(omega C))/R) to 8e-7 rad.
- The build-up at omega0 for Q = 10: the amplitude reaches 1 - 1/e of I0 at 2.03 ms, close to 2L/R = 2 ms.
- The free decay for Q = 10: omega_d = 9987.492 rad/s, the same as sqrt(omega0^2 - gamma^2), and the energy falls as e^{-Rt/L} (the fit gives 999.9998 1/s against R/L = 1000 1/s). q agrees with the exact decay to 6e-8 of C V0.
- With R = 0 the energy changes by -2.7e-6 in 1000 periods: RK4 loses a little energy in each step.

## Tests

- The formulas: omega0 = 1e4 rad/s and Q = 10 for the default circuit, the half-power points have the width R/L and the product omega0^2, and at each of them I0^2 = (1/2)(V0/R)^2 and the lag is 45 degrees.
- The steady state for R = 10, 2 and 50 Ohm at omega/omega0 = 0.3, 0.9, 1, 1.05 and 3: I0, the lag and the capacitor voltage I0/(omega C) agree with the formulas to 1e-6; at omega0 the capacitor voltage is Q V0.
- The half-power points from the computed curve agree with the formulas to 1e-6, and their width gives Q = 10 to 1e-4.
- The free decay agrees with the exact damped oscillation to 1e-6 of C V0.
- The command writes the files and refuses a negative resistance.
