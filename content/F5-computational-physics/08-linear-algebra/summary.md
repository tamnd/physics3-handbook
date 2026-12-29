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
| $\mathsf{H}$ | the Hilbert matrix, with the entries $1/(i + j - 1)$ | @sec:lin-condition |
