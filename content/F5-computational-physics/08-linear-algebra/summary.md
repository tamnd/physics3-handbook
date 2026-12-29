---
title: Summary
---

- The IEEE 14-bus case is a part of the Midwestern US grid of February 1962, kept as a test case. It has 14 buses and 20 connections, 17 lines and 3 transformers. Two generators make 272.4 MW, the loads take 259.0 MW, and 13.4 MW are lost in the lines.
- The DC model @eq:lin-dc-flow takes the flow on a line from the difference of the angles at its ends. It leaves out the losses, the sizes of the voltages and the reactive power. The balance at each bus @eq:lin-balance gives a linear system $\mathsf{B}\boldsymbol{\theta} = \mathbf{P}$.
- With all 14 buses, $\mathsf{B}$ is singular: each row sums to 0, since only differences of angle carry power. Fixing $\theta_1 = 0$ leaves 13 equations with one solution, as choosing a ground does in a circuit.
- Against the AC solution in the case file, 15 of the 20 DC flows agree within 1 MW and all within 9 MW. The root mean square of the differences is 2.4 MW. The largest gap, 9.0 MW on line 1-2, comes from the losses that the model leaves out.
- A zero pivot stops elimination even when the system has one solution. A tiny pivot is worse. With three digits, @eq:lin-tiny-pivot gives $x = 0$ instead of 1 without a swap, and both unknowns right with one.
- Partial pivoting swaps the largest entry of the column into the pivot place, so every multiplier has $\lvert l_{ik} \rvert \le 1$. The entries can then grow at most $2^{N-1}$ times, and in practice they grow little. A diagonally dominant matrix, like $\mathsf{B}$ of the grid, needs no swaps.
- Elimination takes $2N^3/3$ operations @eq:lin-cost, and back substitution $N^2$. On one core of a server, the fit for $N \ge 400$ has the slope 3.1. Small sizes are left out, since fixed costs and the cache distort them. The rate falls from 1.4 to 0.9 billion operations a second as the matrix outgrows the cache.
- A matrix of size 1600 takes 2.9 s, against 2.5 s predicted from $N = 800$. A dense solve of the European test case of 13,659 buses would take about 1900 s.
- $\mathsf{B}$ of the grid has 49 nonzero entries of 169. Elimination in the order of the bus numbers fills in 44 zeros. An order that takes the buses with the fewest neighbours first fills in 8.
- Elimination keeps its multipliers in $\mathsf{L}$ and leaves $\mathsf{U}$, so $\mathsf{P}\mathsf{A} = \mathsf{L}\mathsf{U}$ @eq:lin-plu. The factors cost $2N^3/3$ once, and each right side then costs $2N^2$, in a forward and a back substitution. The inverse costs three times as much as the factors and is less accurate.
- One factoring of the grid's $\mathsf{B}$ and 13 solves give the share of an extra megawatt at each bus that lines 1-2 and 1-5 carry. At bus 2 line 1-2 takes 84 percent. Even at bus 5, at the end of line 1-5, it takes 61 percent, because the paths through bus 2 are easier.
- A ladder of resistors gives the tridiagonal system @eq:lin-ladder. Its elimination fills in nothing and needs no swaps, about $8N$ operations. Its input resistance tends to $R(1 + \sqrt 5)/2$, @eq:lin-ladder-limit, within 8 digits after 10 rungs. A million rungs take 0.02 s, where a dense solve would take some 20 years.
- A small residual does not mean a small error. For the nearly parallel lines of Volume F3 the wrong answer $(2, 0)$ leaves the residual $(0, 0.01)$ and the error 1.
- With the norms @eq:lin-norm, the relative change of the answer is at most $\kappa_\infty = \lVert\mathsf{A}\rVert_\infty\lVert\mathsf{A}^{-1}\rVert_\infty$ times that of the data, @eq:lin-cond. For the nearly parallel lines $\kappa_\infty = 404.01$.
- Elimination with partial pivoting is backward stable: it solves exactly a system within a few rounding errors of the posed one. So the relative error is at most about $\kappa\,\epsilon_\mathrm{m}$, @eq:lin-digits, and $\log_{10}\kappa$ is an upper estimate of the digits lost, not the loss each time.
- For Hilbert matrices of size 2 to 13 the loss stays 0.6 to 2.2 digits below $\log_{10}\kappa_\infty$. At size 12 it reaches 15.6 digits, and at size 13 the error is larger than the answer, while the residual stays near $10^{-16}$.
- The reduced grid matrix has $\kappa_\infty = 180$ and loses about 1 digit in the solve. Moving every reactance within its printed rounding moves no flow by more than 0.004 MW. The bound allows the angles to move by 11 percent of the largest angle, which would be 16 MW on line 1-2. The 9 MW of the DC model is the error that matters.
- With all 14 buses, elimination of $\mathsf{B}$ in float64 ends on the pivot $9.8 \times 10^{-15}$ instead of 0, raises no error, and gives $\kappa \approx 10^{17}$, above $1/\epsilon_\mathrm{m}$. A program must check $\kappa$, not only look for a zero pivot.
- Two lines with an error band each cross in a patch. It is small when they cross at a wide angle, and long and thin when they are nearly parallel, where $\kappa$ is large.

