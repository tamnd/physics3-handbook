---
title: Solutions
---

## Check yourself

::: answer chk:cov-ready
1. $\sqrt{0.3^2 + 0.4^2} = 0.5$ for both.
2. $\sqrt{1^2 + 1^2} = 1.41$ percent.
3. The mean is 4, and $s = \sqrt{(4 + 0 + 4)/2} = 2$.
4. $\begin{pmatrix} 1 & 2 \end{pmatrix} \begin{pmatrix} 6 \\ 19 \end{pmatrix} = 44$.
:::

::: answer chk:cov-shared-error
1. (a) and (c) share a cause: the calibration of the scale, and the scale of the ruler. (b) shares none, unless one person times both with one hand.
2. The shared part is $\qty{2000}{mm} \times 0.001 = \qty{2.0}{mm}$, and the independent part is 0.5 mm. Together they give 2.06 mm.
3. The error of $z$: it enters both with the sign $-1$.
:::

::: answer chk:cov-covariance
1. $0.06/(0.2 \times 0.5) = 0.6$.
2. $2.000 \times 3.000 \times 0.001^2\ \mathrm{m^2} = \qty{6e-6}{m^2} = \qty{6}{mm^2}$.
3. No: $r = 3/(1 \times 2) = 1.5$, beyond the bound $\lvert r \rvert \le 1$.
:::

::: answer chk:cov-law
1. $\sqrt{1 + 1 + 1.6} = 1.90$ for the sum and $\sqrt{1 + 1 - 1.6} = 0.63$ for the difference.
2. $2 \times 2 \times (-3)\, u(x_1, x_2) = -12\, u(x_1, x_2)$.
3. A length of 2.000 m: the scale factor gives $\qty{2000}{mm} \times 0.0011547 = \qty{2.309}{mm}$ to the sum, as to one length of 2 m.
:::

::: answer chk:cov-ratio
1. The factor enters $P = K^2 r_V^2/(K r_R)$ with the power $2 - 1 = 1$, so it adds 0.2 percent.
2. For $D/H$ the powers are $1$ and $-1$, so the cross term is negative, and the covariance helps.
3. The display adds an independent error to each reading, and it does not cancel.
:::

::: answer chk:cov-codata
1. $4 \times 10^{-10} \times \sqrt{2(1 - 0.98)} = 8 \times 10^{-11}$.
2. In $\alpha^2 m_\mathrm{e}$ the powers 2 and 1 have the same sign, so the cross term has the sign of $r$, and a negative $r$ takes away. In $m_\mathrm{p}/m_\mathrm{e}$ the powers have opposite signs, so a positive $r$ takes away.
:::

::: answer chk:cov-lab
1. $0.28868$ percent of 7.2555 g/cm³, which is 0.0209 g/cm³.
2. $D$ and $H$ are both divided, so $p_D p_H = 2$ is positive, and the shared offset gives a positive covariance.
3. The metal fills $7.2555/8.9$ of the stack, so air fills 18.5 percent of its 19.508 mm, or 3.6 mm: about 0.36 mm for each coin.
:::

## Shared errors and covariance

::: answer exr:cov-predict-check
(a) 0.627 mm against 1.719 mm. (b) The calibration cancels, so $u_\mathrm{r}$ is near 0; with a display of 0.1 g it is 0.031 percent. (c) A difference or a ratio gains; a sum or a product loses.
:::

::: solution exr:cov-predict-check
(a) By @eq:cov-sum-difference, $\sqrt{1.41774^2 + 0.97125^2 - 2 \times 1.28} = \qty{0.627}{mm}$, against $\sqrt{1.41774^2 + 0.97125^2} = \qty{1.719}{mm}$: 2.7 times better. (b) The calibration factor has the power $1 - 1 = 0$ in the ratio and cancels (@sec:cov-ratio). Only the display is left, which gives 0.031 percent for 250.0 g and 100.0 g (@ex:cov-ratio). (c) The difference of two lengths on one tape gains; the area of a rectangle read with one tape loses (@exr:cov-rectangle).
:::

::: answer exr:cov-paired
(a) $s(q) = \qty{0.025495}{V}$, $s(w) = \qty{0.038471}{V}$, $s(q, w) = \qty{0.000975}{V^2}$, $r = 0.9941$. (b) 0.011402 V, 0.017205 V and $\qty{0.000195}{V^2}$. (c) $\qty{0.996}{V}$, with $u = \qty{0.0060}{V}$, or 0.0206 V without the covariance.
:::

