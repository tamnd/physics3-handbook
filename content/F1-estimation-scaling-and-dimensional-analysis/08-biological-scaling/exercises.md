---
title: Exercises
---

## Allometry and the surface

::: exercise exr:bio-factors {level=1 kind=computation}
(a) A quantity grows as $m^{2/3}$. By what factor does it grow when the mass grows by the factor 27? (b) Another quantity doubles when the mass grows by the factor 16. Find its exponent. (c) For animals of one shape, $m \propto L^{3}$. Show that $y \propto m^{\alpha}$ means $y \propto L^{3\alpha}$.
:::

::: exercise exr:bio-crab-phase2 {level=2 kind=data}
Huxley's table goes on to the larger crabs, in which the claw weighs half as much as the rest of the body or more (@fig:bio-exr-crab). The 10 groups of the second phase are below, in milligrams [@huxley1932].

| $x$ | 872.4 | 983.1 | 1079.9 | 1165.5 | 1211.7 | 1291.3 | 1363.2 | 1449.1 | 1807.9 | 2235.0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $y$ | 417.6 | 460.8 | 537.0 | 593.8 | 616.8 | 670.0 | 699.3 | 777.8 | 1009.1 | 1380.0 |

(a) Fit a line to $\log_{10} y$ against $\log_{10} x$, and give the slope with its standard uncertainty. (b) Compare it with Huxley's value 1.255 and with the slope of the young crabs. (c) Find the share $y/x$ of the first and of the last group. Is the growth still allometric?
:::

::: figure fig:bio-exr-crab {fig=f1-08-exr-crab width=0.8}
Huxley's young crabs with their fitted line, and the larger crabs of the second phase, for @exr:bio-crab-phase2.
:::

::: exercise exr:bio-rubner-man {level=1 kind=computation}
Kleiber gives the constant of Meeh's formula for people as $K = 12.3$ square decimetres for each $\mathrm{kg}^{2/3}$ [@kleiber1947]. (a) Find the area of the skin of a person of 70 kg. (b) Find the power of this person at rest by Rubner's rule of 1000 kcal for each square metre each day. (c) Compare it with Kleiber's law.
:::

::: exercise exr:bio-sphere {level=1 kind=derivation}
Richet found the surface of his rabbits as if they were spheres of the density of water [@kleiber1947]. (a) Show that a sphere of water of mass $m$ in kilograms has the area $4.84\, m^{2/3}$ square decimetres. (b) A person has $K = 12.3$ in the same units. How many times larger is the skin of a person than the surface of a sphere of the same mass? (c) Give two reasons why.
:::

## Kleiber's law and the data

::: exercise exr:bio-residuals {level=2 kind=data}
@fig:bio-exr-residuals shows the residuals of your fit in the lab, with the number of each group of Kleiber's table. The birds are the hen (9), the pigeon (10) and the ring dove (13). (a) Use your residuals to find the mean residual of the three birds. (b) Find its standard uncertainty from the standard deviation $s$ of the residuals of the lab. (c) Do the birds lie on the line of the mammals? (d) Why do the data not show that birds and mammals follow the same law?
:::

::: figure fig:bio-exr-residuals {fig=f1-08-exr-residuals width=0.8}
The residuals of the fit of @sec:bio-kleiber-lab, numbered as the rows of Kleiber's table, for @exr:bio-residuals.
:::

::: exercise exr:bio-local-exponent {level=2 kind=computation}
The parabola of @eq:bio-parabola, fitted to `mammal-bmr`, has $c_1 = 0.7179 \pm 0.0076$ and $c_2 = 0.0365 \pm 0.0054$. The covariance of $c_1$ and $c_2$ is $7.1 \times 10^{-6}$. (a) Show that the local exponent is $c_1 + 2 c_2 \log_{10} m$. (b) Find it at 100 kg and at 10 g, each with its standard uncertainty. (c) Find the uncertainty at 10 g again without the covariance. Why does the covariance matter? (d) At which masses is the local exponent 2/3 and 3/4 (@fig:bio-exr-local)?
:::

