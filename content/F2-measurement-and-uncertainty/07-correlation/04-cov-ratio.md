---
title: Ratios and products
---

Weigh two masses on one kitchen scale that reads 1 percent high. Both readings are then 1 percent too large, but their ratio is still right. Can the uncertainty of the ratio know that? A ratio is a product of powers, like a density or the $g$ of a pendulum. Chapter 6 gave the law of such models in relative form for independent inputs (@eq:prp-power). The covariance adds cross terms to it. Here the cross terms decide whether a shared calibration helps or hurts.

## The relative form with covariance

Take $y = C\, x_1^{p_1} x_2^{p_2} \cdots x_N^{p_N}$ with an exact constant $C$. The sensitivity coefficient of $x_i$ is then $c_i = p_i\, y/x_i$. Put it into @eq:cov-law and divide by $y^2$:
$$ u_\mathrm{r}^2(y) = \sum_{i=1}^{N} p_i^2\, u_\mathrm{r}^2(x_i) + 2 \sum_{i=1}^{N-1} \sum_{j=i+1}^{N} p_i p_j\, \frac{u(x_i, x_j)}{x_i x_j} . $$ {#eq:cov-power}
The fraction in each cross term is a relative covariance, $r(x_i, x_j)\, u_\mathrm{r}(x_i)\, u_\mathrm{r}(x_j)$. The law needs the conditions of @eq:cov-law, and every estimate must be far from zero, so that each relative uncertainty is small.

Which way does a cross term push? Its sign is the sign of $p_i p_j\, u(x_i, x_j)$. Take a positive covariance. Two inputs on the same side of the fraction, both multiplied or both divided, then give a positive term, and the correlation hurts. One input above the line and one below give a negative term, and the correlation helps.

## A shared calibration factor

The kitchen scale of the opening is the plainest case. Suppose every input is read on one instrument whose calibration factor $K$ you do not know exactly: $x_i = K\, r_i$, where $r_i$ is the reading. Then
$$ y = C\, K^{p_1 + p_2 + \dots + p_N}\, r_1^{p_1} r_2^{p_2} \cdots r_N^{p_N} . $$
The factor enters $y$ once, with the power $\sum_i p_i$, so it adds $\lvert \sum_i p_i \rvert\, u_\mathrm{r}(K)$ to $u_\mathrm{r}(y)$. Written this way, with $K$ as an input of its own, the model needs no covariance. For a ratio, $p_1 + p_2 = 1 - 1 = 0$, and the factor cancels whatever its size. For a product of two readings it enters twice.

The two routes must agree, and they do. Written with $x_1$ and $x_2$, a ratio has the cross term $2 \times 1 \times (-1) \times u_\mathrm{r}^2(K)$, and it takes away the two squares $u_\mathrm{r}^2(K)$ that the inputs carry. Written with $K$, the factor never appears. @fig:cov-ratio shows the cancelling for two masses on one scale.

::: example ex:cov-ratio (The ratio of two masses on one scale)
A kitchen scale with a display of 0.1 g reads $m_1 = \qty{250.0}{g}$ and $m_2 = \qty{100.0}{g}$. Its calibration is within 1 percent of true. Find $u_\mathrm{r}$ of each mass and of the ratio $m_1/m_2$.

*Estimate.* Each mass is known to about $1/\sqrt{3}$ percent, near 0.6 percent, from the calibration. The ratio loses the calibration and keeps only the display, near $0.05/100$, or a few hundredths of a percent.

*Solve.* The calibration factor has $u_\mathrm{r}(K) = 0.01/\sqrt{3} = 0.57735$ percent. The display adds $u = 0.05/\sqrt{3}\ \mathrm{g} = \qty{0.028868}{g}$ to each reading, independently. So $u_\mathrm{r}(m_1) = \sqrt{0.57735^2 + (100 \times 0.028868/250.0)^2}\ \% = 0.57747$ percent, and $u_\mathrm{r}(m_2) = 0.57807$ percent. For the ratio $m_1/m_2 = 2.5$ the factor cancels, and
$$ u_\mathrm{r}\Bigl( \frac{m_1}{m_2} \Bigr) = \sqrt{ \Bigl( \frac{0.028868}{250.0} \Bigr)^2 + \Bigl( \frac{0.028868}{100.0} \Bigr)^2 } = 0.031091\ \% . $$
Treated as independent, the two masses would give 0.81709 percent, 26 times as large.

*Check.* The two masses have $r(m_1, m_2) = 0.57735^2/(0.57747 \times 0.57807) = 0.99855$. Put it into @eq:cov-power with the powers 1 and $-1$: $0.57747^2 + 0.57807^2 - 2 \times 0.99855 \times 0.57747 \times 0.57807$ is $9.667 \times 10^{-4}$ in percent squared, whose root is 0.03109 percent.
:::

::: figure fig:cov-ratio {fig=f2-07-ratio width=1}
The ratio of two masses on one kitchen scale. (a) The two masses, 250.0 g and 100.0 g, as bars, each with the band of its relative uncertainty 0.58 percent from the calibration of the scale, drawn ten times wider. Both bars scale by the same unknown factor. (b) The relative standard uncertainty of the ratio against the correlation coefficient of the two masses, from 0 to 1, in percent on a log scale. It falls from 0.817 percent at $r = 0$ to 0.031 percent at $r = 0.9986$, marked.
:::

## A shared offset: the density of a coin

A shared error does not always cancel so neatly. A caliper whose jaws do not close to zero adds the same length to every reading. That offset is large beside a short length and small beside a long one, so it does not cancel the way a factor does. In the density of a coin, $\rho = 4m/(\pi D^2 H)$, both $D$ and $H$ are divided. So their cross term is positive, and the shared offset hurts.

::: example ex:cov-coin (The density of one coin)
The coin of @ex:cov-caliper has $D = \qty{21.21}{mm}$ and $H = \qty{1.95}{mm}$, with $u(D) = u(H) = \qty{0.011902}{mm}$ and $u(D, H) = \qty{1.3333e-4}{mm^2}$. A jeweller's scale gives $m = \qty{5.000}{g}$ with $u(m) = \qty{0.005}{g}$, independent of the caliper. Find $\rho$ and $u(\rho)$, with and without the covariance.

*Estimate.* The thickness is the weak input: 0.012 mm in 1.95 mm is 0.6 percent. The diameter adds $2 \times 0.06$ percent and the mass 0.1 percent. The cross term should add a few tenths of a percent squared.

*Solve.* $\rho = 4 \times \qty{5.000}{g} / (\pi \times 21.21^2 \times 1.95\ \mathrm{mm^3}) = 7.2571$ g/cm³. The powers are $1$ for $m$, $-2$ for $D$ and $-1$ for $H$. In percent squared, the terms of @eq:cov-power are 0.01000 for $m$, $(2 \times 100 \times 0.011902/21.21)^2 = 0.01260$ for $D$, $(100 \times 0.011902/1.95)^2 = 0.37256$ for $H$, and the cross term
$$ 2 \times (-2) \times (-1) \times \frac{\qty{1.3333e-4}{mm^2}}{\qty{21.21}{mm} \times \qty{1.95}{mm}} \times 10^4 = 0.12895 . $$
Without it, $u_\mathrm{r}(\rho) = \sqrt{0.39516}\ \% = 0.62862$ percent. With it, $u_\mathrm{r}(\rho) = \sqrt{0.52411}\ \% = 0.72395$ percent, which is 15 percent more. So $\rho = 7.257$ g/cm³ with $u(\rho) = 0.053$ g/cm³, against 0.046 g/cm³ without the covariance.

*Check.* Make the shared offset an input of its own, $\delta_0$, with $D = D_\mathrm{read} - \delta_0$ and $H = H_\mathrm{read} - \delta_0$. Its sensitivity coefficient, relative, is $2/D + 1/H = \qty{0.60712}{mm^{-1}}$, and times $u_0 = \qty{0.011547}{mm}$ it gives 0.70104 percent. The display adds $2 \times 0.0028868/21.21$ and $0.0028868/1.95$, which are 0.02722 and 0.14804 percent, and the mass 0.1 percent. Their sum in quadrature is again 0.72395 percent. @fig:cov-coin shows the terms.
:::

::: figure fig:cov-coin {fig=f2-07-coin width=1}
The density of one coin, $\rho = 4m/(\pi D^2 H)$. (a) The coin as a short cylinder with its mass $m$, its diameter $D$ and its thickness $H$; one caliper reads both lengths. (b) The terms of $u_\mathrm{r}^2(\rho)$ in percent squared, as bars: 0.010 for $m$, 0.013 for $D$, 0.373 for $H$ and 0.129 for the covariance of $D$ and $H$. Without the last bar $u_\mathrm{r}(\rho) = 0.629$ percent; with it, 0.724 percent.
:::

## When a correlation helps

The scale and the coin give one rule. A positive covariance between two inputs helps when the model takes their difference or their ratio. It hurts when the model takes their sum or their product, and a negative covariance does the opposite. In each case the sign of $p_i p_j\, u(x_i, x_j)$ in @eq:cov-power, or of $c_i c_j\, u(x_i, x_j)$ in @eq:cov-law, decides it. A careful design uses this. It reads the things to be compared on one instrument. It reads the things to be multiplied on instruments with separate calibrations.

::: check chk:cov-ratio
1. A power $P = V^2/R$ is found from a voltage and a resistance read on one meter whose calibration factor has $u_\mathrm{r}(K) = 0.2$ percent. How much does the factor add to $u_\mathrm{r}(P)$?
2. For the coin, would the covariance of $D$ and $H$ help or hurt if the model were $D/H$?
3. The ratio of two masses on one scale is $m_1/m_2$. Which error does not cancel in it?
:::