::: solution exr:cov-paired
(a) The means are $\bar{q} = \qty{1.020}{V}$ and $\bar{w} = \qty{2.016}{V}$. @eq:rep-s gives $s(q)$ and $s(w)$. The products of the deviations sum to $\qty{0.0039}{V^2}$, so $s(q, w) = 0.0039/4 = \qty{0.000975}{V^2}$, and $r = 0.000975/(0.025495 \times 0.038471) = 0.9941$. (b) Divide each by $\sqrt{5}$, and the covariance by 5 (@eq:cov-s-means). (c) $\bar{w} - \bar{q} = \qty{0.996}{V}$. By @eq:cov-sum-difference, $u^2 = 0.011402^2 + 0.017205^2 - 2 \times 0.000195$, which is $3.6 \times 10^{-5}\ \mathrm{V^2}$, so $u = \qty{0.0060}{V}$. Without the covariance, $\sqrt{0.011402^2 + 0.017205^2} = \qty{0.0206}{V}$. (d) The differences are 0.99, 1.01, 0.98, 1.01 and 0.99 V. Their $s$ is 0.013416 V, and $0.013416/\sqrt{5} = \qty{0.0060}{V}$, as in (c).
:::

::: answer exr:cov-resistors
(a) $u(R_1) = \qty{0.10004}{\Omega}$, $u(R_2) = \qty{0.22002}{\Omega}$, $u(R_1, R_2) = \qty{0.022}{\Omega^2}$, $r = 0.9995$. (b) $\qty{0.3200}{\Omega}$, against 0.2417 Ω. (c) 0.0032 percent, against 0.141 percent.
:::

::: solution exr:cov-resistors
(a) The display gives $0.005/\sqrt{3} = \qty{0.0028868}{\Omega}$ to each reading. The factor gives $\qty{0.100}{\Omega}$ to $R_1$ and $\qty{0.220}{\Omega}$ to $R_2$, so $u(R_1) = \sqrt{0.1^2 + 0.0028868^2} = \qty{0.10004}{\Omega}$ and $u(R_2) = \qty{0.22002}{\Omega}$. By @eq:cov-shared, $u(R_1, R_2) = 100.00 \times 220.00 \times 0.001^2 = \qty{0.022}{\Omega^2}$, and $r = 0.022/(0.10004 \times 0.22002) = 0.9995$. (b) $\sqrt{0.10004^2 + 0.22002^2 + 2 \times 0.022} = \qty{0.3200}{\Omega}$, which is $0.1$ percent of $\qty{320.00}{\Omega}$ to four digits; without the covariance, $\qty{0.2417}{\Omega}$. (c) The factor cancels, so $u_\mathrm{r} = \sqrt{(0.0028868/100)^2 + (0.0028868/220)^2} = 0.0032$ percent. Without the covariance, $\sqrt{(0.10004/100)^2 + (0.22002/220)^2} = 0.141$ percent.
:::

::: answer exr:cov-bounds
(b) $r = 1/2$. (c) Only $r = 1$. (d) A factor of 10.
:::

::: solution exr:cov-bounds
(a) By @eq:cov-sum-difference with $u(x_1, x_2) = r u^2$, $u^2(x_1 \pm x_2) = 2u^2 \pm 2ru^2 = 2u^2(1 \pm r)$. (b) $2(1 - r) = 1$ gives $r = 1/2$. (c) The mean has $u\sqrt{2(1 + r)}/2 = u\sqrt{(1 + r)/2}$, which equals $u$ only at $r = 1$. A shared error does not average away. (d) $\sqrt{2}/\sqrt{2 \times 0.01} = 10$.
:::

::: answer exr:cov-not-a-matrix
(b) $-2.4$. (c) No set of estimates can have these numbers: the report is wrong.
:::

::: solution exr:cov-not-a-matrix
(a) Each is 0.9 in size. (b) $\mathbf{c}^\mathsf{T} \mathsf{V}\, \mathbf{c} = 3 + 2[(1)(-1)(0.9) + (1)(1)(-0.9) + (-1)(1)(0.9)] = 3 - 5.4 = -2.4$. (c) It would be the variance of $x_1 - x_2 + x_3$, and a variance cannot be negative. So the matrix is not positive semidefinite and is no uncertainty matrix. (d) If 1 goes with 2 and 2 goes with 3, then 1 goes with 3. A strong positive $r_{12}$ and $r_{23}$ force $r_{13}$ to be positive too.
:::

## The law with covariance

