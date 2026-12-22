---
title: Equilibrium of a rigid body
---

A sign hangs over the door of a shop, at the end of a rod that a cable holds level. Nothing moves, so it seems that nothing happens. But the cable is tight, and the rod presses hard on the wall. How large are these forces? The sign stays at rest, so its acceleration is zero, and Newton's second law gives equations for the forces. The part of mechanics that finds the forces on bodies at rest is **statics**. This section finds those equations, shows that they have a simple form in the plane, and turns them into a method.

## Two conditions, not one

The bodies of this chapter are rigid: the distance between any two of their points does not change. A real beam bends a little under a load, but the bend is so small that the forces hardly change. Chapter 8 uses the same model of a rigid body for rotation.

Chapter 5 showed that the centre of mass of any system moves as one particle with the whole mass and the net outside force, $M\mathbf{a}_\mathrm{cm} = \mathbf{F}_\text{ext}$ (@der:cm-motion). So a body at rest needs a net force of zero. That is not enough. Push a ruler that lies on a smooth table with two equal and opposite forces, one at each end and at a right angle to the ruler, as in @fig:equilibrium-two-conditions (b). The forces add to zero, and the centre of the ruler stays where it was. But the ruler turns.

::: figure fig:equilibrium-two-conditions {fig=m1-10-equilibrium-two-conditions width=1}
Two forces of the same size and opposite directions on a ruler, seen from above. (a) The forces act along one line: they add to zero, their torques cancel, and the ruler stays at rest. (b) The forces act along two parallel lines a distance $d$ apart. They still add to zero, so the centre stays still. But together they have the torque $Fd$, and the ruler turns about its centre.
:::

