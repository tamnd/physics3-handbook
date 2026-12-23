---
title: Correlated inputs
---

Two lengths read with one caliper share the error of its zero, and Chapter 7 found that this changes the uncertainty of a density (@sec:cov-coin-lab). A simulation that draws the two lengths independently loses that link. It must draw them so that they share the error too, and there are two ways to do it.

## Two ways to draw correlated pairs

*Model the shared error.* Write the shared error as an input of its own. For the caliper, $D = D' - Z_0 - E_D$ and $H = H' - Z_0 - E_H$. Here $D'$ and $H'$ are the readings, $Z_0$ is the error of the zero, and $E_D$, $E_H$ are the errors of the two readings. Each trial draws $Z_0$ once and uses it in both lengths. The correlation then appears by itself, with the right shape for every input.

*Draw from the correlation coefficient.* Sometimes only $u_1$, $u_2$ and the correlation coefficient $r$ are known. Then take two independent standard normal draws $z_1$ and $z_2$, and form
$$ x_1 = \mu_1 + u_1 z_1 , \qquad x_2 = \mu_2 + u_2 \bigl( r z_1 + \sqrt{1 - r^2}\, z_2 \bigr) . $$ {#eq:mcp-pairs}
The second draw has the variance $u_2^2 \bigl(r^2 + 1 - r^2\bigr) = u_2^2$. The covariance of the pair is $u_1 u_2 r \langle z_1^2 \rangle = r u_1 u_2$, as it should be. JCGM 101 uses the same idea for any number of inputs, with the uncertainty matrix of @sec:cov-matrix in place of $r$ [@jcgm2008mc].

Which way should you choose? The first way is the better one when the cause of the shared error is known. The second way fixes only the variances and the covariance, and it makes the pair Gaussian whatever the inputs were.

## The coin of Chapter 7

The coin of @ex:cov-coin has $D = \qty{21.21}{mm}$, $H = \qty{1.95}{mm}$ and $m = \qty{5.000}{g}$ with $u(m) = \qty{0.005}{g}$. Its density is $\rho = 4m/(\pi D^2 H) = \qty{7.2571}{g/cm^3}$. The zero of the caliper is within $\pm 0.02$ mm, a rectangle with $u = \qty{0.011547}{mm}$ that both lengths share. Each reading adds a rectangle of $\pm 0.005$ mm, with $u = \qty{0.0028868}{mm}$. So $u(D) = u(H) = \qty{0.011902}{mm}$, the covariance is $u(D, H) = 0.011547^2\ \mathrm{mm^2} = \qty{1.3333e-4}{mm^2}$, and $r = 0.941$. The law gives $u(\rho) = \qty{0.05254}{g/cm^3}$ with the covariance and 0.04562 g/cm³ without it.

| Draws | $\tilde{y}$ (g/cm³) | $u(\tilde{y})$ (g/cm³) | 95 % interval (g/cm³) |
| --- | --- | --- | --- |
| Normal pairs, $r = 0.941$ | 7.2575 | 0.05254 | 7.1554 to 7.3614 |
| Normal pairs, $r = 0$ | 7.2574 | 0.04559 | 7.1687 to 7.3474 |
| Shared zero and readings as rectangles | 7.2575 | 0.05251 | 7.1678 to 7.3484 |

: The density of the coin from $10^6$ simulated trials for each way of drawing $D$ and $H$, with the mass normal. {#tbl:mcp-coin}

@tbl:mcp-coin gives $10^6$ trials for each way of drawing. The normal pairs with $r = 0.941$ reproduce the law with the covariance, 0.05254 g/cm³, and the independent pairs the law without it. The shared zero gives the same $u$ as the correlated pairs, 0.05251 g/cm³, so the two ways agree on the standard uncertainty. Do they also agree on the interval? They do not. With the zero drawn as a rectangle, the 95 percent interval is $\pm 0.090$ g/cm³ about the mean. That is 12 percent shorter than the $\pm 0.103$ g/cm³ of the normal pairs.

The reason is the shape. The zero dominates the budget, and its rectangle passes through to $\rho$, whose 95 percent interval is then about $\pm 1.72\,u$ rather than $\pm 1.96\,u$. The normal pairs keep only $r$ and so lose the shape (@fig:mcp-coin-rho). Both give the right $u$, but only the model of the shared zero gives the right interval.

::: figure fig:mcp-coin {fig=f2-11-coin width=1}
The coin of Chapter 7 by simulation. (a) 2000 simulated normal pairs of $D - \qty{21.21}{mm}$ and $H - \qty{1.95}{mm}$ with $r = 0.941$, from $-0.045$ mm to $+0.045$ mm on both axes. They form an ellipse of points along the rising diagonal. (b) 2000 simulated pairs from the shared zero and the two readings as rectangles. They form a narrow band along the same diagonal, with straight edges ending at $\pm 0.025$ mm.
:::

::: figure fig:mcp-coin-rho {fig=f2-11-coin-rho width=1}
The density of the coin from the trials of @fig:mcp-coin. The histograms of $\rho$ from $10^6$ simulated trials of each way, drawn as densities from 7.0 g/cm³ to 7.5 g/cm³. The normal pairs give a bell, the shared zero a flatter shape with steeper sides, and the independent pairs a narrower bell. Bars under the histograms mark the three 95 percent intervals of @tbl:mcp-coin.
:::

::: check chk:mcp-correlated
1. In @eq:mcp-pairs, what pairs do $r = 1$ and $r = -1$ give?
2. Why does the shared zero raise $u(\rho)$, although it is the same error in both lengths?
3. A simulation draws $D$ and $H$ independently, each with $u = \qty{0.011902}{mm}$. Which value of $u(\rho)$ does it give, and which effect does it miss?
:::
