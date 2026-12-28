---
title: Solutions
---

## Check yourself

::: answer chk:orb-ready
1. $\mathcal{L} = \tfrac12 m(\dot r^2 + r^2\dot\phi^2) - U(r)$. The angle $\phi$ is cyclic, and its momentum $p_\phi = mr^2\dot\phi$ is the angular momentum.
2. At both points the velocity is at right angles to the radius, so $v_2 = v_1r_1/r_2 = (\qty{8.0}{km/s})(7000/9000) = \qty{6.22}{km/s}$. With $GM_\mathrm{E} = \const{GM_E}$, $\tfrac12 v^2 - GM_\mathrm{E}/r$ is \qty{-24.9}{MJ/kg} at both points.
3. $f'(r) = -\ell^2/(mr^3) + \kappa/r^2 = 0$ at $r = \ell^2/(m\kappa)$, where $f = -m\kappa^2/(2\ell^2)$.
4. $u = c + (u_0 - c)\cos\phi$.
5. By Kepler's third law $T = (0.387)^{3/2}$ years $= 0.241$ years, or \qty{87.9}{d}.
:::

::: answer chk:orb-two-body
1. $\mu = m/2$. The centre of mass is halfway between them. Each body goes round it on an orbit half the size of the orbit of $\mathbf{r}$.
2. In that frame $\mathbf{r}_1' = -(m_2/M)\,\mathbf{r}$ and $\mathbf{r}_2' = (m_1/M)\,\mathbf{r}$. The sum is $(m_1m_2^2 + m_2m_1^2)/M^2\;\mathbf{r}\times\dot{\mathbf{r}} = \mu\,\mathbf{r}\times\dot{\mathbf{r}} = \boldsymbol{\ell}$.
3. Yes. The frame is so heavy that $\mu$ is the mass of the free ball to many digits, and the frame stays at rest.
4. A shift along $z$ keeps $P_z$, a turn about the $z$ axis keeps $\ell_z$, and the force does not depend on time, so $E$ is kept. $P_x$, $P_y$, $\ell_x$ and $\ell_y$ are not kept, and the motion need not stay in a plane: a body can wind round the axis as it moves along it.
:::

::: answer chk:orb-effective
1. $U_\mathrm{eff}' = \kappa/r^2 - \ell^2/(\mu r^3) = 0$ at $r_0 = \ell^2/(\mu\kappa)$. There $E = U_\mathrm{eff}(r_0) = -\mu\kappa^2/(2\ell^2) = -\kappa/(2r_0)$.
2. Twice: $n = 1$, so $\omega_r/\dot\phi = 2$.
3. With $U' > 0$ and $U'' > 0$ at $r_0$, the right side of @eq:orb-ratio is more than 3. So $U_\mathrm{eff}''(r_0) > 0$, and $U_\mathrm{eff}$ has a minimum there.
4. $\qty{64.6}{d} - \qty{52.8}{d} = \qty{11.8}{d}$. At \qty{0.5}{au} the body already moves fast, and the pull grows as $1/r^2$ as it falls.
:::

::: answer chk:orb-orbit-equation
1. $\mathrm{d}U/\mathrm{d}u = 0$, so there is no force. Then $u = A\cos(\phi - \phi_0)$, or $r\cos(\phi - \phi_0) = 1/A$: a straight line.
2. $E = -\kappa(1 - e^2)/(2p) = 0$ gives $e = 1$, a parabola.
3. $n = 2$, so $\psi = 180^\circ/\sqrt5 = 80.5^\circ$. The ratio $\psi/360^\circ$ is not a fraction of whole numbers, so the orbit never closes.
4. From one near point to the next the orbit turns by $270^\circ$. After four near points it has turned by $1080^\circ$, three full turns, and it closes. Bertrand's theorem does not allow it: only $\psi = 90^\circ$ and $180^\circ$ close every bound orbit.
:::