The turning effect of a force is its torque, from Chapter 8. Take a point $O$, and let $\mathbf{r}$ be the vector from $O$ to the point where the force $\mathbf{F}$ acts. The torque of $\mathbf{F}$ about $O$ is $\boldsymbol{\tau} = \mathbf{r}\times\mathbf{F}$. In this chapter all forces lie in the $x$-$y$ plane, so each torque points along $z$, and its one component is
$$ \tau_z = xF_y - yF_x . $$ {#eq:torque-plane}
Its size is $Fd$, where the lever arm $d$ is the distance from $O$ to the line of the force. We count the torque as positive when the force turns the body counterclockwise about $O$, and negative when it turns it clockwise. The unit is the newton metre, N m. A pair of equal and opposite forces on two parallel lines, as in @fig:equilibrium-two-conditions (b), is a [couple]{.idx}. Its net force is zero and its torque is $Fd$.

## The conditions from Newton's laws

Why must the torques add to zero for a body at rest? Newton's laws for the particles of the body give the answer, and the answer needs only the laws of Chapter 3.

::: derivation der:equilibrium-conditions (The conditions of equilibrium)
Think of the body as many particles, with the masses $m_i$ at the positions $\mathbf{r}_i$, where the index $i$ counts the particles. On particle $i$ acts an outside force $\mathbf{F}_i$, and each other particle $j$ pushes or pulls it with the inside force $\mathbf{F}_{ij}$. The body is at rest, so each particle has $\mathbf{a}_i = 0$, and for each particle the second law gives
$$ \mathbf{F}_i + \sum_{j \ne i} \mathbf{F}_{ij} = 0 . $$
Add these equations over all particles. By the third law $\mathbf{F}_{ji} = -\mathbf{F}_{ij}$, so the inside forces cancel in pairs, and
$$ \sum_i \mathbf{F}_i = 0 . $$ {#eq:sum-forces-zero}
Now take the cross product of each equation with $\mathbf{r}_i$ from the left, and add again:
$$ \sum_i \mathbf{r}_i\times\mathbf{F}_i + \sum_i\sum_{j \ne i} \mathbf{r}_i\times\mathbf{F}_{ij} = 0 . $$
In the double sum, the terms of each pair $i, j$ give $\mathbf{r}_i\times\mathbf{F}_{ij} + \mathbf{r}_j\times\mathbf{F}_{ji} = (\mathbf{r}_i - \mathbf{r}_j)\times\mathbf{F}_{ij}$. The inside forces between two particles act along the line that joins them, so $\mathbf{F}_{ij}$ is parallel to $\mathbf{r}_i - \mathbf{r}_j$, and the cross product is zero. What is left is
$$ \sum_i \mathbf{r}_i\times\mathbf{F}_i = 0 . $$ {#eq:sum-torques-zero}
:::

So a body at rest has a net outside force of zero and a net outside torque of zero. The inside forces drop out of both. The converse holds too: if both sums are zero, a rigid body that is at rest stays at rest. Its centre of mass does not start to move, by @der:cm-motion, and it does not start to turn, because Chapter 8 shows that a net torque is what makes a rigid body turn.

::: definition def:static-equilibrium (Static equilibrium)
A rigid body is in **static equilibrium** when it is at rest and stays at rest. Then the net outside force and the net outside torque on it are zero:
$$ \sum\mathbf{F} = 0 , \qquad \sum\boldsymbol{\tau} = 0 . $$
:::

## The torque about any point

@eq:sum-torques-zero uses torques about the origin. Which origin? Any point will do, and this freedom is the main tool of statics.

::: derivation der:torque-any-point (With no net force, the torque is the same about every point)
Let forces $\mathbf{F}_i$ act at the points $\mathbf{r}_i$, with $\sum_i\mathbf{F}_i = 0$. Their net torque about a point $P$ at $\mathbf{r}_P$ is
$$ \boldsymbol{\tau}_P = \sum_i (\mathbf{r}_i - \mathbf{r}_P)\times\mathbf{F}_i = \sum_i \mathbf{r}_i\times\mathbf{F}_i - \mathbf{r}_P\times\sum_i\mathbf{F}_i = \boldsymbol{\tau}_O - \mathbf{r}_P\times 0 = \boldsymbol{\tau}_O . $$
The second step takes the constant vector $\mathbf{r}_P$ out of the sum, by the distributive law of the cross product (math3:A1, Chapter 1).
:::

So when the forces add to zero, the net torque has one value for all points. If it is zero about one point, it is zero about every point, even about a point outside the body. @fig:torque-any-point checks this on a plank on two supports.

::: figure fig:torque-any-point {fig=m1-10-torque-any-point width=1}
A plank of weight $\qty{200}{N}$ rests on two supports, $\qty{1.6}{m}$ apart, with its centre $\qty{1.0}{m}$ from the left support. The supports push up with $\qty{75}{N}$ and $\qty{125}{N}$. The net torque is zero about the left end $O$, about the point $P$ outside the plank, and about the point $Q$ above it. The table after the figure gives the torque of each force about each point.
:::

The torques of @fig:torque-any-point, in N m, with counterclockwise positive:

| Force | About $O$ ($x = 0$) | About $P$ ($x = -\qty{0.5}{m}$) | About $Q$ ($x = \qty{1.3}{m}$) |
| --- | --- | --- | --- |
| $\qty{75}{N}$ up at $x = 0$ | $0$ | $+37.5$ | $-97.5$ |
| $\qty{200}{N}$ down at $x = \qty{1.0}{m}$ | $-200$ | $-300$ | $+60$ |
| $\qty{125}{N}$ up at $x = \qty{1.6}{m}$ | $+200$ | $+262.5$ | $+37.5$ |
| Sum | $0$ | $0$ | $0$ |

The forces are vertical, so only the horizontal distances enter, and $Q$ gives the same numbers as any point on the vertical line through it.

## Three equations in the plane

When all forces lie in one plane, the vector equations of @def:static-equilibrium become three equations for numbers:
$$ \sum F_x = 0 , \qquad \sum F_y = 0 , \qquad \sum \tau_z = 0 \ \text{about one point.} $$ {#eq:three-equations}
Three equations can fix at most three unknowns: the size and direction of the force at a [hinge]{.idx} (two numbers) and the tension in a cable, for example. You may replace one of the force equations by a torque equation about a second point. Then the line through the two points must not be at a right angle to the axis of the force equation that you keep. You may also replace both force equations by torques about three points that are not on one line. Each set stays equivalent to @eq:three-equations, and it is often shorter to solve.

## The method

Each problem of statics goes through the same steps, which @fig:statics-method-strip shows on the sign of the next example.

1. Choose the body. Draw it by itself, cut free from its supports.
2. Draw each outside force at the point where it acts: the weight at the centre of gravity (@sec:centre-of-gravity), a force at each point of contact, and the pull of each cable along the cable. Give each unknown a symbol. If you do not know the direction of a force, as at a hinge, draw its two components.
3. Choose the axes, and choose the point for the torques. Take a point where an unknown force acts: its torque about that point is zero, so it drops out.
4. Write the three equations of @eq:three-equations and solve them. A negative answer means that the force points the other way from your drawing.
5. Check the result with a torque about a second point, and check the units.

::: figure fig:statics-method-strip {fig=m1-10-statics-method-strip width=1}
The method on the sign of @ex:sign-cable. (1) The rod, cut free from the wall and the cable. (2) Each force at its point: the two weights, the tension $F_T$ along the cable and the two components $H_x$, $H_y$ of the force of the hinge. (3) The axes, and the hinge as the point for the torques, so that $H_x$ and $H_y$ drop out. (4) The three equations. (5) The check with the torques about the far end.
:::

::: example ex:sign-cable (The tension in the cable of a sign)
A uniform rod of length $\ell = \qty{1.20}{m}$ and mass $m_r = \qty{3.0}{kg}$ sticks out at a right angle from a wall, on a hinge. A sign of mass $m_s = \qty{8.0}{kg}$ hangs from the far end of the rod. A cable from the far end to the wall holds the rod level, at $40^\circ$ to the rod, as @fig:sign-cable shows. Find the tension in the cable and the force of the hinge on the rod.

*Estimate.* A vertical cable at the far end would carry about half the weight of the rod and all the weight of the sign, about $(1.5 + 8.0) \times \qty{10}{N} \approx \qty{95}{N}$. The real cable pulls at a slope, so only its vertical part, $F_T\sin 40^\circ \approx 0.64\,F_T$, holds this up. So expect $F_T \approx \qty{150}{N}$.

*Solution.* Put $x$ along the rod, away from the wall, and $y$ up. Four forces act on the rod: its weight $m_r g$ at its middle, the pull $m_s g$ of the sign at the far end, the tension $F_T$ along the cable toward the wall, and the hinge force. The hinge force has the components $H_x$ and $H_y$. Take the torques about the hinge. $H_x$ and $H_y$ have no lever arm there. The tension acts at the far end with the vertical part $F_T\sin 40^\circ$ and the lever arm $\ell$, and its horizontal part points at the hinge:
$$ F_T \ell\sin 40^\circ - m_r g\,\tfrac12 \ell - m_s g\,\ell = 0 , $$
so
$$ F_T = \frac{(\tfrac12 m_r + m_s)\,g}{\sin 40^\circ} = \frac{\qty{9.5}{kg} \times \const{g}}{0.6428} = \qty{145}{N} . $$
The length $\ell$ cancels. The two force equations give the hinge:
$$ H_x = F_T\cos 40^\circ = \qty{111}{N} , \qquad H_y = (m_r + m_s)\,g - F_T\sin 40^\circ = \qty{107.9}{N} - \qty{93.2}{N} = \qty{14.7}{N} . $$
The hinge pushes the rod away from the wall with $\qty{111}{N}$ and up with $\qty{14.7}{N}$: a force of $\qty{112}{N}$ at $7.5^\circ$ above the rod.

*Check.* Take the torques about the far end of the rod. There $F_T$ and the pull of the sign have no lever arm, and $H_x$ acts along the rod. What is left is $H_y \ell - m_r g\,\tfrac12 \ell = \qty{14.7}{N} \times \qty{1.20}{m} - \qty{3.0}{kg} \times \const{g} \times \qty{0.60}{m} \approx 0$, as it must be. Each term is a force times a length, in N m.
:::

::: figure fig:sign-cable {fig=m1-10-sign-cable width=1}
(a) A sign hangs from the end of a rod on a hinge, which a cable holds level at $40^\circ$. (b) The free-body diagram of the rod: the weights $m_r g$ and $m_s g$, the tension $F_T$, and the parts $H_x$ and $H_y$ of the force of the hinge. Each arrow starts at the point where its force acts.
:::

The hinge in @ex:sign-cable carries only $\qty{14.7}{N}$ up, much less than the weights. Most of the lifting is done by the cable, and in exchange it pushes the rod hard into the wall. A cable at a smaller angle pulls harder: at $20^\circ$ the tension is $\qty{272}{N}$. This is why the cables of a sign or a balcony run steeply up to the wall.

::: check chk:equilibrium
1. A body has three forces on it, and they add to zero. Must it be in equilibrium? Give an example.
2. In @ex:sign-cable, why does the torque about the hinge not contain $H_x$, $H_y$ or the horizontal part of the tension?
3. A force $\mathbf{F} = (0, 10)\ \mathrm{N}$ acts at the point $(3, 4)\ \mathrm{m}$. Find its torque about the origin and about the point $(3, 0)\ \mathrm{m}$.
4. A uniform beam of weight $W$ rests on two supports at its ends. Without equations, what force does each support give? Which property of the beam did you use?
:::
