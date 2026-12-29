---
title: Sine, cosine and tangent
---

A roof, a ski run and a wheelchair ramp are often given by an angle, not by the lengths of their sides. In @sec:frc-slope-parts you gave a slope by its height $h$, its base $d$ and its length $L$. You then used the ratios $h/L$, $d/L$ and $h/d$. This section gives these ratios names, so that an angle gives you the sides, and the sides give you the angle.

## The sides of a right triangle

Draw a right triangle and mark one of its two sharp angles $\theta$, @fig:fan-triangle. The side across from the right angle is the longest side, the hypotenuse. The side across from $\theta$ is the opposite side, and the other side next to $\theta$ is the adjacent side. The hypotenuse also touches $\theta$, but we never call it the adjacent side. The names belong to the angle. Mark the other sharp angle instead, and the opposite and the adjacent sides change places.

::: figure fig:fan-triangle {fig=s15-01-triangle width=0.9}
(a) A right triangle with one sharp angle $\theta$ marked, and its three sides named for that angle. (b) The same triangle with the other sharp angle marked. Look at which two names change places, and which name stays.
:::

## Three ratios

Why give the slope ratios of S14 new names? Every right triangle with the same angle has the same three ratios, so one angle fixes them all. For the angle $\theta$, the three ratios of the sides have names (math3:S19, Chapter 1):
$$ \sin\theta = \frac{\text{opposite}}{\text{hypotenuse}} , \qquad \cos\theta = \frac{\text{adjacent}}{\text{hypotenuse}} , \qquad \tan\theta = \frac{\text{opposite}}{\text{adjacent}} . $$ {#eq:fan-ratios}
We read them as "sine", "cosine" and "tangent". Each ratio depends on the angle, not on the size of the triangle. Two right triangles with the same angle $\theta$ have the same shape: they are similar (math3:S12, Chapter 6). So the ratios of their sides are equal. You saw this in @fig:tdm-direction, where the triangles with sides 4, 3, 5 and 8, 6, 10 point the same way.

The slope of S14 is such a triangle, with the angle $\theta$ at its foot, @fig:fan-slope-ratios. The height $h$ is the opposite side, the base $d$ is the adjacent side, and the length $L$ is the hypotenuse. So
$$ \sin\theta = \frac{h}{L} , \qquad \cos\theta = \frac{d}{L} , \qquad \tan\theta = \frac{h}{d} . $$ {#eq:fan-slope-ratios}
These are the ratios of S14: $h/L$ and $d/L$ gave the parts of the weight, and $h/d$ gave the tilt at which a book slips (@eq:frc-slip). The angle is a new name for the old ratios.

::: figure fig:fan-slope-ratios {fig=s15-01-slope-ratios width=1}
(a) A board as a slope, with its height, base and length as in S14. (b) The same slope as a triangle, with the angle $\theta$ at its foot and the three ratios. Look at which sides of (a) go into each ratio of (b).
:::

The triangle also gives three facts. The two short sides are shorter than the hypotenuse, so the sine and the cosine of a sharp angle lie between 0 and 1. The tangent can be any positive number, and it is 1 when the two short sides are equal. Pythagoras' theorem (math3:S12, Chapter 9), $h^2 + d^2 = L^2$, divided by $L^2$, gives
$$ \sin^2\theta + \cos^2\theta = 1 , $$ {#eq:fan-sin2-cos2}
where $\sin^2\theta$ means $(\sin\theta)^2$. Last, $h/L$ divided by $d/L$ is $h/d$, so $\tan\theta = \sin\theta / \cos\theta$.

## A calculator in degree mode

In this volume, angles are in degrees. Radians come in Chapter 10, with turning motion. A scientific calculator has the buttons sin, cos and tan. It uses degrees only in degree mode, often marked D or DEG on the screen. Test it before you start: $\sin\qty{30}{°}$ must give 0.5. If it gives $-0.988$, the calculator is in radian mode, and you must change the mode. The calculator of a phone has a switch between deg and rad.

## The two set squares

Three angles come up so often that you can learn their ratios by heart: \qty{30}{°}, \qty{45}{°} and \qty{60}{°}. The two set squares of a geometry set have these angles, @fig:fan-set-squares. Cut an equilateral triangle of side 2 in half, and you get the set square with \qty{30}{°} and \qty{60}{°}. Its sides are 1, $\sqrt{3}$ and 2, by Pythagoras. Cut a square of side 1 along a diagonal, and you get the set square with \qty{45}{°}, with the sides 1, 1 and $\sqrt{2}$. The ratios of their sides give the table (math3:S19, Chapter 2).

| $\theta$ | $\sin\theta$ | $\cos\theta$ | $\tan\theta$ |
| --- | --- | --- | --- |
| \qty{30}{°} | $1/2 = 0.500$ | $\sqrt{3}/2 = 0.866$ | $1/\sqrt{3} = 0.577$ |
| \qty{45}{°} | $1/\sqrt{2} = 0.707$ | $1/\sqrt{2} = 0.707$ | 1 |
| \qty{60}{°} | $\sqrt{3}/2 = 0.866$ | $1/2 = 0.500$ | $\sqrt{3} = 1.732$ |

::: figure fig:fan-set-squares {fig=s15-01-set-squares width=1}
(a) The set square with the angles of \qty{30}{°} and \qty{60}{°}, which is half of an equilateral triangle. (b) The set square with two angles of \qty{45}{°}, which is half of a square. Look at the shortest side of (a): it is half of the hypotenuse.
:::

The sine of \qty{30}{°} equals the cosine of \qty{60}{°}. This is no accident. The two sharp angles of a right triangle add up to \qty{90}{°}, and the side opposite one of them is adjacent to the other. So the sine of an angle is the cosine of the other sharp angle, $\sin\theta = \cos(\qty{90}{°} - \theta)$.

## An angle from a ratio

How steep is a ramp that you can measure only with a tape? The sides give a ratio, and the inverse buttons $\sin^{-1}$, $\cos^{-1}$ and $\tan^{-1}$ turn a ratio back into its angle (math3:S19, Chapter 11). For example, $\sin^{-1}$ turns 0.5 into \qty{30}{°}. The $-1$ is not a power here, so $\sin^{-1}$ does not mean $1/\sin$.

::: example ex:fan-345 (The angle of a ramp)
A ramp is \qty{5.0}{m} long, and its top is \qty{3.0}{m} above the floor, @fig:fan-ex-345. Find the sine, the cosine and the tangent of its angle, and then the angle.

Inputs: $L = \qty{5.0}{m}$; $h = \qty{3.0}{m}$.

Estimate: the height is a little more than half the length. A slope of \qty{30}{°} has $h/L = 0.500$ and a slope of \qty{45}{°} has $h/L = 0.707$, so the angle lies between \qty{30}{°} and \qty{45}{°}.

The base comes from Pythagoras:
$$ d = \sqrt{L^2 - h^2} = \qty{4.0}{m} . $$
Then @eq:fan-slope-ratios gives
$$ \sin\theta = \frac{h}{L} = 0.60 , \qquad \cos\theta = \frac{d}{L} = 0.80 , \qquad \tan\theta = \frac{h}{d} = 0.75 . $$
Put the calculator in degree mode. The button $\sin^{-1}$ turns 0.60 into the angle $\theta = \qty{36.87}{°}$, and $\cos^{-1}$ of 0.80 and $\tan^{-1}$ of 0.75 give the same angle. To two figures, like the inputs, the ramp rises at \qty{37}{°}.

Units: each ratio is a length over a length, so it has no unit. The angle is in degrees.

Check: $\sin^2\theta + \cos^2\theta = 0.36 + 0.64 = 1$, as @eq:fan-sin2-cos2 requires, and $0.60/0.80 = 0.75$ is the tangent. A lower ramp has a smaller $h$, and as $h$ goes to zero, the sine and the angle go to zero too. The angle lies inside the range of the estimate.
:::

::: figure fig:fan-ex-345 {fig=s15-01-ex-345 width=0.6}
The ramp of @ex:fan-345 as a right triangle to scale, with its length, height and base, and the angle at its foot. Look at which side is opposite the angle and which is adjacent to it.
:::

With the three ratios, you can split a force at an angle into two parts, one along each axis. @sec:fan-components does this.

::: check chk:fan-sine-cosine
1. In a right triangle, which side is the hypotenuse? Which side is adjacent to the angle $\theta$?
2. A board \qty{1.0}{m} long rests with its top \qty{0.50}{m} above the floor. Find $\sin\theta$, $\cos\theta$ and the angle $\theta$.
3. Your calculator gives $-0.988$ for $\sin\qty{30}{°}$. What is wrong?
4. Without a calculator, give $\cos\qty{60}{°}$ and $\tan\qty{45}{°}$.
5. A wheelchair ramp rises \qty{1}{m} for each \qty{12}{m} along the floor. Find its angle.
:::