::: answer chk:orb-precession
1. Back, against the motion: the total pull falls off more slowly than $1/r^2$.
2. In each orbit $\Delta\varpi$ goes as $1/p^2$, so it falls by the factor $(6998.6/14000)^2 = 0.250$. The orbits in a day fall by $(7000/14000)^{3/2} = 0.354$, so the turn in a day falls by 0.088, to \qty{0.64}{\degree} a day.
3. $\Delta\varpi = 6\pi GM_\odot/(c^2a(1 - e^2)) = \qty{1.86e-7}{rad}$ in each orbit. With 100.0 orbits a century, that is 3.84 arcseconds a century.
4. It is not a motion of the orbits. The equinox, from which the angles are measured, moves round the sky, so every angle measured from it changes by the same amount.
:::

## Exercises

::: answer exr:orb-hydrogen
(a) $0.999456$ and $0.999728$. (b) \qty{656.29}{nm}. (c) On the side of the shorter wavelengths.
:::

::: solution exr:orb-hydrogen
(a) $\mu/m_\mathrm{e} = m/(m + m_\mathrm{e})$: $1836.153/1837.153 = 0.999456$ for hydrogen and $3670.483/3671.483 = 0.999728$ for deuterium. (b) The wavelength goes as $1/\mu$, so $\lambda_\mathrm{D} = (\qty{656.47}{nm})(0.999456/0.999728) = \qty{656.29}{nm}$, \qty{0.18}{nm} shorter. (c) The reduced mass of deuterium is larger, so its levels are a little further apart, and its line is at a shorter wavelength. Urey saw it \qty{0.18}{nm} to the blue side of the red line of hydrogen.
:::

::: answer exr:orb-energy-split
(c) $m_\mathrm{M}/(m_\mathrm{E} + m_\mathrm{M}) = 1.2$ percent.
:::

::: solution exr:orb-energy-split
(a) Put $\mathbf{r}_1 = \mathbf{R} - (m_2/M)\,\mathbf{r}$ and $\mathbf{r}_2 = \mathbf{R} + (m_1/M)\,\mathbf{r}$ into $m_1\mathbf{r}_1\times\dot{\mathbf{r}}_1 + m_2\mathbf{r}_2\times\dot{\mathbf{r}}_2$. The terms with one $\mathbf{R}$ and one $\mathbf{r}$ have the factors $-m_1m_2/M$ and $+m_2m_1/M$, and cancel. The rest is $M\mathbf{R}\times\dot{\mathbf{R}} + (m_1m_2^2 + m_2m_1^2)/M^2\;\mathbf{r}\times\dot{\mathbf{r}}$, and the factor is $\mu$. (b) In that frame $\dot{\mathbf{r}}_1' = -(m_2/M)\,\dot{\mathbf{r}}$ and $\dot{\mathbf{r}}_2' = (m_1/M)\,\dot{\mathbf{r}}$. So $K_1/K_2 = m_1m_2^2/(m_2m_1^2) = m_2/m_1$. (c) The Earth has $K_\mathrm{E}/(K_\mathrm{E} + K_\mathrm{M}) = m_\mathrm{M}/(m_\mathrm{E} + m_\mathrm{M}) = 0.0123/1.0123 = 0.012$, so 1.2 percent.
:::

::: answer exr:orb-creep
(b) $\lambda = \sqrt{|U_\mathrm{eff}''(r_0)|/\mu}$. (c) $\lambda = 1$.
:::

::: solution exr:orb-creep
(a) Near $r_0$, the bottom of the time integral is $\sqrt{|U_\mathrm{eff}''|/\mu}\;|r - r_0|$, so $t = \sqrt{\mu/|U_\mathrm{eff}''|}\int\mathrm{d}r/|r - r_0|$. That is a logarithm of $|r - r_0|$, which has no limit as $r \to r_0$. (b) From @eq:orb-radial-energy, $\dot r = -\lambda\,(r - r_0)$ for a body that comes in from outside, so $r - r_0$ falls as $e^{-\lambda t}$, with $\lambda = \sqrt{|U_\mathrm{eff}''(r_0)|/\mu}$. (c) $U_\mathrm{eff}' = -1/r^3 + 1/r^4$ is zero at $r_0 = 1$, and $U_\mathrm{eff}'' = 3/r^4 - 4/r^5 = -1$ there. So $\lambda = 1$: the gap falls by the factor $e$ in each unit of time, while the body goes round by one radian. The orbit winds round the circle $r = 1$ again and again and comes ever closer to it, but never reaches it.
:::

