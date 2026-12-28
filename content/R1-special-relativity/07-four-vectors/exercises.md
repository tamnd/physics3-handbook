---
title: Exercises
---

## Four-vectors

::: exercise exr:fvc-event {level=1 kind=computation}
An event has $(ct, x, y, z) = (10, 6, 3, 0)$ metres in the frame $S$. (a) Find its coordinates in a frame $S'$ that moves at $0.8c$ along $x$. (b) Find the interval between the origin and the event in both frames.
:::

::: exercise exr:fvc-indices {level=1 kind=computation}
(a) Write $x'^2 = \Lambda^2{}_\nu x^\nu$ out as a sum of four terms for the boost of @eq:fvc-boost. Which terms are not zero? (b) How many terms does $\eta_{\mu\nu} A^\mu B^\nu$ have when it is written out, and how many of them can be different from zero? (c) Which of $A^\mu B^\mu$, $\Lambda^\mu{}_\nu x^\nu$ and $\eta_{\mu\nu} A^\nu$ follow the summation convention? For each one that does, name its free index.
:::

::: exercise exr:fvc-two-boosts {level=2 kind=computation}
The displacement of the ship of @ex:fvc-ship is $(5, 4, 0, 0)$ in $S$, in years and light years. A frame $S'$ moves at $0.6c$ along $S$, and a frame $S''$ moves at $0.6c$ along $S'$, all along $x$. (a) Find the components in $S''$ with two boosts in turn. (b) Find the speed of $S''$ in $S$ with @eq:lrt-two-boosts, and the components in $S''$ with one boost at that speed. (c) Check the norm in $S''$.
:::

::: exercise exr:fvc-turn {level=2 kind=derivation}
The space axes of a frame $S'$ are those of $S$ turned by an angle $\theta$ about the $z$ axis, so that $x' = x\cos\theta + y\sin\theta$, $y' = -x\sin\theta + y\cos\theta$, $z' = z$ and $t' = t$. (a) Write the $4 \times 4$ matrix of this change of frame. (b) Show that it keeps the interval between any two events. (c) Write the matrix of a boost at $\beta c$ along $y$. Apply it at $0.6c$ to the event $(ct, x, y, z) = (5, 0, 4, 0)$.
:::

## The scalar product

::: exercise exr:fvc-sort {level=1 kind=computation}
Take the four-vectors $A = (3, 2, 2, 0)$, $B = (1, 3, 0, 0)$, $C = (5, 3, 4, 0)$ and $D = (-2, 1, 1, 1)$. (a) Find the norm of each, and say whether it is timelike, lightlike or spacelike. (b) Which of the timelike and lightlike ones point into the upper half of the light cone? (c) Find $A \cdot B$, $A \cdot C$ and $C \cdot D$.
:::

::: exercise exr:fvc-beacon {level=1 kind=computation}
The arrow from the departure of the ship to the flash of the beacon in @fig:fvc-opening is $B = (2, 4, 0, 0)$ in $S$, in years and light years. (a) Find the speed of the frame in which the two events happen at one time, and the distance between them in that frame. (b) In which frames that move along $x$ does the beacon flash before the departure?
:::

::: exercise exr:fvc-polar {level=2 kind=derivation}
(a) Show that $A \cdot B = \tfrac{1}{4}\left[(A + B) \cdot (A + B) - (A - B) \cdot (A - B)\right]$ for any two four-vectors. (b) Use (a) to show that a matrix that keeps the norm of every four-vector also keeps the scalar product of every pair. (c) Check (a) with the arrows $A = (5, 4, 0, 0)$ and $B = (2, 4, 0, 0)$ of @ex:fvc-three-arrows.
:::

::: exercise exr:fvc-orthogonal {level=3 kind=derivation}
(a) Show that a four-vector orthogonal to a timelike four-vector is spacelike, unless it is zero. (b) Can two timelike four-vectors be orthogonal? (c) Show that two lightlike four-vectors, neither of them zero, are orthogonal only when one is a multiple of the other.
:::

## Four-velocity

::: exercise exr:fvc-gps {level=1 kind=estimation}
A satellite of GPS moves at \qty{3.874}{km/s} in the frame of the Earth. (a) Use $\gamma_u \approx 1 + u^2/2c^2$ to find by what fraction $U^0$ exceeds $c$. Since $U^0/c = dt/d\tau$, this is also the fraction by which the clock of the satellite falls behind for its speed. How much is that in a day? (b) By how much, in metres per second, does the space part of $U$ exceed the velocity of the satellite? Which of the two differences matters for the system?
:::

::: exercise exr:fvc-probe-across {level=2 kind=computation}
A rocket moves at $0.6c$ along the $x$ axis of $S$. It fires a probe at $0.8c$ along its own $y$ axis. (a) Write the four-velocity of the probe in the frame of the rocket. (b) Find it in $S$ with the boost back. (c) Find the velocity, the speed and the Lorentz factor of the probe in $S$, and check the factor with @eq:fvc-gamma-product.
:::

::: exercise exr:fvc-acceleration {level=3 kind=derivation}
The four-acceleration of a body is $a^\mu = dU^\mu/d\tau$. (a) Differentiate $U \cdot U = c^2$ with respect to $\tau$ to show that $U \cdot a = 0$. (b) In a frame in which the body is at rest at one moment, show that $a^0 = 0$ at that moment. Is $a$ timelike, lightlike or spacelike? (c) A muon with $\gamma_u = 29.33$ circles at a steady speed in the ring of @sec:tdl-storage-ring, of radius \qty{7.0}{m}. Show that in the frame of the ring $a^0 = 0$ and the space part of $a$ has the size $\gamma_u^2 u^2/r$. Find it in units of $g$.
:::
