---
title: Products and powers
---

Many models in physics are products of powers: $g = 4\pi^2 L T^{-2}$, a volume $\pi D^3/6$, a density $m/V$. For them, the law of propagation takes a simple form in relative terms. The **relative standard uncertainty** of an estimate $x \neq 0$ is its standard uncertainty divided by the magnitude of the estimate,
$$ u_\mathrm{r}(x) = \frac{u(x)}{\lvert x \rvert} . $$
It has no unit, and it is often given in percent or in parts per million [@jcgm2012vim]. It is not defined for an estimate of zero.

## The rule for products and powers

Take a model $Y = c X_1^{p_1} X_2^{p_2} \cdots X_N^{p_N}$, where $c$ and the powers $p_i$ are exact numbers. The sensitivity coefficient of $X_i$ is
$$ c_i = \frac{\partial f}{\partial X_i} = p_i \frac{c X_1^{p_1} \cdots X_N^{p_N}}{X_i} = p_i \frac{y}{x_i} , $$
taken at the estimates. Put it into @eq:prp-law and divide both sides by $y^2$. Each term becomes $p_i^2 u^2(x_i)/x_i^2$, so
$$ u_\mathrm{r}^2(y) = \sum_{i=1}^{N} p_i^2\, u_\mathrm{r}^2(x_i) . $$ {#eq:prp-power}
The relative uncertainties add in quadrature, each multiplied by its power. A square doubles a relative uncertainty, a square root halves it, and a quotient adds it as if it were a product, since $p = -1$ has $p^2 = 1$. The constant $c$ drops out. The rule is the law of @sec:prp-law, so its conditions are the same: independent inputs, and a model nearly linear across the uncertainties. For a power, this means that $\lvert p_i \rvert u_\mathrm{r}(x_i)$ is small beside one. Every estimate must also be nonzero.

@eq:prp-power has a second reading. The logarithm of the model is a sum, $\ln y = \ln c + \sum_i p_i \ln x_i$. A small error of $x_i$ changes $\ln x_i$ by about $\delta_i/x_i$, its relative error. So on a log-log plot, each power is a straight line whose slope is $p_i$. @fig:prp-power-rule draws three of them.

::: figure fig:prp-power-rule {fig=f2-06-power-rule width=1 interactive=power-rule}
The power rule as a slope on log-log axes. (a) $y = x^p$ for $p = 1/2$, 1 and 2 from $x = 0.5$ to 2, both axes logarithmic. Each is a straight line of slope $p$. A band of $\pm 5$ percent about $x = 1$ becomes a band of $\pm 2.5$, $\pm 5$ and $\pm 10$ percent of $y$. (b) The relative uncertainty of $x^p$ against $p$ from $-3$ to 3 for $u_\mathrm{r}(x) = 1$ percent: a V of lines with the value $\lvert p \rvert$ percent.
:::

## The pendulum in relative terms

For $g = 4\pi^2 L T^{-2}$ the powers are 1 for $L$ and $-2$ for $T$. With the numbers of @ex:prp-pendulum, $u_\mathrm{r}(L) = 0.002/0.800 = 0.250$ percent and $u_\mathrm{r}(T) = 0.002/1.794 = 0.1115$ percent. By @eq:prp-power,
$$ u_\mathrm{r}(g) = \sqrt{(0.250\ \%)^2 + (2 \times 0.1115\ \%)^2} = \sqrt{(0.250\ \%)^2 + (0.2230\ \%)^2} = 0.3350\ \% . $$
Times $g = \qty{9.81307}{m/s^2}$, this is $u_\mathrm{c}(g) = \qty{0.032872}{m/s^2}$, the same as @ex:prp-pendulum to every digit. It must be, since the rule is the law rewritten. The factor 2 on $T$ is why a period known to 0.11 percent contributes almost as much as a length known to 0.25 percent. The answer to the third question of the Predict is the length, but by a small margin.

::: example ex:prp-sphere (The volume of a ball bearing)
A steel ball has the diameter $D = \qty{25.40}{mm}$, measured with a micrometer to $u(D) = \qty{0.02}{mm}$. Find its volume $V = \pi D^3/6$ and $u(V)$.

*Estimate.* The diameter is known to about 0.08 percent. The cube triples it to about 0.24 percent of a volume near $0.52 \times 25^3$, about 8000 mm³. So $u(V)$ is near 20 mm³.

*Solve.* $V = \pi \times 25.40^3/6\ \mathrm{mm^3} = \qty{8580.247}{mm^3}$. The relative uncertainty of the diameter is $u_\mathrm{r}(D) = 0.02/25.40 = 0.07874$ percent. The power is 3 and $\pi/6$ is exact, so by @eq:prp-power,
$$ u_\mathrm{r}(V) = 3 \times 0.07874\ \% = 0.2362\ \% , \qquad u(V) = 3 \times \frac{0.02}{25.40} \times \qty{8580.247}{mm^3} = \qty{20.268}{mm^3} . $$
So $V = \qty{8580}{mm^3}$ with $u(V) = \qty{20}{mm^3}$.

*Check.* A step of $+u(D)$ gives a volume larger by $\qty{20.284}{mm^3}$, and a step of $-u(D)$ a volume smaller by $\qty{20.252}{mm^3}$. Their mean is 20.268 mm³, the value of the rule, and they differ by 0.16 percent. @fig:prp-sphere shows why a thin shell is $3\,\delta/D$ of the volume.
:::

::: figure fig:prp-sphere {fig=f2-06-sphere width=0.9}
Why the volume of a ball has three times the relative uncertainty of its diameter (@ex:prp-sphere). (a) A ball of diameter $D$ inside a shell of thickness $\delta/2$, not to scale: a diameter larger by $\delta$. The volume of the shell is its area $\pi D^2$ times its thickness, $\pi D^2 \delta/2$, which is $3\delta/D$ of the volume. (b) The relative uncertainties of $D$, 0.079 percent, and of $V$, 0.236 percent, as bars.
:::

Note what @eq:prp-power does not say. It does not add relative uncertainties with plain sums, $\lvert p_1 \rvert u_\mathrm{r}(x_1) + \lvert p_2 \rvert u_\mathrm{r}(x_2)$. That sum, 0.473 percent for the pendulum, is an upper bound on the relative error if each error is no larger than its uncertainty. It is not a standard uncertainty, and it overstates $u_\mathrm{r}(g)$ by 41 percent here. Nor does the rule hold for a sum: the relative uncertainty of $a + b$ is not found from those of $a$ and $b$ by @eq:prp-power. For a sum, go back to @eq:prp-law, with every $c_i = 1$.

::: check chk:prp-products
1. A cylinder has $V = \pi r^2 h$, with $r$ known to 0.5 percent and $h$ to 0.3 percent, independently. Find $u_\mathrm{r}(V)$.
2. A density is $\rho = m/V$, with $u_\mathrm{r}(m) = 0.1$ percent and $u_\mathrm{r}(V) = 0.4$ percent. Find $u_\mathrm{r}(\rho)$.
3. Why can @eq:prp-power not give $u_\mathrm{r}$ of a length measured as zero?
:::