::: answer exr:cov-rectangle
(a) 0.6708 mm, 0.5000 mm, $\qty{0.24}{mm^2}$, $r = 0.716$. (b) 2.173 mm, against 1.673 mm. (c) $\qty{526.5}{mm^2}$, against $\qty{402.5}{mm^2}$. (d) It hurts both.
:::

::: solution exr:cov-rectangle
(a) $u(a) = \sqrt{0.6^2 + 0.3^2} = \qty{0.6708}{mm}$ and $u(b) = \sqrt{0.4^2 + 0.3^2} = \qty{0.5000}{mm}$. By @eq:cov-shared, $u(a, b) = 600 \times 400 \times 0.001^2\ \mathrm{mm^2} = \qty{0.24}{mm^2}$, and $r = 0.24/(0.6708 \times 0.5) = 0.716$. (b) The perimeter has $c = 2$ for both: $2\sqrt{0.6708^2 + 0.5^2 + 2 \times 0.24} = \qty{2.173}{mm}$, against $2\sqrt{0.6708^2 + 0.5^2} = \qty{1.673}{mm}$. (c) The area has $c_a = b$ and $c_b = a$. With $a$ and $b$ in mm, $u^2 = (400 \times 0.6708)^2 + (600 \times 0.5)^2 + 2 \times 400 \times 600 \times 0.24$, which gives $\qty{526.5}{mm^2}$, or 0.219 percent of $\qty{0.24}{m^2}$. Without the covariance, $\qty{402.5}{mm^2}$. (d) Both are sums or products with positive coefficients, so the positive covariance adds.
:::

::: answer exr:cov-tare
(a) $\qty{50.44}{g}$ and $\qty{34.87}{g}$, each with $u = \qty{0.0283}{g}$; $u(m_\mathrm{A}, m_\mathrm{B}) = \qty{0.0004}{g^2}$, $r = 0.5$. (b) 0.0283 g and 0.0490 g. (c) 0.0719 percent, against 0.0986 percent.
:::

::: solution exr:cov-tare
(a) $m_\mathrm{A} = 135.64 - 85.20 = \qty{50.44}{g}$ and $m_\mathrm{B} = 120.07 - 85.20 = \qty{34.87}{g}$. Each has $u = 0.02\sqrt{2} = \qty{0.028284}{g}$. They share $z$ with $a = b = -1$, so @eq:cov-shared gives $u(m_\mathrm{A}, m_\mathrm{B}) = 0.02^2 = \qty{0.0004}{g^2}$, and $r = 0.0004/0.0008 = 0.5$. (b) $\sqrt{0.0008 + 0.0008 - 0.0008} = \qty{0.0283}{g}$ for the difference, which is the difference of two readings; $\sqrt{0.0008 + 0.0008 + 0.0008} = \qty{0.0490}{g}$ for the sum. (c) $m_\mathrm{A}/m_\mathrm{B} = 1.4465$. By @eq:cov-power, $u_\mathrm{r}^2 = (0.028284/50.44)^2 + (0.028284/34.87)^2 - 2 \times 0.0004/(50.44 \times 34.87)$, so $u_\mathrm{r} = 0.0719$ percent; without the last term, 0.0986 percent. (d) In the difference $z$ has the coefficients $-1$ and $+1$, which add to zero. In the ratio, $\partial(m_\mathrm{A}/m_\mathrm{B})/\partial z = (m_\mathrm{A} - m_\mathrm{B})/m_\mathrm{B}^2$, which is not zero: an offset is not a factor.
:::

::: answer exr:cov-three-lengths
(b) 1.058 mm, against 0.707 mm. (c) 1.020 mm.
:::

::: solution exr:cov-three-lengths
(a) The diagonal holds $L_i^2 u^2(k) + 0.2^2$: 0.29, 0.13 and $\qty{0.08}{mm^2}$. The off-diagonal cells hold $L_i L_j u^2(k)$: 0.15 for the first two, 0.10 for the first and third, and $\qty{0.06}{mm^2}$ for the last two. (b) With $\mathbf{c} = (1, 1, 1)$, @eq:cov-matrix-law adds every cell: $0.50 + 2 \times 0.31 = \qty{1.12}{mm^2}$, so $u = \qty{1.058}{mm}$. Without the off-diagonal cells, the sum is $\qty{0.707}{mm}$. (c) One reading has $\sqrt{1.0^2 + 0.2^2} = \qty{1.020}{mm}$. The scale factor gives the same 1.0 mm to both. Three readings add three reading errors, one reading adds one.
:::

