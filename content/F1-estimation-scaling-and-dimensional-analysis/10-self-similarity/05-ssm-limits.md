---
title: Where self-similarity ends
---

Each self-similar solution in this chapter holds for a time and then fails. The sugar reaches the top of the glass, the water stops in the tube, and the blast becomes a sound wave. In each case a scale that was left out of the list comes back. This section finds the scales, and the window of time between them. It ends with problems whose exponent the dimensions cannot give at all.

## The blast becomes a sound wave

The law of the blast left out the pressure $p_0$ of the air ahead. With $p_0$ back in the list, the problem has a length of its own. The energy $E$ fills a ball of the radius
$$ R_0 = \left( \frac{E}{p_0} \right)^{1/3} $$ {#eq:ssm-r0}
with the pressure $p_0$. For the 16.6 kt of Trinity, $E = \qty{6.93e13}{J}$. With $p_0 = \qty{1e5}{Pa}$, $R_0$ is 885 m. While $R$ is much smaller than $R_0$, the air inside the front holds far more energy per volume than the air ahead. The shock is then strong. At $R = \qty{37}{m}$, 1 ms after the start, @eq:ssm-jump gives $p_2 = 2200\,p_0$. At 25 ms the front is at 134 m, and $p_2 = 46\,p_0$. At 0.1 s it is down to $9\,p_0$, as @ex:ssm-fireball-later found.

Far out, the front is a weak pressure wave, and a weak pressure wave moves at the speed of sound, 343 m/s at 20 °C. Then $R$ grows by about 343 m in each second, and the shape of the wave no longer scales with $R$. By @eq:ssm-blast, $U = \frac{2}{5} R/t$ falls to the speed of sound at 0.53 s and 452 m, about half of $R_0$. The real front passes from one law to the other over this range of times.

@fig:ssm-blast-end shows the two limits. All the points of Taylor's table lie below 190 m, so well inside $R_0$. That is why the law fits them so well. The law also fails at the start, for another reason. The bomb had a size of about a metre and a mass of a few tonnes. While the front has swept up less air than this mass, the material of the bomb carries the energy, and the list lacks it. The air in a ball of 10 m holds about 5 t. So the law holds between some 10 m and some 400 m, a factor of about 40 in the radius.

::: figure fig:ssm-blast-end {fig=f1-10-blast-end width=0.84 interactive=ssm-blast-front}
The radius of the front of a blast of 16.6 kt against the time, on log scales. Solid: the law of the strong blast, @eq:ssm-blast. Dashed: a front that goes on at the speed of sound from the point where the law gives this speed, the hollow dot. Points: the radii of Taylor's table. The dotted line marks $R_0 = (E/p_0)^{1/3}$.
:::

## The rise stops at the height of Jurin

The tube of @sec:ssm-rising-liquids has the same two limits. With the weight in the equation of the flow, the rise has a closed form. Write $x = h/h_\text{J}$. Then
$$ \frac{t}{\tau_\text{J}} = -x - \ln(1 - x) , $$ {#eq:ssm-rise-full}
with $h_\text{J}$ from @eq:ssm-jurin and $\tau_\text{J}$ from @eq:ssm-tau-jurin. For small $x$, the right side is $x^{2}/2$ to the lowest order, and @eq:ssm-washburn comes back. Near $x = 1$, the logarithm grows without a limit, and the column comes close to $h_\text{J}$ but never passes it.

@fig:ssm-wick-stop uses values that look like a paper towel. The front reaches 1.2 cm in 6 s and 3 cm in 43 s, close to the root law. At 6 cm, half of $h_\text{J}$, it is 1.2 times below the root law, and at 9 cm it is 1.5 times below. A real strip also loses water by evaporation from its sides, so it can stop below $h_\text{J}$. At the other end, the first millimetres take less than a second. There the mass of the water and the shape of the meniscus still matter, and the root law needs a few seconds to set in.

::: figure fig:ssm-wick-stop {fig=f1-10-wick-stop width=0.8 interactive=ssm-wick-front}
The height of the wet front in a strip of paper towel against the time, from @eq:ssm-rise-full. The values $h_\text{J} = \qty{12}{cm}$ and $\tau_\text{J} = \qty{1150}{s}$ are chosen to look like a paper towel. Dashed: the law of Lucas and Washburn. Dotted: $h_\text{J}$.
:::

## A window of time

The three cases have the same form. The solution holds while $t$ is long next to each time of the start and short next to each time of the walls:
$$ t_1 \ll t \ll t_2 . $$ {#eq:ssm-window}
Here $t_1$ is the longest time of the start, and $t_2$ is the shortest time of the walls. In this window the problem has forgotten how it started, and it has not yet felt where it ends. Barenblatt calls such a solution an **intermediate asymptotic** [@barenblatt2003]. For the sugar, $t_1$ is the time to dissolve, and $t_2$ is $H^{2}/D$. For the blast, they are the times for the front to reach about 10 m and about 400 m. For the tube, $t_1$ is the start time $\rho r_\text{t}^{2}/(8\mu)$ of @sec:ssm-rising-liquids, and $t_2$ is $\tau_\text{J}$.

The window also tells you how to test a law of growth. On a log-log plot the data follow a straight line only inside the window. A fit over all the points, with the start and the end, gives a wrong exponent, as Chapter 9 found for the tails of distributions.

## Exponents that the dimensions do not give

In the ink, the blast and the tube, the list of quantities fixed the exponent. Some problems are not like this. A shock that runs inward, into a point, is one of them. Think of a spherical shell of gas that a short push has sent inward. The front closes on the centre and gets faster and stronger as it goes. Guderley solved this problem in 1942 [@guderley1942]. Near the centre, the radius falls as
$$ R \propto (t_\text{c} - t)^{\beta} , $$ {#eq:ssm-guderley}
where $t_\text{c}$ is the time when the front reaches the centre. For $\gamma = 1.4$, $\beta = 0.717$.

Why do the dimensions not give $\beta$? For the outgoing blast, the energy $E$ stays in the flow, and it brings its own unit into the list. In the shock that runs inward, no quantity of this kind stays fixed. The pressure at the front grows. But the energy in the shrinking region near the front falls, because most of the energy stays in the gas farther out. What stays from the start is a constant with a unit that contains the power $\beta$. Its unit is not known until $\beta$ is known. The exponent comes out of the equations of the flow, as the one value for which the profile behind the front is smooth. Barenblatt calls this **self-similarity of the second kind** [@barenblatt2003]. In the first kind, the dimensions give the exponent, as in @eq:ssm-blast.

The spreading drop of @sec:ssm-rising-liquids lies between the two. The dimensions gave a function of two groups, and one more law, the law of the edge, made it a power with the exponent 1/10. In such cases a data collapse, as in @sec:ssm-similarity-variable, finds the exponent from measurements. You change the exponent until the curves of all the times fall onto one curve.

::: check chk:ssm-limits
1. Find $R_0$ of @eq:ssm-r0 for a blast of $\qty{4e9}{J}$ in air with $p_0 = \qty{1e5}{Pa}$.
2. The column in a tube stands at half of $h_\text{J}$. Find the time in units of $\tau_\text{J}$ from @eq:ssm-rise-full.
3. A fit of a law of growth over all the points gives a smaller exponent than a fit over the early points. What does that say about the window?
:::
