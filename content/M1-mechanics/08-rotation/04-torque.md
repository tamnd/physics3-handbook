---
title: Torque
---

Push on a door near its free edge, and it swings open with ease. Push with the same force near the hinges, and it hardly moves. Push on the edge toward the hinges, and it does not turn at all. The size of the force is not the only thing that decides how fast a body starts to turn. Where the force acts and in which direction also matter. The quantity that combines the three is the torque.

## The torque of a force

::: definition def:torque (Torque)
A force $\mathbf{F}$ acts at a point whose position from a point O is $\mathbf{r}$. The **torque** of the force about O is
$$ \boldsymbol{\tau} = \mathbf{r}\times\mathbf{F} . $$ {#eq:torque}
Its unit is the newton metre, N m.
:::

The size of the cross product is $\tau = rF\sin\phi$, where $\phi$ is the angle between $\mathbf{r}$ and $\mathbf{F}$. @fig:lever-arm shows three ways to read this product. (a) Take the product of the two lengths and the sine of the angle between them. (b) Draw the line of action of the force, the line through the point of action along $\mathbf{F}$. The distance from O to this line is $r_\perp = r\sin\phi$. Then $\tau = r_\perp F$. (c) Split the force into a part along $\mathbf{r}$ and a part $F_\perp = F\sin\phi$ at right angles to it. The part along $\mathbf{r}$ pulls on the pivot and has no torque. Then $\tau = rF_\perp$.

::: figure fig:lever-arm {fig=m1-08-lever-arm width=1.0}
Three ways to read the torque of one force about O. (a) $\tau = rF\sin\phi$. (b) $\tau = r_\perp F$, with the lever arm $r_\perp$ from O to the line of action. (c) $\tau = rF_\perp$, with the part of the force at right angles to $\mathbf{r}$.
:::

We call the distance $r_\perp$ from O to the line of action the **lever arm** of the force. A force has no torque about O if its line of action passes through O. A force that you move along its line of action keeps its torque, because the lever arm does not change.

The torque is a vector. By the rule of the cross product, it is at right angles to both $\mathbf{r}$ and $\mathbf{F}$, as in @fig:torque-cross-product. Curl the fingers of the right hand in the sense in which the force tries to turn the body about O, and the thumb points along $\boldsymbol{\tau}$. This is the same right-hand rule as for $\boldsymbol{\omega}$ in @fig:right-hand-rule.

::: figure fig:torque-cross-product {fig=m1-08-torque-cross-product width=0.65}
The force $\mathbf{F}$ acts at P, at the position $\mathbf{r}$ from O. The torque $\boldsymbol{\tau} = \mathbf{r}\times\mathbf{F}$ is at right angles to the plane of $\mathbf{r}$ and $\mathbf{F}$.
:::

The unit of torque, the newton metre, is the same product of units as the joule. But a torque is not an energy. A torque is a vector, and in a torque the force is at right angles to the lever arm. In a work, the force and the displacement are along the same line. We always write the unit of torque as N m, never as J. @sec:work-in-rotation shows how torque and work are related.

::: example ex:wrench (A spanner at an angle)
You pull on the end of a spanner of length $r = \qty{0.25}{m}$ with the force $F = \qty{50}{N}$, at the angle $\phi = \qty{30}{°}$ to the handle, as in @fig:wrench-30. Find the torque about the centre of the bolt. What force at right angles to the handle gives the same torque?

*Solution.* The point O is the centre of the bolt, and $\mathbf{r}$ goes from O to the end of the handle.

The size of the torque is
$$ \tau = rF\sin\phi = \qty{0.25}{m} \times \qty{50}{N} \times \sin\qty{30}{°} = \qty{6.25}{N m} \approx \qty{6.3}{N m} . $$
The lever arm is $r\sin\phi = \qty{0.125}{m}$. A force at right angles to the handle has the lever arm $\qty{0.25}{m}$, so it needs only $\qty{6.25}{N m}/\qty{0.25}{m} = \qty{25}{N}$.

*Check.* At $\qty{30}{°}$, only half of the force turns the bolt. The other part pulls along the handle and pushes the spanner against the bolt.
:::

::: figure fig:wrench-30 {fig=m1-08-wrench-30 width=0.75}
A spanner of length $\qty{0.25}{m}$ on a bolt O. A force of $\qty{50}{N}$ pulls at $\qty{30}{°}$ to the handle. The lever arm is the distance from O to the dashed line of action.
:::

## Torque about a fixed axis

For a body on a fixed axis, only the part of the torque along the axis can turn the body. The other parts try to tilt the axis, and the bearings stop them. Let the axis be the $z$ axis, and take the point O on it. Then only the part of the force in the plane at right angles to the axis has a $z$ torque, and only the distance from the axis enters. We write $\tau_z$, or $\tau$ when the axis is clear. Its sign follows the sign of $\theta$: a torque that tries to turn the body counterclockwise is positive.

Three kinds of force have no torque about the axis. The first is a force whose line of action passes through the axis, such as the force of the axle. The second is a force parallel to the axis, and the third is a force along the radius from the axis. Only the part of the force along the circle of its point of action, at right angles to the radius, turns the body.

## Newton's second law for rotation

Now we find how the torque changes the angular velocity. We use only Newton's laws for the particles of the body.

::: derivation der:tau-i-alpha (The law of rotation about a fixed axis)
A rigid body turns about the fixed $z$ axis with the angular acceleration $\alpha$. Cut it into particles of mass $m_i$ at the distances $r_i$ from the axis, as in @fig:torque-derivation-particles. Particle $i$ moves on a circle, and @eq:v-omega-r gives its acceleration along the circle: $a_{\parallel,i} = r_i\alpha$. By the second law, the net force on the particle along the circle is
$$ F_{\parallel,i} = m_i r_i\alpha . $$
Multiply by $r_i$. The left side, $r_iF_{\parallel,i}$, is the $z$ torque of all the forces on particle $i$, because the other parts of the forces have no $z$ torque. So $\tau_{z,i} = m_i r_i^2\alpha$. Add over all particles:
$$ \sum_i \tau_{z,i} = \Big(\sum_i m_i r_i^2\Big)\alpha = I\alpha . $$
The left side contains the torques of the external forces and of the internal forces. Particles $i$ and $j$ push or pull on each other with equal and opposite forces, by the third law. We assume that these forces act along the line between the two particles. Then the two forces have the same line of action, the same lever arm and opposite senses, so their torques cancel. Only the external torques stay.
:::

So for a rigid body on a fixed axis,
$$ \tau_{\text{ext},z} = I\alpha . $$ {#eq:tau-i-alpha}
@eq:tau-i-alpha has the form of the second law. The net external torque takes the place of the net force, the moment of inertia takes the place of the mass, and the angular acceleration takes the place of the acceleration. A body with a large moment of inertia needs a large torque to change its angular velocity.

::: figure fig:torque-derivation-particles {fig=m1-08-torque-derivation-particles width=0.65}
Two particles $i$ and $j$ of a body on the axis O pull on each other with equal and opposite forces along the line between them. The two forces have the same lever arm and opposite torques, so they cancel. Only the external forces change the turn of the body.
:::

The assumption about the internal forces holds for the contact forces in a solid and for gravity. Chapter 9 states it again for the angular momentum of a system. The forces of the axle act on the axis, so they have no torque. The bearings must still hold the axis in place, and they give the forces that keep the centre of mass on its path.

**The torque of the weight.** Gravity acts on each particle of a body. In a uniform field $\mathbf{g}$, the sum of the torques of the weights about O is
$$ \sum_i \mathbf{r}_i\times m_i\mathbf{g} = \Big(\sum_i m_i\mathbf{r}_i\Big)\times\mathbf{g} = \mathbf{R}_\mathrm{cm}\times M\mathbf{g} , $$
with @def:centre-of-mass. So the weight of a body has the same torque as one force $M\mathbf{g}$ at the centre of mass. A body on an axis through its centre of mass has no torque from its weight, and it stays at rest in any position. A wheel that always stops with the same point at the bottom is out of balance: its centre of mass is not on the axle.

## Two examples

::: example ex:door (Where to push a door)
A door of mass $M = \qty{20}{kg}$ and width $w = \qty{0.80}{m}$ turns on its hinges. You push at right angles to the door with the force $F = \qty{10}{N}$, first at $\qty{0.75}{m}$ from the hinges and then at $\qty{0.20}{m}$. Find the angular acceleration in each case. Ignore the friction of the hinges.

*Solution.* The door is a uniform plate of width $w$ that turns about one edge. Every vertical strip of the door is at the same distance from the hinges as the matching piece of a rod of length $w$. So the door has the moment of inertia of a rod about its end, from @ex:rod-end: $I = \tfrac13Mw^2$. The height of the door does not enter.

The moment of inertia is $I = \tfrac13 \times \qty{20}{kg} \times (\qty{0.80}{m})^2 = \qty{4.27}{kg m^2}$. The weight and the forces of the hinges have no torque about the vertical axis. At $\qty{0.75}{m}$, $\tau = \qty{0.75}{m} \times \qty{10}{N} = \qty{7.5}{N m}$, and
$$ \alpha = \frac{\tau}{I} = \frac{\qty{7.5}{N m}}{\qty{4.27}{kg m^2}} = \qty{1.76}{rad/s^2} . $$
At $\qty{0.20}{m}$, $\tau = \qty{0.20}{m} \times \qty{10}{N} = \qty{2.0}{N m}$, and $\alpha = \tau/I = \qty{0.47}{rad/s^2}$.

*Check.* The same push gives an angular acceleration almost four times larger at the edge, the ratio $0.75/0.20$ of the lever arms. @fig:door-push shows how the torque grows along the door and how it shrinks when the push is not at right angles.
:::

::: figure fig:door-push {fig=m1-08-door-push width=0.95}
(a) A door seen from above, with the same push at $\qty{0.75}{m}$ and at $\qty{0.20}{m}$ from the hinges O. (b) The torque of a push of $\qty{10}{N}$ against its distance from the hinges, at three angles to the door. At the edge, it is $\qty{8.0}{N m}$ at $\qty{90}{°}$, $\qty{6.9}{N m}$ at $\qty{60}{°}$ and $\qty{4.0}{N m}$ at $\qty{30}{°}$.
:::

::: example ex:atwood-heavy-pulley (An Atwood machine with a heavy pulley)
A light cord passes over a pulley, a uniform disc of mass $M = \qty{0.50}{kg}$ on a fixed axle without friction. A block of $m_1 = \qty{1.0}{kg}$ hangs on the left and a block of $m_2 = \qty{1.2}{kg}$ on the right, as in @fig:atwood-heavy-pulley. The cord does not slip on the pulley. Find the acceleration of the blocks and the tensions in the two parts of the cord.

*Solution.* The pulley turns, so the tensions on its two sides are not equal: their difference gives the torque that speeds it up. We write a second law for each block and @eq:tau-i-alpha for the pulley. The cord does not slip, so a point of the rim moves with the cord: $a = \alpha R$, with @eq:v-omega-r.

Take the sense of motion as positive: $m_2$ down, $m_1$ up, and the pulley clockwise. The free-body diagrams of @fig:atwood-heavy-pulley (b) give
$$ F_{T1} - m_1g = m_1a , \qquad m_2g - F_{T2} = m_2a , \qquad (F_{T2} - F_{T1})R = \tfrac12MR^2\,\frac{a}{R} . $$
The last equation gives $F_{T2} - F_{T1} = \tfrac12Ma$. Add the three equations. The tensions cancel, and
$$ a = \frac{(m_2 - m_1)g}{m_1 + m_2 + \tfrac12M} = \frac{\qty{0.20}{kg} \times \const{g}}{\qty{2.45}{kg}} = \qty{0.80}{m/s^2} . $$
Then $F_{T1} = m_1(\const{g} + a) = \qty{10.6}{N}$ and $F_{T2} = m_2(\const{g} - a) = \qty{10.8}{N}$.

*Check.* The radius of the pulley drops out: a pulley of any size with $I = \tfrac12MR^2$ acts like an extra mass $\tfrac12M$ to be moved. With a light pulley, $a_0 = \qty{0.20}{kg} \times \const{g}/\qty{2.2}{kg} = \qty{0.89}{m/s^2}$, so the heavy pulley slows the blocks by about 10 percent. The difference of the tensions, $\tfrac12Ma = \qty{0.20}{N}$, is small but not zero.
:::

::: figure fig:atwood-heavy-pulley {fig=m1-08-atwood-heavy-pulley width=0.9}
(a) An Atwood machine with a heavy pulley: $m_1 = \qty{1.0}{kg}$, $m_2 = \qty{1.2}{kg}$ and a disc of $\qty{0.50}{kg}$. (b) The free-body diagrams. The tension $F_{T2}$ is larger than $F_{T1}$, and the difference turns the pulley. The axle holds the pulley up.
:::

::: check chk:torque
1. A force of $\qty{20}{N}$ acts at $\qty{0.50}{m}$ from an axis, at $\qty{90}{°}$ to the radius. Find the torque. What is the torque if the force points straight at the axis?
2. The force $\mathbf{F} = (0, 3, 0)\,\mathrm{N}$ acts at $\mathbf{r} = (2, 0, 0)\,\mathrm{m}$. Find $\boldsymbol{\tau} = \mathbf{r}\times\mathbf{F}$.
3. A wheel with $I = \qty{0.40}{kg m^2}$ gets a net torque of $\qty{2.0}{N m}$. What is its angular acceleration? How long does it take to reach $\qty{50}{rad/s}$ from rest?
4. A rod is pivoted at one end and held horizontal. Where does its weight act for the torque about the pivot?
5. In @ex:atwood-heavy-pulley, why are the two tensions not equal, while they are equal for a light pulley?
:::
