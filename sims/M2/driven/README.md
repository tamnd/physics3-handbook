# driven

A damped oscillator driven by a sine-wave force: x'' + gamma x' + omega0^2 x = F0 cos(omega t), with the quality factor Q = omega0/gamma. The program integrates it by the classical fourth-order Runge-Kutta method (RK4) and compares the motion with the exact solution: the steady motion x = A cos(omega t - delta), with A = F0/sqrt((omega0^2 - omega^2)^2 + gamma^2 omega^2) and tan(delta) = gamma omega/(omega0^2 - omega^2), plus the free motion that the start adds. It is the simulation `driven` of M2, Chapter 3.

The oscillator has f0 = 1 Hz (T0 = 1 s, omega0 = 2 pi rad/s) and F0 = omega0^2 per unit mass, so the static displacement F0/omega0^2 is 1 and each amplitude is in units of it. For each drive frequency the oscillator starts at rest and runs for at least 50/gamma (a whole number of drive periods), so the transient falls by e^{-25}. Then x is projected on cos(omega t) and sin(omega t) over two periods. This gives A and delta, and the mean power gamma <v^2> that the force gives to the drag. The program finds the peak of the computed amplitude by golden-section search and the half-power points of the computed power by bisection.

## Run

```sh
cd sims
go run ./M2/driven -out M2/driven/out
```

Flags: `-f0` (the natural frequency, 1 Hz), `-steps` (the RK4 steps in each period, 200), `-q` (the Q of the response curves, 1,2,5,10,30), `-points` (the points on each curve, omega/omega0 from 3/points to 3, 150), `-build-q` (the Q of the start at resonance, 10), `-beat-q` and `-beat-w` (the Q and the drive omega/omega0 of the start near resonance, 30 and 0.9), `-region-q` (the Q of the motion below, at and above resonance, 5), `-tq` (the Q of the transmission curves, 1,2,5,10) and `-out` (the output folder).

## Output

- `response.csv`: for Q = 1, 2, 5, 10 and 30 and omega/omega0 from 0.02 to 3, the computed amplitude, lag (degrees) and mean power, each with its exact value. These are the resonance curve, the phase lag and the power curve.
- `regions.csv`: the force cos(omega t) and x over 3 periods T0 at omega = 0.5, 1 and 2 omega0, for Q = 5, started on the steady motion. Below resonance x follows the force, at resonance it lags by a quarter period, and above resonance it moves against the force.
- `buildup.csv`: the start at resonance from rest for Q = 10, with the exact x = Q (sin(omega0 t) - (omega0/omega_d) e^{-gamma t/2} sin(omega_d t)) and the envelope Q (1 - e^{-gamma t/2}).
- `beats.csv`: the start from rest at omega = 0.9 omega0 for Q = 30, with the exact x and the steady motion. The transient beats with the steady motion and dies away.
- `transmission.csv`: a mass on a spring whose far end moves as Y cos(omega t), for Q = 1, 2, 5 and 10. The ratio X/Y is computed and also given exactly, sqrt(omega0^4 + gamma^2 omega^2)/sqrt((omega0^2 - omega^2)^2 + gamma^2 omega^2).
- `summary.json`: all the numbers below.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above:

- The computed curves agree with the formulas to 2.3e-7 (amplitude), 4.9e-7 rad (lag) and 4.7e-7 (power), the largest values being at Q = 30.
- The resonance curve, with omega in units of omega0 and the amplitude in units of F0/omega0^2:

  | Q | peak at | sqrt(1 - 1/(2 Q^2)) | largest amplitude | Q/sqrt(1 - 1/(4 Q^2)) | half-power points | width | Q from the width |
  | --- | --- | --- | --- | --- | --- | --- | --- |
  | 1 | 0.707107 | 0.707107 | 1.154701 | 1.154701 | 0.618034, 1.618034 | 1.000000 | 1.0000 |
  | 2 | 0.935414 | 0.935414 | 2.065591 | 2.065591 | 0.780776, 1.280776 | 0.500000 | 2.0000 |
  | 5 | 0.989949 | 0.989949 | 5.025189 | 5.025189 | 0.904988, 1.104988 | 0.200000 | 5.0000 |
  | 10 | 0.997497 | 0.997497 | 10.012524 | 10.012523 | 0.951249, 1.051249 | 0.100000 | 10.0000 |
  | 30 | 0.999722 | 0.999722 | 30.004168 | 30.004168 | 0.983472, 1.016806 | 0.033333 | 30.0000 |

  The amplitude at omega0 is Q (to 2e-8 relative) and the lag there is 90 degrees for each Q. The mean power is largest at omega0 for every Q. It is half of the peak at sqrt(omega0^2 + gamma^2/4) -+ gamma/2, so the width is exactly gamma = omega0/Q. At these two points the lag is 45 and 135 degrees. The peak of the amplitude is below omega0 and comes nearer to it as Q grows.
- The three regions for Q = 5: at 0.5 omega0 the amplitude is 1.3216 with a lag of 7.6 degrees, at omega0 it is 5 with 90 degrees, and at 2 omega0 it is 0.3304 with 172.4 degrees. RK4 stays on the steady motion to 4e-10 over 3 periods.
- The start at resonance, Q = 10: the turning points reach 1 - 1/e of the steady amplitude at 3.191 s, against 2Q/omega0 = 3.183 s. The turning points are a little off the envelope, so the two do not agree exactly. x agrees with the exact start to 1.5e-7 of the steady amplitude.
- The start near resonance, Q = 30 at 0.9 omega0: the beat period 2 pi/|omega - omega_d| is 10.014 s. The steady amplitude is 5.199, and the largest |x| in the run is 8.343, 1.6 times as large. x agrees with the exact start to 1.3e-6.
- The transmission X/Y is 1 at omega = sqrt(2) omega0 for each Q (computed: 1 to 1.2e-8). It is Q sqrt(1 + 1/Q^2) at omega0: 1.414 for Q = 1 and 10.05 for Q = 10. Above sqrt(2) omega0 the ratio is less than 1, and more damping makes it larger: at 2 omega0 it is 0.620 for Q = 1 and 0.339 for Q = 10, and at 3 omega0 it is 0.370 and 0.130. The curves agree with the formula to 8e-8.

## Tests

- The formulas: the peak of the amplitude and its value by a fine scan, half of the peak power at the two points, the width omega0/Q, the lags 45, 90 and 135 degrees, and the amplitude Q at omega0, for Q = 1, 2, 5 and 30.
- The exact motion starts at x0 and v0 and solves the equation (finite differences).
- RK4 from rest agrees with the exact start to 1e-6 Q for Q = 10 at omega0, Q = 30 at 0.9 omega0 and Q = 2 at 2.5 omega0.
- The steady amplitude, lag and power from the projection agree with the formulas to 1e-6 for Q = 2, 10 and 30 at seven frequencies from 0.2 to 3 omega0.
- The width of the computed power curve is omega0/Q to 1e-5, and the computed peak of the amplitude is at omega0 sqrt(1 - 1/(2 Q^2)) to 1e-3, for Q = 2, 10 and 30.
- The transmission is 1 at sqrt(2) omega0 to 1e-6 for Q = 1 and 5.
- The command writes the files and refuses a Q at or below 1/sqrt(2), fewer than 20 steps and a bad list.
