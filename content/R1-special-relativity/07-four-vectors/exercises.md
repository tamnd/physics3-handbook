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

## Four-momentum

::: exercise exr:fvc-electron-energy {level=1 kind=computation}
An electron, of rest energy \qty{0.511}{MeV}, has the kinetic energy \qty{1.000}{MeV}. Find its energy, its momentum, its Lorentz factor and its speed.
:::

::: exercise exr:fvc-boost-momentum {level=2 kind=computation}
A proton moves at $0.6c$ along $x$, with $E = \qty{1172.84}{MeV}$ and $pc = \qty{703.70}{MeV}$ as in @sec:fvc-four-momentum. (a) Find its energy and momentum in a frame that moves at $0.8c$ along $x$. (b) Check that the norm gives the rest energy of the proton. (c) Find the velocity of the proton in that frame from the components, and check it with @eq:lrt-add.
:::

::: exercise exr:fvc-photon-pair {level=2 kind=derivation}
In the bubble chamber of @sec:fvc-tracks-lab a photon makes an electron and a positron near a nucleus. Show that a photon cannot make the pair in empty space. Compare the norm of the four-momentum before and after.
:::

::: exercise exr:fvc-energy-every-frame {level=3 kind=derivation}
@der:fvc-conservation started from momentum. Start from energy instead. (a) Suppose that energy is conserved in every inertial frame. Show that the component of the momentum along $x$ is conserved. (b) Show the same for the components along $y$ and $z$.
:::

## Invariants of two particles

::: exercise exr:fvc-two-ships {level=1 kind=computation}
In the frame of the Earth, ship A flies at $0.8c$ along $x$ and ship B at $0.6c$ along $y$. Use @eq:fvc-relative to find the speed of B in the frame of A.
:::

::: exercise exr:fvc-two-photons {level=2 kind=computation}
A neutral pion, of rest energy \qty{134.977}{MeV} [@navas2024], decays in flight into two photons of energies \qty{100}{MeV} and \qty{300}{MeV}. (a) Use @eq:fvc-pair-mass to find the angle between the two photons. (b) What is the energy of the pion?
:::

## Tracks

::: exercise exr:fvc-muon-track {level=1 kind=computation}
A muon, of rest energy \qty{105.66}{MeV}, has the momentum $\qty{1}{GeV}/c$ in a field of \qty{2}{T} at right angles to its path. (a) Find the radius of its track. (b) Find the sagitta of the track over a chord of \qty{1}{m}. (c) Find its Lorentz factor and its speed.
:::

::: exercise exr:fvc-beam-sagitta {level=2 kind=data}
*Data.* The data set `cern-bubble-1972` gives the field of the 2 m bubble chamber of CERN, \qty{1.7}{T}, and the momentum of its beam protons, $\qty{24}{GeV}/c$ [@woithe2018]. (a) Check the radius of \qty{47}{m} that the worksheet gives for a beam track. (b) On a print on which the 2 m of the chamber are \qty{12.5}{cm} long, find the sagitta of a beam track over the whole chamber, in millimetres on the print. (c) What momentum would give a sagitta of \qty{1}{mm} on that print, over the same length?
:::
