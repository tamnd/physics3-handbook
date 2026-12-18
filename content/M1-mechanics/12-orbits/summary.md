---
title: Summary
---

- Kepler's laws. The planets move on ellipses with the Sun at one focus (@law:kepler-first). The line from the Sun to a planet sweeps equal areas in equal times (@law:kepler-second). The square of the period is proportional to the cube of the orbit size, $T^2 = 4\pi^2r^3/(GM)$ for a circle (@eq:kepler-third-circular). They are laws of the data. The Horizons orbits of the eight planets support the third law to one part in a thousand, and Jupiter shows a small failure.
- The ellipse. An ellipse has the semi-major axis $a$, the semi-minor axis $b = a\sqrt{1 - e^2}$ and the eccentricity $e = c/a$. Seen from a focus it is $r = p/(1 + e\cos\theta)$ with $p = a(1 - e^2)$ (@eq:ellipse-polar). The nearest and the farthest points are at $r_p = a(1 - e)$ and $r_a = a(1 + e)$.
- The Kepler problem. A body of mass $m$ moves under the gravity $-GMm\,\mathbf{r}/r^3$ of a fixed body of mass $M$ (@mod:kepler-problem). The model treats both bodies as points and leaves out all other bodies. Section 12.5 lets the central body move.
- Central forces. A force along the line to a fixed centre exerts no torque about it, so the angular momentum $\mathbf{L}$ is constant (@der:angular-momentum-conservation). The orbit stays in the plane at right angles to $\mathbf{L}$, and the area swept per second is $L/(2m)$ (@eq:areal-velocity). This is Kepler's second law, for every central force, not only for gravity (@der:kepler-second-law).
- The effective potential. The energy $E = \tfrac12 mv^2 - GMm/r$ is constant. With $L$ fixed, the radial motion is a motion in one dimension in the effective potential $U_\text{eff} = L^2/(2mr^2) - GMm/r$ (@eq:effective-potential). The turning points are where $E = U_\text{eff}$. An orbit with $E < 0$ is bound, with $r \le GMm/(-E)$, and an orbit with $E \ge 0$ goes to infinity. The minimum of $U_\text{eff}$ is the circular orbit, with the speed $v_c = \sqrt{GM/R}$ (@eq:circular-speed).
- The shape. With $u = 1/r$ and the angle $\theta$ as the variable, the radial equation becomes $u'' + u = GMm^2/L^2$ (@eq:binet). Its solution is the conic $r(1 + e\cos(\theta - \varpi)) = p$ with $p = L^2/(GMm^2)$ (@eq:orbit). It is an ellipse for $0 \le e < 1$, a parabola for $e = 1$ and a hyperbola for $e > 1$. The centre of force is at a focus, which is Kepler's first law (@der:kepler-first-law). The eccentricity vector points at the periapsis and is constant (@eq:eccentricity-vector), and $e^2 = 1 + 2EL^2/(G^2M^2m^3)$ (@eq:eccentricity-energy).
- Launching an orbit. A body launched across the radius at $r_0$ with the speed $kv_c$ has $e = \lvert k^2 - 1 \rvert$ and $a = r_0/(2 - k^2)$ (@eq:launch-orbit). At $k = \sqrt2$ it escapes on a parabola.
- What Lean checks. physics3-lean checks @der:kepler-second-law, @der:effective-potential and @der:kepler-first-law in the model of @mod:kepler-problem. It takes as given that the motion is in a plane and that the body is never at the centre. This chapter derives the plane from the constant $\mathbf{L}$.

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
