---
title: Summary
---

- The junction rule and the loop rule give linear equations in the currents of a circuit. With one loop current for each loop, the junction rule holds by itself, and each loop gives one equation. This is the loop current method.
- A linear system is $\mathsf{A}\mathbf{x} = \mathbf{b}$, with the matrix $\mathsf{A}$ of the numbers in front of the unknowns. For a circuit, $A_{kk}$ is the sum of the resistances round loop $k$, and $A_{jk}$ is minus the resistance that loops $j$ and $k$ share. The matrix is symmetric.
- Two loops with \qty{1.0}{kΩ}, \qty{2.0}{kΩ} and \qty{3.0}{kΩ}, a battery of \qty{9.0}{V} and a cell of \qty{1.5}{V} have the loop currents \qty{3.68}{mA} and \qty{1.91}{mA}. Each equation of two unknowns is a line, and the answer is the point where the lines cross.
- Gaussian elimination adds multiples of a pivot row to the rows below it, until the matrix is triangular. Then back substitution gives the unknowns from the last row up. The ladder of three loops gives the pivots 4, 4 and 5, and the loop currents \qty{2.93}{mA}, \qty{1.35}{mA} and \qty{0.45}{mA}.
- Check an answer by its residual $\mathbf{b} - \mathsf{A}\mathbf{x}$, with the first matrix. A program swaps rows to take the largest pivot of each column, partial pivoting. For $n$ unknowns elimination needs about $n^3/3$ multiplications.
- A matrix is a map: $\mathsf{A}\mathbf{x}$ is a combination of the columns of $\mathsf{A}$, and the columns are the images of the axes. The product $\mathsf{A}\mathsf{B}$ means "first $\mathsf{B}$, then $\mathsf{A}$", and in general $\mathsf{A}\mathsf{B}$ is not $\mathsf{B}\mathsf{A}$.
- A rotation has $\mathsf{R}^\mathsf{T}\mathsf{R} = \mathsf{I}$, so it keeps lengths and angles, and its inverse is its transpose. A turn by $30^\circ$ sends $(3.0, 4.0)$ to $(0.598, 4.964)$, of the length 5 again. In space the order of two turns matters.
- The determinant is the factor by which a map changes areas or volumes, with a minus sign for a flip. In two dimensions $\det \mathsf{A} = ad - bc$. The determinant of a product is the product of the determinants, and the determinant is the product of the pivots.
- A square system has one answer exactly when $\det \mathsf{A}$ is not zero. Cramer's rule gives each unknown as a ratio of two determinants, but elimination is faster for more than three unknowns.
- A truss gives one balance of forces in $x$ and in $y$ at each joint. The truss of three bars with a load of \qty{10}{kN} has the bar forces \qty{-9.01}{kN}, \qty{-5.59}{kN} and \qty{5.00}{kN}. A determinant of zero means a mechanism that cannot carry a load.
- The line of least squares solves the normal equations $\mathsf{X}^\mathsf{T}\mathsf{X}\,\mathbf{p} = \mathsf{X}^\mathsf{T}\mathbf{y}$. The carbon dioxide at Mauna Loa from 1990 to 2020 gives a slope of \qty{2.01}{µmol/mol} per year, and the curve in the residuals shows that the rise gets faster.
- The condition number $\kappa = \sigma_\mathrm{max}/\sigma_\mathrm{min}$ bounds how much a relative error of the data grows in the answer. Two lines that are nearly parallel give $\kappa = 402$, and a change of 1 percent in the data moves the answer by 201 percent. A small residual does not show a good answer. Take the middle of the data as the zero of a fit.
- In @lab:mtx-network the simulated readings of a multimeter agree with the system of the opening network to 0.6 percent, when the system has the measured resistances and the battery under load. With the marked values, the current in $R_8$, the difference of two loop currents of about \qty{4.6}{mA}, is off by 10 percent.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{E}$ | the voltage of a battery | @sec:mtx-circuits |
| $I_k$ | the loop current of loop $k$ | @sec:mtx-circuits |
| $\mathsf{A}$ | a matrix | @sec:mtx-circuits |
| $A_{ij}$ | the entry of $\mathsf{A}$ in the row $i$ and the column $j$ | @sec:mtx-circuits |
| $\mathbf{x}$ | the column of the unknowns | @sec:mtx-circuits |
| $\mathbf{b}$ | the column of the data | @sec:mtx-circuits |
| $\mathbf{r}$ | the residual, $\mathbf{b} - \mathsf{A}\mathbf{x}$ | @sec:mtx-elimination |
| $\mathbf{a}_j$ | the column $j$ of a matrix | @sec:mtx-matrices |
| $\mathsf{R}(\theta)$ | the rotation by the angle $\theta$ | @sec:mtx-matrices |
| $\mathsf{A}^\mathsf{T}$ | the transpose of $\mathsf{A}$ | @sec:mtx-matrices |
| $\mathsf{I}$ | the identity matrix | @sec:mtx-matrices |
| $\mathsf{A}^{-1}$ | the inverse of $\mathsf{A}$ | @sec:mtx-matrices |
| $\det \mathsf{A}$ | the determinant of $\mathsf{A}$ | @sec:mtx-determinant |
| $T$ | the force of a bar, positive for tension | @sec:mtx-structures |
| $\mathsf{X}$ | the matrix of a fit, with the rows $(1, x_i)$ | @sec:mtx-structures |
| $\sigma_\mathrm{max}$ | the largest stretch of a matrix | @sec:mtx-ill-conditioned |
| $\sigma_\mathrm{min}$ | the smallest stretch of a matrix | @sec:mtx-ill-conditioned |
| $\kappa$ | the condition number | @sec:mtx-ill-conditioned |
