---
title: Exercises
---

## Two bodies become one

::: exercise exr:orb-hydrogen {level=1 kind=context}
The atom of hydrogen is an electron and a proton, and the atom of deuterium is an electron and a deuteron. The proton has 1836.153 times the mass of the electron, and the deuteron 3670.483 times. The energy of each level of the atom is in proportion to the reduced mass of the pair, so each spectral line has a wavelength in inverse proportion to it. (a) Find the reduced mass of each atom as a fraction of the mass of the electron. (b) The red line of hydrogen is at \qty{656.47}{nm}. Where is the same line of deuterium? (c) In 1932 Harold Urey found deuterium as a faint second line next to the red line of hydrogen. Which side of it was the second line on?
:::

::: exercise exr:orb-energy-split {level=2 kind=derivation}
Two bodies have the masses $m_1$ and $m_2$. (a) Show that their total angular momentum about the origin is $M\mathbf{R}\times\dot{\mathbf{R}} + \mu\mathbf{r}\times\dot{\mathbf{r}}$, with the coordinates of @eq:orb-cm-coordinates. (b) In the frame of the centre of mass, show that the kinetic energies of the two bodies are in the ratio $m_2 : m_1$. (c) For the Earth and the Moon, $m_\mathrm{M}/m_\mathrm{E} = 0.012300$. What share of the kinetic energy of the relative motion does the Earth have?
:::

## The effective potential

::: exercise exr:orb-creep {level=2 kind=derivation}
@sec:orb-effective found that a body reaches a turning point in a finite time. (a) Let $U_\mathrm{eff}$ have a maximum at $r_0$, and let the energy be exactly $E = U_\mathrm{eff}(r_0)$. Near $r_0$, $E - U_\mathrm{eff} \approx \tfrac12|U_\mathrm{eff}''(r_0)|\,(r - r_0)^2$. Show that the time in @eq:orb-quadrature to reach $r_0$ has no limit. (b) Show that near $r_0$ the gap $r - r_0$ shrinks as $e^{-\lambda t}$, and find $\lambda$. (c) For the curve $n = -4$ of @fig:orb-stability, $\mu = 1$ and $U_\mathrm{eff} = 1/(2r^2) - 1/(3r^3)$. Find $\lambda$. What does the orbit look like as the body creeps towards $r_0$?
:::

::: exercise exr:orb-yukawa {level=2 kind=derivation}
The potential energy $U = -(\kappa/r)\,e^{-r/a}$, with $\kappa > 0$ and $a > 0$, is a Coulomb pull cut off at the distance $a$. It describes a charge in a plasma, where the other charges screen it, and it was Yukawa's first model of the pull between nucleons. (a) Show that a circular orbit exists at every radius $r_0$. (b) Use @eq:orb-ratio to show that the circle is stable only for $r_0 < \tfrac12(1 + \sqrt5)\,a = 1.618\,a$. (c) Why is it reasonable that a pull that falls off fast at large $r$ has no stable circles there?
:::

## The shape of an orbit

::: exercise exr:orb-hooke {level=2 kind=derivation}
For the spring $U = \tfrac12 kr^2$, @eq:orb-energy-u gives the shape of the orbit. (a) Write $U$ with $u = 1/r$, and put $w = u^2$. Show that $w'^2 = 4\left(2\mu Ew/\ell^2 - \mu k/\ell^2 - w^2\right)$. (b) Show that $w = A + B\cos 2(\phi - \varpi)$ solves it, with $A = \mu E/\ell^2$ and $B^2 = A^2 - \mu k/\ell^2$. (c) Check that $A = \tfrac12(1/X^2 + 1/Y^2)$ for the ellipse @eq:orb-hooke, with the semi-axes $X$ and $Y$.
:::

::: exercise exr:orb-circle {level=2 kind=derivation}
A body moves on a circle of radius $a$ that passes through the centre of force $O$ (@fig:orb-exr-circle). In polar coordinates with $O$ at the origin, the circle is $r = 2a\cos\phi$. (a) Use @eq:orb-binet to show that the force is $F = -8\ell^2a^2/(\mu r^5)$, a pull that grows as $1/r^5$. (b) Find $U(r)$, with $U = 0$ far away, and show that the energy of the orbit is zero. (c) What happens to the speed as the body comes to $O$? Is this a motion that a real body can follow?
:::

::: figure fig:orb-exr-circle {fig=m3-05-exr-circle width=0.45}
A circle of radius $a$ through the centre of force $O$. A point $P$ on it is at the distance $r = 2a\cos\phi$ from $O$.
:::

