---
title: Summary
---

- Two bodies with a potential energy $U(r)$ of their distance have the Lagrangian $\tfrac12 M\dot{\mathbf{R}}^2 + \tfrac12\mu\dot{\mathbf{r}}^2 - U(r)$, with $M = m_1 + m_2$ and $\mu = m_1m_2/M$. The cross terms cancel.
- The centre of mass is cyclic, so $\mathbf{P} = M\dot{\mathbf{R}}$ is kept. In its frame the pair is one body of mass $\mu$ pulled towards a fixed centre. Each real body moves on a copy of the relative orbit, shrunk by $m_2/M$ or $m_1/M$.
- The Sun and Jupiter have $\mu = 0.99905\,m_\mathrm{J}$. Their centre of mass is \qty{7.42e8}{m} from the Sun's centre, 1.07 times the radius of the Sun, and the Sun goes round it at \qty{12.5}{m/s} in \qty{11.9}{yr}.
- A turn about any axis leaves $U(r)$ unchanged, so the whole vector $\boldsymbol{\ell} = \mathbf{r}\times\mu\dot{\mathbf{r}}$ is kept, and the motion stays in a plane. In it, $\phi$ is cyclic and keeps $\ell = \mu r^2\dot\phi$, and the energy $E$ is kept.
- With $\ell$ put into the radial equation, the body moves along $r$ in the effective potential $U_\mathrm{eff} = U + \ell^2/(2\mu r^2)$. A bound orbit swings between the apses $r_1$ and $r_2$, where $U_\mathrm{eff} = E$.
- The time and the angle are the quadratures $\int\mathrm{d}r/\sqrt{(2/\mu)(E - U_\mathrm{eff})}$ and $\int\ell\,\mathrm{d}r/(\mu r^2\sqrt{(2/\mu)(E - U_\mathrm{eff})})$. They are finite at a turning point.
- The puck on a spring of @ex:orb-puck swings between \qty{0.0917}{m} and \qty{0.2070}{m}. The Earth, stopped and let fall, reaches \qty{0.5}{au} in \qty{52.8}{d} and the Sun in \qty{64.6}{d}.
- A circle at $r_0$ has $U'(r_0) = \ell^2/(\mu r_0^3)$. Its radius swings at $\omega_r$, with $\omega_r^2/\dot\phi^2 = 3 + r_0U''/U'$. For $F = -kr^n$ this is $n + 3$, so the circle is stable when the force falls off more slowly than $1/r^3$.
- With $u = 1/r$ and $\phi$ as the variable, the orbit equation is $u'' + u = -(\mu/\ell^2)\,\mathrm{d}U/\mathrm{d}u$. Its first integral is $u'^2 + u^2 = (2\mu/\ell^2)(E - U)$.
- Gravity gives $u = (1 + e\cos(\phi - \varpi))/p$ with $p = \ell^2/(\mu\kappa)$: an ellipse with the centre at a focus. A spring gives $1/r^2 = A + B\cos 2(\phi - \varpi)$: an ellipse about the centre.
- The apsidal angle $\psi$ is the angle from a near point to the next far point. Gravity gives $180^\circ$ and a spring $90^\circ$ for every orbit. For a nearly circular orbit in $F = -kr^n$, $\psi = 180^\circ/\sqrt{n + 3}$. Other forces give rosettes.
- Bertrand's theorem: only $U = -\kappa/r$ and $U = \tfrac12 kr^2$ close every bound orbit.
- A small extra term $-\beta/r^3$ turns the ellipse forward by $\Delta\varpi = 6\pi\beta/(\kappa p^2)$ in each orbit.
- The flattening of the Earth turns a satellite orbit by $3\pi J_2(R_\mathrm{E}/p)^2$ in each orbit. Between \qty{6900}{km} and \qty{7100}{km} over the equator this is $0.486^\circ$ an orbit, $7.2^\circ$ a day.
- Mercury's perihelion moves 5599.74 arcseconds a century. The precession of the equinoxes gives 5025.6 and the planets 531.5, which leaves 42.56 with an uncertainty of 0.94. A planet acts as a ring that pulls outward, so it moves the perihelion forward. The leading term gives 158.7 for Jupiter, against Clemence's 153.6.
- General relativity adds $\Delta\varpi = 6\pi GM_\odot/(c^2a(1 - e^2))$ in each orbit: 42.98 arcseconds a century for Mercury.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $m_1$, $m_2$ | the masses of the two bodies | @sec:orb-two-body |
| $M$ | the total mass $m_1 + m_2$ | @sec:orb-two-body |
| $\mathbf{R}$ | the place of the centre of mass | @sec:orb-two-body |
| $\mathbf{r}$ | the place of body 2 seen from body 1 | @sec:orb-two-body |
| $r$ | the distance between the bodies | @sec:orb-two-body |
| $\mu$ | the reduced mass $m_1m_2/M$ | @sec:orb-two-body |
| $\mathbf{P}$ | the total momentum of the pair | @sec:orb-two-body |
| $\boldsymbol{\ell}$ | the angular momentum of the relative motion | @sec:orb-two-body |
| $\ell$ | the length of $\boldsymbol{\ell}$, $\mu r^2\dot\phi$ | @sec:orb-two-body |
| $U_\mathrm{eff}$ | the effective potential of the motion in $r$ | @sec:orb-effective |
| $r_1$, $r_2$ | the near and far apses of a bound orbit | @sec:orb-effective |
| $\omega_r$ | the angular frequency of a small swing in $r$ about a circle | @sec:orb-effective |
| $n$ | the power of the distance in a force $F = -kr^n$ | @sec:orb-effective |
| $k$ | the strength of a force $-kr^n$, or of a spring | @sec:orb-effective |
| $u$ | the inverse distance $1/r$ | @sec:orb-orbit-equation |
| $\kappa$ | the strength of a pull of $1/r^2$, in $U = -\kappa/r$ | @sec:orb-orbit-equation |
| $p$ | the semi-latus rectum of a conic, $\ell^2/(\mu\kappa)$ | @sec:orb-orbit-equation |
| $e$ | the eccentricity of a conic | @sec:orb-orbit-equation |
| $\varpi$ | the direction of a near point | @sec:orb-orbit-equation |
| $\psi$ | the apsidal angle, from a near point to the next far point | @sec:orb-orbit-equation |
| $\beta$ | the strength of a small extra term $-\beta/r^3$ in $U$ | @sec:orb-precession |
| $\Delta\varpi$ | the turn of the near point in each orbit | @sec:orb-precession |
| $J_2$ | the number that measures the flattening of the Earth | @sec:orb-precession |
| $R_\mathrm{E}$ | the equatorial radius of the Earth | @sec:orb-precession |
| $m_\mathrm{p}$ | the mass of a planet treated as a ring | @sec:orb-precession |
| $a_\mathrm{p}$ | the radius of the orbit of that planet | @sec:orb-precession |
