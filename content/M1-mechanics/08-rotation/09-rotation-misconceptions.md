---
title: Misconceptions about rotation
---

In this chapter each quantity of the motion along a line got a partner. The angle stands for the position, the torque for the force, and the moment of inertia for the mass. The partners help you to remember the formulas, but they do not behave in the same way in all things. Students who know the formulas often keep ideas that the formulas do not support. A study of students in courses on mechanics found that many of them mix up force and torque. Few of them could give the speeds of the points of a rolling wheel or the direction of the friction on it [@rimoldini2005]. Each box names an idea, says why it fails and points to the place where the text settles it.

::: misconception mis:heavier-rolls-faster (A heavier body rolls down faster)
"A heavy ball wins the race against a light ball." For a body that rolls without slipping, @eq:rolling-acceleration gives $a = g\sin\theta/(1 + I_\mathrm{cm}/MR^2)$. The mass and the radius cancel: only the ratio $I_\mathrm{cm}/MR^2$ is left, and that ratio depends only on the shape. All solid balls, large or small, heavy or light, arrive together, and all thin rings arrive together after them. @fig:misconception-heavier-rolls-faster shows four such races. What wins is the body that keeps its mass near its axis. The idea seems right because a heavy body falls through the air faster than a light feather. But that comes from the drag of the air, not from the weight. See @sec:rolling and @lab:rolling-race.
:::

::: figure fig:misconception-heavier-rolls-faster {fig=m1-08-misconception-heavier-rolls-faster width=1}
The times to roll $\qty{1}{m}$ down a slope of $\qty{10}{°}$ for solid balls and thin rings of different masses and radii. The time does not change with the mass or the radius. It changes only with the shape: every ball takes $\qty{1.28}{s}$ and every ring takes $\qty{1.53}{s}$.
:::

::: misconception mis:inertia-fixed (A body has one moment of inertia)
"The moment of inertia of this rod is $\tfrac1{12}ML^2$." The mass of a body is one number, but its moment of inertia is not. It depends on the axis: the same rod has $\tfrac1{12}ML^2$ about its centre and $\tfrac13ML^2$ about one end, which is four times more. A sentence about a moment of inertia must name the axis. The parallel-axis theorem links the values for parallel axes, and the value about an axis through the centre of mass is the smallest of them. See @sec:moment-of-inertia and @thm:parallel-axis.
:::

::: misconception mis:contact-point-slides (The bottom of a rolling wheel moves forward)
"Every point of a wheel moves forward with the car." The centre of the wheel moves at $v_\mathrm{cm}$. But the point that touches the road is at rest at that instant, and the top moves at $2v_\mathrm{cm}$. The velocity of a point is the sum of the velocity of the centre and the velocity of the turn, and at the bottom the two cancel. See @sec:rolling and @fig:rolling-contact-point.
:::

::: misconception mis:torque-is-energy (A torque is an energy)
"The torque is $\qty{50}{N m}$, so the motor gives 50 joules." A torque and a work have the same unit, the newton metre, but they are different things. A torque is the product of a force and a lever arm at one instant, and it needs no motion. Work needs a turn: a constant torque does the work torque times angle, with the angle in radians, by @eq:work-torque. A wrench that holds a stuck bolt with $\qty{50}{N m}$ does no work on it. We write torques in $\mathrm{N\,m}$ and energies in joules, so that the two do not get mixed. See @sec:work-in-rotation.
:::

::: misconception mis:friction-always-slows (Friction always slows a rolling body)
"The friction on a ball that rolls down a slope points back and slows it." For a body that rolls down a slope without slipping, the static friction points up the slope. It does slow the motion of the centre of mass, but it also gives the torque that makes the body turn faster. It does no work, because the point where it acts is at rest. For a ball that skids on a lane, the kinetic friction slows the centre but speeds up the turn. For a car that speeds up, the friction of the road on the driven wheels points forward, as @fig:misconception-friction-direction shows: it is the force that makes the car go. The direction of the static friction is the direction that stops slipping at the contact point. See @sec:rolling and @sec:translation-and-rotation.
:::

::: figure fig:misconception-friction-direction {fig=m1-08-misconception-friction-direction width=1}
The direction of the friction of the ground on three rolling bodies. (a) A ball that rolls down a slope: the friction points up the slope. (b) A driven wheel of a car that speeds up: the friction points forward. (c) A ball that skids on a lane and turns too slowly: the kinetic friction points back and speeds up the turn.
:::