::: exercise exr:orb-capture {level=3 kind=derivation}
A body comes in from far away with the speed $v_0$ and the impact parameter $b$, so that $\ell = \mu v_0b$. The force is the pull $-C/r^3$, with $U = -C/(2r^2)$, as in @ex:orb-spiral. (a) Show that the orbit equation is $u'' + (1 - \mu C/\ell^2)\,u = 0$. (b) For $\ell^2 > \mu C$, show that the body comes in, turns and goes out again, and find its least distance. (c) For $\ell^2 < \mu C$, show that it spirals into the centre. (d) Show that the body is caught when $b < \sqrt{C/\mu}/v_0$. What area of the incoming beam is caught?
:::

::: exercise exr:orb-120 {level=2 kind=computation}
(a) For which power $n$ of the force $-kr^n$ does a nearly circular orbit have the apsidal angle $\psi = 120^\circ$? (b) Sketch such an orbit. After how many turns does it close, and how many near points has it? (c) For the same force, the orbit from $r_1 = 1$ to $r_2 = 3$ has $\psi = 117.0^\circ$, from @eq:orb-psi-integral. Does that orbit close? What does Bertrand's theorem say about it?
:::

## Orbits that turn

::: exercise exr:orb-extra-circle {level=2 kind=derivation}
Take the potential energy @eq:orb-extra and a circular orbit of radius $r_0$. Put $\delta = \beta/(\kappa r_0^2)$, a small number. (a) Use @eq:orb-ratio to show that $\omega_r^2/\dot\phi^2 = 1 - 6\delta$ to the first order in $\delta$. (b) Show that the near point moves forward by $6\pi\delta$ in each orbit, as @eq:orb-turn gives with $p = r_0$. (c) The force falls off locally as $r^n$ with $n = \mathrm{d}\ln|F|/\mathrm{d}\ln r$. Find $n$ at $r_0$, and show that @eq:orb-psi-circle with this $n$ gives the same turn.
:::

::: exercise exr:orb-exact-turn {level=2 kind=derivation}
Add a small $1/r^2$ term to the Kepler potential: $U = -\kappa/r - \gamma/r^2$. (a) Show that the orbit equation is $u'' + \nu^2u = 1/p$, with $\nu^2 = 1 - 2\mu\gamma/\ell^2$ and $p = \ell^2/(\mu\kappa)$. (b) Solve it. Show that $r$ is the same function of $\nu\phi$ as $r$ of a Kepler ellipse is of $\phi$, so that the near point turns by $2\pi/\nu - 2\pi$ in each orbit, with no approximation. (c) For small $\gamma$, show that the turn is $2\pi\gamma/(\kappa p)$. Which way does it go for $\gamma > 0$? Newton found this result in Book I of the *Principia*.
:::

::: exercise exr:orb-ring {level=2 kind=derivation}
A planet of mass $m_\mathrm{p}$ is spread into a ring of radius $a_\mathrm{p}$ round the Sun. Inside it, near the Sun, it adds $\delta U = -Gm_\mathrm{p}\mu r^2/(4a_\mathrm{p}^3)$ to the potential energy of Mercury. (a) Use @eq:orb-ratio for a circular orbit of radius $a$ to show that $\omega_r^2/\dot\phi^2 = 1 - 6\varepsilon$, with $\varepsilon = (m_\mathrm{p}/4M_\odot)(a/a_\mathrm{p})^3$. (b) Derive @eq:orb-ring. (c) Find the part of Saturn, with $m_\mathrm{p}/M_\odot = 1/3497.9$, $a_\mathrm{p} = \qty{9.537}{au}$ and 415.2 orbits of Mercury a century, and compare it with Clemence's 7.30 arcseconds a century.
:::

::: exercise exr:orb-gr-planets {level=1 kind=computation}
(a) Use @eq:orb-gr to find the turn of the perihelion of Venus from general relativity, in arcseconds a century. Venus has $a = \qty{0.72334}{au}$, $e = 0.00678$ and a period of \qty{224.70}{d} [@standish1992]. (b) Show that for orbits of small $e$ the turn in a century goes as $a^{-5/2}$. (c) Mercury has $a = \qty{0.38710}{au}$ and $e = 0.20564$. Use (b) and the eccentricities to find the ratio of the turns of Mercury and Venus, and check it with 42.98 and your answer to (a).
:::

