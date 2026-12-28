---
title: Summary
---

- A ship leaves the Earth for a planet 4 light years away and arrives after 5 years. In a frame at $0.6c$ the same trip takes 3.25 years and 1.25 light years. The two frames disagree on the components of the arrow from the departure to the arrival, and they agree on its norm, 9 square years.
- An event is a column $x^\mu = (ct, x, y, z)$, with the index $\mu$ from 0 to 3. A boost changes it by the $4 \times 4$ matrix $\Lambda^\mu{}_\nu$, $x'^\mu = \Lambda^\mu{}_\nu x^\nu$. An index that appears once high and once low in a term is summed from 0 to 3.
- A four-vector is a set of four components that change from frame to frame as the displacement $\Delta x^\mu$ does. The ordinary velocity with $c$ put in front of it, $(c, \mathbf{u})$, is not one: the boost at $0.6c$ makes $(c, 0.8c, 0, 0)$ into $(0.65c, 0.25c, 0, 0)$, while the body moves at $0.385c$ in the new frame.
- The Minkowski metric $\eta_{\mu\nu} = \mathrm{diag}(1, -1, -1, -1)$ writes the interval as $s^2 = \eta_{\mu\nu}\,\Delta x^\mu \Delta x^\nu$. The scalar product of two four-vectors is $A \cdot B = \eta_{\mu\nu} A^\mu B^\nu = A^0 B^0 - A^1 B^1 - A^2 B^2 - A^3 B^3$, and every Lorentz transformation keeps it. A quantity that has the same value in every inertial frame is a Lorentz invariant.
- The sign of the norm sorts four-vectors as the interval sorts pairs of events: positive inside the light cone (timelike), zero on it (lightlike), negative outside it (spacelike). The three arrows of the opening have the norms 9, 0 and $-12$ in both frames, and $A \cdot B = -6$ in both.
- Two four-vectors are orthogonal when their scalar product is zero. The time and space axes of a moving frame, $e'_0 = (\gamma, \beta\gamma, 0, 0)$ and $e'_1 = (\beta\gamma, \gamma, 0, 0)$, are orthogonal, though on the diagram they lean towards each other. The scalar products of a four-vector with these two give its components in $S'$, the second with a minus sign. Lowering the index, $A_\mu = \eta_{\mu\nu} A^\nu$, changes the sign of the space components, and $A \cdot B = A_\mu B^\mu$.
- The four-velocity of a body is $U^\mu = dx^\mu/d\tau = \gamma_u (c, \mathbf{u})$, with $\tau$ its proper time. Its norm is $c^2$ for every body, so its tip lies on a hyperbola. Its space part $\gamma_u \mathbf{u}$ has no upper limit: for a muon in the storage ring it is $29.313c$.
- One boost of the four-velocity gives the rules for adding velocities, and its time component gives $\gamma_u = \gamma\gamma_{u'}(1 + u'_x v/c^2)$.
- The four-momentum of a particle of mass $m$ is $P^\mu = mU^\mu = (E/c, \mathbf{p})$, with the energy $E = \gamma_u mc^2$ and the momentum $\mathbf{p} = \gamma_u m\mathbf{u}$. Its norm gives $E^2 = (pc)^2 + (mc^2)^2$: a beam proton of $\qty{24}{GeV}/c$ has $E = \qty{24.0183}{GeV}$. A particle without mass has $E = pc$.
- If the total momentum is conserved in every inertial frame, so is the total energy, and the sum of the four-momenta is conserved. In the decay of a neutral kaon into two pions the four-momenta add up to that of the kaon in every frame, while the masses and the kinetic energies do not.
- Scalar products of two four-vectors give invariants of a pair. $U_1 \cdot U_2 = \gamma_\mathrm{rel} c^2$ gives the relative speed, and $P_1 \cdot P_2/m_1$ the energy of particle 2 in the frame of particle 1. The norm of $P_1 + P_2$ gives the mass of the pair, 497.61 MeV/$c^2$ for the two pions.
- A charge $q$ in a field $B$ runs on a circle of radius $r = p/(qB)$, and the radius measures $p = \gamma_u m u$. From a chord $L$ and its sagitta $s$, $r = L^2/(8s) + s/2$. An electron track of radius \qty{56}{mm} in the 2 m bubble chamber of CERN, at \qty{1.7}{T}, gives $\qty{28.5}{MeV}/c$ and $\gamma = 55.9$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $x^\mu$ | the coordinates of an event, $(ct, x, y, z)$, with $\mu = 0, 1, 2, 3$ | @sec:fvc-four-vectors |
| $\Lambda^\mu{}_\nu$ | the matrix of a Lorentz transformation, acting on four-vectors | @sec:fvc-four-vectors |
| $A^\mu$ | the components of a four-vector $A$ | @sec:fvc-four-vectors |
| $\eta_{\mu\nu}$ | the Minkowski metric, $\mathrm{diag}(1, -1, -1, -1)$ | @sec:fvc-scalar-product |
| $A \cdot B$ | the scalar product of two four-vectors, $\eta_{\mu\nu} A^\mu B^\nu$ | @sec:fvc-scalar-product |
| $A_\mu$ | the components of a four-vector with the index lowered, $\eta_{\mu\nu} A^\nu$ | @sec:fvc-scalar-product |
| $e'_0$ | the four-vector from the origin to the first mark on the $ct'$ axis of the frame $S'$, of norm 1 | @sec:fvc-scalar-product |
| $e'_1$ | the four-vector from the origin to the first mark on the $x'$ axis of the frame $S'$, of norm $-1$ | @sec:fvc-scalar-product |
| $U^\mu$ | the four-velocity of a body, $dx^\mu/d\tau$ | @sec:fvc-four-velocity |
| $\gamma_u$ | the Lorentz factor of a body that moves at the speed $u$ | @sec:fvc-four-velocity |
| $P^\mu$ | the four-momentum of a particle, $mU^\mu = (E/c, \mathbf{p})$ | @sec:fvc-four-momentum |
