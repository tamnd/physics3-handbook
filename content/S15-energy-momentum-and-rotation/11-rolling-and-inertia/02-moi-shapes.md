---
title: Shapes
---

A ring and a disc can have the same mass and the same radius. Turn each one about its axle with the same torque, and the disc gains angular velocity faster. All the mass of the ring is at the rim, but much of the mass of the disc lies near the axle. How much does the way the mass is spread change the moment of inertia?

## The ring

Think of a thin ring as many small pieces round a circle of radius $r$. Turn it about the axis through its centre, at right angles to its plane. Every piece is then at the same distance $r$ from the axis. By @eq:moi-sum, each piece adds its mass times $r^2$, and the masses of the pieces add up to the mass $m$ of the ring:
$$ I = m r^2 . $$
A thin-walled tube is a row of rings side by side, so its moment of inertia is $m r^2$ too. An empty drink can is close to such a tube, if we leave out its two ends. The ends hold some mass nearer the axis, so a real empty can has a little less.

## The table

In other bodies, the mass lies at many distances from the axis. To add up the pieces then needs calculus, which this book does not use. @tbl:moi-shapes gives the results, and @fig:moi-shapes draws each body with its axis. Each body is uniform: its mass is spread evenly through it. The radius of the round bodies is $r$, and the length of the rod is $L$.

| Body | Axis | $I$ | $I/(m r^2)$ |
| --- | --- | --- | --- |
| thin ring, or thin-walled tube | through the centre, at right angles to the ring | $m r^2$ | 1 |
| solid disc, or solid cylinder | through the centre, at right angles to the disc | $\frac{1}{2} m r^2$ | 0.5 |
| solid sphere | through the centre | $\frac{2}{5} m r^2$ | 0.4 |
| thin hollow sphere | through the centre | $\frac{2}{3} m r^2$ | 0.67 |
| thin rod | through its middle, across the rod | $\frac{1}{12} m L^2$ | not used |
| thin rod | through one end, across the rod | $\frac{1}{3} m L^2$ | not used |