::: answer exr:cov-tree-heights
(a) $\qty{0.01068}{m^2}$, $r = 0.44$. (b) 0.133 m, against 0.111 m. (c) The zero of the inclination.
:::

::: solution exr:cov-tree-heights
(a) The zero has $u = 0.3^\circ/\sqrt{3} = 0.17321^\circ = \qty{0.0030230}{rad}$. By @eq:cov-shared with two shared inputs, the covariance is $0.02^2 + 37.271 \times 30.190 \times 0.0030230^2 = 0.0004 + 0.010283 = \qty{0.010683}{m^2}$. Then $r = 0.010683/(0.169 \times 0.143) = 0.44$. (b) The mean has $c = 1/2$ for each height: $u = \tfrac12\sqrt{0.169^2 + 0.143^2 + 2 \times 0.010683} = \qty{0.133}{m}$. Without the covariance, $\qty{0.111}{m}$. (c) The zero gives $\qty{0.010283}{m^2}$, 96 percent of the covariance. Chapter 8 returns to means of correlated results.
:::

## Ratios, constants and the lab

::: answer exr:cov-codata-ratio
(a) $4.01 \times 10^{-10}$, against $5.95 \times 10^{-10}$ for independent masses. (b) $1.25 \times 10^{-11}$, three times the published value.
:::

::: solution exr:cov-codata-ratio
(a) By @eq:cov-power with the powers $1$ and $-1$, in units of $10^{-10}$: $\sqrt{5.075^2 + 3.109^2 - 2 \times 0.61281 \times 5.075 \times 3.109} = 4.01$. This agrees with the published 3.99 to the rounding. (b) $\sqrt{2.991^2 + 3.109^2 - 2 \times 0.99991 \times 2.991 \times 3.109}$, with the unrounded uncertainties, is 0.125, so $1.25 \times 10^{-11}$. (c) In (b) the formula subtracts two numbers near 18.6 to leave about 0.016. The five digits of $r$ and the two digits of each uncertainty cannot carry that. In (a) the result is not a small difference, and the rounding does not matter. Use the published ratio when there is one (@sec:cov-codata).
:::

::: answer exr:cov-lab-result
(a) 0.0253 g/cm³, against 0.0240 g/cm³. (b) 0.2007 percent with it and 0.1655 percent without it, 21 percent more.
:::

::: solution exr:cov-lab-result
(a) The total is 0.12196 percent squared with the cross term and 0.10907 without it. So $u_\mathrm{r}$ is 0.3492 and 0.3303 percent, and $u_\mathrm{c}(\rho)$ is 0.0253 and 0.0240 g/cm³. (b) $\sqrt{0.00500 + 0.01384 + 0.00856 + 0.01289} = 0.2007$ percent and $\sqrt{0.00500 + 0.01384 + 0.00856} = 0.1655$ percent. The ratio is 1.213. (c) The cross term stays the same while the total shrinks, so its share grows from 11 to 32 percent of the variance.
:::

::: answer exr:cov-lab-own
Your own readings. The covariance of $D$ and $H$ should add a few percent to $u_\mathrm{c}(\rho)$, and your density should come out well below that of the alloy.
:::

::: solution exr:cov-lab-own
(a) Give the readings, the means, $s$ and $u$ of each mean, the caliper error as a shared term, and the terms of $u_\mathrm{r}^2(\rho)$ as in @sec:cov-coin-lab. (b) Coins of copper and nickel are near 8.9 g/cm³, of brass near 8.5 g/cm³, and of steel plated with copper or nickel near 7.8 g/cm³. A plated coin is a mix, and its alloy value is uncertain. (c) If the rim stands $t$ above the field on each face, each coin adds about $2t$ of air to the stack, less where the reliefs fit into each other. Compare $10 \times 2t$ with the gap $H(1 - \rho/\rho_\mathrm{alloy})$.
:::

::: hint exr:cov-var-derive
In (a), write $\operatorname{Var}(Z) = \operatorname{E}[(Z - \operatorname{E}Z)^2]$ for $Z = aX + bY$ and expand the square. In (b), (a) gives $2 \pm 2r$, which cannot be negative. In (c), the variance of $X/\sigma_X - Y/\sigma_Y$ is zero.
:::

::: hint exr:cov-three-negative
Take $\mathbf{c} = (1, 1, 1)$, so that $\mathbf{c}^\mathsf{T} \mathsf{V}\, \mathbf{c}$ is the variance of the sum. With $u = 1$ it is $3 + 6r$. For $N$ estimates the same column gives $N + N(N - 1)r$.
:::
