---
title: Correlated results
---

Two pendulums hang side by side, one 0.400 m long and one 2.000 m long. Both lengths are read with one tape whose hook at the zero end is bent. Nobody knows by how much, but the error is the same in both readings. The two values of $g$ now share an error, and the weighted mean of @eq:cmb-wmean no longer applies. What replaces it?

## Two results with a covariance

Combine them as before, $\bar{x} = a\,x_1 + (1 - a)\,x_2$, but now keep the covariance $u_{12} = u(x_1, x_2)$ in the law of propagation:
$$ u^2(\bar{x}) = a^2 u_1^2 + (1 - a)^2 u_2^2 + 2a(1 - a)\,u_{12} , $$
where $u_1 = u(x_1)$ and $u_2 = u(x_2)$. Setting the slope to zero gives the best weight and the smallest variance (@exr:cmb-corr-derive):
$$ a = \frac{u_2^2 - u_{12}}{u_1^2 + u_2^2 - 2u_{12}} , \qquad u^2(\bar{x}) = \frac{u_1^2 u_2^2 - u_{12}^2}{u_1^2 + u_2^2 - 2u_{12}} . $$ {#eq:cmb-corr-mean}
With $u_{12} = 0$ these are the weights $1/u^2$ and @eq:cmb-u-wmean.

Look at the numerator of $a$. Let $x_2$ be the result with the smaller uncertainty. If $u_{12} > u_2^2$, which means $r > u_2/u_1$, the weight $a$ of the worse result turns negative. Then $\bar{x}$ lies outside the interval between the two values, beyond the better one. That looks wrong, but it is not. A large shared error moves both values the same way. If it moves the worse result more, the gap between the two shows how large the shared error is. The mean then corrects for it.

For $n$ results with the uncertainty matrix $\mathsf{V}$ of Chapter 7, the rule becomes a matrix formula. The weights are the sums of the rows of $\mathsf{V}^{-1}$, divided by the sum of all its elements, and $u^2(\bar{x})$ is one over that sum. @sec:cmb-big-g uses it for the values of $G$.

::: example ex:cmb-correlated (Two pendulums and a bent hook)
The short pendulum, $L_1 = \qty{0.400}{m}$, gives $g_1 = \qty{9.7905}{m/s^2}$, and the long one, $L_2 = \qty{2.000}{m}$, gives $g_2 = \qty{9.8062}{m/s^2}$; both are simulated. Their budgets without the hook give $\qty{0.0080}{m/s^2}$ and $\qty{0.0030}{m/s^2}$. The hook adds the same error $\delta_0$ to both lengths, within $\pm\qty{1.5}{mm}$. Find the weighted mean with the covariance, and compare it with the mean that ignores it.

*Estimate.* An error of 1 mm is 0.25 percent of the short length and 0.05 percent of the long one. So the hook moves $g_1$ five times as much as $g_2$, and the gap between them is mostly the hook. The mean should lie a little beyond $g_2$, away from $g_1$.

*Solve.* As a rectangle, $u(\delta_0) = 1.5/\sqrt{3}\ \mathrm{mm} = \qty{0.866025}{mm}$. Since $g = 4\pi^2 L/T^2$, a change $\delta_0$ in $L$ changes $g$ by $(g/L)\,\delta_0$. The shared parts are $(9.7905/0.400) \times 0.866025 \times 10^{-3} = \qty{0.0211971}{m/s^2}$ and $(9.8062/2.000) \times 0.866025 \times 10^{-3} = \qty{0.00424621}{m/s^2}$. So
$$ u_1 = \sqrt{0.0211971^2 + 0.0080^2} = \qty{0.0226565}{m/s^2} , \qquad u_2 = \sqrt{0.00424621^2 + 0.0030^2} = \qty{0.00519907}{m/s^2} , $$
and $u_{12} = 0.0211971 \times 0.00424621 = 9.0007 \times 10^{-5}\ \mathrm{(m/s^2)^2}$, with $r = 0.764$. That is above $u_2/u_1 = 0.229$, so the mean will leave the interval. @eq:cmb-corr-mean gives
$$ a = \frac{2.703 - 9.001}{51.332 + 2.703 - 18.001} = -0.1748 , $$
with every term in units of $10^{-5}\ \mathrm{(m/s^2)^2}$. Then $\bar{g} = -0.1748 \times 9.7905 + 1.1748 \times 9.8062 = \qty{9.80894}{m/s^2}$ and $u(\bar{g}) = \qty{0.00400}{m/s^2}$.

*Check.* Ignore the covariance, and @eq:cmb-wmean gives $\qty{9.80541}{m/s^2}$ with the standard uncertainty $\qty{0.00507}{m/s^2}$, between the two values. The two answers differ by 0.0035 m/s², almost one $u$.

*Meaning.* The short pendulum reads lower, so the hook probably makes both lengths read short. The long pendulum feels a fifth of that, and the mean adds it back. @fig:cmb-correlated draws both means. This works only if the model of the shared error is right: one offset, the same in both lengths. A shared scale factor, which changes each $g$ by the same fraction, would give a different covariance and a different mean.
:::

::: figure fig:cmb-correlated {fig=f2-08-correlated width=1 interactive=correlated-pair}
Two correlated values of $g$, simulated, from a short and a long pendulum read with one bent tape hook. Each has a bar of one standard uncertainty: 9.7905 with $u = 0.0227$ and 9.8062 with $u = 0.0052$, in m/s². The filled diamond is the weighted mean with the covariance, 9.8089 with $u = 0.0040$, outside the interval between the two values. The open diamond is the mean that ignores the covariance, 9.8054 with $u = 0.0051$. In the online figure a slider sets the correlation coefficient $r$, which starts at 0.764. As $r$ passes $u_2/u_1 = 0.229$, the mean leaves the interval.
:::

## A shared error does not average away

The hook was a lucky case: the two results felt it with different strengths. Often a shared error enters every result in the same way, as when two labs use one reference standard. Then the gap between the results carries no news of it, and no weighting can remove it. Write each uncertainty as a shared part $u_s$ and an independent part. The mean of results that share $u_s$ fully has $u^2(\bar{x}) \ge u_s^2$, however many results you take. This is the floor of @eq:rep-var-mean-rho, met again. A mean that treats such results as independent counts the shared error as if each result had drawn its own. It then averages the error away, but on paper only.

::: check chk:cmb-correlated
1. Two results have $u_1 = 2$, $u_2 = 1$ and $r = 0.6$. Will their weighted mean lie between them?
2. For $u_1 = u_2 = u$ and any $r$, show from @eq:cmb-corr-mean that $a = 1/2$, and find $u^2(\bar{x})$.
3. Two thermometers calibrated against one reference read 20.13 °C and 20.17 °C. Can their mean be known better than the reference?
:::
