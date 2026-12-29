---
title: Exercises
---

## How a body turns

::: exercise exr:rgd-two-turns {level=1 kind=computation}
Let $\mathsf{R}_z$ be the turn by $90^\circ$ about the axis $z$, and $\mathsf{R}_x$ the turn by $90^\circ$ about the axis $x$. Both go counterclockwise, seen from the tip of the axis. (a) Write both matrices. (b) Find $\mathsf{R}_x\mathsf{R}_z$ and $\mathsf{R}_z\mathsf{R}_x$, and say where each sends the vector $(1, 0, 0)$. (c) Now let a body turn with $\mathsf{R}(t) = \mathsf{R}_z(\Omega t)\,\mathsf{R}_x(\omega t)$. Use the rule for adding angular velocities to find $\boldsymbol\omega$ in room axes.
:::

::: exercise exr:rgd-screw {level=1 kind=computation}
(a) A phone leaves your hand with its centre moving straight up at \qty{3.0}{m/s}, while it turns at \qty{10}{rad/s} about a level axis $x$. Find its screw axis and its pitch at that instant. Which points of the phone, or of the space around it, are at rest? (b) A body has $\boldsymbol\omega = (0, 0, 2)\,\unit{rad/s}$, and its point at the origin moves with $(1, 0, 0.5)\,\unit{m/s}$. Find the screw axis, the pitch, and the speed of the slide.
:::

::: exercise exr:rgd-cone {level=2 kind=derivation}
A solid cone with the half angle $\alpha$ at its tip lies on its side on a table and rolls without slipping. Its tip stays at one point, and the line of contact goes round once in the time $T$. (a) Explain why $\boldsymbol\omega$ lies along the line of contact. (b) Write $\boldsymbol\omega$ as the turn of the axis of the cone about the vertical plus the spin of the cone about its own axis. Find the size of each. (c) For $\alpha = 30^\circ$ and $T = \qty{2.0}{s}$, find $\lvert\boldsymbol\omega\rvert$.
:::

## The inertia tensor and its axes

::: exercise exr:rgd-trace {level=1 kind=derivation}
(a) Take three axes at right angles through one point. Show that the sum of the moments of a body about them is $2\sum m\,r^2$, whatever the choice of axes. (b) Use this to find the moment of a solid ball about a diameter in two lines, from $\int r^2\,\mathrm{d}m = \tfrac35MR^2$. (c) A thin spherical shell has all its mass at the radius $R$. Find its moment about a diameter in the same way.
:::

::: exercise exr:rgd-cube {level=2 kind=computation}
The beech cube of F4 has the side $a = \qty{5.0}{cm}$ and the mass \qty{85}{g}. Put the origin at one corner and the axes along its edges (@fig:rgd-exr-cube). (a) Use @eq:rgd-parallel to find its inertia tensor about the corner. (b) Find the principal moments and axes about the corner. (c) The cube hangs from that corner on a small hook and swings a little. Use @sec:sml-linearize to find its period. Why does the period not depend on the direction of the swing?
:::

::: figure fig:rgd-exr-cube {fig=m3-07-exr-cube width=0.6}
A cube of side $a$ with the origin at a corner and the axes along its edges. The body diagonal runs from the corner to the far corner.
:::

::: exercise exr:rgd-square {level=2 kind=derivation}
A carpenter's square is made of two thin straight rods, each of mass $m$ and length $l$. They are joined at a right angle at the corner $O$ (@fig:rgd-exr-square). (a) Find its inertia tensor about $O$, with axes along the two rods. Show that every line through $O$ in the plane of the square is a principal axis. (b) Find its tensor about the centre of mass, and its principal axes and moments there. (c) Check both results with the triangle rule @eq:rgd-triangle.
:::

::: figure fig:rgd-exr-square {fig=m3-07-exr-square width=0.5}
A carpenter's square of two rods of length $l$ joined at the corner $O$. Its centre of mass lies on the line that halves the right angle, at $(l/4, l/4)$.
:::

::: exercise exr:rgd-balance {level=2 kind=computation}
A car wheel has two lead weights of \qty{30}{g}, both at the radius \qty{0.20}{m}. One sits on the inner rim, \qty{8.0}{cm} on one side of the middle plane of the wheel. The other sits on the outer rim, \qty{8.0}{cm} on the other side, and on the opposite side of the axle. Take $z$ along the axle. (a) Show that the weights do not move the centre of mass off the axle. (b) Find the products of inertia that they add. (c) The car drives at \qty{15}{m/s} on wheels of radius \qty{0.30}{m}. Find the torque that the axle must give. (d) Why must a balancing machine spin the wheel, rather than let it rest on a knife edge?
:::

## The energy and the paths of L

::: exercise exr:rgd-predict-check {level=1 kind=computation}
Go back to @fig:rgd-predict and your guess. (a) Compare it with @ex:rgd-book. (b) Now the book is tossed three times with the same rate, \qty{5.0}{rad/s}, about each axis. Which spin carries the most energy now, and which the least? (c) Explain why the order of (b) is the reverse of the order in @ex:rgd-book.
:::

::: exercise exr:rgd-bounds {level=2 kind=derivation}
Let $I_1 < I_2 < I_3$. (a) Use @eq:rgd-separatrix to show that a free body with $2K > L^2/I_2$ can never have $L_1 = 0$. Which loops does its $\mathbf{L}$ follow? (b) The phone of @fig:rgd-opening spins at \qty{10}{rad/s} about axis 2, with a wobble of \qty{0.10}{rad/s} about axis 1 and about axis 3. Find the sign of $2K - L^2/I_2$, and say which part of $\mathbf{L}$ keeps its sign. (c) Which part keeps its sign if the wobble is about axis 1 only?
:::

::: exercise exr:rgd-flat-spin {level=2 kind=context}
A satellite shaped like a rod is \qty{2.0}{m} long and \qty{0.15}{m} across, with the mass \qty{14}{kg}. It is spun at 750 turns per minute about its long axis. Four thin wire aerials stick out from its side, and they flex a little at each turn and turn some energy into heat. (a) Treat it as a uniform solid cylinder and find its moments. (b) No torque acts, so $L$ stays the same. If the aerials go on taking energy until no more can be lost, about which axis does it end up turning, and at what rate? (c) What share of the energy is lost? (d) Does the rule "spin about the axis of least moment is stable" hold for a body that flexes a little?
:::
