---
title: The blast wave
---

Chapter 5 found the law of the fireball from the groups only, $R = S(\gamma)(E t^{2}/\rho_0)^{1/5}$ in @eq:bpi-blast. With $S = 1$, Taylor's radii gave 19.5 kt of TNT. The groups could not give $S$. It hides in the flow of the air behind the front, and that flow is self-similar. This section finds the flow and the constant, and then the energy of the Trinity test.

## The flow keeps its shape

Behind the front the air moves out with the speed $u$, and it has the density $\rho$ and the pressure $p$. Each depends on the place $r$ and the time $t$, and on $E$, $\rho_0$ and $\gamma$. The pressure $p_0$ of the air ahead is left out, for a strong front, as in @sec:bpi-trinity. From $E$, $\rho_0$ and $t$ there is only one length, $(E t^{2}/\rho_0)^{1/5}$, and $R$ is a fixed multiple of it. So the place comes in only through the similarity variable
$$ \xi = \frac{r}{R(t)} , $$ {#eq:ssm-xi}
0 at the centre and 1 at the front. The front moves with the speed $U = \mathrm{d}R/\mathrm{d}t = \frac{2}{5} R/t$. Each quantity is then a scale that changes with the time, times a fixed function of $\xi$:
$$ u = u_2\, f(\xi) , \qquad \rho = \rho_2\, g(\xi) , \qquad p = p_2\, h(\xi) , $$ {#eq:ssm-blast-form}
with $f = g = h = 1$ at the front. The flow at one time is the flow at another time, stretched by the ratio of the radii. That is what @fig:ssm-opening shows for the fireball.

## The front

The front is a shock, a thin layer in which the air is pushed from rest to a high speed. Mass, momentum and energy are conserved across it. For a strong shock in a gas with the ratio $\gamma$ of the heat capacities, they give the values right behind the front [@kamm2007]:
$$ \rho_2 = \frac{\gamma + 1}{\gamma - 1}\, \rho_0 , \qquad u_2 = \frac{2 U}{\gamma + 1} , \qquad p_2 = \frac{2 \rho_0 U^{2}}{\gamma + 1} . $$ {#eq:ssm-jump}
For air with $\gamma = 1.4$, the density right behind the front is $6\rho_0$, and the air moves at $0.83\,U$. A strong shock can make the air only 6 times denser, however strong it is. These values hold when $p_2$ is much larger than $p_0$, the condition of a strong shock.

## The profiles behind the front

Put @eq:ssm-blast-form into the equations of the flow, for the mass, the momentum and the entropy of each piece of air. They become ordinary differential equations in $\xi$, as the diffusion equation did in @der:ssm-gaussian. Von Neumann, Taylor and Sedov solved them independently in the 1940s [@kamm2007]. Sedov's solution has a closed form, and @fig:ssm-sedov plots it for $\gamma = 1.4$, with the formulas of Kamm and Timmes [@kamm2007].

::: figure fig:ssm-sedov {fig=f1-10-sedov width=0.8}
The flow behind the front of a blast wave in a gas with $\gamma = 1.4$, from the solution of Sedov. The density, the speed and the pressure are each divided by their values right behind the front, and the axis across is $\xi = r/R$.
:::

The density falls steeply behind the front. About 79 % of all the air that the blast has swept up lies in the outer tenth of the radius. Inside is a hot, thin gas. The speed falls nearly in proportion to $\xi$. The pressure falls only to 0.37 of $p_2$ and stays nearly constant over the inner half. A high pressure at a low density means a high temperature. This hot, nearly empty ball is the fireball of the photographs, and the shell of dense air is its edge.

## The constant

The energy of the blast is the kinetic energy and the internal energy of the air inside the front:
$$ E = \int_0^{R} \left( \frac{1}{2} \rho u^{2} + \frac{p}{\gamma - 1} \right) 4\pi r^{2}\, \mathrm{d}r . $$
By @eq:ssm-blast-form and @eq:ssm-jump, $\rho u^{2}$ and $p$ are each $\rho_0 U^{2}$ times a function of $\xi$, and $\mathrm{d}r = R\,\mathrm{d}\xi$. So the integral is $\rho_0 U^{2} R^{3}$ times a pure number. With $U = \frac{2}{5} R/t$,
$$ E = \alpha\, \frac{\rho_0 R^{5}}{t^{2}} , $$ {#eq:ssm-alpha}
and $\alpha$ is the integral of the profiles over $\xi$. It depends only on $\gamma$. This is the law of Chapter 5 again, now with its number. For $\gamma = 1.4$ the profiles give $\alpha = 0.851$ [@kamm2007]. Solve @eq:ssm-alpha for $R$:
$$ R = \xi_0 \left( \frac{E t^{2}}{\rho_0} \right)^{1/5} , \qquad \xi_0 = \alpha^{-1/5} . $$ {#eq:ssm-blast}
So $\xi_0 = 0.851^{-1/5} = 1.033$ is the constant $S$ of @eq:bpi-blast. The front of a point release that grows by this law is a **blast wave**. The same energy integral gives $\xi_0$ for other values of $\gamma$:

| $\gamma$ | 1.2 | 1.3 | 1.4 | 5/3 |
| --- | --- | --- | --- | --- |
| $\xi_0$ | 0.898 | 0.974 | 1.033 | 1.152 |

A gas with a smaller $\gamma$ is easier to compress. More of its air piles up in the shell, the front moves more slowly for the same energy, and $\xi_0$ is smaller. The energy from a radius goes as $\xi_0^{-5}$. So a change of 6 % in $\xi_0$, from 1.4 to 1.3 in $\gamma$, changes the energy by 34 %.

## The energy of Trinity

::: example ex:ssm-trinity-energy (The energy of the Trinity test)
Fit @eq:ssm-blast to the 24 points of `taylor-trinity` from 19.9 m on, with the exponent fixed at $\frac{2}{5}$. Take $\rho_0 = \qty{1.2}{kg/m^3}$ and $\gamma = 1.4$. Find $E$ and its uncertainty from the scatter.

*The fit.* With the exponent fixed, the fit of $\log_{10} R = A + \frac{2}{5} \log_{10} t$ has one parameter. Least squares puts $A$ at the mean of $\log_{10} R - \frac{2}{5}\log_{10} t$, with $R$ in metres and $t$ in seconds. That mean is $A = 2.7664$. The residuals have the standard deviation 0.0099, so $u(A) = 0.0099/\sqrt{24} = 0.0020$.

*The energy.* By @eq:ssm-blast, $E = \rho_0\, 10^{5A}/\xi_0^{5} = 1.2 \times 10^{13.832}/1.175\ \unit{J} = \qty{6.93e13}{J}$. In kilotons, $6.93 \times 10^{13}/(4.184 \times 10^{12}) = 16.6$ kt.

*The uncertainty.* $E$ goes as $10^{5A}$, so $u(E)/E = 5 \ln 10 \times u(A) = 0.023$, and $u(E) = 0.4$ kt.

*Check.* With $\xi_0 = 1$, Chapter 5 found 19.5 kt (@ex:bpi-trinity-energy), and $19.5/1.175 = 16.6$ kt. Taylor gave 16.8 kt [@taylor1950b].
:::

The uncertainty of 0.4 kt comes from the scatter of the points only. The points also show a slow trend. With the exponent free, Chapter 5 found $0.390 \pm 0.002$, about four uncertainties below $\frac{2}{5}$. @fig:ssm-trinity-fits shows the trend in a plot that removes the law. It divides each radius by $t^{2/5}$, so a law with the exponent $\frac{2}{5}$ is a level line. The points fall slowly across the range.

::: figure fig:ssm-trinity-fits {fig=f1-10-trinity-fits width=1}
The radius of the Trinity fireball divided by $t^{2/5}$, against the time on a log axis, from `taylor-trinity`. The first point is hollow and is not in the fits. The level line in the accent is the fit with the exponent $\frac{2}{5}$. The grey line is the fit with the exponent free, 0.390.
:::

So the energy depends on the part of the range that you fit. The 13 points from 0.24 ms to 1.93 ms give 17.8 kt, and the 11 points from 3.26 ms to 62 ms give 15.3 kt. This difference of 2.5 kt is larger than the uncertainty from the scatter. An honest result is $E = 17 \pm 1$ kt for $\gamma = 1.4$, with the uncertainty set by the trend.

@fig:ssm-yields compares the estimates. The blast law gives two thirds of the yield of Selby and colleagues, $24.8 \pm 2.0$ kt [@selby2021]. Their value is higher than the value of 21 kt that the Department of Energy gave before [@selby2021]. The gap from the blast law is far larger than the uncertainty of the fit. So one of the conditions of the law must fail.

::: figure fig:ssm-yields {fig=f1-10-yields width=0.8}
Estimates of the energy of the Trinity test, in kilotons of TNT. From the top: the blast law with $\xi_0 = 1$ from Chapter 5, and with $\xi_0 = 1.033$ of this section. The bar of the second is the range of the early and the late points. Then come Taylor's estimate of 1950, the value of the Department of Energy, and the value of Selby and colleagues with its uncertainty.
:::

Two conditions are weak. The first is the gas. In the fireball the air is hot enough to break its molecules apart. That takes energy, and the air then acts as a gas with a smaller $\gamma$. With $\gamma = 1.3$ and $\xi_0 = 0.974$, the same fit gives 22.3 kt. The second is the energy itself. The law counts only the energy that the air carries. Energy that leaves the fireball as light is not in $E$. The photographs by themselves cannot tell these two apart. Still, they give the energy to within about a third, from one page of reasoning and a table of radii.

::: example ex:ssm-fireball-later (The fireball at 0.1 s)
Use @eq:ssm-blast with $E = 16.6$ kt, $\rho_0 = \qty{1.2}{kg/m^3}$ and $\xi_0 = 1.033$. Find the radius of the front at $t = \qty{0.1}{s}$, and test the condition of a strong shock there, with $p_0 = \qty{1e5}{Pa}$.

*The radius.* $E t^{2}/\rho_0 = 6.93 \times 10^{13} \times 0.01/1.2\ \unit{m^5} = \qty{5.78e11}{m^5}$. Its fifth root is 225 m, so $R = 1.033 \times 225 = \qty{232}{m}$.

*The speed and the pressure.* $U = \frac{2}{5} R/t = \qty{930}{m/s}$. By @eq:ssm-jump, $p_2 = 2 \times 1.2 \times 930^{2}/2.4\ \unit{Pa} = \qty{8.6e5}{Pa}$, or $8.6\,p_0$.

*The condition.* The pressure behind the front is only about 9 times that of the air ahead. The front is no longer a strong shock, and the law is near its end.

*Check.* The pressure behind the front falls as $U^{2} \propto t^{-6/5}$. By the law it would reach $p_0$ at 0.60 s, at a radius of 477 m. Long before that, $p_0$ must come back into the list, and the front slows to a sound wave.
:::

::: check chk:ssm-blast
1. The front of a blast is at 130 m after 25 ms. Find its speed, and the density and the pressure right behind it, for $\gamma = 1.4$ and $\rho_0 = \qty{1.2}{kg/m^3}$.
2. The same radii are fitted with $\xi_0 = 0.974$ instead of 1.033. By what factor does the energy change?
3. Why can the density right behind a strong front be at most $(\gamma + 1)/(\gamma - 1)$ times $\rho_0$, however strong the front?
:::
