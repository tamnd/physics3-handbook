---
title: The milestone check
---

The milestone of this book is the energy of the Trinity test from the photographs of its fireball, as G. I. Taylor found it in 1950. Chapter 5 found the law of the front from the dimensions alone, and Chapter 10 found its constant. This page puts the two steps together with the 25 points of Taylor. Do each step on paper before you read the result. If a step is difficult, read the section in brackets again.

## The law from the dimensions

A point release of energy $E$ into air of density $\rho_0$ makes a front of radius $R$ at the time $t$. Only one dimensionless group can be made from $R$, $t$, $E$ and $\rho_0$, so the radius obeys @eq:bpi-blast, with a constant $S(\gamma)$ that the groups cannot give (@sec:bpi-trinity). On log-log axes the law is a line of slope $\frac{2}{5}$.

The data set `taylor-trinity` holds 25 points, from 11.1 m at 0.10 ms to 185 m at 62 ms. The fit to the 24 points from 19.9 m on gives the slope $0.390 \pm 0.002$, close to $\frac{2}{5}$. With $S = 1$, the frame at 25.0 ms and 130 m gives 17.0 kt, and the geometric mean of the 24 points gives $19.5 \pm 0.5$ kt (@ex:bpi-trinity-energy). One kiloton is $\qty{4.184e12}{J}$.

## The constant from self-similarity

Behind the front the profiles of the flow keep their shape, and the energy is a pure number $\alpha$ times $\rho_0 R^{5}/t^{2}$ (@eq:ssm-alpha). For air, with $\gamma = 1.4$, $\alpha = 0.851$, so $S = \xi_0 = 0.851^{-1/5} = 1.033$ (@eq:ssm-blast). The energy goes as $\xi_0^{-5}$, so the value of Chapter 5 falls by the factor $1.175$.

## The energy and its uncertainty

The fit with the exponent fixed at $\frac{2}{5}$ gives $E = 16.6 \pm 0.4$ kt, where the uncertainty comes from the scatter of the points (@ex:ssm-trinity-energy). The scatter is not the whole story. The 13 early points give 17.8 kt and the 11 late points give 15.3 kt, so the result is $E = 17 \pm 1$ kt for $\gamma = 1.4$.

| Estimate | Energy (kt) |
| --- | --- |
| blast law, $S = 1$, mean of 24 points | $19.5 \pm 0.5$ |
| blast law, $\xi_0 = 1.033$ | $17 \pm 1$ |
| Taylor, 1950 | 16.8 |
| Department of Energy | 21 |
| Selby and colleagues, 2021 | $24.8 \pm 2.0$ |

The blast law gives about two thirds of the yield of Selby and colleagues (@fig:ssm-yields). The gap is far larger than the uncertainty of the fit, so a condition of the law fails. The hot air of the fireball acts as a gas with a smaller $\gamma$, and light carries energy out of the fireball. Still, one page of dimensional analysis and a table of radii give the energy to within about a third.

## Check yourself

1. Take $\gamma = 1.3$, so $\xi_0 = 0.974$. Find the energy from the fit with the exponent fixed.
2. Find the energy from the first point, 11.1 m at 0.10 ms, with $\alpha = 0.851$. Why is it far below the others?
3. Take the yield of Selby and colleagues and $\gamma = 1.4$. What radius should the front have at 25.0 ms?

Answers. 1. The energy goes as $\xi_0^{-5}$, so $16.6 \times (1.033/0.974)^{5} = 22.3$ kt. 2. $E = \alpha \rho_0 R^{5}/t^{2} = 0.851 \times 1.2 \times 11.1^{5}/(1.0 \times 10^{-4})^{2} = \qty{1.72e13}{J}$, or 4.1 kt. So early, the energy is not yet all in the motion of the air, and the condition of a point release does not hold. 3. $R = 1.033 \times (1.038 \times 10^{14} \times 0.0250^{2}/1.2)^{1/5} = \qty{145}{m}$, 11 % more than the 130 m of the photograph. Since $E$ goes as $R^{5}$, a gap of 11 % in the radius is a gap of a factor 1.7 in the energy.