::: exercise exr:orb-moon {level=3 kind=context}
The Sun pulls on the Earth and the Moon. Over a year its pull on the Moon, relative to the Earth, averages out to the pull of a ring of the Sun's mass round the Earth at \qty{1}{au}. (a) Use @eq:orb-ring with the Earth in place of the Sun to show that the perigee of the Moon turns by $(3\pi/2)(T_\mathrm{m}/T_\mathrm{y})^2$ in each month, where $T_\mathrm{m}$ is the month and $T_\mathrm{y}$ the year. (b) With $T_\mathrm{m} = \qty{27.321662}{d}$ and $T_\mathrm{y} = \qty{365.25636}{d}$, find the turn in degrees. (c) The perigee comes back after \qty{27.554550}{d}, the anomalistic month [@espenak2026]. Find the observed turn in each month, and the time for a full turn of the perigee. (d) In 1747 Clairaut found the result of (a) and thought that Newton's law of gravity was wrong. Two years later he found the error. What do you think it was?
:::

::: exercise exr:orb-mercury-data {level=2 kind=data}
Use the extract `clemence1947.csv` of the data set `mercury-perihelion` [@clemence1947; @berche2024]. (a) Add the parts of the planets, the Sun and the general precession, and compare the sum with the printed sum 5557.18. (b) The rest is the observed turn minus the sum. Its uncertainty comes from the uncertainties 0.41 of the observation and 0.85 of the sum, which are independent. Find it. (c) How many uncertainties is the rest from the 43.03 of Clemence and from the 42.98 of Nobili and Will [@nobili1986]? (d) If the mass of Venus were one percent larger than Clemence took it, how much would the rest change? Compare it with the uncertainty of (b).
:::

## The angle of a deflection

::: exercise exr:orb-coulomb-integral {level=2 kind=derivation}
For $U = k/r$ with $k > 0$, the integral @eq:orb-deflection is $\phi_0 = \int_0^{u_\mathrm{max}} b\,\mathrm{d}u/\sqrt{1 - du - b^2u^2}$, with $u = 1/r$ and $d = k/E$. (a) Complete the square: write $1 - du - b^2u^2 = A^2 - w^2$ with $w = b\,(u + d/(2b^2))$, and find $A$. (b) Show that $\phi_0 = \pi/2 - \arcsin(d/(2bA))$. (c) Show that $\Theta = \pi - 2\phi_0$ gives $\tan(\Theta/2) = d/(2b)$, @eq:orb-coulomb-angle.
:::

::: exercise exr:orb-hyperbola {level=2 kind=derivation}
For the push $U = k/r$, the orbit equation @eq:orb-binet is $u'' + u = -\mu k/\ell^2$. (a) With @eq:orb-far-constants, show that $\mu k/\ell^2 = d/(2b^2)$. (b) Show that the orbit is $u = (d/2b^2)\,(e\cos(\phi - \phi_\mathrm{m}) - 1)$, where $\phi_\mathrm{m}$ is the direction of the near point, and that $u \to 0$ far away gives $e = \sqrt{1 + 4b^2/d^2}$. (c) Show that $e = 1/\sin(\Theta/2)$, so the path is a hyperbola. Which focus is the centre at? (d) For the path turned through $90^\circ$ in @ex:orb-closest, find $e$.
:::

::: exercise exr:orb-inverse-cube {level=2 kind=derivation}
A body is pushed away from a centre by the force $2C/r^3$, so $U = C/r^2$ with $C > 0$. (a) Show that the integral @eq:orb-deflection can be done exactly, and that $\Theta = \pi\left(1 - b/\sqrt{b^2 + C/E}\right)$. (b) Find $\Theta$ for $b \to 0$ and for $b^2 \gg C/E$. (c) Show that at small angles $\mathrm{d}\sigma/\mathrm{d}\Omega \approx \pi C/(4E\,\Theta^2\sin\Theta)$, which grows as $\Theta^{-3}$, more slowly than the $\Theta^{-4}$ of @eq:orb-rutherford. Why should a force that falls off faster give fewer particles at small angles?
:::

::: exercise exr:orb-well {level=2 kind=derivation}
A sphere of radius $a$ pulls a particle in only at its surface: $U = -U_0$ inside and $U = 0$ outside, with $U_0 > 0$ (@fig:orb-exr-well). (a) At the surface the force is along the radius. Use the angular momentum to show that the particle bends like a ray of light, with $\sin\alpha = n\sin\beta$ and $n = \sqrt{1 + U_0/E}$, where $\alpha$ and $\beta$ are the angles to the radius outside and inside. (b) Show that $\sin\alpha = b/a$ and that $\Theta = 2(\alpha - \beta)$. (c) For $U_0 = 3E$, find $\Theta$ for $b = a/2$, and the largest angle of all. (d) Why are there no particles beyond that angle?
:::

