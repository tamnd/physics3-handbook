---
title: A recipe
---

A cart on a curved track, a skateboarder in a bowl and a bead on a bent wire all move along a given curve. Newton's laws need the push of the track at each point, and its direction changes with the shape of the curve. How much of that push does the motion depend on? Lagrange's equations need none of it, only the speed and the height as functions of one coordinate. This section turns @eq:lag-euler-lagrange into a recipe of six steps, and uses it on a ruler that swings, on a bead on a parabola and on the Atwood machine.

## Six steps

The recipe works the same way for every holonomic system whose applied forces come from a potential.

1. Count the degrees of freedom with @eq:cns-count, and choose that many generalized coordinates $q_j$ that fit the constraints.
2. Write the position of each particle in the coordinates. For a rigid body, write the position of its centre of mass and its angle.
3. Write the kinetic energy $K$. Differentiate the positions, square the velocities and add. For a body that turns, add $\tfrac12 I_\mathrm{cm}\omega^2$ about its centre of mass, as in M1, Chapter 8.
4. Write the potential energy $U$ in the same coordinates.
5. Form $\mathcal{L} = K - U$. For each coordinate find $\partial\mathcal{L}/\partial\dot q_j$, its time derivative, and $\partial\mathcal{L}/\partial q_j$, and set up @eq:lag-euler-lagrange.
6. Check the units of each term, and check a limit whose answer you know.

Steps 2 and 3 hold the physics. Step 5 is calculus with no choices left in it. Step 6 catches most mistakes before they spread.

## A ruler that swings

The upper half of the double pendulum of @fig:lag-opening is a ruler on a nail. It is a rigid body, not a point, and the recipe handles it with one more term in $K$.

::: example ex:lag-ruler (A ruler on a nail)
*Problem.* A uniform ruler of mass $m$ and length $l$ hangs from a nail through one end and swings in a vertical plane (@fig:lag-ruler). Find its equation of motion, and its period of small swings for $l = \qty{0.30}{m}$.

*Solution.* (1) One degree of freedom, the angle $\theta$ of the ruler from the downward vertical. (2) The centre of mass is at $\tfrac12 l(\sin\theta, -\cos\theta)$. (3) The ruler turns about the fixed nail. By @eq:i-rod-centre and @eq:parallel-axis its moment of inertia about the nail is $\tfrac{1}{12}ml^2 + m(l/2)^2 = \tfrac13 ml^2$, so $K = \tfrac16 ml^2\dot\theta^2$. (4) The weight acts at the centre of mass, so $U = -\tfrac12 mgl\cos\theta$. (5) Then
$$ \mathcal{L} = \tfrac16 ml^2\dot\theta^2 + \tfrac12 mgl\cos\theta , \qquad \frac{\mathrm{d}}{\mathrm{d}t}\Bigl(\tfrac13 ml^2\dot\theta\Bigr) + \tfrac12 mgl\sin\theta = 0 , $$
$$ \ddot\theta = -\frac{3g}{2l}\sin\theta . $$
For small angles $\sin\theta \approx \theta$, and the ruler swings with $\omega_0 = \sqrt{3g/(2l)}$. For $l = \qty{0.30}{m}$, $\omega_0 = \qty{7.00}{rad/s}$ and the period is $2\pi/\omega_0 = \qty{0.897}{s}$.

*Check.* (6) Each term of the equation has the unit $\mathrm{s^{-2}}$. M2 found the physical pendulum by torques, @eq:sho-physical-pendulum, with $\omega_0^2 = mgd/I$. Here $d = l/2$ and $I = \tfrac13 ml^2$, which gives $3g/(2l)$ again. A bob on a thread of the same length swings with $\omega_0^2 = g/l$, more slowly, because all its mass is at the far end.
:::

::: figure fig:lag-ruler {fig=m3-02-ruler width=0.45}
A ruler of length $l$ on a nail through one end, at the angle $\theta$ from the downward vertical. Its weight $mg$ acts at the centre of mass, at $l/2$ from the nail.
:::

## A bead on a parabola

A bead on a bent wire has one degree of freedom, and its horizontal place $x$ is a coordinate that fits, as long as the wire never turns back. The wire of this example is a parabola, the shape of a simple bowl or of the track of a toy.

::: example ex:lag-parabola (A bead on a parabola)
*Problem.* A bead of mass $m$ slides on a smooth wire bent into the parabola $y = x^2/(2a)$, in a vertical plane with $y$ up (@fig:lag-parabola). Find its equation of motion, and its period of small swings for $a = \qty{0.50}{m}$.

