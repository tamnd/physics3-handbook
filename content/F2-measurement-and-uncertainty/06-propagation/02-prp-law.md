---
title: The law of propagation of uncertainty
---

A model with many inputs, $Y = f(X_1, \dots, X_N)$, has an error in every input. Each input $X_i$ has an estimate $x_i$ and an error $\delta_i$ that you do not know. Near the estimates, a smooth function of many variables is close to its tangent plane (math3:N2, Chapter 4), so the error of the output is close to a sum:
$$ f(x_1 + \delta_1, \dots, x_N + \delta_N) - f(x_1, \dots, x_N) \approx \sum_{i=1}^{N} c_i\, \delta_i , \qquad c_i = \frac{\partial f}{\partial X_i} \bigg|_{x_1, \dots, x_N} . $$ {#eq:prp-sensitivity}
The partial derivative $c_i$, taken at the estimates, is the **sensitivity coefficient** of the input $X_i$. It says how much the output moves per unit change of that input, with the other inputs held at their estimates. It has units: those of $Y$ divided by those of $X_i$. Chapter 5 found the same number as a ratio of a step in $y$ to a step in $x_i$ (@eq:bdg-step). The derivative is the limit of that ratio for a small step.

@fig:prp-surface draws the tangent plane for two inputs. The curved surface of the model and its tangent plane meet at the estimates. Across a small patch they are close, and the rule of propagation works inside that patch.

::: figure fig:prp-surface {fig=f2-06-surface width=1}
A model of two inputs and its tangent plane, for $g = 4\pi^2 L/T^2$ near $L = \qty{0.800}{m}$ and $T = \qty{1.794}{s}$. (a) Contour lines of $g$ in m/s² over a range of $L$ and $T$ far wider than their uncertainties. The lines are curves that fan out. (b) The same map zoomed to a patch of $\pm 3$ standard uncertainties about the estimates. The contours of $g$, solid, and those of its tangent plane, dashed, are straight, parallel and on top of each other.
:::

@fig:prp-slopes takes the two slices through the estimate that define the sensitivity coefficients. One holds $T$ and varies $L$; the other holds $L$ and varies $T$. The slope of each slice at the estimate is $c_i$.

::: figure fig:prp-slopes {fig=f2-06-slopes width=1}
The sensitivity coefficients of $g = 4\pi^2 L/T^2$ as the slopes of two slices. (a) $g$ against $L$ with $T = \qty{1.794}{s}$ held: a straight line of slope $c_L = \qty{12.27}{s^{-2}}$. (b) $g$ against $T$ with $L = \qty{0.800}{m}$ held: a falling curve with its tangent of slope $c_T = \qty{-10.94}{m/s^3}$ at the estimate. The bands of $\pm u$ of each input and the bands of $g$ they give are shaded.
:::

## The variance of a linear sum

The right side of @eq:prp-sensitivity is a linear sum of errors. Its variance follows from the rules of Chapter 3 for a sum (@sec:rep-standard-error and math3:P1, Chapter 4). For constants $c_i$ and errors $\delta_i$,
$$ \operatorname{Var}\Bigl( \sum_i c_i \delta_i \Bigr) = \sum_i c_i^2 \operatorname{Var}(\delta_i) + 2 \sum_{i<j} c_i c_j \operatorname{Cov}(\delta_i, \delta_j) . $$ {#eq:prp-var-linear}
A constant comes out of a variance squared, which is why a sign does not matter in the first sum. The second sum holds the covariances, one for each pair of inputs. If the errors of the inputs are independent, every covariance is zero and the second sum drops out.

## The law

Take the standard deviation of each error as the standard uncertainty of its input, $u(x_i)$. Then @eq:prp-var-linear for independent inputs gives
$$ u_\mathrm{c}^2(y) = \sum_{i=1}^{N} c_i^2\, u^2(x_i) . $$ {#eq:prp-law}
This is the **law of propagation of uncertainty** for independent inputs [@jcgm2008gum]. Each term is the square of an uncertainty contribution $u_i(y) = \lvert c_i \rvert u(x_i)$. So @eq:prp-law is the sum in quadrature of Chapter 5 (@eq:bdg-rss), with each contribution found from a derivative.

The law holds under stated conditions, and each condition is part of the law:

- *The model is nearly linear across the uncertainties.* For every input, the slope changes little across a few $u(x_i)$, as in @sec:prp-one-input. A step of $\pm u(x_i)$ that moves $y$ by $\pm \lvert c_i \rvert u(x_i)$ to within a few percent is a good sign.
- *The inputs are independent.* Their errors have zero covariance. Inputs that share a cause, such as one tape for two lengths or one thermometer for two corrections, are correlated. For them, @eq:prp-var-linear keeps its second sum, and Chapter 7 treats it.
- *The coefficients are taken at the estimates.* $c_i$ is a number, the slope at $x_1, \dots, x_N$, not a formula to evaluate at another point.

The law does not need the errors to be normal. It needs only their variances. What it gives is a standard uncertainty, not an interval with a stated probability. Chapter 13 turns one into the other.

::: example ex:prp-pendulum (The uncertainty of g from a pendulum)
A pendulum has the length $L = \qty{0.800}{m}$ with $u(L) = \qty{0.002}{m}$ and the period $T = \qty{1.794}{s}$ with $u(T) = \qty{0.002}{s}$. The two are measured with different instruments, so their errors are independent. Find $g = 4\pi^2 L/T^2$ and $u_\mathrm{c}(g)$, and the share of each input.

*Estimate.* The length is known to 0.25 percent and the period to 0.11 percent. $T$ enters squared, so it gives about 0.22 percent of $g$. Combined, about $\sqrt{0.25^2 + 0.22^2} = 0.33$ percent of 9.8 m/s², near 0.033 m/s².

*Solve.* $g = 4\pi^2 \times 0.800 / 1.794^2 = \qty{9.81307}{m/s^2}$. The sensitivity coefficients at the estimates are
$$ c_L = \frac{4\pi^2}{T^2} = \qty{12.2663}{s^{-2}} , \qquad c_T = -\frac{8\pi^2 L}{T^3} = \qty{-10.9399}{m/s^3} . $$
The contributions are $u_L(g) = 12.2663 \times 0.002 = \qty{0.024533}{m/s^2}$ and $u_T(g) = 10.9399 \times 0.002 = \qty{0.021880}{m/s^2}$. By @eq:prp-law,
$$ u_\mathrm{c}(g) = \sqrt{0.0245327^2 + 0.0218798^2}\ \mathrm{m/s^2} = \qty{0.032872}{m/s^2} . $$
So $g = \qty{9.813}{m/s^2}$ with $u_\mathrm{c}(g) = \qty{0.033}{m/s^2}$. The length gives 55.7 percent of $u_\mathrm{c}^2$, and the period 44.3 percent.

*Check.* Step each input by $+u$, as Chapter 5 did. A step in $L$ moves $g$ by $+\qty{0.024533}{m/s^2}$, the same as $c_L u(L)$, since $g$ is linear in $L$. A step in $T$ moves $g$ by $-\qty{0.021843}{m/s^2}$, within 0.2 percent of $c_T u(T)$. The model is straight across both bands. @fig:prp-pendulum-g draws the contributions.
:::

::: figure fig:prp-pendulum-g {fig=f2-06-pendulum-g width=1 interactive=contributions}
The budget of $g$ in @ex:prp-pendulum. (a) The two contributions as bars, in m/s²: the length, 0.0245, and the period, 0.0219, with the combined standard uncertainty 0.0329 below them. (b) The same numbers as the sides of a right triangle: the two contributions are the legs and $u_\mathrm{c}(g)$ is the hypotenuse. The squares on the legs are 55.7 and 44.3 percent of the square on the hypotenuse, which is marked 100 percent.
:::

The sign of $c_T$ is negative: a longer period means a smaller $g$. In @eq:prp-law the sign is squared away. It returns when two inputs are correlated, because the covariance term of @eq:prp-var-linear carries $c_i c_j$ with its sign. Chapter 7 uses that sign to make some correlations help.

::: check chk:prp-law
1. Find the sensitivity coefficients of $v = s/t$ for $s = \qty{2.00}{m}$ and $t = \qty{0.80}{s}$, with their units.
2. Two inputs have $c_1 u(x_1) = 0.30$ and $c_2 u(x_2) = -0.40$, in the units of $y$. Find $u_\mathrm{c}(y)$ for independent inputs.
3. Which condition of the law fails for the two lengths of a table measured with one tape whose scale is off by an unknown factor?
:::
