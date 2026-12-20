# rails

A metal rod of mass m slides without friction on two rails a distance L apart, in a uniform field B at a right angle to the plane of the rails. The rails are joined at one end through a resistor R, and in two of the cases also through a battery of emf E0 or with a constant push F on the rod. The current is I = (E0 - B L v)/R and the field pushes the rod with the force B L I, so

m dv/dt = F + (B L/R)(E0 - B L v).

The program integrates this equation by the classical fourth-order Runge-Kutta method (RK4), together with the heat in the resistor (the integral of I^2 R), the work of the push (the integral of F v), the energy from the battery (the integral of E0 I) and the charge (the integral of I). At each step it checks the energy: K + heat - K0 - work - battery must be zero. It compares each run with the exact solution v = v_t + (v0 - v_t) e^{-t/tau}, with tau = m R/(B^2 L^2) and the terminal speed v_t = F R/(B^2 L^2) + E0/(B L). It is the Go program that the E1 plan asks for in Problem 10.17 of Chapter 10 (Faraday's law), for the rod of the worked example `ex:far-rails`.

The program can also turn the sign of Faraday's law round, so that I = (E0 + B L v)/R. Then the force on the rod points along its motion, and the energy check fails.

The default rod is the rod of the worked example: m = 0.10 kg, B = 0.50 T, L = 0.20 m and R = 0.50 Ohm, so tau = 5.0 s.

## Run

```sh
cd sims
go run ./E1/rails -out E1/rails/out
```

Flags: `-m`, `-b`, `-l` and `-r` (the rod, 0.10 kg, 0.50 T, 0.20 m and 0.50 Ohm), `-v0` (the speed at the start of the coast, 2.0 m/s), `-push` (the constant push from rest, 0.040 N), `-emf` (the battery that drives the rod from rest, 0.20 V), `-steps` (the RK4 steps in each tau, 1000), `-end` (the end of the coast, the push and the motor, 6 tau), `-wrong-end` (the end of the run with the wrong sign, 2 tau), `-every` (keep one point in this many steps, 10) and `-out` (the output folder).

## Output

- `coast.csv`: the rod coasts from 2.0 m/s with no push and no battery.
- `wrong.csv`: the same rod with the other sign in Faraday's law, for 10 s.
- `push.csv`: the rod pushed from rest by 0.040 N.
- `motor.csv`: the rod driven from rest by a battery of 0.20 V in series with R (a simple electric motor, the exercise `exr:far-rail-battery`).
- Each of these four files has the columns t, x, v, the exact v, I, K, the heat, the exact heat, the work of the push, the energy from the battery, the charge and the imbalance K + heat - K0 - work - battery.
- `steps.csv`: the error of the speed and the imbalance of the coast at t = 2 tau against the steps in each tau, for RK4 and for Euler's method.
- `summary.json`: all the numbers below.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above:

- The coast: the speed agrees with 2.0 e^{-t/tau} m/s to 1e-14 m/s. After tau = 5.0 s it is 1/e of v0 (0.367879). After 6 tau = 30 s the rod has moved 9.975 m of the 10 m (v0 tau) that it moves in all, and the heat in the resistor is 0.199999 J of the kinetic energy K0 = 0.20 J at the start. The imbalance stays below 5e-15 J at each step: the heat is the kinetic energy that the rod has lost.
- The wrong sign: the speed grows as v0 e^{t/tau}, to 14.778 m/s (e^2 x 2.0 m/s) after 10 s. The kinetic energy is then 10.92 J and the heat 10.72 J. K - heat stays at K0 = 0.20 J, so K + heat - K0 is 21.44 J of energy that nothing has supplied.
- The push of 0.040 N from rest: the speed tends to the terminal speed F R/(B^2 L^2) = 2.0 m/s, and reaches 1.995 m/s after 30 s. Then the push does work at 0.0798 W and the resistor gets 0.0796 W; in the steady state both are F v_t = 0.080 W, as in the worked example. Over the 30 s the push does 2.001 J of work: 0.199 J is in the kinetic energy of the rod and 1.802 J is heat. The imbalance stays below 2e-14 J.
- The motor with 0.20 V from rest: the speed tends to E0/(B L) = 2.0 m/s. After 30 s the battery has sent 1.995 C round and given 0.399 J. The rod has 0.199 J of kinetic energy and the resistor 0.200 J of heat, so heat/battery = 0.5012, which tends to 1/2: the battery gives m v_t^2 in all, half to the rod and half to the resistor, whatever R is. B L q = m v at each moment (to round-off), because the impulse of the force B L I is B L q.
- The step: the error of RK4 falls as h^4 (order 4.003) and the error of Euler's method as h (order 1.001). With 10 steps in each tau, the imbalance at 2 tau is 4.4e-7 J with RK4 and 1.0e-2 J with Euler's method, 5 per cent of K0.

## Tests

- The exact solution solves the equations (central differences of x, v, the heat, the work, the energy from the battery and the charge), for the coast, the wrong sign, the push and the motor.
- The coast: tau = 5 s, the speed against v0 e^{-t/tau} to 1e-12, the imbalance below 1e-12 J at each step, the distance v0 tau and the heat K0 after 12 tau.
- The wrong sign: v = v0 e^2 after 2 tau, K - heat = K0, and the imbalance is twice the heat.
- The push and the motor: the terminal speeds, the push power equal to I^2 R in the steady state, B L q = m v, the heat half of the energy from the battery, and the imbalance below 1e-11 J.
- The order of RK4 (4) and of Euler's method (1), and an Euler imbalance more than 1000 times that of RK4 with 10 steps in each tau.
- The command writes the files and refuses a zero resistance, fewer than 10 steps and a negative emf.
