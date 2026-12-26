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

## Virtual work

::: exercise exr:cns-ideal-which {level=1 kind=context}
Say for each constraint whether it is ideal, and give the reason. (a) A bead on a rough wire. (b) A ball that rolls without slipping on a turntable that a motor turns. (c) A ladder whose top slides on a smooth wall and whose foot slides on a smooth floor. (d) A rope dragged over a rusty pulley that does not turn. (e) A car tyre that skids on the road.
:::

::: exercise exr:cns-crowbar {level=1 kind=computation}
A crowbar lifts the edge of a crate. Its claw is \qty{4.0}{cm} from the point on which it turns, and you push at right angles to the bar \qty{80}{cm} from that point. The edge of the crate needs \qty{1200}{N} to lift it. (a) Find your push by virtual work. (b) Your hand moves \qty{10}{cm}. How far does the edge rise?
:::

::: exercise exr:cns-blocks {level=2 kind=computation}
Two blocks lie on the two smooth faces of a fixed wedge, joined by a light cord over a smooth pulley at its top (@fig:cns-exr-blocks). The block of \qty{2.0}{kg} lies on the face at $30^\circ$, and the other on the face at $45^\circ$. (a) Let the cord move by $\delta s$, and find the mass of the second block that holds the pair at rest. (b) Write the generalized force $Q_s$ for a second block of \qty{1.0}{kg}. Which way do the blocks start to move?
:::

::: figure fig:cns-exr-blocks {fig=m3-01-exr-blocks width=0.6}
Two blocks on the smooth faces of a wedge, at $30^\circ$ and $45^\circ$, joined by a cord over a pulley at the top. When the cord moves by $\delta s$, one block goes up its face by $\delta s$ and the other comes down its face by $\delta s$.
:::

::: exercise exr:cns-toggle {level=2 kind=derivation}
A toggle press has two light bars of length $l$, joined by a pin at the knee (@fig:cns-exr-toggle). The top bar turns on a fixed pin, and the lower bar pushes a piston down a vertical guide. A horizontal force $P$ on the knee straightens the bars, which make the angle $\beta$ with the vertical. (a) Show that the press holds the force $R = P/(2\tan\beta)$ on the piston. (b) Find $R$ for $P = \qty{100}{N}$ at $\beta = 10^\circ$ and at $\beta = 5^\circ$. (c) What happens to $R$ as the bars become straight, and what limits it in a real press?
:::

::: figure fig:cns-exr-toggle {fig=m3-01-exr-toggle width=0.45}
A toggle press. Two bars of length $l$ make the angle $\beta$ with the vertical. A horizontal force $P$ on the knee pushes it toward the line of the bars, and the piston presses on the work below with the force $R$.
:::

::: exercise exr:cns-wire-force {level=2 kind=derivation}
A bead of mass $m$ slides on a smooth wire bent into the parabola $y = x^2/(2a)$, in a vertical plane with $y$ up. (a) Use $x$ as the generalized coordinate, and show that the weight gives $Q_x = -mgx/a$. (b) A small magnet pulls the bead with a steady horizontal force $F$. Where does the bead rest? (c) Find the place for $m = \qty{20}{g}$, $a = \qty{0.50}{m}$ and $F = \qty{0.050}{N}$.
:::

## D'Alembert's principle

::: exercise exr:cns-turning-rod {level=2 kind=derivation}
A bead slides without friction on a straight rod that a motor turns in a horizontal plane, at the steady rate $\Omega$ about a vertical axle through one end. (a) Use d'Alembert's principle to show that the distance $r$ of the bead from the axle obeys $\ddot r = \Omega^2 r$. (b) The bead starts at rest on the rod at $r_0 = \qty{10}{cm}$, and $\Omega = \qty{2.0}{rad/s}$. When does it leave the end of the rod, \qty{50}{cm} from the axle? (c) The bead speeds up. Which force does work on it?
:::

::: exercise exr:cns-turning-small {level=3 kind=derivation}
Use @eq:cns-turning-hoop-motion for the hoop of @ex:cns-turning-hoop. (a) Show that the bead swings about the bottom with the angular frequency $\sqrt{g/R - \Omega^2}$ when $\Omega < \Omega_\mathrm{c}$. Find it for $\Omega = \qty{5.0}{rad/s}$. (b) Above $\Omega_\mathrm{c}$, show that the bead swings about the tilted place of rest with the angular frequency $\Omega\sin\theta_\mathrm{b}$, where $\cos\theta_\mathrm{b} = g/(R\Omega^2)$. Find it for $\Omega = \qty{10.0}{rad/s}$.
:::

::: exercise exr:cns-atwood-pulley {level=2 kind=derivation}
The pulley of an Atwood machine is a uniform disc of mass \qty{0.40}{kg} and radius $r$, so its moment of inertia is $I = \tfrac12 (0.40)\,r^2$. The string does not slip on it. (a) Apply d'Alembert's principle to the two masses and the pulley, with the inertial torque $-I\ddot\phi$ of the pulley, and show that $\ddot y = (m_2 - m_1)g/(m_1 + m_2 + I/r^2)$. (b) Find $\ddot y$ for $m_1 = \qty{1.0}{kg}$ and $m_2 = \qty{1.5}{kg}$, and compare it with @ex:cns-atwood. (c) Why does the friction between the string and the pulley not enter?
:::

## The lab

::: exercise exr:cns-lab-efficiency {level=1 kind=computation}
Use the simulated readings of @lab:cns-pulley-block. (a) For $n = 4$ going up, find the work done by the hand in a pull of \qty{40}{cm}, and the work done on the bottle. (b) Find the efficiency, and the value of $\eta$ that @eq:cns-block-pull gives. (c) Your own block gives \qty{0.52}{kg} going up and \qty{0.27}{kg} going down with $n = 4$. Is the mean still a good estimate of $m/n$?
:::
