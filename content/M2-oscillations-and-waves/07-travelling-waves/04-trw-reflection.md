---
title: Reflection and transmission
---

Now we return to the [knot]{.idx key="knot between two strings"} of @fig:trw-opening. A wave comes along one string and reaches a second string with a different impedance. How much of it goes on, and how much comes back? Two conditions at the knot are enough to answer. After that we take the limits of a fixed end, a free end and an end held by a dashpot.

## Two strings joined at a knot

Tie a string with the impedance $Z_1$ to a string with the impedance $Z_2$, and pull both with the same tension $F_\mathrm{T}$. Put the knot at $x = 0$. A wave comes from the left. In general three waves are present: the [incident wave]{.idx key="wave!incident"} $f(x - v_1 t)$ and the reflected wave $g(x + v_1 t)$ on the left string, and the transmitted wave $h(x - v_2 t)$ on the right string. Let $w_\mathrm{i}$, $w_\mathrm{r}$ and $w_\mathrm{t}$ be the velocities that the three waves give to the string at the knot. Before the incident wave arrives, all three are zero.

::: derivation der:trw-join (The conditions at a join)
The first condition is that the string does not break. The two strings have the same height at the knot at each time, so the velocities agree too:
$$ w_\mathrm{i} + w_\mathrm{r} = w_\mathrm{t} . $$
The second condition is [Newton's second law]{.idx} for the knot. The knot has no mass, so the net force on it is zero. Along $x$, the two pulls are both $F_\mathrm{T}$ and cancel. Along $y$, the right string pulls on the knot with $F_\mathrm{T}\,\partial y/\partial x$ on its side, and the left string with $-F_\mathrm{T}\,\partial y/\partial x$ on its side. So the slope is the same on the two sides.

Now write each slope with a velocity. A wave that moves to the right has $\partial y/\partial x = -(1/v)\,\partial y/\partial t$, and a wave that moves to the left has $\partial y/\partial x = +(1/v)\,\partial y/\partial t$. The equal slopes give
$$ \frac{F_\mathrm{T}}{v_1}\,(w_\mathrm{i} - w_\mathrm{r}) = \frac{F_\mathrm{T}}{v_2}\,w_\mathrm{t} , \qquad\text{that is,}\qquad Z_1\,(w_\mathrm{i} - w_\mathrm{r}) = Z_2\,w_\mathrm{t} , $$
with $Z = F_\mathrm{T}/v$ from @eq:trw-z. Put $w_\mathrm{t}$ from the first condition into the second: $Z_1(w_\mathrm{i} - w_\mathrm{r}) = Z_2(w_\mathrm{i} + w_\mathrm{r})$. Solve for $w_\mathrm{r}$, and then use the first condition for $w_\mathrm{t}$.
:::

::: lean der:trw-join
Lean checks this derivation for $F_\mathrm{T} > 0$, $v_1 > 0$ and $v_2 > 0$, with $Z_1 = F_\mathrm{T}/v_1$ and $Z_2 = F_\mathrm{T}/v_2$. From the two conditions, with the slopes written with the velocities, it shows $Z_1(w_\mathrm{i} - w_\mathrm{r}) = Z_2 w_\mathrm{t}$, $w_\mathrm{r} = \mathcal{R} w_\mathrm{i}$ and $w_\mathrm{t} = \mathcal{T} w_\mathrm{i}$, with $\mathcal{R}$ and $\mathcal{T}$ from @eq:trw-coefficients. It also shows $1 + \mathcal{R} = \mathcal{T}$ and @eq:trw-energy.
:::

The result is $w_\mathrm{r} = \mathcal{R}\,w_\mathrm{i}$ and $w_\mathrm{t} = \mathcal{T}\,w_\mathrm{i}$, with
$$ \mathcal{R} = \frac{Z_1 - Z_2}{Z_1 + Z_2} , \qquad \mathcal{T} = \frac{2Z_1}{Z_1 + Z_2} . $$ {#eq:trw-coefficients}
$\mathcal{R}$ is the **reflection coefficient** and $\mathcal{T}$ is the **transmission coefficient**. They hold at each instant, so they hold for the displacements too, because all three displacements start at zero. The [reflected wave]{.idx key="wave!reflected"} is a copy of the incident wave, $\mathcal{R}$ times as high, and the [transmitted wave]{.idx key="wave!transmitted"} is a copy $\mathcal{T}$ times as high. The first condition gives $1 + \mathcal{R} = \mathcal{T}$ at once.

The two coefficients depend only on the ratio $Z_2/Z_1$, not on the shape of the wave. A pulse, a harmonic wave and any other shape split in the same way. When $Z_2 = Z_1$, $\mathcal{R} = 0$ and $\mathcal{T} = 1$: the wave passes with no echo. When $Z_2 > Z_1$, $\mathcal{R} < 0$ and the reflected wave is [upside down]{.idx key="reflection!with inversion"}. When $Z_2 < Z_1$, $\mathcal{R} > 0$ and $\mathcal{T} > 1$: the transmitted wave is higher than the incident wave.

The shapes of the pulses change too. At the knot each of them lasts the same time, but the transmitted pulse moves at $v_2$, so its length on the string is $v_2/v_1$ times the length of the incident pulse. The reflected pulse moves at $v_1$ and keeps the length of the incident pulse.

::: example ex:trw-join (A light string tied to a heavy string)
A string of \qty{1.0}{g/m} is tied to a string of \qty{4.0}{g/m}, and both are pulled with \qty{10}{N}. A pulse of the height \qty{6.0}{mm} comes along the light string. Find the heights of the reflected and the transmitted pulses, and the fraction of the energy that each carries.

*Solution.* The speeds are $v_1 = \sqrt{(\qty{10}{N})/(\qty{1.0e-3}{kg/m})} = \qty{100}{m/s}$ and $v_2 = \qty{50}{m/s}$. The impedances are $Z_1 = \sqrt{(\qty{10}{N})(\qty{1.0e-3}{kg/m})} = \qty{0.100}{kg/s}$ and $Z_2 = \qty{0.200}{kg/s}$. By @eq:trw-coefficients,
$$ \mathcal{R} = \frac{0.100 - 0.200}{0.100 + 0.200} = -\frac13 , \qquad \mathcal{T} = \frac{2 \times 0.100}{0.100 + 0.200} = \frac23 . $$
The reflected pulse is upside down and reaches \qty{2.0}{mm} below the line. The transmitted pulse is \qty{4.0}{mm} high and half as long as the incident pulse. The energy fractions are $\mathcal{R}^2 = 1/9 = 0.111$ reflected and $(Z_2/Z_1)\,\mathcal{T}^2 = 2 \times 4/9 = 8/9 = 0.889$ transmitted, by @eq:trw-energy below. They add up to 1.
:::

::: simulation sim:trw-join (Two strings on a grid) {sim=join}
The program `sims/M2/join` steps the wave equation on the two strings of @ex:trw-join, with a time step of \qty{50}{µs} and $v\,\Delta t/\Delta x = 1$ on each string, the choice that makes the grid exact (@sim:weq-string). The knot is a grid point that obeys Newton's second law. The reflected pulse has the height $-0.333333$ and the transmitted pulse $0.666667$ of the incident pulse, and the motion agrees with @eq:trw-coefficients to $3 \times 10^{-15}$. The energies are 0.111111 and 0.888889 of the incident energy. For $Z_2/Z_1$ from 0.1 to 10 the program agrees with @eq:trw-coefficients to $8 \times 10^{-15}$: for example $\mathcal{R} = 0.8182$ and $\mathcal{T} = 1.8182$ at $Z_2/Z_1 = 0.1$.
:::

## Energy at the join

The knot has no mass, so it stores no energy. All the power that comes in must leave in the two other waves. @sec:trw-impedance found that a wave on a string carries the power $Zw^2$, where $w$ is the velocity that it gives to the string. So
$$ Z_1 w_\mathrm{i}^2 = Z_1 w_\mathrm{r}^2 + Z_2 w_\mathrm{t}^2 , \qquad\text{that is,}\qquad \mathcal{R}^2 + \frac{Z_2}{Z_1}\,\mathcal{T}^2 = 1 . $$ {#eq:trw-energy}
Check it with @eq:trw-coefficients: $(Z_1 - Z_2)^2 + 4Z_1Z_2 = (Z_1 + Z_2)^2$. The coefficients [keep the energy]{.idx key="energy!conservation at a join"}, although no energy condition went into them. A transmitted pulse higher than the incident pulse does not make energy: when $Z_2 < Z_1$ the factor $Z_2/Z_1$ makes its share less than 1.

@fig:trw-rt-ratio and @fig:trw-energy-fractions draw @eq:trw-coefficients and @eq:trw-energy. The energy fractions are the same for $Z_2/Z_1$ and for $Z_1/Z_2$: on the log scale the curves are symmetric about the ratio 1. A wave that crosses the knot from the heavy string to the light string loses the same fraction as a wave that crosses the other way. The coefficients are not symmetric: only the sign of $\mathcal{R}$ tells which string is heavier.

::: figure fig:trw-energy-fractions {fig=m2-07-energy-fractions width=0.8}
The fractions of the energy that the reflected and the transmitted waves carry, against the ratio of the impedances. The two curves add up to 1 at each ratio. The dots are the join of @ex:trw-join.
:::

::: figure fig:trw-rt-ratio {fig=m2-07-rt-ratio width=0.8}
The reflection and the transmission coefficients against the ratio of the impedances, on a log scale. The dots are the join of @ex:trw-join. Toward the left the second string becomes a free end, and toward the right a fixed end.
:::

## A fixed end and a free end

An [end tied to a wall]{.idx key="string!fixed end"} cannot move. It is the limit $Z_2 \to \infty$, so $\mathcal{R} = -1$ and $\mathcal{T} = 0$. The pulse comes back upside down, with its full height, and it carries all the energy back.

@fig:trw-fixed-end shows a second way to see this. Think of the string as going on beyond the wall, with an upside-down [image]{.idx key="method of images"} of the pulse that moves toward the wall from the other side. The pulse and its image reach the wall together, and there they cancel at each time. So the sum obeys the wave equation and keeps the end still, and on the real string it is the motion. After the pulse has passed through the wall and the image has come out, the string carries the image: a pulse upside down that moves to the left.

::: figure fig:trw-fixed-end {fig=m2-07-fixed-end width=1 interactive=trw-image-pulse}
A pulse reflects at a fixed end, at three times. The dashed pulse beyond the wall is the image: an upside-down copy that moves to the left. At each time the string is the sum of the pulse and its image, on the left of the wall.
:::

An end tied to a light ring that slides on a smooth pole is a [free end]{.idx key="string!free end"}. The pole exerts no force along $y$ on the ring, so the slope of the string at the ring is zero. This is the limit $Z_2 \to 0$, so $\mathcal{R} = +1$: the pulse comes back upright, with its full height. Here the image is upright (@fig:trw-free-end). When the pulse and its image meet at the ring, they add, and the ring rises to twice the height of the pulse. This is $\mathcal{T} = 2$: the "transmitted wave" is the motion of the ring. The program `sims/M2/string` finds the height 2.000000 at a free end, and the height $-1.000000$ for the pulse that comes back from a fixed end.

::: figure fig:trw-free-end {fig=m2-07-free-end width=1}
A pulse reflects at a free end, a ring on a smooth pole, at three times. The image is upright. When the pulse is at the ring, the ring reaches twice the height $h$ of the pulse.
:::

Now go back to @fig:trw-predict. In (a) a heavy rope is tied to a light string, so $Z_2 < Z_1$. The reflected pulse is upright, and the pulse that goes on into the light string is higher than the incident pulse. In (b) the end is free, so an upright pulse of the full height comes back.

## An end held by a dashpot

@sec:trw-impedance found that a dashpot with $b = Z$ pushes on the end of a string exactly as more string would. A [dashpot]{.idx key="dashpot!at the end of a string"} with any $b$ acts on the end as a second string with $Z_2 = b$ would, because both need the force $bw$ to move at the velocity $w$. So the reflection coefficient at the dashpot is
$$ \mathcal{R} = \frac{Z - b}{Z + b} , $$
and the dashpot takes the fraction $1 - \mathcal{R}^2$ of the energy as heat.

@fig:trw-dashpot-end shows three dashpots. A weak dashpot, $b = Z/4$, is close to a free end, and $\mathcal{R} = 0.6$. A strong dashpot, $b = 4Z$, is close to a fixed end, and $\mathcal{R} = -0.6$. Each takes $1 - 0.36 = 0.64$ of the energy. With $b = Z$ nothing comes back: in `sims/M2/join` the reflected pulse is $3 \times 10^{-16}$ of the incident pulse, the round-off of the computer. A string that ends in this dashpot behaves as a [string with no end]{.idx key="string!matched end"}. The program uses such a dashpot at the far end of its second string, so that nothing comes back from there.

::: figure fig:trw-dashpot-end {fig=m2-07-dashpot-end width=1}
A string ends at a ring held by a dashpot with the constant $b$, for three values of $b$. Each row shows the reflected pulse after the incident pulse (dashed) has reached the end.
:::

::: check chk:trw-reflection
1. A string of \qty{4.0}{g/m} is tied to a string of \qty{1.0}{g/m}, at the same tension. A pulse comes along the heavy string. Find $\mathcal{R}$, $\mathcal{T}$ and the two energy fractions.
2. Show that $\mathcal{R} = -1$ and $\mathcal{T} = 0$ satisfy @eq:trw-energy for any $Z_2/Z_1$, and explain why this does not mean that they hold for any join.
3. A pulse reaches the end of a string held by a dashpot with $b = 2Z$. Find $\mathcal{R}$ and the fraction of the energy that the dashpot takes.
4. Why is the transmitted pulse in @fig:trw-join-pulses narrower than the incident pulse, while the reflected pulse is as wide?
:::

::: figure fig:trw-join-pulses {fig=m2-07-join-pulses width=1 interactive=trw-join}
A pulse at the join of a string of \qty{1}{g/m} and a string of \qty{4}{g/m}, at the tension \qty{10}{N}. (a) Before the pulse reaches the knot. (b) After. Compare the heights and the widths of the three pulses.
:::