::: figure fig:orb-exr-well {fig=m3-05-exr-well width=0.6}
Paths through a sphere that pulls a particle in at its surface, $U_0 = 3E$, at the impact parameters $0.2a$, $0.4a$, $0.6a$, $0.8a$ and $0.95a$. Each path bends towards the radius on the way in and away from it on the way out, like a ray through a glass ball.
:::

## The cross section

::: exercise exr:orb-sigma-integral {level=2 kind=derivation}
(a) Integrate @eq:orb-rutherford over the solid angle of all directions with $\Theta > \Theta_0$, and show that the result is @eq:orb-sigma-beyond. Use $\sin\Theta = 2\sin(\Theta/2)\cos(\Theta/2)$ and $x = \sin(\Theta/2)$. (b) Do the same for the hard sphere, and check your answer to @chk:orb-cross-section.
:::

::: exercise exr:orb-silver-bound {level=1 kind=computation}
Alpha particles of \qty{7.69}{MeV} hit silver, with $Z = 47$ and a mass of \qty{107.87}{u}. (a) Find the energy of the relative motion and $d$. (b) Find the nearest distance of an alpha turned through $150^\circ$. (c) Nuclear radii are close to $(\qty{1.2}{fm})A^{1/3}$, with $A$ the mass number. Compare the bound with the radius of silver, $A = 108$, and the bound of @sec:orb-geiger-marsden with the radius of gold, $A = 197$.
:::

## The counts of 1913

::: exercise exr:orb-gm-series2 {level=2 kind=data}
The second series of Table II of Geiger and Marsden used a thinner gold foil, \qty{0.1}{cm} of air, and a narrower pencil, and reached down to $5^\circ$ [@geiger1913]. Its counts for gold, in other units than the first series, are 3.1, 8.4, 48.2, 200, 607 and 3320 at $30^\circ$, $22.5^\circ$, $15^\circ$, $10^\circ$, $7.5^\circ$ and $5^\circ$. They are in the file `data/Q1/geiger-marsden1913/extract/table2-angle.csv`. (a) Fit $A$ in $N = A/\sin^4(\Theta/2)$ to all six points with @eq:orb-fit. (b) Find the residuals in percent and the scatter $s$. (c) Do the residuals rise towards small angles, as those of the first series do below $45^\circ$? What does that say about the rise in @fig:orb-gm-fit?
:::

## Scattering seen from the lab

::: exercise exr:orb-recoil {level=2 kind=derivation}
(a) In the frame of the centre of mass the target moves at $(m_1/M)\,v$ before and after the collision, and its direction turns by $\Theta$. Add the velocity of the centre of mass and show that the target leaves the lab at $(180^\circ - \Theta)/2$ to the beam, with the energy @eq:orb-recoil. (b) An alpha of \qty{7.7}{MeV} is sent straight back by a nucleus at rest. Find its energy after the collision if the nucleus is gold, \qty{196.97}{u}, and if it is aluminium, \qty{26.98}{u}. (c) Why could an observer of 1913 tell a light foil from a heavy one by the brightness of the flashes at large angles?
:::

::: exercise exr:orb-lab-cross-section {level=3 kind=derivation}
A counter in the lab sees the solid angle $\mathrm{d}\Omega_1$ round the angle $\theta_1$, which corresponds to the solid angle $\mathrm{d}\Omega$ round $\Theta$ in the frame of the centre of mass. The same particles go through both, so $(\mathrm{d}\sigma/\mathrm{d}\Omega_1)\,\mathrm{d}\Omega_1 = (\mathrm{d}\sigma/\mathrm{d}\Omega)\,\mathrm{d}\Omega$. (a) With $\gamma = m_1/m_2$ and @eq:orb-lab-angle, show that
$$ \frac{\mathrm{d}\Omega}{\mathrm{d}\Omega_1} = \frac{(1 + 2\gamma\cos\Theta + \gamma^2)^{3/2}}{|1 + \gamma\cos\Theta|} . $$
(b) For equal masses, show that this is $4\cos\theta_1$. (c) For alphas on gold, find the factor at $\Theta = 30^\circ$, $90^\circ$ and $150^\circ$. (d) At each of these angles, compare $\mathrm{d}\sigma/\mathrm{d}\Omega_1$ with @eq:orb-rutherford taken at the lab angle $\theta_1$ and with the $d = k/K$ of a fixed nucleus. What do you find?
:::
