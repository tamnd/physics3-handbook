---
title: Boiling an egg
---

Recipes give a boiled egg a time in minutes, but the right time depends on the egg and on the kitchen. The egg is a good test of the last section. Its shape is simple, its inside is mostly water, and the state of its yolk shows how hot the inside became. In this section we find the time for a soft yolk and for a hard one. Then we see how it changes with the size of the egg, the start from the fridge and the height of the kitchen.

## A model egg

A real egg has a shell, a white and a yolk, and it is longer than it is wide. Our model egg is a sphere of one material (@fig:cok-egg-model). We give it the density of water, $\rho = \qty{1000}{kg/m^3}$, so a $\qty{60}{g}$ egg has the radius
$$ R = \left(\frac{3m}{4\pi\rho}\right)^{1/3} = \left(\frac{3 \times \qty{0.060}{kg}}{4\pi \times \qty{1000}{kg/m^3}}\right)^{1/3} = \qty{2.43}{cm} . $$
For the yolk we use the portions of the USDA tables. A large egg of $\qty{50}{g}$ without its shell has a yolk of $\qty{17}{g}$ and a white of $\qty{33}{g}$ [@usda2019sr]. The yolk is 34 percent of the mass. If the yolk is a sphere at the centre with the same density, its radius is $0.34^{1/3}R = 0.70\,R$.

::: figure fig:cok-egg-model {fig=b1-06-egg-model width=0.85}
(a) An egg in section, with its shell, white and yolk. (b) The model egg: a sphere of radius $R$ with the density of water and one value of $D$ throughout. The edge of the yolk is at $0.70\,R$.
:::

The thermal diffusivity of the model is $D = \qty{1.5e-7}{m^2/s}$. Vega and Mercadé-Prieto give $\qty{1.41e-7}{m^2/s}$ for egg white, $\qty{1.22e-7}{m^2/s}$ for yolk and $\qty{1.53e-7}{m^2/s}$ for water. In their own model of an egg they use $\qty{1.5e-7}{m^2/s}$ [@vega2011]. The thin shell and the air cell at the blunt end are left out.

## Heat in a sphere

