---
title: The parts of the weight on a slope
---

Tilt a board with a book on it, and the weight of the book still points straight down. The board now lies at a slant, so the weight points neither along the board nor straight into it. Part of the weight tries to slide the book down the board, and part of it presses the book into the board. This section finds the two parts from the sides of the slope, with no angles.

## The length, the height and the base

Seen from the side, a flat slope and the floor under it make a right triangle, @fig:frc-slope-sides. Its longest side is the slope itself, of length $L$. The height $h$ is measured straight up from the floor to the top of the slope, and the base $d$ along the floor. By Pythagoras' theorem (math3:S12, Chapter 9),
$$ L^2 = h^2 + d^2 . $$
The ratio $h/d$ tells how steep the slope is. A level floor has $h = 0$ and $d = L$, and a steeper slope of the same length has a larger $h$ and a smaller $d$.

::: figure fig:frc-slope-sides {fig=s14-10-slope-sides width=0.9}
A board as a slope seen from the side. Its length $L$ lies along the board, its height $h$ is straight up, and its base $d$ lies along the floor. Look at the right angle between the height and the base: the three sides make a right triangle.
:::

## Two triangles of the same shape

In Chapter 5 you split a vector into two perpendicular parts along $x$ and $y$ (@sec:tdm-pythagoras). Here the two directions are along the slope and across it. The part along the slope, $F_\parallel$, points down the slope, and the part across it, $F_\perp$, points into the slope. Together they make the weight, so these two forces are the **parts of the weight**. Drawn tip to tail, they form a right triangle whose longest side is the weight, @fig:frc-similar.

::: figure fig:frc-similar {fig=s14-10-similar width=1}
(a) A book on a board, with its weight split into a part along the slope and a part across it. The dashed lines complete the rectangle. (b) The triangle of the weight and its two parts beside the triangle of the slope. Look at the marked angles: the angle between the weight and the part across the slope equals the angle at the foot of the slope.
:::

This triangle of forces has the same shape as the triangle of the slope. Why should forces and lengths make the same shape? The weight is perpendicular to the base $d$, and $F_\perp$ is perpendicular to the slope $L$. Turn the triangle of the slope by a right angle, and its base points along the weight while its slope points along $F_\perp$. So the angle between the weight and $F_\perp$ equals the angle at the foot of the slope. Both triangles also have a right angle, so they are similar (math3:S12, Chapter 6). The ratios of their matching sides are equal, and this gives the two parts.

::: derivation der:frc-slope-parts (The parts of the weight on a slope)
A body of weight $F_g$ lies on a flat slope of length $L > 0$, height $h$ and base $d$, with $L^2 = h^2 + d^2$. Split the weight into the part $F_\parallel$ along the slope and the part $F_\perp$ across it. The triangle of $F_g$, $F_\parallel$ and $F_\perp$ is similar to the triangle of $L$, $h$ and $d$. Here $F_g$ matches the longest side $L$, $F_\parallel$ matches $h$, and $F_\perp$ matches $d$. So $F_\parallel / F_g = h/L$ and $F_\perp / F_g = d/L$, that is
$$ F_\parallel = F_g \frac{h}{L} , \qquad F_\perp = F_g \frac{d}{L} . $$ {#eq:frc-parts}
:::

The rule holds for a flat slope, with $h$ measured straight up and $d$ along the level floor. A curved hill has a different slope at each point, so use the $h$ and $d$ of a short straight piece of it. The parts are not new forces but the weight, written as two forces that are easier to use on a slope. So never draw them as well as the weight in a free-body diagram.

Two checks show that the rule makes sense. On a level floor $h = 0$ and $d = L$, so $F_\parallel = 0$ and $F_\perp = F_g$: nothing pulls the body along the floor. The two parts are perpendicular, so by Pythagoras
$$ F_\parallel^2 + F_\perp^2 = F_g^2 \frac{h^2 + d^2}{L^2} = F_g^2 , $$
because $h^2 + d^2 = L^2$. The parts rebuild the whole weight, as they must.

## Steeper slopes

What changes when you lift the board higher? As the slope gets steeper, $h/L$ grows and $d/L$ shrinks, so the part along the slope grows and the part across it shrinks, @fig:frc-slope-tilts. The weight itself stays the same. On a slope that is almost a wall, nearly all the weight pulls the body down, and almost none presses it in.

::: figure fig:frc-slope-tilts {fig=s14-10-slope-tilts width=1 interactive=frc-slope}
The same block on slopes of the same length and three heights. Its weight and the two parts of the weight are all to one scale. (a) A gentle slope. (b) A steeper slope. (c) A slope that is almost a wall. Look at how the part along the slope grows and the part across it shrinks.
:::

::: example ex:frc-book-parts (The parts of the weight of a book)
A book of mass \qty{2.0}{kg} lies on a board \qty{1.0}{m} long whose top is \qty{0.60}{m} above the floor. Find the two parts of its weight.

Inputs: $m = \qty{2.0}{kg}$; $g = \const{g}$; $L = \qty{1.0}{m}$; $h = \qty{0.60}{m}$.

Estimate: the weight is about \qty{20}{N}. The height is a little more than half the length, so the part along the slope is a little more than \qty{10}{N}.

The base comes from Pythagoras:
$$ d = \sqrt{L^2 - h^2} = \qty{0.80}{m} . $$
The weight is $F_g = m g = \qty{19.62}{N}$, and @eq:frc-parts gives
$$ F_\parallel = F_g \frac{h}{L} = \qty{11.8}{N} , \qquad F_\perp = F_g \frac{d}{L} = \qty{15.7}{N} . $$
The part along the slope points down the slope, and the part across it points into the board.

Units: $h/L$ and $d/L$ are lengths over a length, so they have no unit, and each part is in newtons.

Check: with the unrounded parts, $\sqrt{F_\parallel^2 + F_\perp^2} = \qty{19.62}{N}$, the weight. The part along the slope is close to the estimate.
:::

The part across the slope is the push of the book into the board. In @sec:frc-on-a-slope it sets the normal force, and so the limit of friction.

::: check chk:frc-slope-parts
1. A ramp is \qty{5.0}{m} long and \qty{3.0}{m} high. Find its base.
2. Which side of the triangle of the slope matches the part of the weight along the slope? Which side matches the weight?
3. A box of weight \qty{50}{N} lies on the ramp of question 1. Find the two parts of its weight.
4. Find the two parts of the weight of a box on a level floor.
5. A board is made steeper. Which part of the weight grows, and which part shrinks?
:::
