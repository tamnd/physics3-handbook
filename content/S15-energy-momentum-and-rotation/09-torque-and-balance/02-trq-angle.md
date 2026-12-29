---
title: Forces at an angle
---

A nut behind a pipe often leaves no room for a push at right angles to the spanner. You push where your hand fits, at a slant to the handle. Does a slanted push turn the nut less, and by how much?

## Two ways to the same torque

Let a force $F$ act at a point a distance $r$ from the axis, @fig:trq-angle. Let $\theta$ be the angle between the line from the axis to that point and the force. Draw the line of the force, and draw a line from the axis that meets it at right angles. This makes a right triangle, with $r$ as its hypotenuse and the lever arm opposite the angle $\theta$. The sine of @sec:fan-sine-cosine (see also math3:S19, Chapter 1) then gives the lever arm,
$$ r_\perp = r\sin\theta . $$ {#eq:trq-lever-arm}
Put this into @eq:trq-torque, and the torque is
$$ \tau = rF\sin\theta . $$ {#eq:trq-angle}

The same product has a second reading, @fig:trq-angle (b). Split the force into a part along the line from the axis and a part across it. The part along the line, $F\cos\theta$, points at the axis or away from it. Its line passes through the axis, so its torque is zero. The part across the line is $F\sin\theta$, and its lever arm is $r$. Its torque, $r \times F\sin\theta$, is the whole torque. Use whichever reading suits the drawing. The lever arm is easier for a force whose line is easy to draw, such as a weight that hangs straight down. The part across is easier for a force given at an angle to a rod or a handle.

The angle sets the size. At \qty{90}{°}, $\sin\theta = 1$ and the torque is the largest, $rF$. At \qty{0}{°} or \qty{180}{°}, the force points along the line through the axis, $\sin\theta = 0$, and the torque is zero.

::: example ex:trq-spanner-angle (A push at a slant)
You push on the spanner of @ex:trq-spanner with the same \qty{40}{N} at the same point, \qty{0.25}{m} from the axis, but at \qty{60}{°} to the handle, @fig:trq-angle. Find the torque in both ways, seen from the front.

Inputs: $F = \qty{40}{N}$; $r = \qty{0.25}{m}$; $\theta = \qty{60}{°}$.

Estimate: the push is not far from a right angle, so the torque is a little less than the \qty{10}{N m} of @ex:trq-spanner.

*With the lever arm.* By @eq:trq-lever-arm, $r_\perp = r\sin\theta = \qty{0.25}{m} \times \sin\qty{60}{°} = \qty{0.217}{m}$. Then $\tau = F r_\perp = \qty{40}{N} \times \qty{0.217}{m} = \qty{8.7}{N m}$.

*With the part across.* The part of the force across the handle is $F\sin\theta = \qty{40}{N} \times \sin\qty{60}{°} = \qty{34.6}{N}$, with the lever arm $r$. Then $\tau = \qty{34.6}{N} \times \qty{0.25}{m} = \qty{8.7}{N m}$.

Before rounding, both ways give
$$ \tau = rF\sin\theta = \qty{0.25}{m} \times \qty{40}{N} \times \sin\qty{60}{°} = \qty{8.66}{N m} , $$
or \qty{8.7}{N m} to two figures. The push turns the nut counterclockwise, so $\tau = +\qty{8.7}{N m}$.

Units: $\mathrm{m} \times \mathrm{N} = \mathrm{N\,m}$; a sine has no unit.

Check: at \qty{90}{°}, $\sin\theta = 1$ and the torque is \qty{10}{N m}, as in @ex:trq-spanner. At \qty{0}{°}, the push points along the handle, away from the axis, and gives no torque. The push at \qty{60}{°} keeps 87 percent of the largest torque.
:::

::: figure fig:trq-angle {fig=s15-09-angle width=0.9}
A push at 60° to the handle of a spanner. (a) The lever arm is the distance from the axis to the dashed line of the push, measured at right angles. (b) The push split into a part along the handle and a part across it. Only the part across turns the nut.
:::

## The torque against the angle

@fig:trq-sine plots the torque of this push against its angle. The curve is a sine curve, with its top at $rF = \qty{10}{N m}$. It rises fast from \qty{0}{°}, flattens near \qty{90}{°} and falls back to zero at \qty{180}{°}. Near the top the curve is flat, so a push a little off the right angle loses little torque. A push at a small angle to the handle wastes most of its force. The same holds for a door. Pull the handle at \qty{30}{°} to the door, and you get half the torque of a pull at right angles.

::: figure fig:trq-sine {fig=s15-09-sine width=0.6}
The torque of a push of 40 N, 0.25 m from the axis, against its angle to the handle. Look at the flat top near 90° and at the dots for 60° and 90°.
:::

A net torque on a body makes it turn faster or slower, as Chapter 11 shows. A body at rest needs its torques to cancel, and @sec:trq-balance turns this idea into the conditions for equilibrium. At university level, the torque becomes a vector along the axis, as in Chapters 8 and 10 of M1.

::: check chk:trq-angle
1. A force of \qty{50}{N} acts \qty{0.40}{m} from an axis, at \qty{30}{°} to the line from the axis. Find the torque.
2. Find the lever arm of the force in question 1.
3. Give the angle at which a push gives the largest torque, and the angles at which it gives none.
4. Two pushes of the same size act at the same point, one at \qty{30}{°} and one at \qty{150}{°} to the line from the axis. Compare their torques.
5. You pull on a door handle \qty{0.75}{m} from the hinge with \qty{20}{N}, at \qty{60}{°} to the door. Find the torque about the hinge.
:::
