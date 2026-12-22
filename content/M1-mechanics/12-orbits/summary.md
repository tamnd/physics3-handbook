---
title: Summary
---

- Kepler's laws. The planets move on ellipses with the Sun at one focus (@law:kepler-first). The line from the Sun to a planet sweeps equal areas in equal times (@law:kepler-second). The square of the period is proportional to the cube of the orbit size, $T^2 = 4\pi^2r^3/(GM)$ for a circle (@eq:kepler-third-circular). They are laws of the data. The Horizons orbits of the eight planets support the third law to two parts in a thousand, and the giant planets show a small failure.
- The ellipse. An ellipse has the semi-major axis $a$, the semi-minor axis $b = a\sqrt{1 - e^2}$ and the eccentricity $e = c/a$. Seen from a focus it is $r = p/(1 + e\cos\theta)$ with $p = a(1 - e^2)$ (@eq:ellipse-polar). The nearest and the farthest points are at $r_p = a(1 - e)$ and $r_a = a(1 + e)$.
- The Kepler problem. A body of mass $m$ moves under the gravity $-GMm\,\mathbf{r}/r^3$ of a fixed body of mass $M$ (@mod:kepler-problem). The model treats both bodies as points and leaves out all other bodies. Section 12.5 lets the central body move.
- Central forces. A force along the line to a fixed centre exerts no torque about it, so the angular momentum $\mathbf{L}$ is constant (@der:angular-momentum-conservation). The orbit stays in the plane at right angles to $\mathbf{L}$, and the area swept per second is $L/(2m)$ (@eq:areal-velocity). This is Kepler's second law, for every central force, not only for gravity (@der:kepler-second-law).
- The effective potential. The energy $E = \tfrac12 mv^2 - GMm/r$ is constant. With $L$ fixed, the radial motion is a motion in one dimension in the effective potential $U_\text{eff} = L^2/(2mr^2) - GMm/r$ (@eq:effective-potential). The turning points are where $E = U_\text{eff}$. An orbit with $E < 0$ is bound, with $r \le GMm/(-E)$, and an orbit with $E \ge 0$ goes to infinity. The minimum of $U_\text{eff}$ is the circular orbit, with the speed $v_c = \sqrt{GM/R}$ (@eq:circular-speed).
- The shape. With $u = 1/r$ and the angle $\theta$ as the variable, the radial equation becomes $u'' + u = GMm^2/L^2$ (@eq:binet). Its solution is the conic $r(1 + e\cos(\theta - \varpi)) = p$ with $p = L^2/(GMm^2)$ (@eq:orbit). It is an ellipse for $0 \le e < 1$, a parabola for $e = 1$ and a hyperbola for $e > 1$. The centre of force is at a focus, which is Kepler's first law (@der:kepler-first-law). The eccentricity vector points at the periapsis and is constant (@eq:eccentricity-vector), and $e^2 = 1 + 2EL^2/(G^2M^2m^3)$ (@eq:eccentricity-energy).
- Launching an orbit. A body launched across the radius at $r_0$ with the speed $kv_c$ has $e = \lvert k^2 - 1 \rvert$ and $a = r_0/(2 - k^2)$ (@eq:launch-orbit). At $k = \sqrt2$ it escapes on a parabola.
- Two bodies. Two bodies under their mutual gravity reduce to one: the relative position $\mathbf{r}$ obeys the Kepler problem with $G(m_1 + m_2)$ in place of $GM$ (@der:orbit-two-body). In the frame of the centre of mass each body moves on a copy of the relative orbit, shrunk by $m_2/M$ or $m_1/M$ (@eq:two-body-positions). The reduced mass $\mu = m_1m_2/M$ carries the energy and the angular momentum of the relative motion.
- The third law. An orbit of semi-major axis $a$ has the period $T^2 = 4\pi^2a^3/(G(m_1 + m_2))$, whatever its eccentricity (@der:kepler-third-law). From orbits we know $GM$ to many digits, but the masses only as well as we know $G$. The sum of the masses explains the small failure of the third law for the Moon and the giant planets. At this level the pull of the other planets matters too.
- Energy and speed. The energy of an orbit fixes its semi-major axis, $E = -GMm/(2a)$ (@eq:orbit-energy-axis), and the vis-viva equation $v^2 = GM(2/r - 1/a)$ gives the speed at each point (@eq:vis-viva). An orbit with $E \ge 0$ escapes, and from a circle the escape speed is $\sqrt2\,v_c$ (@eq:escape-circular).
- Moving between orbits. A Hohmann transfer goes from one circle to another on half an ellipse that touches both, with two burns (@eq:hohmann). To catch up with a craft ahead on the same circle, you burn backward: the lower orbit has the shorter period.
- Satellites. The ISS is 417 km up, with the period 92.9 min and the speed 7.66 km/s (@ex:iss-orbit). Drag lowers it and speeds it up. A geostationary satellite is on a circle in the plane of the equator at $a = 42\,164\ \mathrm{km}$. Six orbital elements fix an orbit: $a$, $e$, $i$, $\Omega$, $\omega$ and the mean anomaly at the epoch. The clocks of GPS need corrections from relativity of about $38\ \mathrm{\mu s}$ a day.
- The labs. A bottle on a string sweeps equal areas about its rest point, with the rest point at the centre of the ellipse, as for the force $-k\mathbf{r}$ (@lab:spherical-pendulum). An ellipse fitted to three orbits of Mars from JPL Horizons gives $a = 1.523\,69\ \mathrm{au}$ and $e = 0.093\,40 \pm 0.000\,04$ (@lab:mars-orbit). The residuals, 9200 km in root mean square, come from the pulls of the other planets.
- What Lean checks. physics3-lean checks @der:kepler-second-law, @der:effective-potential and @der:kepler-first-law in the model of @mod:kepler-problem. It takes as given that the motion is in a plane and that the body is never at the centre. This chapter derives the plane from the constant $\mathbf{L}$. It also checks the algebra of @der:kepler-third-law, with the area $\pi ab$ of the ellipse as an assumption. And it checks the dimensions of @der:orbit-units.

