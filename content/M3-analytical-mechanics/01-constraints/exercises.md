---
title: Exercises
---

## Degrees of freedom

::: exercise exr:cns-count-systems {level=1 kind=computation}
Count the degrees of freedom of each system with @eq:cns-count. (a) A bead on a fixed wire bent into a helix. (b) A small ball that slides on the outside of a fixed sphere and does not leave it. (c) A rigid stick that slides on a smooth table. (d) Two balls joined by a light rod, free in space. (e) A triple pendulum, three rods and three bobs, swinging in one plane.
:::

::: exercise exr:cns-molecule {level=1 kind=computation}
Treat the atoms of a molecule as particles. (a) A molecule of carbon dioxide is straight, O=C=O. If its shape could not change at all, how many degrees of freedom would it have? (b) Do the same for the bent molecule of water. (c) Real bonds stretch and bend, so the three atoms of each molecule have nine degrees of freedom. For each molecule, how many of the nine change its shape? Chapter 6 finds these motions.
:::

::: exercise exr:cns-linkage {level=2 kind=computation}
@fig:cns-exr-linkage shows two linkages in a plane, with rods joined by pins. The pins at O and C are fixed to the ground; the others move. (a) Count the degrees of freedom of the four-bar linkage (left). (b) Count those of the five-bar linkage (right). (c) Engineers use the four-bar linkage in windscreen wipers and in the suspensions of cars. Why is the count of (a) what they want?
:::

::: figure fig:cns-exr-linkage {fig=m3-01-exr-linkage width=0.9}
Left: a four-bar linkage, with the ground between the fixed pins O and C as the fourth bar and the moving joints A and B. Right: a five-bar linkage, with the moving joints A, B and D.
:::

## Generalized coordinates

::: exercise exr:cns-helix {level=1 kind=derivation}
A bead slides on a smooth wire bent into a helix about a vertical axis: $x = \rho\cos\phi$, $y = \rho\sin\phi$, $z = c\phi$, with $\rho = \qty{5.0}{cm}$ and a rise of \qty{5.0}{cm} for each turn. (a) Use $\phi$ as the generalized coordinate, and write $K$ and $U$. (b) Use the constancy of $K + U$ to find the downward acceleration $\ddot z$. (c) Compare it with a block on a smooth slope of the same steepness.
:::

::: exercise exr:cns-cone {level=2 kind=derivation}
A bead slides on the smooth inside surface of a cone with its tip down and its axis vertical. The surface makes the angle $\alpha$ with the axis. Use as coordinates the distance $r$ of the bead from the tip, measured along the surface, and its angle $\phi$ round the axis. (a) Show that $K = \tfrac12 m(\dot r^2 + r^2\sin^2\alpha\,\dot\phi^2)$ and $U = mgr\cos\alpha$. (b) Neither the weight nor the push of the surface has a torque about the axis. What quantity stays constant, and how does it limit how close to the tip the bead can come?
:::

::: exercise exr:cns-config-paths {level=2 kind=context}
@fig:cns-exr-config-paths shows three paths of a double pendulum in its configuration space, the square of @fig:cns-torus. (a) Describe the motion of the two rods on each path. (b) Which path leaves the square through one edge and comes back through the opposite edge? What does the pendulum do then? (c) Which path is a normal mode, in which the two angles keep a fixed ratio, as for the coupled pendulums of M2, Chapter 4?
:::

::: figure fig:cns-exr-config-paths {fig=m3-01-exr-config-paths width=0.6}
Three paths in the configuration space of a double pendulum. The axes are the angles $\theta_1$ and $\theta_2$, each from $-\pi$ to $\pi$.
:::

::: exercise exr:cns-sliding-support {level=3 kind=derivation}
A pendulum of length $l$ and mass $m$ hangs from a block of mass $M$. The block slides without friction on a horizontal rail, and the pendulum swings in the vertical plane of the rail. (a) Count the degrees of freedom, and choose generalized coordinates. (b) Show that $K = \tfrac12 (M + m)\dot x^2 + ml\cos\theta\,\dot x\dot\theta + \tfrac12 ml^2\dot\theta^2$, with $x$ the position of the block and $\theta$ the angle of the pendulum. (c) Find a quantity, linear in the velocities, that stays constant, and say why.
:::

## Holonomic constraints

::: exercise exr:cns-predict-check {level=1 kind=computation}
Look at the answers that you wrote for @fig:cns-predict. A bead of \qty{10}{g} starts at rest at the top of a smooth hoop of radius \qty{0.20}{m}. (a) Find its speed at the side of the hoop and at the bottom. (b) Find the push of the wire at the side and at the bottom, with its direction. (c) At what height above the centre is the push zero? Was it where you marked it?
:::

::: exercise exr:cns-atwood-unequal {level=1 kind=computation}
An Atwood machine carries \qty{2.0}{kg} and \qty{2.5}{kg}, and starts from rest. (a) Use the height of the lighter mass as the coordinate, and find its acceleration from the constancy of $K + U$. (b) Find the speed of the masses when the heavier one has fallen \qty{0.50}{m}. (c) Find the tension.
:::

::: exercise exr:cns-classify {level=1 kind=context}
For each constraint, say whether it is holonomic, whether it contains the time, and whether it can let go. (a) A bead on a fixed wire bent into a parabola. (b) A pendulum whose pivot a motor moves up and down. (c) A marble inside a smooth bowl. (d) An ice skate on a frozen pond. (e) A can that rolls straight down a slope without slipping.
:::

::: exercise exr:cns-dome-ice {level=1 kind=computation}
A block of ice slides from rest at the top of a smooth dome of radius \qty{0.50}{m}, as in @fig:cns-dome. (a) At what height above the centre does it leave the dome? (b) How fast is it moving then, and in what direction?
:::

::: exercise exr:cns-ladder {level=3 kind=derivation}
A uniform ladder of mass $m$ and length $l$ leans against a smooth wall, with its foot on a smooth floor, as in @fig:cns-exr-ladder. It starts from rest at the angle $\theta_0$ from the wall and slides down. (a) While both ends touch, how many degrees of freedom does it have? (b) Show that its kinetic energy is $K = \tfrac16 ml^2\dot\theta^2$. (c) The wall can only push. Show that the top of the ladder leaves the wall when $\cos\theta = \tfrac23\cos\theta_0$.
:::

::: figure fig:cns-exr-ladder {fig=m3-01-exr-ladder width=0.5}
A ladder of length $l$ slides with its top on a smooth wall and its foot on a smooth floor. The angle $\theta$ is measured from the wall; the centre of the ladder moves on a circle of radius $l/2$ about the corner.
:::

## Rolling

::: exercise exr:cns-coin-circle {level=1 kind=computation}
A coin of radius \qty{12}{mm} rolls upright once round a circle of radius \qty{8.0}{cm} drawn on a table, and ends where it started, facing the same way. (a) How many times has it turned about its axle? (b) Where is a mark that started at the top of its rim? (c) What radius of circle would bring the mark back to the top?
:::

::: exercise exr:cns-parking {level=2 kind=computation}
A car parks with two moves in reverse. In each, the middle of its rear axle moves on an arc of radius \qty{5.0}{m} while the car turns by $15^\circ$, first one way and then the other. (a) Show that the car ends parallel to where it began, shifted sideways by $2\rho(1 - \cos\alpha)$ and backward by $2\rho\sin\alpha$, with $\rho$ the radius and $\alpha$ the angle. (b) Find both shifts. (c) Every move obeyed @eq:cns-no-sideslip. Explain how the car still moved sideways.
:::
