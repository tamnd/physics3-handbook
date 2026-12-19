# rc

A resistor R and a capacitor C in series with a source vs(t). The charge Q on the capacitor obeys dQ/dt = I = (vs - Q/C)/R. The program integrates it by the classical fourth-order Runge-Kutta method (RK4), with the source at the middle of each step held for the whole step, and the steps placed so that each jump of the source falls on the end of a step. With the charge it integrates the heat in the resistor, the integral of I^2 R, and the work of the source, the integral of vs I. It is the simulation `rc` of E1, Chapter 6, for the charge and the discharge of a capacitor and the Arduino RC lab.

Between two jumps of the source the exact voltage is vc = vs + (vc0 - vs) e^{-t/RC}. The program compares each step with this piecewise exponential:

- Charge: a step source from 0 to V0 at t = 0, vc = V0 (1 - e^{-t/RC}).
- Discharge: a step from V0 to 0, vc = V0 e^{-t/RC}.
- Square wave: V0 in the first half of each period P and 0 in the second half, from vc = 0. In the steady state vc goes from V0 x/(1 + x) to V0/(1 + x), with x = e^{-P/(2RC)}, and the resistor takes V0 C (Vmax - Vmin) of heat in each period.

## Run

```sh
cd sims
go run ./E1/rc -out E1/rc/out
```

Flags: `-r` (the resistance, 10e3 Ohm), `-c` (the capacitance, 100e-6 F), `-v0` (the source voltage, 5 V), `-steps` (the RK4 steps in each RC, 1000), `-end` (the end of the charge and the discharge, 8 RC), `-every` (keep one point in this many steps, 20), `-periods` (the periods of the square wave in units of RC, 10,2,0.5) and `-out` (the output folder). The default circuit has RC = 1 s, the values of the Arduino lab.

## Output

- `charge.csv` and `discharge.csv`: the time `t`, the source `vs`, the capacitor voltage `vc` and its exact value `vc_exact`, the current `i`, the energy in the capacitor `e_c`, the heat in the resistor `e_r` and the work of the source `e_s`, from 0 to 8 RC.
- `square.csv`: the same columns after `period_over_tau`, for P = 10, 2 and 0.5 RC, from rest for 20 RC (at least 4 periods).
- `steps.csv`: the error of vc at t = 3 RC for 5 to 320 steps in each RC, by RK4 and by Euler's method.
- `summary.json`: all the numbers below.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above:

- Charge: vc(RC) = 0.632121 V0, and vc reaches 90 per cent at 2.3026 RC (ln 10) and 99 per cent at 4.6052 RC (ln 100). The largest error against V0 (1 - e^{-t/RC}) is 1.6e-14 V.
- The energy split: by 8 RC the resistor has taken 1.25000 mJ, which is (1/2) C V0^2, and the capacitor holds 1.24916 mJ; the source has given 2.49916 mJ, so the resistor takes 0.50017 of the work of the source. As t grows the source gives C V0^2 = 2.5 mJ, half to the capacitor and half to the resistor, and this split does not depend on R.
- Discharge: the resistor takes 1.25000 mJ, all of the energy (1/2) C V0^2 of the capacitor; the largest error against V0 e^{-t/RC} is 1.8e-14 V.
- Square wave, steady state: P = 10 RC, vc from 0.033464 to 4.966536 V, heat 2.4665 mJ in each period; P = 2 RC, 1.344707 to 3.655293 V, 1.1553 mJ; P = 0.5 RC, 2.189117 to 2.810883 V, 0.3109 mJ. Each agrees with the exact limits to 1e-6 V or better, and the error against the piecewise exponential is at most 2.4e-14 V.
- The step: at 1000 steps in each RC the error is at the level of round-off. From 160 to 320 steps in each RC the error falls by the factor 2^4.008 with RK4 (from 9.5e-12 to 5.9e-13 V) and by 2^1.000 with Euler's method (from 2.3e-3 to 1.2e-3 V).

## Tests

- The charge and the discharge agree with V0 (1 - e^{-t/RC}) and V0 e^{-t/RC} to 1e-11 V.
- The energy split for R = 10, 1e3 and 1e5 Ohm: the source gives C V0^2, the resistor and the capacitor each take (1/2) C V0^2 to 1e-9 of their value; at t = RC the heat is (1/2) C V0^2 (1 - e^{-2}); the discharge turns (1/2) C V0^2 to heat with no work from the source.
- The square wave for P = 0.5, 2 and 10 RC agrees with the piecewise exponential to 1e-10 V, and its last period with the steady-state limits to 1e-9 V.
- The order of the error is 3.9 to 4.1 for RK4 and 0.95 to 1.05 for Euler's method.
- The command writes the files, its summary gives vc(RC) = (1 - 1/e) V0, t90 = ln 10 RC and the discharge heat (1/2) C V0^2, and it refuses R = 0.