::: answer exr:orb-yukawa
(b) Stable for $r_0/a < \tfrac12(1 + \sqrt5)$.
:::

::: solution exr:orb-yukawa
(a) $U' = \kappa e^{-r/a}(1/r^2 + 1/(ar)) > 0$ at every $r$, so @eq:orb-circle gives the angular momentum $\ell^2 = \mu r_0^3U'(r_0)$ of a circle at any $r_0$. (b) $rU''/U' = \mathrm{d}\ln U'/\mathrm{d}\ln r$. With $x = r/a$, $\ln U' = -x - 2\ln r + \ln(1 + x) + \text{constant}$, so $rU''/U' = -x - 2 + x/(1 + x) = -x - (2 + x)/(1 + x)$. The circle is stable when @eq:orb-ratio is positive: $3 - x - (2 + x)/(1 + x) > 0$. Multiply by $1 + x$: $1 + x - x^2 > 0$, so $x < \tfrac12(1 + \sqrt5) = 1.618$. (c) The force falls off locally as $r^n$ with $n = rU''/U'$, and at large $x$ this is about $-x - 1$, far below $-3$. By @eq:orb-power-ratio a circle needs $n > -3$: the barrier $\ell^2/(2\mu r^2)$ must fall off faster than the pull.
:::

::: answer exr:orb-hooke
(b) $A = \mu E/\ell^2$ and $B^2 = A^2 - \mu k/\ell^2$.
:::

::: solution exr:orb-hooke
(a) $U = k/(2u^2)$, so @eq:orb-energy-u is $u'^2 + u^2 = (2\mu/\ell^2)(E - k/(2u^2))$. With $w' = 2uu'$, multiply by $4u^2 = 4w$: $w'^2 = 4w(2\mu E/\ell^2 - w) - 4\mu k/\ell^2$. (b) For $w = A + B\cos 2(\phi - \varpi)$, $w'^2 = 4B^2\sin^2 2(\phi - \varpi) = 4(B^2 - (w - A)^2) = 4(-w^2 + 2Aw + B^2 - A^2)$. Compare the terms: $2A = 2\mu E/\ell^2$ and $B^2 - A^2 = -\mu k/\ell^2$. (c) On the ellipse, with $\omega^2 = k/\mu$, $\ell = \mu\omega XY$ and $E = \tfrac12 k(X^2 + Y^2)$. Then $A = \tfrac12 k(X^2 + Y^2)/(\mu\omega^2X^2Y^2) = (X^2 + Y^2)/(2X^2Y^2) = \tfrac12(1/X^2 + 1/Y^2)$.
:::

::: answer exr:orb-circle
(b) $U = -2\ell^2a^2/(\mu r^4)$ and $E = 0$. (c) The speed has no limit.
:::

::: solution exr:orb-circle
(a) $u = 1/(2a\cos\phi)$. Then $u'' = (\sin^2\phi + 1)/(2a\cos^3\phi)$, and $u'' + u = 1/(a\cos^3\phi) = 8a^2u^3$. So $\mathrm{d}U/\mathrm{d}u = -8\ell^2a^2u^3/\mu$, and $U = -2\ell^2a^2u^4/\mu = -2\ell^2a^2/(\mu r^4)$. The force is $-\mathrm{d}U/\mathrm{d}r = -8\ell^2a^2/(\mu r^5)$. (b) With $u' = \sin\phi/(2a\cos^2\phi)$, $u'^2 + u^2 = 1/(4a^2\cos^4\phi) = 4a^2u^4$. @eq:orb-energy-u then reads $4a^2u^4 = (2\mu/\ell^2)E + 4a^2u^4$, so $E = 0$. (c) With $E = 0$, $\tfrac12\mu v^2 = -U = 2\ell^2a^2/(\mu r^4)$, which grows without bound as $r \to 0$. The body passes $O$ with no limit to its speed, so no real body can follow the orbit: near $O$ the force law must fail.
:::

