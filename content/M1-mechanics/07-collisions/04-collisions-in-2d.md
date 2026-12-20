---
title: Collisions in two dimensions
---

On a [billiard table]{.idx}, on an [air table]{.idx} or in a gas, the bodies do not move on one line. A ball that hits another a little off centre sends it off at an angle and turns away itself. This section [extends the rules of the line to the plane]{.idx key="collision!in two dimensions"}. Momentum gives two equations in place of one, and the centre-of-mass frame gives a simple picture of every elastic collision. With these, the question of the Predict box at the start of the chapter has a short answer.

## Momentum in a plane

Momentum is a vector, and with no external force the total momentum does not change (Chapter 5). For two bodies in a plane,
$$ m_1\mathbf{v}_{1\mathrm{i}} + m_2\mathbf{v}_{2\mathrm{i}} = m_1\mathbf{v}_{1\mathrm{f}} + m_2\mathbf{v}_{2\mathrm{f}} . $$ {#eq:momentum-2d}
This is one equation for each component, $x$ and $y$. In an elastic collision the kinetic energy gives a third equation. After the collision there are four unknowns, the two components of each final velocity. So three equations are one too few. The fourth piece of information is how the bodies meet: how far off centre the first one hits. If an experiment measures the angle of the struck body after the collision, the equations give the rest. The angle of the first body is not always enough: when the first body is the heavier one, two paths fit that angle.

@fig:two-d-momentum-triangle shows @eq:momentum-2d as a drawing for a body that hits a body at rest. The momentum $\mathbf{p}_{1\mathrm{i}}$ before the collision is the sum of the two momenta after it, so the three arrows make a triangle.

::: figure fig:two-d-momentum-triangle {fig=m1-07-two-d-momentum-triangle width=1}
(a) Body 1 hits body 2 at rest off centre, and both leave at angles to the first path. (b) The momenta after the collision, placed tip to tail, add up to the momentum before it: $\mathbf{p}_{1\mathrm{i}} = \mathbf{p}_{1\mathrm{f}} + \mathbf{p}_{2\mathrm{f}}$. The triangle holds for each collision, elastic or not.
:::

## Equal masses leave at a right angle

Take two bodies of the same mass $m$, with body 2 at rest, and an elastic collision. Divide the momentum and the energy equations by $m$, and by $m/2$:
$$ \mathbf{v}_{1\mathrm{i}} = \mathbf{v}_{1\mathrm{f}} + \mathbf{v}_{2\mathrm{f}} , \qquad v_{1\mathrm{i}}^2 = v_{1\mathrm{f}}^2 + v_{2\mathrm{f}}^2 . $$ {#eq:equal-masses-2d}

::: derivation der:equal-masses-right-angle (Equal masses leave at a right angle)
Take the dot product of the first equation of @eq:equal-masses-2d with itself (math3:S23, Chapter 3):
$$ v_{1\mathrm{i}}^2 = (\mathbf{v}_{1\mathrm{f}} + \mathbf{v}_{2\mathrm{f}}) \cdot (\mathbf{v}_{1\mathrm{f}} + \mathbf{v}_{2\mathrm{f}}) = v_{1\mathrm{f}}^2 + v_{2\mathrm{f}}^2 + 2\,\mathbf{v}_{1\mathrm{f}} \cdot \mathbf{v}_{2\mathrm{f}} . $$
Subtract the second equation of @eq:equal-masses-2d. What is left is
$$ \mathbf{v}_{1\mathrm{f}} \cdot \mathbf{v}_{2\mathrm{f}} = 0 . $$ {#eq:right-angle}
A dot product of two vectors is zero when one of them is zero or when they are at a right angle. So there are two cases. In a head-on collision body 1 stops and body 2 takes its velocity, as in @sec:collisions-in-1d. In every other collision the two bodies leave at $90^\circ$ to each other.
:::

::: lean der:equal-masses-right-angle
Lean checks @eq:right-angle for velocities in a space of any dimension. A body of mass $m \ne 0$ with the velocity $\mathbf{v}_{1\mathrm{i}}$ hits a body of the same mass at rest. If the total momentum and the total kinetic energy after the collision are those before it, then $\mathbf{v}_{1\mathrm{f}} \cdot \mathbf{v}_{2\mathrm{f}} = 0$. The two cases, a head-on collision and a right angle, are the reading of this zero in the text. They are not part of the statement in Lean.
:::

So the answer to the Predict box is $90^\circ$, and it does not depend on how far off centre the first ball hits. The offset sets how the right angle is shared between the two paths. A hit that is nearly head on sends the second ball nearly straight ahead, fast, and the first ball off nearly sideways, slowly. A grazing hit turns the first ball by only a little and pushes the second ball off nearly sideways, slowly. The sum of the two angles to the first path is always $90^\circ$. The three velocities of @eq:equal-masses-2d make a right triangle with $\mathbf{v}_{1\mathrm{i}}$ as its long side, as @fig:billiards-90-degrees shows.

::: figure fig:billiards-90-degrees {fig=m1-07-billiards-90-degrees width=1}
(a) A ball hits a ball of the same mass at rest, off centre. After an elastic collision the two paths make a right angle. (b) The velocities: $\mathbf{v}_{1\mathrm{f}}$ and $\mathbf{v}_{2\mathrm{f}}$ add up to $\mathbf{v}_{1\mathrm{i}}$ and are at a right angle, so their tips lie on a circle with $\mathbf{v}_{1\mathrm{i}}$ as its diameter.
:::

Real billiard balls lose a few percent of the kinetic energy in a collision, and then the angle is a little less than $90^\circ$. The balls also roll and spin on the cloth. The spin does not change the angle at the moment when the balls part, but friction with the cloth bends the path of the first ball afterwards. Players use this.

## The scattering angle

::: definition def:scattering-angle (Scattering angle)
The **scattering angle** $\theta$ of a body in a collision is the angle between its velocity after the collision and its velocity before it. In the centre-of-mass frame the scattering angle is $\theta'$.
:::

In the centre-of-mass frame an elastic collision is simple in the plane too. The two momenta are equal and opposite before and after the collision (@eq:cm-momenta), and the kinetic energy $K_\text{rel}$ does not change. So each body leaves with the speed it came with. Only the directions change: both velocities turn by the same angle $\theta'$, and they stay opposite.

Now go back to the lab frame, for body 1 that hits body 2 at rest with the velocity $\mathbf{v}$. The centre of mass moves with $\mathbf{v}_\mathrm{cm} = m_1\mathbf{v}/M$, where $M = m_1 + m_2$. In the centre-of-mass frame body 1 comes in with the speed $v - v_\mathrm{cm} = m_2 v/M$ and leaves with the same speed, in a direction turned by $\theta'$. Its velocity in the lab after the collision is
$$ \mathbf{v}_{1\mathrm{f}} = \mathbf{v}_\mathrm{cm} + \mathbf{v}_{1\mathrm{f}}' , \qquad \lvert\mathbf{v}_{1\mathrm{f}}'\rvert = \frac{m_2}{M}\,v . $$ {#eq:velocity-diagram}
The tip of $\mathbf{v}_{1\mathrm{f}}$ lies on a circle of radius $m_2 v/M$ around the tip of $\mathbf{v}_\mathrm{cm}$. This is the [velocity diagram]{.idx} of @fig:velocity-diagram-cm. Each angle $\theta'$ gives one point on the circle.

::: figure fig:velocity-diagram-cm {fig=m1-07-velocity-diagram-cm width=1 interactive=velocity-diagram-cm}
The velocity diagram of an elastic collision with body 2 at rest. The arrow $\mathbf{v}_\mathrm{cm}$ ends at the centre C of a circle of radius $m_2 v/M$. Body 1 leaves the collision with a velocity whose tip lies on the circle, at the angle $\theta'$ from the first direction as seen from C. (a) $m_1 < m_2$: the circle encloses the start of the arrows, and body 1 can scatter at any angle. (b) $m_1 = m_2$: the circle passes through the start. (c) $m_1 > m_2$: the start lies outside the circle, and the scattering angle $\theta_1$ cannot exceed $\theta_\text{max}$.
:::

The components of @eq:velocity-diagram along $\mathbf{v}$ and across it are $(m_1 + m_2\cos\theta')\,v/M$ and $m_2 v\sin\theta'/M$. Their ratio is the tangent of the scattering angle in the lab:
$$ \tan\theta_1 = \frac{\sin\theta'}{\cos\theta' + m_1/m_2} . $$ {#eq:lab-scattering-angle}
Body 2 starts at rest, so in the centre-of-mass frame it comes in with $-\mathbf{v}_\mathrm{cm}$, of size $m_1 v/M$. The tip of its final velocity lies on a circle of radius $m_1 v/M$ around the tip of $\mathbf{v}_\mathrm{cm}$, and this circle passes through the start of the arrows. Body 2 leaves at the angle $\theta_2 = (180^\circ - \theta')/2$ to $\mathbf{v}$, because the two radii to the start and to the tip make an isosceles triangle.

The three cases of @fig:velocity-diagram-cm differ in where the start of the arrows lies.

- *A light body hits a heavy one*, $m_1 < m_2$. The start lies inside the circle. Body 1 can leave in any direction, also straight back. A ball bounces back from a wall in this way.
- *Equal masses.* The start lies on the circle. Then $\tan\theta_1 = \sin\theta'/(1 + \cos\theta') = \tan(\theta'/2)$, so $\theta_1 = \theta'/2$ and $\theta_1 + \theta_2 = 90^\circ$, as in @der:equal-masses-right-angle.
- *A heavy body hits a light one*, $m_1 > m_2$. The start lies outside the circle. The direction of body 1 turns most when $\mathbf{v}_{1\mathrm{f}}$ touches the circle. Then the radius is at a right angle to $\mathbf{v}_{1\mathrm{f}}$, and
$$ \sin\theta_\text{max} = \frac{m_2 v/M}{m_1 v/M} = \frac{m_2}{m_1} . $$ {#eq:max-scattering-angle}

::: example ex:alpha-electron (An alpha particle hits an electron)
An [alpha particle]{.idx}, of mass $m_\alpha = \qty{6.645e-27}{kg}$, hits an electron at rest. The force between them acts only while they are close, so the collision is elastic. What is the largest angle by which the electron can turn the alpha particle?

*Estimate.* The alpha particle is several thousand times heavier than the electron, so the angle is a few parts in ten thousand of a radian.

*Solution.* By @eq:max-scattering-angle, with $m_e = \const[4]{m_e}$,
$$ \sin\theta_\text{max} = \frac{m_e}{m_\alpha} = 1.371 \times 10^{-4} , $$
so $\theta_\text{max} = \qty{1.371e-4}{rad}$, or $0.0079^\circ$.

*Check.* A bowling ball that hits a ping pong ball does not turn either. In 1909 [Geiger and Marsden]{.idx key="Geiger and Marsden experiment"} sent alpha particles through a thin gold foil, and a few of them came back. Electrons cannot turn an alpha particle by more than $0.008^\circ$, so something in the atom is heavier than an alpha particle. Rutherford found it in 1911: the small, heavy nucleus.
:::

## Hard discs and the impact parameter

What sets the angle $\theta'$? For two smooth [hard discs]{.idx key="hard disc"}, or two smooth balls, it is the offset of the hit.

::: definition def:impact-parameter (Impact parameter)
The **impact parameter** $b$ of a collision is the distance between the line along which body 1 moves before the collision and the parallel line through the centre of body 2.
:::

Let the discs have the radii $R_1$ and $R_2$, and let $d = R_1 + R_2$. They touch only if $b < d$. At the moment of contact their centres are the distance $d$ apart, and the line through the centres makes the angle $\alpha$ with the velocity of body 1, where
$$ \sin\alpha = \frac{b}{d} , $$ {#eq:contact-angle}
as @fig:impact-parameter-discs shows. Smooth discs push each other only along the line of the centres. In the centre-of-mass frame the component of each velocity along that line reverses, and the component across it stays the same, as for a ball that bounces off a wall. Each velocity is reflected in the plane of contact. The angle between the incoming velocity and the line of centres is $\alpha$, so the velocity turns by $180^\circ - 2\alpha$:
$$ \theta' = 180^\circ - 2\alpha , \qquad \cos\frac{\theta'}{2} = \frac{b}{d} . $$ {#eq:hard-disc-angle}
A head-on hit, $b = 0$, gives $\theta' = 180^\circ$: the bodies come straight back in the centre-of-mass frame. A grazing hit, $b \to d$, gives $\theta' \to 0$. Body 2 is pushed along the line of the centres, so it leaves the lab at the angle $\alpha$ to the first direction. This agrees with $\theta_2 = (180^\circ - \theta')/2$.

::: figure fig:impact-parameter-discs {fig=m1-07-impact-parameter-discs width=1}
Two smooth hard discs at the moment of contact. Disc 1 moves along a line at the distance $b$, the impact parameter, from the centre of disc 2. The line of the centres, of length $d = R_1 + R_2$, makes the angle $\alpha$ with the first direction, with $\sin\alpha = b/d$. The push acts along the line of the centres, so disc 2 leaves along it.
:::

For equal masses the scattering angle of body 1 in the lab is $\theta_1 = \theta'/2$, so $\cos\theta_1 = b/d$. @fig:scattering-angle shows $\theta_1$ against $b/d$ for three mass ratios.

::: figure fig:scattering-angle {fig=m1-07-scattering-angle width=1}
The scattering angle $\theta_1$ of disc 1 in the lab against the impact parameter $b/d$, for elastic collisions of smooth hard discs, with disc 2 at rest. For $m_1/m_2 = 0.25$ a head-on hit sends disc 1 straight back, at $180^\circ$. For equal masses $\cos\theta_1 = b/d$. For $m_1/m_2 = 4$ the angle never exceeds $\theta_\text{max} = 14.5^\circ$.
:::

::: example ex:half-ball-hit (A half-ball hit)
A billiard ball at $v = \qty{2.0}{m/s}$ hits a ball of the same mass and size at rest, with the impact parameter equal to the radius of a ball. Treat the balls as smooth and the collision as elastic. Find the directions and the speeds of both balls after the collision.

*Estimate.* The hit is half way between head on and grazing, so each ball takes a fair share of the speed.

*Solution.* Here $d$ is the diameter, twice the radius, so $b/d = 0.5$. By @eq:contact-angle, $\alpha = 30^\circ$. Ball 2 leaves along the line of the centres at $30^\circ$, and ball 1 at $\theta_1 = 60^\circ$ on the other side, since $\cos\theta_1 = b/d = 0.5$. The speeds follow from the right triangle of @fig:billiards-90-degrees:
$$ v_{1\mathrm{f}} = v\cos 60^\circ = \qty{1.0}{m/s} , \qquad v_{2\mathrm{f}} = v\cos 30^\circ = \sqrt{3}\,\mathrm{m/s} = \qty{1.73}{m/s} . $$

*Check.* Along the first direction, $1.0\cos 60^\circ + \sqrt{3}\cos 30^\circ = 0.50 + 1.50 = 2.0$, in $\mathrm{m/s}$. Across it, $1.0\sin 60^\circ - \sqrt{3}\sin 30^\circ = 0.866 - 0.866 = 0$. The squares of the speeds add up: $1.0 + 3.0 = 4.0 = 2.0^2$, so the kinetic energy is the same.
:::

## Many bodies

A gas is a crowd of molecules that collide all the time. A model of hard discs that move in a box shows what collisions do to a crowd. Each collision keeps the total momentum. If each collision is elastic, the total kinetic energy stays too, but it is shared out in a new way at each collision. If $e < 1$, each collision takes away a part of $K_\text{rel}$ of its pair, and the crowd slowly cools.

@fig:collide-snapshot shows 30 discs in a box whose edges wrap around: a disc that leaves at the right comes back at the left. So no wall pushes on the discs, and no external force acts. @fig:collide-conservation shows the total momentum and the total kinetic energy against time, computed one collision at a time.

::: figure fig:collide-snapshot {fig=m1-07-collide-snapshot width=1 interactive=collide-snapshot}
Thirty equal hard discs in a square box whose edges wrap around, with their velocities as arrows, at the start (a) and after 200 collisions (b). At the start all discs have the same speed in random directions. After many collisions some discs are fast and others are slow.
:::

::: figure fig:collide-conservation {fig=m1-07-collide-conservation width=1}
The discs of @fig:collide-snapshot over time. (a) The two components of the total momentum: they stay the same to the rounding error of the computer, for $e = 1$ and for $e = 0.9$. (b) The total kinetic energy divided by its value at the start: it stays at 1 for $e = 1$ and falls for $e = 0.9$, more slowly as the discs slow down and collide less often.
:::

Some things change and some do not. The momentum of the crowd stays. The energy stays when $e = 1$. But the speeds of single discs spread out: the crowd moves from equal speeds to a wide spread of speeds and then stays near that spread. This spread of speeds is the start of the kinetic theory of gases in Volume T3.

::: simulation sim:collide (Collisions one at a time) {sim=collide}
The program `sims/M1/collide` computes the collisions of this chapter with the formulas of the chapter. On a line it gives the values of @ex:sticky-cars, @ex:elastic-two-carts and @ex:head-on-vs-wall. It also looks at the carts of @ex:elastic-two-carts from frames that move at 0 to \qty{2.0}{m/s}. The momentum and the kinetic energy change with the frame, but the relative velocity and the energy that the collision takes do not. In the plane it gives the angles of @fig:scattering-angle: the largest angle of disc 1 is $14.48^\circ$ for $m_1/m_2 = 4$ and $30.00^\circ$ for $m_1/m_2 = 2$, as @eq:max-scattering-angle says. It moves the 30 discs of @fig:collide-snapshot from one collision to the next, with no time step, so the only errors are rounding errors. The total momentum changes by about $10^{-16}$. For $e = 1$ the kinetic energy changes by $2 \times 10^{-15}$ of its value over 249 collisions, and the speeds spread from 0.14 to 2.31 times the speed at the start. For $e = 0.9$ half of the kinetic energy is gone at $t = 1.35$, and 32 percent is left after 200 collisions, at $t = 2.24$. The time is in units of the side of the box divided by the speed at the start. The start is random, so these numbers differ a little from those of @fig:collide-conservation. Change the number of discs with the flag `-n`, their radius with `-radius` and the coefficient of restitution with `-e`.
:::

::: check chk:collisions-2d
1. A puck of $\qty{0.20}{kg}$ at $\qty{3.0}{m/s}$ along $x$ hits a puck of $\qty{0.20}{kg}$ at rest. After the collision the first puck moves at $\qty{1.5}{m/s}$ at $60^\circ$ to the $x$ axis. Find the velocity of the second puck.
2. Is the collision of question 1 elastic?
3. A heavy body of mass $m_1 = 2m_2$ hits a body of mass $m_2$ at rest, elastically. What is the largest scattering angle of the heavy body?
4. Two smooth equal discs collide with $b/d = 0.80$. Find the scattering angle of disc 1 in the centre-of-mass frame and in the lab.
:::