::: figure fig:bio-exr-local {fig=f1-08-exr-local width=0.8}
The local exponent of the parabola fitted to the mammals of `mammal-bmr`, with its band of one standard uncertainty, for @exr:bio-local-exponent.
:::

::: exercise exr:bio-two-point-error {level=2 kind=data}
Kleiber's table gives the female rat of 0.173 kg with 20.2 kcal per day, and the cow of 388 kg with 6421 kcal per day. (a) Find the exponent from these two groups only. (b) Estimate its uncertainty from the scatter $s$ of the lab. (c) Compare it with the fit to all 13 groups.
:::

::: exercise exr:bio-best-intercept {level=3 kind=derivation}
A line $Y = a + \alpha X$ with a fixed slope $\alpha$ is fitted to $n$ points. (a) Show that the best intercept is the mean of $Y - \alpha X$. (b) Show that the sum of the squares of the residuals is $S(\alpha) = S_\text{min} + S_{XX} (\alpha - \hat\alpha)^{2}$. (c) In the lab, $S_\text{min} = 0.012257$ and $S(3/4) = 0.015649$, with $\hat\alpha = 0.7376$. Find $S_{XX}$, and from it the standard uncertainty of the slope.
:::

## Models and clocks of the body

::: exercise exr:bio-network-count {level=1 kind=computation}
A network splits each tube into three (@fig:bio-exr-network). (a) How many tubes has level 2? (b) Find $\beta$ and $\gamma$ by the rules of @sec:bio-models. (c) The last level of a network of this kind is $k = 10$. How many capillaries has it? (d) Show that the total cross-section of the tubes is the same at each level.
:::

::: figure fig:bio-exr-network {fig=f1-08-exr-network width=0.5}
A network that splits each tube into three, for @exr:bio-network-count.
:::

::: exercise exr:bio-elastic {level=2 kind=derivation}
Two columns follow elastic similarity (@fig:bio-exr-elastic). The second is 4 times as long and 8 times as thick as the first. (a) Show that they obey @eq:bio-elastic. (b) Find the ratio of their masses. (c) Check that $d \propto m^{3/8}$ and $l \propto m^{1/4}$ for this ratio. (d) By what factor would each length grow for this ratio of masses, if the shape stayed the same?
:::

::: figure fig:bio-exr-elastic {fig=f1-08-exr-elastic width=0.5}
Two columns of elastic similarity, for @exr:bio-elastic.
:::

::: exercise exr:bio-network-volume {level=3 kind=derivation}
In the network of @sec:bio-models, the blood in the tubes of level $k$ has the volume $V_k = n^{k} \pi r_k^{2} l_k$. (a) Show that $V_k = V_0\, n^{-k/3}$. (b) Sum the volumes of all $N + 1$ levels, and show that for many levels the sum is $V_0/(1 - n^{-1/3})$. Find this factor for $n = 2$. (c) Show that $V_0 \propto N_\mathrm{c}^{4/3}$ for capillaries of one size, and so derive @eq:bio-network.
:::

::: exercise exr:bio-mouse-food {level=2 kind=estimation}
Estimate the dry food that a house mouse of 20 g eats in a day. Assume that it follows Kleiber's law at rest, and that its mean power over a day is 3 times this. Take 15 kJ for each gram of dry food. Give the food also as a share of the mass of the mouse, and compare it with the shrew of @ex:bio-shrew-elephant.
:::

::: exercise exr:bio-human-beats {level=2 kind=computation}
A person has a heart rate of 70 per minute at rest and lives 80 years. (a) Find the heartbeats in this life. (b) Find the heart rate of a person of 70 kg by Brody's law. (c) Compare the heartbeats of (a) with the median of the mammals. (d) How long would the person live with the median number of beats?
:::
