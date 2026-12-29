---
title: Rotational motion
---

::: figure fig:rot-opening {fig=s15-10-opening width=0.9}
Three things that turn about an axis: a drill, the drum of a washing machine and the wheel of a bicycle. Each label gives a typical number of turns in a minute.
:::

A drill, the drum of a washing machine and the wheel of a bicycle all turn about an axis, @fig:rot-opening. A drill in its fast gear makes about 1500 turns a minute. The drum of a washing machine makes about 1200 turns a minute while it spins the water out of the clothes. The wheel of a bicycle at \qty{25}{km/h} makes only about 200. A count of turns does not tell you how fast each point of the body moves, though. The drum is much wider than the drill bit, so a point on its wall travels a longer path in each turn. How fast is the edge of a spinning disc?

In Chapter 9, a torque was the cause of a turn. This chapter describes the turn itself, and Chapter 11 joins the turn to its cause. @sec:rot-angle measures the angle through which a body turns, in a new unit, the radian. @sec:rot-angular-velocity finds how fast this angle grows, and how fast each point of the body moves. @sec:rot-angular-acceleration describes a turn that speeds up or slows down, with equations like those of a motion along a line.

::: note {for=teachers}
Goal: every point of a rigid body turns through the same angle in the same time, but a point far from the axis moves faster. The angular quantities belong to the whole body, and the linear quantities belong to each point. Many learners bring the idea that a turning wheel has one speed for all its points. How to help: let two pupils walk in a circle side by side, one inside and one outside, and keep in line with the centre. Ask who walks faster, and who turns faster. Let learners change degrees and turns to radians by hand with $\pi$ before they use a calculator. Run the Predict below as an interactive lecture demonstration [@sokoloff1997].
:::

## Goals

After this chapter you can:

- measure an angle in radians, and change turns and degrees to radians;
- find the angular velocity of a turning body, in rad/s and in turns a minute;
- use $s = r\theta$, $v = \omega r$ and $a_t = \alpha r$;
- use the equations of constant angular acceleration, side by side with those of a motion along a line.

## Are you ready?

Each question names the place where you met its idea.

::: check chk:rot-ready
1. Find the distance round a circle of radius \qty{0.30}{m}, its circumference $2\pi r$. (a formula of geometry)
2. A cyclist rides \qty{1.2}{km} in \qty{4.0}{min}. Find the average speed in m/s. (@sec:vel-average)
3. A car moves at \qty{12}{m/s} and brakes with an acceleration of \qty{-3.0}{m/s^2}. Find the time it takes to stop. (@sec:acc-equations)
4. Find $\cos\qty{60}{°}$, and say which mode your calculator must be in. (@sec:fan-sine-cosine)
5. Name the quantity that measures the turning effect of a force, and give its unit. (@sec:trq-turning-effect)
:::

## Predict

A bicycle stands upside down, and you turn its wheel at a steady rate, @fig:rot-predict. Point A is on a spoke near the hub, and point B is on the rim. Does every point of the wheel move with the same speed? Write down your answer and your reason; @sec:rot-angular-velocity gives the answer.

::: figure fig:rot-predict {fig=s15-10-predict width=0.45}
A bicycle wheel that turns at a steady rate, with point A near the hub and point B on the rim. Predict which point moves faster, or whether they move at the same speed.
:::
