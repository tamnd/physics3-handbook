---
title: Two springs
---

A spring that is too stiff or too soft for a job can be changed: join a second spring to it. You can hang the second spring below the first, or put the two side by side. The two ways give opposite results, and Hooke's law (@law:spr-hooke) tells you how large each one is.

## Springs in series

Hang one spring from a hook, hang a second spring from its lower end, and put the load on the second spring. Two springs joined end to end in this way are *in series*. @fig:spr-series-parallel (b) shows two equal springs in series under a load.

How far does the pair stretch? Each spring in the pair carries the whole load. The lower spring holds the load, and the upper spring holds the lower spring and, through it, the load. If the springs are light, the upper spring feels the same force $F$ as the lower one. Each spring stretches by its own amount, and the stretches add:
$$ x = \frac{F}{k_1} + \frac{F}{k_2} , $$
where $k_1$ and $k_2$ are the spring constants of the two springs. The pair acts as one spring with the spring constant $k = F/x$, so
$$ \frac{1}{k} = \frac{1}{k_1} + \frac{1}{k_2} . $$ {#eq:spr-series}

Two equal springs in series stretch twice as far as one of them, so the pair has half the spring constant. This answers the Predict of the chapter, because a wire twice as long is like two short wires end to end. Each half carries the whole load and stretches as much as the short wire, so the long wire stretches twice as much. @sec:spr-materials builds on this idea.

## Springs in parallel

Now hang two springs side by side from the same beam, and join their lower ends with a light bar. Hang the load from the middle of the bar, so that the bar stays level. Two springs that share a load in this way are *in parallel*, @fig:spr-series-parallel (c).

The bar stays level, so both springs have the same extension $x$. They share the load, and their two pulls up on the bar add to the load: $F = k_1 x + k_2 x$. The pair acts as one spring with
$$ k = k_1 + k_2 . $$ {#eq:spr-parallel}

Two equal springs in parallel each carry half the load. Each one stretches half as far as a single spring would, so the pair has twice the spring constant of one of them. These rules hold for light springs below their limits of proportionality, with the load at the middle of the bar for springs in parallel.

::: figure fig:spr-series-parallel {fig=s14-12-series-parallel width=1 interactive=spr-series-parallel}
Springs of \qty{200}{N/m}, drawn to scale under the same load of \qty{10}{N}. (a) One spring. (b) Two springs in series. (c) Two springs in parallel, joined by a light bar. The dashed lines mark the bottom of each set with no load. Look at the extension of each set.
:::

::: example ex:spr-two (Two springs in series and in parallel)
Two equal springs each have $k_1 = k_2 = \qty{200}{N/m}$. A load of \qty{10}{N} hangs from them. Find the extension and the spring constant of the pair (a) in series and (b) in parallel.

Inputs: $k_1 = k_2 = \qty{200}{N/m}$, $F = \qty{10}{N}$. The springs are light, and the load stays below their limits of proportionality.

Estimate: a single spring would stretch by $10/200$ of a metre, \qty{5}{cm}. In series the extension should be about twice this, and in parallel about half.

(a) In series each spring carries the whole \qty{10}{N} and stretches by $F/k_1 = \qty{0.050}{m}$. The extensions add:
$$ x = \qty{0.050}{m} + \qty{0.050}{m} = \qty{0.100}{m} . $$
By @eq:spr-series, $1/k = 1/200 + 1/200$ in metres per newton, so $k = \qty{100}{N/m}$.

(b) In parallel each spring carries half the load, \qty{5.0}{N}, so
$$ x = \frac{\qty{5.0}{N}}{\qty{200}{N/m}} = \qty{0.025}{m} . $$
By @eq:spr-parallel, $k = \qty{200}{N/m} + \qty{200}{N/m} = \qty{400}{N/m}$.

Units: newtons divided by N/m give metres.

Check: in each case $F/k$ gives the same extension again: $10/100 = 0.100$ and $10/400 = 0.025$ in metres. The pair in series is four times as soft as the pair in parallel.
:::

In the moving version of @fig:spr-series-parallel you can switch between the two ways of joining the springs and change the load.

## A car on four springs

A car rests on four springs, one above each wheel, @fig:spr-car. The body of the car presses on all four at once, so the springs are in parallel and their spring constants add. Take a car whose springs each have $k = \qty{30000}{N/m}$, so the four together have $k = \qty{120000}{N/m}$. How far does the car sink when four people with a total mass of \qty{300}{kg} get in? Their weight of \qty{2943}{N} makes it sink by
$$ x = \frac{\qty{2943}{N}}{\qty{120000}{N/m}} = \qty{0.0245}{m} , $$
about \qty{2.5}{cm}.

::: figure fig:spr-car {fig=s14-12-car width=0.9}
A car seen from the side, with a spring between the body and each wheel. Two of the four springs are seen; the other two are behind them. (a) The car with nobody in it. (b) The same car with four people in it. The sink is drawn larger than it is. Look at the gap between the body and the wheels.
:::

The springs of a car are stiff, but not too stiff. On a bumpy road they let the wheels move up and down while the body moves much less. A load on a spring that you pull down and let go bobs up and down, and Volume M2 studies this motion. A stretched spring also stores energy, as Volume S15 shows.

::: check chk:spr-two-springs
1. Two springs of \qty{50}{N/m} hang in series. Find the spring constant of the pair.
2. The same two springs hang in parallel. Find the spring constant of the pair.
3. A load stretches one spring by \qty{4.0}{cm}. By how much does the same load stretch two such springs in series, and two in parallel?
4. Why does each spring of a pair in series carry the whole load?
5. A car rests on four springs of \qty{25000}{N/m} each. By how much does it sink when a person of \qty{70}{kg} gets in?
:::