::: answer exr:orb-capture
(b) $r_\mathrm{min} = \sqrt{b^2 - C/(\mu v_0^2)}$. (d) The area $\pi C/(\mu v_0^2)$.
:::

::: hint exr:orb-capture
Here $\mathrm{d}U/\mathrm{d}u = -Cu$. In (b), put $\gamma^2 = 1 - \mu C/\ell^2$; the solution that starts far away is $u = A\sin\gamma\phi$. Find the least distance from @eq:orb-energy-u with $u' = 0$, $E = \tfrac12\mu v_0^2$ and $\ell = \mu v_0b$. In (c), $\gamma^2 < 0$ and $u$ is a $\sinh$, which grows without bound. The boundary case $\ell^2 = \mu C$ gives $u = A\phi$, a spiral too.
:::

::: answer exr:orb-120
(a) $n = -3/4$. (b) After two turns, with three near points. (c) No.
:::

::: solution exr:orb-120
(a) @eq:orb-psi-circle: $\sqrt{n + 3} = 180/120 = 3/2$, so $n = -3/4$. (b) From one near point to the next the orbit turns by $240^\circ$. After three near points it has turned by $720^\circ$ and closes, after two turns. The orbit is a loop with three lobes, drawn twice round the centre. (c) It closes only if $\psi/360^\circ$ is a fraction of whole numbers. The angle depends on the size of the orbit, $120^\circ$ near the circle and $117.0^\circ$ for this one, so most orbits do not close. Bertrand's theorem says that only $n = 1$ and $n = -2$ close every bound orbit.
:::

::: answer exr:orb-extra-circle
(c) $n = -2 - 6\delta$.
:::

::: solution exr:orb-extra-circle
(a) $U' = \kappa/r^2 + 3\beta/r^4$ and $U'' = -2\kappa/r^3 - 12\beta/r^5$. At $r_0$, $r_0U''/U' = -(2 + 12\delta)/(1 + 3\delta) \approx -2 - 6\delta$, so @eq:orb-ratio gives $1 - 6\delta$. (b) $\psi = \pi\dot\phi/\omega_r = \pi/\sqrt{1 - 6\delta} \approx \pi(1 + 3\delta)$. In each orbit there are two such arcs, so the near point moves by $2\psi - 2\pi = 6\pi\delta = 6\pi\beta/(\kappa r_0^2)$. (c) $|F| = U'$, so $n = r_0U''/U' = -2 - 6\delta$, and @eq:orb-psi-circle gives $\pi/\sqrt{1 - 6\delta}$, the same as (b).
:::

::: answer exr:orb-exact-turn
(c) $2\pi\gamma/(\kappa p)$, forward.
:::

::: solution exr:orb-exact-turn
(a) $\mathrm{d}U/\mathrm{d}u = -\kappa - 2\gamma u$, so @eq:orb-binet gives $u'' + u = \mu\kappa/\ell^2 + (2\mu\gamma/\ell^2)u$, which is $u'' + \nu^2u = 1/p$. (b) $u = (1 + e\cos\nu(\phi - \varpi))/(p\nu^2)$. This is the ellipse @eq:orb-kepler with $p\nu^2$ in place of $p$ and $\nu\phi$ in place of $\phi$. So $u$ is largest again when $\nu\phi$ has grown by $2\pi$, after the angle $2\pi/\nu$, and the near point moves by $2\pi/\nu - 2\pi$ in each orbit, for any $\gamma$ with $\nu^2 > 0$. (c) $\nu \approx 1 - \mu\gamma/\ell^2$, so the turn is $2\pi\mu\gamma/\ell^2 = 2\pi\gamma/(\kappa p)$. For $\gamma > 0$, $\nu < 1$, and the near point moves forward.
:::