- The FIRAS spectrum of the cosmic microwave background has 43 points from 2.27 to 21.33 per cm. A black body fits it with one number, $T = 2.725$ K, and $\chi^2 = 45.1$ for 42 degrees of freedom.
- A fit with more equations than unknowns asks for the $\mathbf{c}$ that makes $\lVert\mathsf{A}\mathbf{c} - \mathbf{y}\rVert$ smallest. With each row divided by its $\sigma_i$, the squared length is the chi-square @eq:lin-chi2.
- The normal equations @eq:lin-normal square the condition number, @eq:lin-kappa-square. In Läuchli's matrix with $\delta = 10^{-8}$, $1 + \delta^2$ rounds to 1, and $\mathsf{A}^\mathsf{T}\mathsf{A}$ is singular before the solve begins.
- Householder reflections @eq:lin-householder keep every length and turn $\mathsf{A}$ into $\mathsf{R}$ with $\kappa(\mathsf{R}) = \kappa(\mathsf{A})$. The smallest chi-square is $\lVert\mathbf{y}_2\rVert^2$, @eq:lin-qr-split. QR costs about twice as much as the normal equations for a tall matrix.
- In the powers of $\nu$, $\kappa(\mathsf{R})$ grows about 40 times with each degree, to $2.6 \times 10^{18}$ at degree 12. There the normal equations give $\chi^2 = 44.05$ instead of 39.87. The gap of 4.2 is larger than the 3.84 that marks a real term.
- The chi-square is flat near its lowest point: an error $\boldsymbol{\delta}$ of the coefficients raises it by $\lVert\mathsf{A}\boldsymbol{\delta}\rVert^2$. So up to degree 10 both methods give the exact chi-square, though the normal equations have lost 13 digits of the coefficients. QR gives the exact chi-square at every degree.
- In the powers of $x = (\nu - 11.80)/9.53$, $\kappa(\mathsf{R})$ at degree 12 is $4.2 \times 10^4$. QR loses about $\log_{10}\kappa$ digits of the coefficients, and the normal equations about twice as many: 6.1 and 11.3 at degree 16. In the powers of $\nu$ the losses follow the $\kappa$ of the matrix with columns of equal length.
- A carbon atom in silicon gives a line at 607 per cm, above the highest vibration of the crystal, 520.2 per cm. It is a local mode. In a chain with one light atom of mass ratio $\mu$, the shifts fall by $z = \mu/(2 - \mu)$ from atom to atom, and $\lambda_\mathrm{L} = 4/(\mu(2 - \mu))$, @eq:lin-local. For carbon-12 that is 635 per cm, 5 percent high, with the isotopes in the right order.
- The power method multiplies by $\mathsf{A}$ again and again. The Rayleigh quotient errs by $\varepsilon^2$ times the gap @eq:lin-rayleigh. So its error shrinks by $(\lambda_2/\lambda_1)^2$ a step. That factor is 0.45 with carbon, where the method takes 47 steps. In the pure chain it is 0.9986, and the method takes 13 839 steps.
- A test of the change per step stops with an error $1/(1 - r)$ times the change. In the pure chain that is 700 times, $3.0 \times 10^{-11}$ against a tolerance of $4 \times 10^{-14}$. The residual $\lVert\mathsf{A}\mathbf{x} - \rho\mathbf{x}\rVert$ bounds the error of a symmetric matrix at any speed.
- Inverse iteration factors $\mathsf{A} - s\mathsf{I}$ once and finds the eigenvalue nearest the shift $s$. The shift 0 finds the slowest mode, $\lambda = 0.000959$, in 9 steps, and the shift 6 the local mode in 7, with the ratio 0.024.
- Jacobi's rotations find every mode: those of the pure chain to $10^{-13}$ in 11 sweeps. With carbon the second eigenvalue is $\lambda_{100}$ of the pure chain, since the even modes have a node at the carbon atom. A sweep costs about $9N^3$, so Jacobi is slower than the library method by tridiagonal form and QR.
- In the lab, the balances of current at three nodes give @eq:lin-network, a symmetric and diagonally dominant matrix with $\kappa_\infty = 4.5$. The solve loses less than one digit, so every difference comes from the inputs or the model.
- The differences are worked out before the network is built. Resistors of 5 % may move the voltages by up to 53 to 76 mV. Resistances read to 0.1 % move them by 1.0 to 1.5 mV. A meter of 10 MΩ loads the nodes by less than 0.2 mV. Scale errors of the meter cancel in the voltages. An ammeter of 10 Ω lowers the current by 0.3 %.
- With the simulated readings, the predictions from the nominal resistances miss by up to 8.6 mV. Those from the measured resistances miss by at most 0.9 mV. The current reads 1.078 mA against 1.080 mA predicted with the burden. The 0.2 % left is the scale errors of three ranges of the meter.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\theta_i$ | the phase angle of the voltage at bus $i$, in radians | @sec:lin-elimination |
| $x_{ij}$ | the reactance of the line from bus $i$ to bus $j$, in per-unit | @sec:lin-elimination |
| $P_{ij}$ | the real power from bus $i$ to bus $j$, in per-unit | @sec:lin-elimination |
| $P_i$ | the net power into bus $i$, generation minus load | @sec:lin-elimination |
| $\mathsf{B}$ | the matrix of the DC model, with $\sum_j 1/x_{ij}$ on the diagonal | @sec:lin-elimination |
| $N$ | the number of unknowns | @sec:lin-elimination |
| $l_{ik}$ | the multiplier that clears entry $(i, k)$ | @sec:lin-elimination |
| $\mathsf{L}$ | the lower triangular factor, with 1 on its diagonal | @sec:lin-lu |
| $\mathsf{U}$ | the upper triangular factor | @sec:lin-lu |
| $\mathsf{P}$ | the permutation matrix of the row swaps | @sec:lin-lu |
| $v_i$ | the voltage of node $i$ of the ladder, for a source of 1 V | @sec:lin-lu |
| $R_\mathrm{in}$ | the input resistance of the ladder | @sec:lin-lu |
| $\lVert\mathbf{x}\rVert_\infty$ | the largest size of a part of $\mathbf{x}$ | @sec:lin-condition |
| $\lVert\mathsf{A}\rVert_\infty$ | the largest row sum of sizes of $\mathsf{A}$ | @sec:lin-condition |
| $\kappa_\infty$ | the condition number $\lVert\mathsf{A}\rVert_\infty\lVert\mathsf{A}^{-1}\rVert_\infty$ | @sec:lin-condition |
| $\epsilon_\mathrm{m}$ | the machine epsilon of float64, $2^{-52}$ | @sec:lin-condition |
| $\mathsf{H}$ | the Hilbert matrix, with the entries $1/(i + j - 1)$; in @sec:lin-least-squares, a Householder reflection | @sec:lin-condition |
| $\nu$ | the wavenumber of a point of the spectrum, per cm | @sec:lin-least-squares |
| $\sigma_i$ | the standard uncertainty of point $i$ | @sec:lin-least-squares |
| $\mathbf{c}$ | the coefficients of the fitted polynomial | @sec:lin-least-squares |
| $\chi^2$ | the weighted sum of the squared residuals of a fit | @sec:lin-least-squares |
| $\mathsf{Q}$ | the orthogonal factor of QR, the product of the reflections | @sec:lin-least-squares |
| $\mathsf{R}$ | the upper triangular factor of QR | @sec:lin-least-squares |
| $x$ | the shifted and scaled variable $(\nu - 11.80)/9.53$ | @sec:lin-least-squares |
| $\mu$ | the mass of the light atom over the mass of silicon | @sec:lin-eigen |
| $\lambda$ | an eigenvalue, the square of a frequency in units of $k/M$ | @sec:lin-eigen |
| $u_n$ | the shift of atom $n$ in a mode | @sec:lin-eigen |
| $z$ | the factor by which the shifts of the local mode fall from atom to atom | @sec:lin-eigen |
| $\rho$ | the Rayleigh quotient, the estimate of an eigenvalue | @sec:lin-eigen |
| $s$ | the shift of inverse iteration | @sec:lin-eigen |
| $G$ | the conductance $1/R$ of a resistor | @sec:lin-network-lab |
| $V_k$ | the voltage of node $k$ of the lab against g, for $k$ = a, b, c, d | @sec:lin-network-lab |
| $R_\mathrm{m}$ | the input resistance of a voltmeter | @sec:lin-network-lab |