Why should a sphere need its own formula, when the slab already gave a time? In a sphere the heat comes in from all sides at once, and the inner layers are smaller than the outer ones. The heat equation of @sec:cok-diffusion takes a different form when the temperature depends only on the distance $r$ from the centre. For a sphere that starts at $T_0$ and whose surface is held at $T_\mathrm{w}$ from $t = 0$, with $\theta = (T - T_\mathrm{w})/(T_0 - T_\mathrm{w})$ as before, the solution is
$$ \theta = \sum_{n=1}^{\infty} 2\,(-1)^{n+1}\,\frac{\sin(n\pi r/R)}{n\pi r/R}\,e^{-n^2 t/\tau} , \qquad \tau = \frac{R^2}{\pi^2 D} . $$ {#eq:cok-sphere-series}
We state it without proof (math3:N9). At the centre, $r \to 0$, each ratio $\sin(n\pi r/R)/(n\pi r/R)$ tends to 1, and $\theta_\mathrm{c} = 2\sum_n (-1)^{n+1} e^{-n^2 t/\tau}$.

For the $\qty{60}{g}$ egg, $\tau = (\qty{0.02429}{m})^2/(\pi^2 \times \qty{1.5e-7}{m^2/s}) = \qty{398}{s}$, or 6.6 minutes. Once $t$ is larger than $\tau$, the second term is less than $e^{-3} = 5$ percent of the first. Then the first term is enough at the centre. Set $\theta_\mathrm{c} = 2e^{-t/\tau}$ and solve for the time at which the centre reaches $T_\mathrm{c}$:
$$ t = \frac{R^2}{\pi^2 D}\,\ln\frac{2\,(T_\mathrm{w} - T_0)}{T_\mathrm{w} - T_\mathrm{c}} . $$ {#eq:cok-egg-time}
@eq:cok-egg-time holds for a sphere with a uniform start, a surface held at a fixed temperature and a constant $D$. The time it gives must also be longer than $\tau$. @fig:cok-egg-centre compares it with the full series. Like the slab, the time grows as $R^2$; the logarithm holds the temperatures.

::: figure fig:cok-egg-centre {fig=b1-06-egg-centre width=0.8}
The temperature at the centre of the model egg of $\qty{60}{g}$ in boiling water, from $\qty{4}{°C}$, against the time. The solid curve is the full series of @eq:cok-sphere-series, the dashed curve its first term. The two differ by $\qty{3.5}{K}$ at $t = \tau = \qty{6.6}{min}$ and by less than $\qty{0.5}{K}$ after $1.5\tau$.
:::

## A soft yolk and a hard one

Egg proteins set at different temperatures. A yolk becomes thick near $\qty{63}{°C}$ to $\qty{65}{°C}$, and it is firm and crumbly when it has reached about $\qty{85}{°C}$ [@vega2011]. We use two rules for the model. An egg is *soft-boiled* when the edge of its yolk, at $r = 0.70\,R$, reaches $\qty{63}{°C}$. The white is then set and the yolk inside is still liquid. An egg is *hard-boiled* when its centre reaches $\qty{85}{°C}$. @fig:cok-egg-profile shows the temperature across the egg at the two moments.

::: figure fig:cok-egg-profile {fig=b1-06-egg-profile width=0.85 interactive=cok-egg}
The temperature across the model egg of $\qty{60}{g}$ in boiling water, from $\qty{4}{°C}$, against the distance from the centre, from @eq:cok-sphere-series. The upper curve is at the hard-boiled time, $\qty{16.9}{min}$, and the lower curve at the soft-boiled time, $\qty{4.8}{min}$. The dashed line marks the edge of the yolk, and the dotted lines $\qty{63}{°C}$ and $\qty{85}{°C}$. In the moving figure, sliders set the mass of the egg, its start temperature and the water temperature. The soft-boiled time comes from the full series and the hard-boiled time from @eq:cok-egg-time, as in the text. The egg in section shows where it is above $\qty{63}{°C}$ and above $\qty{85}{°C}$ at each.
:::

::: example ex:cok-egg-60 (A 60 gram egg)
An egg of $\qty{60}{g}$ goes into water boiling at $\qty{100}{°C}$. How long does it take to become hard-boiled when it comes from a fridge at $\qty{4}{°C}$, and when it comes from a room at $\qty{20}{°C}$?

*Estimate.* $\tau$ is about 7 minutes. The ratio $2 \times 96/15$ is near 13, whose logarithm is between 2 and 3, so the time is between 14 and 20 minutes.

*Solution.* From the fridge, by @eq:cok-egg-time,
$$ t = \qty{398.4}{s} \times \ln\frac{2 \times (100 - 4)}{100 - 85} = \qty{398.4}{s} \times \ln 12.8 = \qty{398.4}{s} \times 2.549 = \qty{1016}{s} , $$
which is $\qty{16.9}{min}$. From the room, the ratio is $2 \times 80/15 = 10.67$, with the logarithm 2.367, so $t = \qty{398.4}{s} \times 2.367 = \qty{943}{s}$, or $\qty{15.7}{min}$.

*Check.* Both times are more than twice $\tau$, so the first term is enough; the full series agrees to a second. The soft-boiled times are $\qty{4.8}{min}$ from the fridge and $\qty{3.8}{min}$ from the room. They need the full series, because the edge of the yolk reaches $\qty{63}{°C}$ before $t = \tau$.
:::

So a start at room temperature saves 1.2 minutes for a hard egg, 7 percent of the time. For a soft egg it saves 1.0 minute, a fifth of the time. The start matters most when the time is short. This answers the second question of the Predict box.

## Large and small eggs

Eggs are sold by size, from about $\qty{45}{g}$ to $\qty{70}{g}$. All have about the same shape, so by @eq:cok-mass-law the time grows as $m^{2/3}$. @fig:cok-egg-mass shows the hard-boiled and soft-boiled times of the model for five masses. The hard time grows from $\qty{14.0}{min}$ at $\qty{45}{g}$ to $\qty{18.8}{min}$ at $\qty{70}{g}$, from the fridge. An egg 40 percent heavier needs $1.4^{2/3} = 1.25$ times as long.

::: figure fig:cok-egg-mass {fig=b1-06-egg-mass width=0.8}
The hard-boiled and soft-boiled times of the model egg against its mass, from @eq:cok-sphere-series. The water boils at $\qty{100}{°C}$, and the egg starts at $\qty{4}{°C}$ (solid) or at $\qty{20}{°C}$ (dashed).
:::

## Eggs on a mountain

Water boils when the pressure of its vapour equals the pressure of the air. On a mountain the air pressure is lower, so the water boils at a lower temperature. On the top of Fansipan, at $\qty{3143}{m}$ the highest point of Vietnam, the standard atmosphere gives a pressure of $\qty{68.9}{kPa}$ [@ussa1976]. The saturation curve of water in the data set `water-properties` gives the boiling point at this pressure, $\qty{89.5}{°C}$ [@lemmon2026]. @fig:cok-fansipan shows the boiling point against the height.

::: figure fig:cok-fansipan {fig=b1-06-fansipan width=0.8}
The boiling point of water against the height above the sea. It comes from the pressure of the standard atmosphere [@ussa1976] and the saturation curve of water [@lemmon2026]. The dot marks the top of Fansipan, $\qty{3143}{m}$ and $\qty{89.5}{°C}$.
:::

::: example ex:cok-fansipan (A hard egg on Fansipan)
How long does the egg of @ex:cok-egg-60 take to become hard-boiled on the top of Fansipan, from $\qty{4}{°C}$?

*Estimate.* The water is $\qty{10.5}{K}$ cooler, so it is only $\qty{4.5}{K}$ above the target, against $\qty{15}{K}$ at sea level. The logarithm grows, and so does the time.

*Solution.* By @eq:cok-egg-time with $T_\mathrm{w} = \qty{89.5}{°C}$,
$$ t = \qty{398.4}{s} \times \ln\frac{2 \times (89.5 - 4)}{89.5 - 85} = \qty{398.4}{s} \times \ln 38.0 = \qty{398.4}{s} \times 3.638 = \qty{1449}{s} , $$
which is $\qty{24.2}{min}$, 43 percent longer than at sea level.

*Check.* The time is more than $\tau$, so the first term holds. The answer is sensitive to the setting temperature. With $T_\mathrm{c}$ near $T_\mathrm{w}$ the logarithm grows without limit, and in water boiling below $\qty{85}{°C}$ the centre never reaches $\qty{85}{°C}$. A soft egg suffers less, $\qty{6.0}{min}$ against $\qty{4.8}{min}$.
:::

The model has limits. It holds the surface at the water temperature, while a cold egg first cools the water around it. It leaves out the shell, and it gives the white and the yolk one value of $D$. Vega and Mercadé-Prieto used baths of $\qty{60}{°C}$ to $\qty{70}{°C}$. There an egg warms faster than a conduction model with the diffusivity of egg white predicts [@vega2011]. A model of this kind gives the trends, $R^2$, the logarithm and the boiling point, better than the minutes. The rules matter as well. Many recipes boil a hard egg from the fridge for 10 to 12 minutes. In the model its centre is then between $\qty{58}{°C}$ and $\qty{69}{°C}$, where the yolk is only starting to set. Our rule of $\qty{85}{°C}$ asks for a firmer egg than most cooks want.

::: check chk:cok-egg
1. The model egg of $\qty{60}{g}$ has $\tau = \qty{398}{s}$. What is $\tau$ for an egg of $\qty{30}{g}$ of the same shape?
2. By @eq:cok-egg-time, how long does the egg of $\qty{60}{g}$ need to reach $\qty{70}{°C}$ at its centre, from $\qty{4}{°C}$ in water at $\qty{100}{°C}$?
3. Why does a start at room temperature shorten the soft-boiled time by a larger part than the hard-boiled time?
:::
