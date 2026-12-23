---
title: Relative velocity
---

In @sec:vel-relative a walker moved along a train, and two velocities on one line added as numbers. In a plane the same rule adds them as vectors.

## The rule

Every velocity is measured by an observer, and it is the velocity relative to that observer: a **relative velocity**. A boat moves on a river, and its velocity relative to the water is $\mathbf{v}_\text{BR}$, with B for the boat and R for the river. The water moves relative to the ground with $\mathbf{v}_\text{RG}$, with G for the ground. The velocity of the boat relative to the ground is the vector sum
$$ \mathbf{v}_\text{BG} = \mathbf{v}_\text{BR} + \mathbf{v}_\text{RG} . $$ {#eq:tdm-rel-sum}
Read the letters as a chain whose inner letters match: boat to river, river to ground, so boat to ground. The rule holds when all the speeds are much smaller than the speed of light, as in @sec:vel-relative.

## A boat across a river

::: example ex:tdm-boat (A boat across a river)
A river is \qty{60}{m} wide (made up). A boat moves at \qty{3.0}{m/s} relative to the water and points straight across. The current is \qty{2.0}{m/s} along the river. How long does the boat take to cross? How far down the river does it land? What is its speed relative to the ground?

Axes: let $x$ point along the river, with the current, and $y$ straight across, @fig:tdm-boat. Then $\mathbf{v}_\text{BR}$ has the parts 0 and \qty{3.0}{m/s}, and $\mathbf{v}_\text{RG}$ has the parts \qty{2.0}{m/s} and 0. Add the parts: $\mathbf{v}_\text{BG}$ has $v_x = \qty{2.0}{m/s}$ and $v_y = \qty{3.0}{m/s}$.

Time: only $v_y$ takes the boat across, so $t = \qty{60}{m} / \qty{3.0}{m/s} = \qty{20}{s}$.

Drift: in this time the current moves the boat $\qty{2.0}{m/s} \times \qty{20}{s} = \qty{40}{m}$ down the river.

Speed: the parts are perpendicular, so @eq:tdm-pythagoras gives $v_\text{BG} = \sqrt{2.0^2 + 3.0^2} = \sqrt{13} = \qty{3.61}{m/s}$. Its direction is 3 across for 2 along the river.

Check: in \qty{20}{s} at $\sqrt{13}$ m/s, the boat goes \qty{72.1}{m}. The straight line from the start to the landing point is $\sqrt{60^2 + 40^2} = \qty{72.1}{m}$ long too.
:::

::: figure fig:tdm-boat {fig=s14-05-boat width=1 interactive=tdm-river}
(a) A river \qty{60}{m} wide seen from above, with a current of \qty{2.0}{m/s}. The boat points straight across and lands \qty{40}{m} down the river. (b) The velocities: $\mathbf{v}_\text{BR}$ of \qty{3.0}{m/s} across plus $\mathbf{v}_\text{RG}$ of \qty{2.0}{m/s} along the river give $\mathbf{v}_\text{BG}$ of \qty{3.61}{m/s}.
:::

Does a faster current make the crossing take longer? No. It takes the boat farther down the river, but the crossing still takes \qty{20}{s}, because the current has no part across the river. To land straight across from the start, the boat must point a little up the river. Then a part of its velocity works against the current, and the crossing takes longer.

## A plane in a side wind

::: example ex:tdm-plane (A plane in a side wind)
A plane flies at \qty{250}{km/h} relative to the air and points north. The wind blows toward the east at \qty{60}{km/h} (made up). Find the velocity of the plane relative to the ground. In which direction must the pilot point the plane to go due north?

Rule: with P for the plane and A for the air, $\mathbf{v}_\text{PG} = \mathbf{v}_\text{PA} + \mathbf{v}_\text{AG}$.

Sum: with $x$ east and $y$ north, the parts of $\mathbf{v}_\text{PG}$ are $v_x = \qty{60}{km/h}$ and $v_y = \qty{250}{km/h}$. They are perpendicular, so $v_\text{PG} = \sqrt{60^2 + 250^2} = \sqrt{66\,100} = \qty{257}{km/h}$, and the direction is 60 east for 250 north, a little east of north, @fig:tdm-plane.

Due north: the sum must have no east part. So the pilot points the plane a little west, until the west part of $\mathbf{v}_\text{PA}$ is \qty{60}{km/h} and cancels the wind. The size of $\mathbf{v}_\text{PA}$ is still \qty{250}{km/h}, and it is now the long side of the triangle. So its north part is $\sqrt{250^2 - 60^2} = \qty{243}{km/h}$, and this is the speed over the ground.

Check: the plane goes north more slowly than its speed in the air, because a part of its velocity cancels the wind.
:::

::: figure fig:tdm-plane {fig=s14-05-plane width=0.9}
(a) The plane points north at \qty{250}{km/h} relative to the air. With a wind of \qty{60}{km/h} toward the east, it moves at \qty{257}{km/h} over the ground, a little east of north. (b) Pointed a little west, the plane goes due north at \qty{243}{km/h}.
:::

## Rain on a car

Rain falls straight down at \qty{6.0}{m/s} on a day with no wind (made up), and a car drives through it at \qty{15}{m/s}. With D for a drop and C for the car, @eq:tdm-rel-sum gives $\mathbf{v}_\text{DG} = \mathbf{v}_\text{DC} + \mathbf{v}_\text{CG}$. So the velocity of a drop relative to the car is a difference:
$$ \mathbf{v}_\text{DC} = \mathbf{v}_\text{DG} - \mathbf{v}_\text{CG} = \mathbf{v}_\text{DG} + (-\mathbf{v}_\text{CG}) . $$ {#eq:tdm-rain}
Relative to the car, the drops move \qty{15}{m/s} back and \qty{6.0}{m/s} down, @fig:tdm-rain. The size is $\sqrt{15^2 + 6.0^2} = \qty{16.2}{m/s}$, and the streaks on a side window slope 6 down for 15 back. A faster car gives flatter streaks, and a car at rest gives streaks straight down.

::: figure fig:tdm-rain {fig=s14-05-rain width=0.9}
(a) Seen from the ground, the rain falls straight down at \qty{6.0}{m/s} and the car moves at \qty{15}{m/s}. (b) Seen from the car, the drops move back and down at \qty{16.2}{m/s}, 6 down for 15 back.
:::

Each velocity is relative to something, so in each problem name the observer first, then write the chain of letters.

::: check chk:tdm-relative
1. A swimmer swims at \qty{1.2}{m/s} relative to the water, straight across a river with a current of \qty{0.5}{m/s}. Find the speed of the swimmer relative to the ground.
2. In @ex:tdm-boat the current is \qty{4.0}{m/s} instead of \qty{2.0}{m/s}. Find the time to cross, the drift and the speed relative to the ground.
3. A plane points east at \qty{300}{km/h} relative to the air. The wind blows toward the west at \qty{50}{km/h}. Find the velocity of the plane relative to the ground.
4. In the rain on the car, what is the velocity of the car relative to a drop?
:::
