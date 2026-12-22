---
title: Frames that accelerate in a line
---

Put a ball on the floor of a bus that moves steadily on a level road, and it stays where you put it. The driver brakes, and the ball rolls forward, though nobody touched it. Seen from the bus, Newton's first law has failed. The laws hold in an inertial frame, where a body with no force on it moves at a constant velocity (Chapter 3). For the motions of this section the ground is such a frame to good accuracy. A bus that brakes, a lift that starts and a car on a curve are not. Yet we often want to describe a motion from inside them, because the instruments ride with them. This section finds the rule for a frame that accelerates in a line and does not turn.

## Two views of the braking bus {#sec:bus-two-views}

Take the strap of @fig:opening-bus-pendulum as a small bob of mass $m$ on a light string. Wait until the bob hangs still in the bus at the angle $\theta$ from the vertical, while the bus brakes with the constant acceleration $\mathbf{A}$. Two forces act on the bob: its weight $m\mathbf{g}$, down, and the tension $\mathbf{F}_T$ of the string, along the string.

Seen from the road, the bob moves with the bus, so its acceleration is $\mathbf{A}$, horizontal and toward the rear. By Newton's second law the two forces add up to $m\mathbf{A}$. The vertical parts cancel and the horizontal part of the tension gives $mA$:
$$ F_T\cos\theta = mg, \qquad F_T\sin\theta = mA. $$
Divide the second equation by the first:
$$ \tan\theta = \frac{A}{g}. $$ {#eq:bus-tilt}
The string leans so that its tension points up and to the rear. So the bob hangs forward of the pivot.

Seen from the bus, the bob is at rest. Its acceleration is zero, but the same two forces still have the sum $m\mathbf{A}$, which is not zero. Newton's second law fails in the bus. It holds again if we add one more force, $-m\mathbf{A}$, which points forward. Then the three forces add up to zero, and the bob stays at rest. @fig:bus-two-frames shows the two free-body diagrams.

::: figure fig:bus-two-frames {fig=m1-13-bus-two-frames width=0.85 interactive=bus-two-frames}
The bob of @fig:opening-bus-pendulum while the bus brakes, in two frames. (a) In the frame of the ground, the tension $\mathbf{F}_T$ and the weight $m\mathbf{g}$ add up to $m\mathbf{A}$, which points to the rear: the bob slows down with the bus. (b) In the frame of the bus, the bob is at rest. The inertial force $-m\mathbf{A}$ points forward, and the three forces close into a triangle. On the site you set the braking of the bus, and the two diagrams change together.
:::

## The inertial force {#sec:inertial-force}

::: definition def:non-inertial-frame (Non-inertial frame)
A **non-inertial frame** is a frame that accelerates or turns relative to an inertial frame. In a non-inertial frame, a body with no force on it does not keep a constant velocity.
:::

The braking bus is a non-inertial frame. The next derivation gives the rule for each frame that accelerates and does not turn. @fig:inertial-force-vector shows the two frames.

::: figure fig:inertial-force-vector {fig=m1-13-inertial-force-vector width=0.6}
The inertial frame $S$, with the origin $O$, and the frame $S'$, with the origin $O'$ and axes parallel to those of $S$. The vector $\mathbf{R}$ goes from $O$ to $O'$, and $\mathbf{A} = \ddot{\mathbf{R}}$ is the acceleration of $S'$. A body at $P$ has the position $\mathbf{r}$ in $S$ and $\mathbf{r}'$ in $S'$, with $\mathbf{r} = \mathbf{R} + \mathbf{r}'$.
:::

::: derivation der:linear-inertial-force (The equation of motion in a frame that accelerates without turning)
Let $S$ be an inertial frame and $S'$ a frame whose axes stay parallel to those of $S$. The origin $O'$ of $S'$ is at $\mathbf{R}(t)$ in $S$, with the acceleration $\mathbf{A} = \ddot{\mathbf{R}}$. Both frames use the same clock and the same lengths, as in all of Newtonian mechanics. A body at the position $\mathbf{r}$ in $S$ has the position
$$ \mathbf{r}' = \mathbf{r} - \mathbf{R} $$
in $S'$. The axes do not turn, so the components of a vector are the same in both frames, and we can differentiate each component. Two derivatives give the velocities and the accelerations:
$$ \mathbf{v}' = \mathbf{v} - \dot{\mathbf{R}}, \qquad \mathbf{a}' = \mathbf{a} - \mathbf{A}. $$
In $S$, Newton's second law holds: $m\mathbf{a} = \mathbf{F}$, where $\mathbf{F}$ is the sum of the forces of other bodies on the body. Put $\mathbf{a} = \mathbf{a}' + \mathbf{A}$ into it:
$$ m\mathbf{a}' = \mathbf{F} - m\mathbf{A}. $$ {#eq:linear-inertial-force}
:::

::: lean der:linear-inertial-force
Lean checks this derivation for a body and an origin $O'$ that move in any real normed space. Each motion has a position, a velocity and an acceleration, each the derivative of the one before. The motion relative to $O'$ has the position $\mathbf{r} - \mathbf{R}$, the velocity $\mathbf{v} - \dot{\mathbf{R}}$ and the acceleration $\mathbf{a} - \mathbf{A}$. If $m\mathbf{a} = \mathbf{F}$ at each time, then Lean shows @eq:linear-inertial-force at each time. The acceleration $\mathbf{A}$ can change with time. That the axes do not turn is an assumption in Lean: it subtracts the vectors in one space.
:::

So in $S'$ Newton's second law keeps its form if we add the force $-m\mathbf{A}$ to the forces of other bodies.

::: definition def:inertial-force (Inertial force)
In a non-inertial frame, an **inertial force** is a term that the equation of motion needs in addition to the forces of other bodies. In a frame with the acceleration $\mathbf{A}$ and no turn, the inertial force on a body of mass $m$ is $-m\mathbf{A}$.
:::

An inertial force differs from the forces of Chapters 3 and 4 in three ways. No body exerts it, so it has no partner in the sense of Newton's third law. It is proportional to the mass of the body. And it vanishes when you change to an inertial frame. Some books call it a fictitious force or a pseudo force. The word "fictitious" does not mean that its effects are not real: the strap leans, and a passenger without a belt slides forward. It means that the force comes from the choice of the frame and not from another body.

When $\mathbf{A}$ is constant, the inertial force $-m\mathbf{A}$ acts like an extra uniform gravity. In the braking bus the bob feels the [effective gravity]{.idx} $\mathbf{g} - \mathbf{A}$, of size $\sqrt{g^2 + A^2}$, at the angle $\theta$ of @eq:bus-tilt from the vertical. The bob hangs along it, and it swings about it as a pendulum swings about the vertical.

::: example ex:bus-pendulum (The strap in a braking bus)
A bus brakes at $A = \qty{3.0}{m/s^2}$. A bob of mass $m = \qty{0.20}{kg}$ hangs on a string of length $L = \qty{0.30}{m}$ from the roof. With $g = \const{g}$, find the tilt of the string, its tension, and the period of small swings about the tilt.

*Estimate.* $A$ is about $g/3$, so the tilt is a little less than $\arctan(1/3)$, about 18 degrees, and the tension is a few percent more than the weight, $mg \approx \qty{2}{N}$.

*Solution.* By @eq:bus-tilt,
$$ \theta = \arctan\frac{A}{g} = \qty{17.0}{\degree}. $$
The tension balances the weight and the inertial force together, which add up to $m$ times the effective gravity:
$$ F_T = m\sqrt{g^2 + A^2} = \qty{2.05}{N}. $$
A pendulum in the uniform gravity $g$ has the period $2\pi\sqrt{L/g}$ (Chapter 6). In the bus, replace $g$ by $\sqrt{g^2 + A^2}$:
$$ T = 2\pi\sqrt{\frac{L}{\sqrt{g^2 + A^2}}} = \qty{1.07}{s}. $$

*Check.* For $A = 0$ the tilt is zero, the tension is $mg = \qty{1.96}{N}$ and the period is $T = 2\pi\sqrt{L/g} = \qty{1.10}{s}$. In @fig:opening-bus-pendulum the strap starts at rest at $0^\circ$ when the braking starts, so it swings about the tilt of 17 degrees. Its first swing goes to $30.4^\circ$: nearly twice the tilt. It falls short of twice the tilt because of the damping and because the braking starts over a short time, not at once.
:::

The model needs a constant $\mathbf{A}$. A real bus brakes harder or softer from second to second, and then the strap never settles. It swings about a tilt that changes with the braking, and it follows the changes with a delay of a fraction of its period. Still, the mean tilt over a few swings gives the mean braking, so a strap is a crude accelerometer.

## The lift again

In Chapter 1 a phone measured the height of a lift ride. The lift is also a frame that accelerates, up or down. Seen from inside, a person of mass $m$ who stands on a scale is at rest. Three forces act: the weight $m\mathbf{g}$, the push $\mathbf{F}_N$ of the scale, and the inertial force $-m\mathbf{A}$. With the axis $y$ upward, their sum is zero:
$$ F_N - mg - mA_y = 0, \qquad F_N = m(g + A_y). $$ {#eq:lift-scale}
The scale shows $F_N$, or, if it is marked in kilograms, $F_N/g$. When the lift speeds up upward, or slows down on its way down, $A_y > 0$ and the scale reads more than your mass. @fig:lift-frames shows the forces and the reading during a ride.

::: figure fig:lift-frames {fig=m1-13-lift-frames width=1.0}
(a) A person on a scale in a lift that speeds up upward with the acceleration $\mathbf{A}$. The push $\mathbf{F}_N$ of the scale is larger than the weight $m\mathbf{g}$. (b) The reading $F_N/g$ of the scale for a person of \qty{70}{kg} during a ride up. The lift speeds up at \qty{1.2}{m/s^2} for \qty{2}{s}, moves at \qty{2.4}{m/s} for \qty{6}{s}, and slows down at \qty{1.2}{m/s^2} for \qty{2}{s}. The scale reads \qty{78.6}{kg}, \qty{70}{kg} and \qty{61.4}{kg}. The record is a model, with ramps of \qty{0.25}{s} at each change.
:::

::: example ex:lift-frame-scale (A scale in a lift)
A person of mass $m = \qty{70}{kg}$ stands on a scale in a lift. The lift speeds up upward at $A = \qty{1.5}{m/s^2}$. With $g = \const{g}$, what does the scale read? What does it read when the lift slows down at the same rate on its way up?

*Solution.* Speeding up upward, $A_y = +A$, and by @eq:lift-scale
$$ F_N = m(g + A) = \qty{792}{N}. $$
A scale marked in kilograms divides by $g$ and shows $m(g + A)/g = \qty{80.7}{kg}$. Slowing down on the way up, $A_y = -A$, and
$$ F_N = m(g - A) = \qty{582}{N}, $$
which the scale shows as $m(g - A)/g = \qty{59.3}{kg}$.

*Check.* At a steady speed $A = 0$, and the scale shows \qty{70}{kg}. If the cable broke, the lift would fall with $A_y = -g$, and the scale would read zero.
:::

## What an accelerometer measures {#sec:accelerometer}

Inside your phone, the [accelerometer]{.idx} is a small proof mass on springs, in a case fixed to the phone. The phone measures how far the springs stretch. @fig:accelerometer-model shows a model with one spring along the vertical. In the frame of the case, which has the acceleration $\mathbf{a}$, the proof mass $m$ is at rest when the reading is steady. Three forces act on it: the force $\mathbf{F}_s$ of the spring, its weight $m\mathbf{g}$, and the inertial force $-m\mathbf{a}$. Their sum is zero, so
$$ \frac{\mathbf{F}_s}{m} = \mathbf{a} - \mathbf{g}. $$ {#eq:accelerometer}
The phone shows $\mathbf{F}_s/m$, the force of the spring per unit mass. That is not the acceleration $\mathbf{a}$ of the phone, but $\mathbf{a} - \mathbf{g}$.

::: definition def:proper-acceleration (Proper acceleration)
The **proper acceleration** of a body is $\mathbf{a} - \mathbf{g}$: its acceleration $\mathbf{a}$ in an inertial frame minus the acceleration of free fall $\mathbf{g}$ at its place. It is the sum of the forces on the body other than gravity, per unit mass. An accelerometer measures its proper acceleration.
:::

::: figure fig:accelerometer-model {fig=m1-13-accelerometer-model width=1.0}
A model of an accelerometer: a proof mass on a spring in a case. (a) At rest on a table, $\mathbf{a} = \mathbf{0}$: the spring holds up the mass and the meter reads $g$, upward. (b) In free fall, $\mathbf{a} = \mathbf{g}$: the spring has its natural length and the meter reads zero. (c) Speeding up upward at $g/2$: the spring stretches more and the meter reads $1.5g$.
:::

Lay the phone on a table and it reads $\qty{9.8}{m/s^2}$, upward, though it is not speeding up. What it reads is the push of the table, per unit mass. A phone in free fall reads zero, though it speeds up at $\qty{9.8}{m/s^2}$. @fig:phone-free-fall-record shows a model of such a drop: the phone is held still, falls \qty{1.00}{m} in $\sqrt{2h/g} = \qty{0.452}{s}$, and lands on a cushion. During the fall the reading is zero, apart from the noise of the sensor. The cushion stops the phone in a short time, so the reading jumps to about $\qty{77}{m/s^2}$, about $8g$.

::: figure fig:phone-free-fall-record {fig=m1-13-phone-free-fall-record width=0.9}
The size of the reading of a phone accelerometer in a model of a drop. The phone is held still for \qty{0.5}{s}, falls \qty{1.00}{m} for \qty{0.452}{s}, and lands on a cushion that acts as a spring with damping. The reading is $g$ while the phone is held, zero during the fall, and peaks at about $\qty{77}{m/s^2}$ in the cushion. Then the phone bounces: it leaves the cushion for about \qty{0.3}{s}, the reading is zero again, and it lands with a smaller peak of about \qty{30}{m/s^2}. The model adds a noise of $\qty{0.05}{m/s^2}$, as in a phone sensor that samples 200 times a second.
:::

So an accelerometer cannot tell gravity from acceleration. It cannot tell a phone at rest on the Earth from a phone in a rocket that speeds up at $g$ far from all stars. Section 13.2 makes this a principle. A phone that finds its way must know $\mathbf{g}$ at its place and subtract it. To find which way is down, a phone at rest uses the same fact the other way round: it reads $-\mathbf{g}$.

The astronauts of the International Space Station (ISS) feel no weight. At its height of \qty{420}{km}, gravity is not small. In @ex:iss-gravity it is 88 percent of its value at the ground. The station and the crew fall together around the Earth, and nothing pushes on a body inside it. Their proper acceleration is zero, as for a phone in free fall. The word "[weightless]{.idx key="weightlessness"}" means this: no push of a floor, not no gravity.

::: example ex:iss-gravity (Gravity at the height of the ISS)
The ISS orbits at $h = \qty{420}{km}$ above the ground. Take the radius of the Earth $R = \const{R_E}$ and the mass of the Earth $M = \qty{5.972e24}{kg}$ (Chapter 11), with $G = \const[4]{G}$. Find the acceleration of free fall $g_\mathrm{ISS}$ at that height, and compare it with $g = \const{g}$ at the ground.

*Solution.* By the law of gravitation,
$$ g_\mathrm{ISS} = \frac{GM}{(R + h)^2} = \qty{8.62}{m/s^2}, $$
and the ratio is $g_\mathrm{ISS}/g = 0.879$.

*Check.* The distance from the centre is $1.066$ times the radius of the Earth, and $1/1.066^2 = 0.88$. An accelerometer in the station reads zero, apart from the drag of the thin air, which is of the order of a millionth of $g$.
:::

::: check chk:linear-acceleration
1. A car speeds up from 0 to \qty{100}{km/h} in \qty{8.0}{s} at a constant acceleration. A pair of fluffy dice hangs from the mirror. At what angle does the string hang, and which way?
2. In some of these frames Newton's second law is true without inertial forces. Which ones? (a) a train at a steady \qty{300}{km/h} on a straight level track; (b) a lift that speeds up; (c) a car that goes around a curve at a steady speed?
3. A phone lies flat on the seat of a car that brakes at \qty{4.0}{m/s^2}. What are the size and the direction of its reading?
4. You jump from a chair with a phone in your hand. What does the phone read while you are in the air?
:::