| Symbol | Meaning | Unit | Section |
| --- | --- | --- | --- |
| $a$ | the semi-major axis of an ellipse | m, au | @sec:keplers-laws |
| $b$ | the semi-minor axis | m, au | @sec:keplers-laws |
| $e$ | the eccentricity | | @sec:keplers-laws |
| $p$ | the semi-latus rectum | m, au | @sec:keplers-laws |
| $r_p$, $r_a$ | the distances of the periapsis and the apoapsis | m, au | @sec:keplers-laws |
| $T$ | the period of an orbit | s, d, yr | @sec:keplers-laws |
| $GM$ | the gravitational parameter of the central body | m³/s² | @sec:keplers-laws |
| $\mathbf{L}$ | the angular momentum about the centre of force | kg m²/s | @sec:central-forces |
| $\mathrm{d}A/\mathrm{d}t$ | the areal velocity, $L/(2m)$ | m²/s | @sec:central-forces |
| $E$ | the energy of the orbit | J | @sec:effective-potential |
| $U_\text{eff}$ | the effective potential of the radial motion | J | @sec:effective-potential |
| $v_c$ | the speed on a circular orbit | m/s | @sec:effective-potential |
| $u$ | the inverse distance $1/r$ | 1/m | @sec:orbit-shape |
| $\mathbf{e}$ | the eccentricity vector | | @sec:orbit-shape |
| $\varpi$ | the angle of the periapsis | rad | @sec:orbit-shape |
| $\mathbf{R}$ | the position of the centre of mass | m | @sec:two-bodies |
| $M$ | the total mass $m_1 + m_2$ of two bodies | kg | @sec:two-bodies |
| $\mu$ | the reduced mass $m_1m_2/M$ | kg | @sec:two-bodies |
| $v_\text{esc}$ | the escape speed | m/s | @sec:escape |
| $\Delta v_1$, $\Delta v_2$ | the changes of speed of the two burns of a transfer | m/s | @sec:hohmann |
| $i$ | the inclination of the plane of an orbit | ° | @sec:orbital-elements |
| $\Omega$ | the longitude of the ascending node | ° | @sec:orbital-elements |
| $\omega$ | the argument of the periapsis | ° | @sec:orbital-elements |