*Solution.* On the wire $\dot y = x\dot x/a$, so the speed squared is $\dot x^2 + \dot y^2 = (1 + x^2/a^2)\,\dot x^2$, as in @chk:cns-coordinates. The height gives $U = mgx^2/(2a)$. So
$$ \mathcal{L} = \tfrac12 m\Bigl(1 + \frac{x^2}{a^2}\Bigr)\dot x^2 - \frac{mgx^2}{2a} . $$
The derivatives are
$$ \frac{\partial\mathcal{L}}{\partial\dot x} = m\Bigl(1 + \frac{x^2}{a^2}\Bigr)\dot x , \qquad \frac{\partial\mathcal{L}}{\partial x} = \frac{mx\dot x^2}{a^2} - \frac{mgx}{a} . $$
The time derivative of the first is $m(1 + x^2/a^2)\,\ddot x + 2mx\dot x^2/a^2$. One of the two terms in $\dot x^2$ cancels, and Lagrange's equation is
$$
\Bigl(1 + \frac{x^2}{a^2}\Bigr)\ddot x + \frac{x\dot x^2}{a^2} + \frac{g}{a}\,x = 0 .
$$ {#eq:lag-parabola}
For small swings, $x$ and $\dot x$ are small, the terms with $x^2$ and $x\dot x^2$ are smaller still, and $\ddot x = -(g/a)\,x$. The bead swings with $\omega_0 = \sqrt{g/a}$, and for $a = \qty{0.50}{m}$ the period is $2\pi\sqrt{a/g} = \qty{1.42}{s}$.

*Check.* Near its lowest point the parabola $y = x^2/(2a)$ matches a circle of radius $a$, since a circle of radius $a$ has $y \approx x^2/(2a)$ near its bottom. So for small swings the bead moves like a pendulum of length $a$, with the period $2\pi\sqrt{a/g}$, as found.
:::

::: figure fig:lag-parabola {fig=m3-02-parabola width=0.65}
A bead on the parabola $y = x^2/(2a)$, with its coordinate $x$. The dashed circle of radius $a$ touches the parabola at its lowest point and matches it there, so small swings have the period of a pendulum of length $a$.
:::

The term $x\dot x^2/a^2$ in @eq:lag-parabola has no counterpart for a block on a flat track. It comes from the bending of the wire, which Newton's way would hide inside the push of the wire. Lagrange's way finds it from $\partial\mathcal{L}/\partial x$, because the speed of the bead depends on where it is, as well as on $\dot x$.

## Checks of units and limits

A Lagrange equation has one unit in all its terms: the unit of $\partial\mathcal{L}/\partial q_j$. That is a newton when $q_j$ is a length, and a joule when $q_j$ is an angle. A term with another unit is a slip in steps 2 to 5. A limit is the second check. Let a mass go to zero or to infinity, let an angle be small, or let a rate go to zero, and compare with a case that you know.

Does every slip show in the units? Here is one that does not. Suppose that you forget the vertical motion of the bead, and write $K = \tfrac12 m\dot x^2$ for the parabola. Then Lagrange's equation is $\ddot x = -(g/a)\,x$ at every amplitude. Its units are right, so the first check passes. But far from the bottom the wire is almost vertical, and the bead falls almost straight down: its horizontal acceleration should become small. The wrong equation makes it grow with $x$. In @eq:lag-parabola, for $x$ much larger than $a$ and a bead that starts at rest, $\ddot x$ is close to $-ga/x$, which shrinks as the wire steepens.

## The Atwood machine again

The Atwood machine of @ex:cns-atwood has one coordinate, the height $y$ of mass 1, and the string holds mass 2 at $h - y$. Both masses move at the speed $\dot y$, so

$$ \mathcal{L} = \tfrac12 (m_1 + m_2)\,\dot y^2 - (m_1 - m_2)\,g y , $$

up to a constant in $U$, which no derivative sees. Lagrange's equation is $(m_1 + m_2)\,\ddot y = (m_2 - m_1)\,g$, which is @eq:atwood-a, with no tension in sight. Two limits check it. Equal masses give $\ddot y = 0$, a balance. A mass $m_1$ that goes to zero gives $\ddot y = g$: mass 2 falls freely, and mass 1 is pulled up as fast.

::: check chk:lag-recipe
1. A block of mass $m$ on a spring of stiffness $k$ slides on a smooth table. Write its Lagrangian and its equation of motion. What is the period?
2. A metre ruler hangs from a nail through one end. Find its period of small swings with the result of @ex:lag-ruler.
3. Check the units of each term of @eq:lag-parabola.
4. An Atwood machine carries \qty{2.0}{kg} and \qty{3.0}{kg}. Find the acceleration from the Lagrangian, and check the limit in which the heavier mass is much heavier.
:::