::: answer exr:orb-ring
(c) 7.7 arcseconds a century.
:::

::: solution exr:orb-ring
(a) Here $U = -\kappa/r - cr^2$ with $\kappa = GM_\odot\mu$ and $c = Gm_\mathrm{p}\mu/(4a_\mathrm{p}^3)$. Then $U' = \kappa/r^2 - 2cr$, $U'' = -2\kappa/r^3 - 2c$, and at $r = a$, $aU''/U' = -(2 + 2\varepsilon)/(1 - 2\varepsilon) \approx -2 - 6\varepsilon$ with $\varepsilon = ca^3/\kappa = (m_\mathrm{p}/4M_\odot)(a/a_\mathrm{p})^3$. So @eq:orb-ratio gives $1 - 6\varepsilon$. (b) $\psi \approx \pi(1 + 3\varepsilon)$, and the turn in each orbit is $2\psi - 2\pi = 6\pi\varepsilon = (3\pi/2)(m_\mathrm{p}/M_\odot)(a/a_\mathrm{p})^3$. (c) $(3\pi/2)(1/3497.9)(0.387/9.537)^3 = \qty{9.0e-8}{rad}$ in each orbit; times 415.2 orbits, that is 7.7 arcseconds a century, six percent more than Clemence's 7.30.
:::

::: answer exr:orb-gr-planets
(a) 8.62 arcseconds a century. (c) 4.98.
:::

::: solution exr:orb-gr-planets
(a) $\Delta\varpi = 6\pi GM_\odot/(c^2a(1 - e^2)) = \qty{2.57e-7}{rad}$, or 0.0531 arcseconds, in each orbit. A century has $36525/224.70 = 162.55$ orbits, so the turn is 8.62 arcseconds a century. (b) The turn in each orbit goes as $1/a$, and by Kepler's third law the number of orbits in a century goes as $a^{-3/2}$. (c) $(0.72334/0.38710)^{5/2}(1 - 0.00678^2)/(1 - 0.20564^2) = 4.98$, and $42.98/8.62 = 4.99$.
:::

::: answer exr:orb-moon
(b) \qty{1.51}{\degree}. (c) \qty{3.07}{\degree} in each month, and a full turn in 8.85 years.
:::

::: hint exr:orb-moon
In (a), Kepler's third law gives $GM_\odot = (2\pi/T_\mathrm{y})^2(\qty{1}{au})^3$ and $GM_\mathrm{E} = (2\pi/T_\mathrm{m})^2a_\mathrm{m}^3$. In (c), the Moon goes round by $360^\circ$ in the sidereal month, so in an anomalistic month it goes round by $360^\circ \times 27.554550/27.321662$. In (d), compare the size of $T_\mathrm{m}/T_\mathrm{y}$ with the sizes of the small numbers in the planets. Clairaut's next term, at the next power of $T_\mathrm{m}/T_\mathrm{y}$, was almost as large as the first.
:::

::: answer exr:orb-mercury-data
(a) 5557.154, 0.026 less than the printed sum. (b) 0.94. (c) 0.50 and 0.45 uncertainties. (d) 2.8 arcseconds a century, three uncertainties.
:::

::: solution exr:orb-mercury-data
(a) The planets give 531.499, the Sun 0.010 and the general precession 5025.645, so the sum is 5557.154. The printed 5557.18 is 0.026 more, far less than its uncertainty 0.85. (b) $\sqrt{0.41^2 + 0.85^2} = 0.94$. (c) The rest is $5599.74 - 5557.18 = 42.56$. It is $(43.03 - 42.56)/0.94 = 0.50$ uncertainties below Clemence's relativity value and $(42.98 - 42.56)/0.94 = 0.45$ below the value of Nobili and Will. Both agree. (d) The part of Venus goes as its mass, so it grows by 2.78, and the rest falls by as much, three uncertainties. Clemence needed the mass of Venus to a few parts in a thousand.
:::