: The moments of inertia of some uniform bodies of mass $m$ [@urone2022, Section 10.3; @ling2016, Section 10.4]. {#tbl:moi-shapes}

::: figure fig:moi-shapes {fig=s15-11-shapes width=0.85}
The bodies of @tbl:moi-shapes, each with its axis as a dashed line. They are a ring, a disc, a solid sphere, a hollow sphere, and a rod about two axes. Look at how much of the mass of each body lies far from its axis.
:::

## Why the order

The ring has all its mass at the rim, so it has the largest share, 1. A disc of the same mass and radius has much of its mass near the axle, where it adds little. So the disc has only half the moment of inertia of the ring. In a solid sphere, even more of the mass lies near the axis. Only the band round its equator reaches out to the distance $r$, and its share falls to 0.4. A hollow sphere has all its mass on its surface, but the parts near its poles are close to the axis. Its share, 0.67, lies between those of the disc and the ring.

The rod shows the effect of the axis once more. About its middle, no part of the rod is more than $L/2$ from the axis. About one end, the far end is a whole $L$ away. The moment of inertia about one end is then four times as large as about the middle, since $\frac{1}{3}$ is four times $\frac{1}{12}$.

## One number for each shape

For the ring, the disc and the spheres, the table writes $I$ as a number times $m r^2$. Divide $I$ by $m r^2$, and only this number is left. The ratio $I/(m r^2)$ has no unit, and it does not depend on the mass or the size of the body. A small disc and a large disc both have 0.5, and a light ring and a heavy ring both have 1. So $I/(m r^2)$ is one number for each shape, shared by all bodies of one shape. Here a shape means how the mass is spread through the body, solid or hollow, and not only its outer form. The number tells how far out the mass of the body sits. The scale runs from 0, with all the mass on the axis, to 1, with all the mass at the rim.

Physlib, a library of physics in Lean, defines a uniform solid sphere as a rigid body (RigidBody.solidSphere). Lean is a language whose proofs a computer checks. Physlib states that the moment of inertia of the sphere about any axis through its centre is $\frac{2}{5} m r^2$, so far without a proof (RigidBody.solidSphere_inertiaTensor).

::: example ex:moi-ratio (A disc and a ring)
A solid disc and a thin ring have the same mass and the same radius. Find the moment of inertia of each about its axle, and the ratio $I/(m r^2)$ of each.

Inputs: $m = \qty{2.0}{kg}$ and $r = \qty{0.15}{m}$ for both bodies.

Estimate: $m r^2$ is about $2 \times 0.02 = \qty{0.04}{kg m^2}$. The ring should be near this value, and the disc near half of it.

*The product $m r^2$.* For both bodies,
$$ m r^2 = \qty{2.0}{kg} \times (\qty{0.15}{m})^2 = \qty{0.045}{kg m^2} . $$

*The disc.* By @tbl:moi-shapes,
$$ I = \frac{1}{2} m r^2 = \frac{1}{2} \times \qty{0.045}{kg m^2} = \qty{0.0225}{kg m^2} . $$

*The ring.* By @tbl:moi-shapes, $I = m r^2 = \qty{0.045}{kg m^2}$.

*The ratios.* For the disc, $I/(m r^2) = 0.0225/0.045 = 0.5$. For the ring, $I/(m r^2) = 0.045/0.045 = 1$.

Units: $I$ and $m r^2$ are both in $\mathrm{kg\,m^2}$, so the ratio has no unit.

Check: with twice the mass, both $I$ and $m r^2$ double, so the ratios stay 0.5 and 1. With twice the radius, both grow four times, with the same result.
:::

## The full can

A full can of drink is harder to place in the table. The can is a thin tube of about \qty{15}{g}, and the drink inside has a mass of about \qty{330}{g}. When the can rolls from rest, its wall turns. A thin liquid such as a soft drink slips against the wall, though, and over a short run it barely turns, @fig:moi-cans. Most of the mass then moves down the board without turning.

::: figure fig:moi-cans {fig=s15-11-cans width=0.8}
Two full cans that roll to the right, seen end on. (a) A thin drink: the wall turns, but the drink barely turns and slides along with the can. (b) Thick soup: the soup turns with the wall, like a solid cylinder. Look at the marks on the contents of each can.
:::

Only the wall turns, so $I$ is about the mass of the wall times $r^2$. The mass $m$ in $m r^2$ is the mass of the whole can, wall and drink. A rough value for the full can is then
$$ \frac{I}{m r^2} \approx \frac{\qty{15}{g}}{\qty{15}{g} + \qty{330}{g}} \approx 0.04 . $$
This value holds only for a thin liquid and a short run, and it leaves out the ends of the can. Over a long run, the wall drags the drink round more and more, and the share grows. A can of thick soup is different. The soup turns with the wall, and the can rolls like a solid cylinder, with a share of about 0.5. An empty can, with all its mass in the wall, is close to 1. The full can and the empty can look alike from outside, but their mass is spread in different ways. @sec:moi-rolling shows how these numbers decide the race of the opening.

The moment of inertia comes back in Chapter 12, where a turning body has an angular momentum $L = I\omega$. At university level, Chapter 8 of M1 finds the values of @tbl:moi-shapes with calculus.

::: check chk:moi-shapes
1. A solid disc of \qty{4.0}{kg} has a radius of \qty{0.20}{m}. Find its moment of inertia about its axle.
2. A solid ball of \qty{6.0}{kg} has a radius of \qty{0.11}{m}. Find its moment of inertia about an axis through its centre.
3. A thin rod of \qty{0.50}{kg} is \qty{1.2}{m} long. Find its moment of inertia about its middle and about one end.
4. A ring, a solid disc, a solid sphere and a thin hollow sphere have the same mass and the same radius. Put them in order of their moments of inertia, the largest first.
5. A disc keeps its mass, but its radius doubles. Find the factor by which its moment of inertia changes, and say what happens to $I/(m r^2)$.
:::
