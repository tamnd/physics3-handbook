---
title: Exercises
---

## Shared errors and covariance

::: exercise exr:cov-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) For the two lengths on one tape of @ex:cov-tape, compare the standard uncertainty of their difference with the value for independent lengths. (b) Find $u_\mathrm{r}$ of the ratio of two masses on one kitchen scale whose calibration is within 1 percent, if the display adds nothing. (c) Name one model in which a correlation makes the result more certain and one in which it makes it less certain.
:::

::: exercise exr:cov-paired {level=1 kind=computation}
Two channels of a data logger read two voltages at the same five moments, and both pick up the noise of one power supply (@fig:cov-exr-paired). The readings, in volts, are $q$: 1.02, 1.05, 0.99, 1.04, 1.00 and $w$: 2.01, 2.06, 1.97, 2.05, 1.99. (a) Find $s(q)$, $s(w)$, $s(q, w)$ and $r$. (b) Find $u(\bar{q})$, $u(\bar{w})$ and $u(\bar{q}, \bar{w})$. (c) Find $\bar{w} - \bar{q}$ and its standard uncertainty with the covariance and without it. (d) Check (c) from the five differences $w_k - q_k$.
:::

::: figure fig:cov-exr-paired {fig=f2-07-exr-paired width=0.8}
The five pairs of readings of @exr:cov-paired. The reading $w$ against the reading $q$, in volts, one dot for each moment. The dots lie close to a rising line.
:::

::: exercise exr:cov-resistors {level=1 kind=computation}
One multimeter reads two resistors as $R_1 = \qty{100.00}{\Omega}$ and $R_2 = \qty{220.00}{\Omega}$ (@fig:cov-exr-resistors). Its calibration factor has $u_\mathrm{r}(K) = 0.1$ percent, the same for both, and its display of $\qty{0.01}{\Omega}$ adds a rectangle of half-width $\qty{0.005}{\Omega}$ to each reading. (a) Find $u(R_1)$, $u(R_2)$, $u(R_1, R_2)$ and $r$. (b) Find $u$ of the series resistance $R_1 + R_2$, with the covariance and without it. (c) Find $u_\mathrm{r}$ of the ratio $R_2/R_1$, with and without it.
:::

::: figure fig:cov-exr-resistors {fig=f2-07-exr-resistors width=0.8}
The two resistors of @exr:cov-resistors, $R_1$ and $R_2$, each read in turn by the same multimeter, whose leads go to one resistor at a time.
:::

::: exercise exr:cov-bounds {level=2 kind=derivation}
Two estimates have the same standard uncertainty $u$ and the correlation coefficient $r$. (a) Show that their difference has the standard uncertainty $u\sqrt{2(1 - r)}$ and their sum $u\sqrt{2(1 + r)}$. (b) For what $r$ is the difference known as well as each estimate? (c) For what $r$ is the mean of the two known no better than each estimate? (d) Two lengths on one tape have $r = 0.99$. By what factor is their difference known better than for independent lengths?
:::

::: exercise exr:cov-not-a-matrix {level=2 kind=computation}
A report gives three estimates, each with the standard uncertainty 1, and the correlation coefficients $r_{12} = 0.9$, $r_{13} = -0.9$ and $r_{23} = 0.9$ (@fig:cov-exr-matrix). (a) Check that each $\lvert r \rvert \le 1$. (b) Find $\mathbf{c}^\mathsf{T} \mathsf{V}\, \mathbf{c}$ for $\mathbf{c} = (1, -1, 1)$. (c) What does the sign of (b) say about the report? (d) Why can the three correlations not all be as large as 0.9 in size with these signs?
:::

::: figure fig:cov-exr-matrix {fig=f2-07-exr-matrix width=0.7}
The matrix of correlation coefficients of @exr:cov-not-a-matrix as a grid of three by three cells. It holds 1 on the diagonal, 0.9 for the pairs (1, 2) and (2, 3), and $-0.9$ for the pair (1, 3). Positive cells are shaded dark and negative cells light.
:::

## The law with covariance

::: exercise exr:cov-rectangle {level=1 kind=computation}
A table top is read with one tape as $a = \qty{0.600}{m}$ by $b = \qty{0.400}{m}$ (@fig:cov-exr-rectangle). The scale factor of the tape has $u(k) = 0.001$, and each reading adds an independent $u = \qty{0.3}{mm}$. (a) Find $u(a)$, $u(b)$, $u(a, b)$ and $r$. (b) Find $u$ of the perimeter $2(a + b)$ with the covariance and without it. (c) Find $u$ of the area $ab$ with the covariance and without it. (d) Does the shared scale factor help or hurt each result?
:::

::: figure fig:cov-exr-rectangle {fig=f2-07-exr-rectangle width=0.8}
The table top of @exr:cov-rectangle: a rectangle with the sides $a$ and $b$ marked. The same tape is drawn along each side, where it is laid in turn.
:::

