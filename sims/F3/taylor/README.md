# taylor

The partial sums of the Taylor series about 0 of sin x, cos x, e^x, (1 + x)^p and ln(1 + x), against the exact functions and the bound of Lagrange on the remainder, and the period of a pendulum at any amplitude. It is the simulation `taylor` of F3, Chapter 2 (docs/plan/volumes/F3.md).

Each term of a series comes from the one before: x^k/k! by the factor x/k, the binomial coefficient C(p, k) x^k by (p - k + 1) x/k, and (-1)^(k+1) x^k/k for ln(1 + x). The bound is M |x|^(n+1)/(n + 1)!, with M the largest size of the derivative of order n + 1 between 0 and x (eq:ser-remainder-bound). The ratio T/T0 of the period of a pendulum to the period of small swings comes four ways: by the arithmetic-geometric mean, 1/AGM(1, cos(theta0/2)) (eq:ser-period-agm); by the midpoint rule on the integral of eq:ser-period-integral; by the first turning point of RK4 on d^2 theta/dt^2 = -(2 pi)^2 sin theta, with the time in units of T0; and by the series in kappa = sin(theta0/2) and in theta0 (eq:ser-period-kappa and eq:ser-period-series).

The model is in the package `model/`, with its tests; `main.go` is the command. The WebAssembly bundle of F3, `sims/web/F3`, runs the same package in the moving figures of the site (docs/plan/52-webassembly.md).

## Run

```sh
cd sims
go run ./F3/taylor -out F3/taylor/out
```

Flags: `-points` (the points of the midpoint rule, 8), `-h` (the step of RK4 in units of T0, 0.001) and `-out` (the output folder).

## Output

- `sums.csv`: the partial sums of the text, for each function, power `p`, point `x` and order: the sum, the exact value, the error and the bound.
- `period.csv`: T/T0 from 5 to 175 degrees in steps of 5 degrees: exact by the AGM, by the midpoint rule, by RK4, by three terms of the series in kappa, and by the series in theta0 to the order 0 (T = T0), 1, 2 and 3.
- `swing.csv`: theta/theta0 at 10 and 90 degrees by RK4, from 0 to 5 T0, at 501 times.
- `summary.json`: the amplitudes up to which each order of the series in theta0 is good to 0.1 and to 1 percent, the steps of the AGM at 90 degrees, the number of steps at 170 degrees, the reach of the polynomials of sin of the orders 1, 3, 5 and 7, the clock of sec:ser-pendulum, ln 2 by 10 and 1000 terms, and the largest relative errors of the midpoint rule and of RK4.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above.

## Tests

- The error of each partial sum is no larger than the bound, for the five functions, the orders 0 to 30, six powers and x from -1.8 to 3 inside the domain.
- With 200 terms the sums tend to the functions inside the radius of convergence; at x = 1.5 the sums of ln(1 + x) move away from ln 2.5 as the terms grow.
- The numbers of sec:ser-taylor: sqrt(1.02), e^0.1, e^3 with eight terms (1.2 percent low) and with the order 5 (8.4 percent low), ln 1.5 with 15 terms (error 6.5e-7), ln 2 with 10 and 1000 terms, and the reach of sin.
- The numbers of sec:ser-error: the error and the bound of sin 0.5 = 0.5, the table from 5 to 30 degrees, the limits 13.99 and 4.4 degrees of sin x = x, the errors at x = 0.1, cos 0.5 and 0.5^16/16.
- The table of sec:ser-pendulum at 10, 30, 60 and 90 degrees: the AGM, the midpoint rule with 8 points to 1e-9 and RK4 to 1e-10 of the AGM, and the two series.
- The series in kappa grows to 1/AGM(1, cos(theta0/2)) at each amplitude up to 170 degrees, to 1e-8 with 2000 terms.
- The limits 7.2 and 22.8 degrees of T = T0, 42 and 74 with the first correction and 73 and 106 with the second; the steps of the AGM at 90 degrees and five steps at 170 degrees; the example at 30 degrees; the clock, 11.5 s a day.
- At 3.3 T0 the pendulum at 90 degrees has made 2.7958 periods and is 0.4979 of a period behind the one at 10 degrees; the swing of RK4 comes back to its amplitude after one period of the AGM.
- The command writes the four files, with the comment line and the header, and refuses a bad number of points and a bad step.

The limit of each order is the amplitude where the exact period is longer than the series by the fraction tol of the series: for T = T0 that is T/T0 - 1.