::: exercise exr:cov-tare {level=2 kind=computation}
A balance reads an empty dish as $z = \qty{85.20}{g}$, the dish with sample A as $\qty{135.64}{g}$, and the dish with sample B as $\qty{120.07}{g}$ (@fig:cov-exr-tare). Each reading has an independent $u = \qty{0.02}{g}$. (a) Find $m_\mathrm{A}$, $m_\mathrm{B}$, their standard uncertainties, $u(m_\mathrm{A}, m_\mathrm{B})$ and $r$. (b) Find $u$ of $m_\mathrm{A} - m_\mathrm{B}$ and of $m_\mathrm{A} + m_\mathrm{B}$. (c) Find $u_\mathrm{r}$ of $m_\mathrm{A}/m_\mathrm{B}$ with the covariance and without it. (d) Why does $z$ cancel in the difference but not in the ratio?
:::

::: figure fig:cov-exr-tare {fig=f2-07-exr-tare width=0.8}
The three readings of @exr:cov-tare: the empty dish on a balance, the dish with sample A, and the dish with sample B, each with its reading.
:::

::: exercise exr:cov-three-lengths {level=2 kind=computation}
Three shelves of 0.500 m, 0.300 m and 0.200 m are read with one tape, with $u(k) = 0.001$ and $u = \qty{0.2}{mm}$ for each reading. (a) Write the uncertainty matrix of the three lengths in mm². (b) Find $u$ of their total length by @eq:cov-matrix-law, and the value for independent lengths. (c) Compare with one reading of the total length, 1.000 m, on the same tape.
:::

::: exercise exr:cov-tree-heights {level=2 kind=computation}
In the lab of @sec:prp-height-lab, the heights at 8 m and 15 m were $\qty{16.803}{m}$ and $\qty{16.595}{m}$, with $u_\mathrm{c} = \qty{0.169}{m}$ and $\qty{0.143}{m}$ (@fig:cov-exr-tree). Both use the same eye height, $u(h_\mathrm{e}) = \qty{0.02}{m}$, and the same zero of the inclination, $u = 0.3^\circ/\sqrt{3}$. The coefficients of the angle are $c_\theta = \qty{37.271}{m/rad}$ at 8 m and $\qty{30.190}{m/rad}$ at 15 m. (a) Find the covariance of the two heights and their $r$. (b) Find $u$ of the mean of the two heights, with the covariance and without it. (c) Which of the two shared inputs gives most of the covariance?
:::

::: figure fig:cov-exr-tree {fig=f2-07-exr-tree width=0.9}
The tree of @exr:cov-tree-heights sighted from 8 m and from 15 m. Both lines of sight start at the same eye height $h_\mathrm{e}$, and both angles are read from the same phone with the same zero.
:::

## Ratios, constants and the lab

::: exercise exr:cov-codata-ratio {level=2 kind=data}
Use `codata-correlations` (the table is in `data/F2/codata-correlations/extract/`). (a) $m_\mathrm{n}$ and $m_\mathrm{p}$ have $u_\mathrm{r} = 5.075 \times 10^{-10}$ and $3.109 \times 10^{-10}$, with $r = 0.61281$. Find $u_\mathrm{r}(m_\mathrm{n}/m_\mathrm{p})$ and compare with the published $3.99 \times 10^{-10}$. (b) $m_\mathrm{d}$ and $m_\mathrm{p}$ have $u_\mathrm{r} = 2.991 \times 10^{-10}$ and $3.109 \times 10^{-10}$, with $r = 0.99991$. Find $u_\mathrm{r}(m_\mathrm{d}/m_\mathrm{p})$ by the same formula and compare with the published $4.20 \times 10^{-12}$. (c) Explain the difference between (a) and (b).
:::

::: exercise exr:cov-lab-result {level=1 kind=computation}
Use the simulated result of the lab, $\rho = 7.2555$ g/cm³. The terms of @sec:cov-coin-lab in percent squared are 0.08667 for the mass, 0.01384 for $D$, 0.00856 for $H$ and 0.01289 for the cross term. (a) Find $u_\mathrm{c}(\rho)$ with and without the cross term. (b) A better scale makes the mass term 0.00500. Find $u_\mathrm{r}(\rho)$ with and without the cross term, and the increase in percent. (c) Why does the covariance matter more with the better scale?
:::

::: exercise exr:cov-lab-own {level=2 kind=context}
Do the lab of @sec:cov-coin-lab with ten coins of your own. (a) Give your readings and your budget, with and without the covariance of $D$ and $H$. (b) Look up the alloy of your coin and compare your density with it. (c) Read the thickness of one coin at its rim and at the middle of a face, and use the difference to estimate the air in the stack.
:::

::: exercise exr:cov-var-derive {level=3 kind=derivation}
Let $X$ and $Y$ be random variables with the variances $\sigma_X^2$ and $\sigma_Y^2$ and the covariance $\operatorname{Cov}(X, Y)$. (a) Derive $\operatorname{Var}(aX + bY) = a^2\sigma_X^2 + b^2\sigma_Y^2 + 2ab\operatorname{Cov}(X, Y)$ from the definition of the variance. (b) Apply (a) to $X/\sigma_X \pm Y/\sigma_Y$, and show that $\lvert r \rvert \le 1$. (c) When is $r = 1$ exactly?
:::

::: exercise exr:cov-three-negative {level=3 kind=derivation}
Show that three estimates cannot all have the same correlation coefficient $r$ with one another if $r < -1/2$. Then find the smallest common $r$ that $N$ estimates can share.
:::
