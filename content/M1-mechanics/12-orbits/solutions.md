---
title: Solutions
---

## Check yourself

::: answer chk:keplers-laws
1. $a = (r_p + r_a)/2 = 10\,000\ \mathrm{km}$ and $e = (r_a - r_p)/(r_a + r_p) = 0.3$. Then $b = a\sqrt{1 - e^2} = 9539\ \mathrm{km}$ and $p = a(1 - e^2) = 9100\ \mathrm{km}$.
2. $T = a^{3/2}$ in years when $a$ is in astronomical units: $17.9^{3/2} = 75.7$ years. The measured mean period is close to 76 years.
3. By @eq:kepler-third-circular, $T^2/a^3 = 4\pi^2/(GM)$, so $M$ is inversely proportional to $T^2/a^3$. The star has one quarter of the mass of the Sun.
4. A circle with the Sun moved off its centre by the right amount gets every effect of first order in $e$ right, as the unequal speeds and the unequal distances. The ellipse differs from that circle only at the order $e^2 \approx 0.009$, by its flattening. Turned into directions seen from the Earth, effects of this order reach about 8 minutes of arc. That is too small to see in data good to 10 minutes, as before Tycho, but four times the 2 minute error of Tycho's data.
:::

::: answer chk:central-forces
1. (a) Central. (b) Central: the string pulls the puck toward the pin. (c) Not central: the weight points down at every point, not toward the point of launch, and it has a torque about that point.
2. At both ends of the major axis the velocity is at right angles to the radius, so @eq:apsides gives $v_a = v_p r_p/r_a = 55.1\ \mathrm{km/s} \times 0.575/35.3 = 0.898\ \mathrm{km/s}$.
3. In equal times the body covers equal lengths along its line. The swept triangles have these lengths as their bases, and they all have the same height: the distance from the point to the line. So they have equal areas. This is the law of areas for the force zero, which is a central force about every point.
4. $v_p/v_a = r_a/r_p = 7100/6700 = 1.060$, so it is 6.0 percent faster at the periapsis.
:::

::: answer chk:effective-potential
1. It has two turning points, so it is bound, with $r_p = 2R$ and $r_a = 6R$. The semi-major axis is $a = (r_p + r_a)/2 = 4R$.
2. At $r = 6378.1\ \mathrm{km} + 1000\ \mathrm{km} = 7378.1\ \mathrm{km}$, $v_c = \sqrt{GM_\oplus/r} = 7.350\ \mathrm{km/s}$, and $T = 2\pi r/v_c = 6307\ \mathrm{s} = 105.1\ \mathrm{min}$.
3. On a circle $mv^2/r = GMm/r^2$, so the kinetic energy is $\tfrac12 mv^2 = GMm/(2r)$. The potential energy is $U = -GMm/r$, so the kinetic energy is $-\tfrac12 U$ and the total energy is $U - \tfrac12 U = \tfrac12 U$.
4. With $L = 0$ there is no barrier, and the body moves on a straight line through the centre. It rises to the distance $GMm/(-E)$, stops there for an instant and falls back toward the centre. @eq:bound-orbit is an equality at that highest point, where $\dot r = 0$ and the kinetic energy is zero.
:::

::: answer chk:orbit-shape
1. With $u = (1 + e\cos\theta)/p$, $u'' = -e\cos\theta/p$, so $u'' + u = 1/p$. This is @eq:binet with $1/p = GMm^2/L^2$.
2. $r_p = p/(1 + e) = 7000\ \mathrm{km}$, $r_a = p/(1 - e) = 13\,000\ \mathrm{km}$ and $a = p/(1 - e^2) = 10\,000\ \mathrm{km}$. These are the numbers of @chk:keplers-laws, question 1.
3. $e = \lvert 0.81 - 1 \rvert = 0.19$. The launch point is the apoapsis, and the least distance is $r_p = a(1 - e) = r_0(1 - e)/(2 - k^2) = 0.81\,r_0/1.19 = 0.681\,r_0$. For $r_0 = 6678\ \mathrm{km}$ this is 4546 km, less than the radius of the Earth: the body hits the ground.
4. At that speed $E = \tfrac12 mv^2 - GMm/r = 0$, so @eq:eccentricity-energy gives $e = 1$: a parabola. The energy depends on the speed and on $r$, not on the direction of the velocity, so every direction gives a parabola. The only exception is a launch straight up or down, with $L = 0$, where the body moves on a line.
:::

::: answer chk:orbit-third-law
1. The barycentre is midway between the stars. The two orbits are equal ellipses, turned by half a turn about the barycentre, so the stars are always on opposite sides of it at equal distances.
2. The barycentre is at $19\,600\ \mathrm{km} \times 0.12/1.12 = 2100\ \mathrm{km}$ from the centre of Pluto. This is more than the radius of $1188\ \mathrm{km}$, so the barycentre is outside Pluto, and Pluto too swings around a point in space.
3. The law has $M + m = 1.001\,M$, so $T$ is shorter by the factor $1/\sqrt{1.001}$: shorter by 0.05 percent, or 1 part in 2000.
4. The orbit of a moon gives $GM$ directly, from $a$ and $T$, which we measure to many digits. To get $M$ you must divide by $G$, which is known only to about 2 parts in 100 000. The error of $G$ goes into every mass found this way.
:::

::: answer chk:orbital-energy
1. They have the same energy, $E = -GMm/(2a)$, and the same period, because both depend only on $a$.
2. At $r = a$, @eq:vis-viva gives $v^2 = GM(2/a - 1/a) = GM/a$, the square of the circular speed at $r = a$. The eccentricity does not enter.
3. $v_\text{esc} = \sqrt{2GM/R} = \sqrt{2 \times 4.905 \times 10^{12}/(1.737 \times 10^6)}\ \mathrm{m/s} = 2.38\ \mathrm{km/s}$.
4. Both are backward. The first burn at $r_2$ slows the body, so that its new orbit dips in to $r_1$. At $r_1$ the body is at the periapsis of the transfer ellipse and moves faster than the circular speed there, so the second burn slows it again.
:::

::: answer chk:satellites
1. The period is $T = 86\,400\ \mathrm{s}/16 = 5400\ \mathrm{s}$. The third law gives $a = (GM_\oplus T^2/4\pi^2)^{1/3} = 6653\ \mathrm{km}$, so the height is $6653\ \mathrm{km} - 6378\ \mathrm{km} = 274\ \mathrm{km}$ above the equator.
2. The plane of every orbit passes through the centre of the Earth. A satellite above London, at $51.5^\circ$ north, would need an orbit whose plane is tilted, and it would then move north and south once in each turn. Only an orbit in the plane of the equator can keep a satellite above one point.
3. A burn along the motion stays in the plane of the orbit, so $i$ and $\Omega$ stay the same. The burn changes $a$ and $e$, and with them the place of the periapsis $\omega$ and the anomaly of the station.
4. An orbit with $i = 98^\circ$ reaches the latitude $180^\circ - 98^\circ = 82^\circ$, north and south. The satellite passes over every latitude from $82^\circ$ south to $82^\circ$ north, nearly the whole Earth.
:::

## Problems

::: answer exr:venus-period
$T = 224.69\ \mathrm{d}$, which agrees with the measured 224.70 d to 0.01 d.
:::

::: solution exr:venus-period
As in @ex:mars-period, $T = T_\oplus (a/a_\oplus)^{3/2}$. Here $0.7233^{3/2} = 0.615\,15$, so $T = 365.256\ \mathrm{d} \times 0.615\,15 = 224.69\ \mathrm{d}$.
:::

::: answer exr:ganymede-jupiter
(a) $GM = 1.266 \times 10^{17}\ \mathrm{m^3/s^2}$. (b) $M = 1.896 \times 10^{27}\ \mathrm{kg}$. (c) About 318 times the mass of the Earth.
:::

::: solution exr:ganymede-jupiter
(a) In SI units $r = 1.070 \times 10^9\ \mathrm{m}$ and $T = 7.155 \times 86\,400\ \mathrm{s} = 6.182 \times 10^5\ \mathrm{s}$. Then $GM = \frac{4\pi^2 r^3}{T^2} = \frac{39.48 \times 1.225 \times 10^{27}}{3.822 \times 10^{11}} = 1.266 \times 10^{17}\ \mathrm{m^3/s^2}$. (b) $M = GM/G = 1.896 \times 10^{27}\ \mathrm{kg}$. The value from the tracking of spacecraft is $1.898 \times 10^{27}\ \mathrm{kg}$ [@horizons2026]. The gap of 0.1 percent is inside the rounding of $r$ to four digits, which enters as $r^3$. (c) $1.896 \times 10^{27}/5.972 \times 10^{24} = 317.5$.
:::

::: answer exr:mercury-apsides
(a) $a = 0.3871\ \mathrm{au}$ and $e = 0.2056$. (b) $b = 0.3788\ \mathrm{au}$ and $p = 0.3707\ \mathrm{au}$. (c) $v_p/v_a = 1.518$. (d) $T = 87.97\ \mathrm{d}$.
:::

::: solution exr:mercury-apsides
(a) $a = (r_p + r_a)/2 = 0.7742/2 = 0.3871\ \mathrm{au}$ and $e = (r_a - r_p)/(r_a + r_p) = 0.1592/0.7742 = 0.2056$. (b) @eq:semi-minor-axis gives $b = 0.3871\sqrt{1 - 0.04228} = 0.3788\ \mathrm{au}$, and @eq:ellipse-polar gives $p = a(1 - e^2) = 0.3707\ \mathrm{au}$. The minor axis is only 2 percent shorter than the major axis, although the Sun is $ae = 0.080\ \mathrm{au}$ from the centre. (c) By @eq:apsides, $v_p/v_a = r_a/r_p = 0.4667/0.3075 = 1.518$. (d) $T = 365.256\ \mathrm{d} \times 0.3871^{3/2} = 87.97\ \mathrm{d}$. The measured period is 87.97 d.
:::

::: answer exr:free-body-areas
Each triangle has the area $\tfrac12 d\,v\,\Delta t$, so the line from $O$ sweeps $\tfrac12 dv$ per second. This is $L/(2m)$, because $L = mvd$.
:::

::: solution exr:free-body-areas
The body moves the same distance $v\,\Delta t$ in each step, so each triangle has a base of length $v\,\Delta t$ on the line. All the triangles have their third corner at $O$, so all have the same height $d$. The area of each is $\tfrac12 \times v\,\Delta t \times d$. The angular momentum about $O$ is $\lvert \mathbf{r} \times m\mathbf{v} \rvert = mvd$, because $d$ is the lever arm of the momentum. So $L/(2m) = \tfrac12 vd$, as @eq:areal-velocity says. A zero force is a central force with $F(r) = 0$, so the law of areas must hold. Newton started his proof of the law from this case (@fig:newton-prop1).
:::

::: answer exr:earth-areal-rate
(a) $2.23 \times 10^{15}\ \mathrm{m^2/s}$. (b) $\tfrac12 rv = 2.23 \times 10^{15}\ \mathrm{m^2/s}$, the same to 0.02 percent. (c) $L = 2.66 \times 10^{40}\ \mathrm{kg\,m^2/s}$.
:::

::: solution exr:earth-areal-rate
(a) In one year the line sweeps the whole circle, of area $\pi r^2 = 7.031 \times 10^{22}\ \mathrm{m^2}$. The year has $365.26 \times 86\,400 = 3.156 \times 10^7\ \mathrm{s}$, so the rate is $2.228 \times 10^{15}\ \mathrm{m^2/s}$. (b) $\tfrac12 \times 1.496 \times 10^{11} \times 2.978 \times 10^4 = 2.228 \times 10^{15}\ \mathrm{m^2/s}$. (c) By @eq:areal-velocity, $L = 2m\,\mathrm{d}A/\mathrm{d}t = 2 \times 5.97 \times 10^{24} \times 2.228 \times 10^{15} = 2.66 \times 10^{40}\ \mathrm{kg\,m^2/s}$.
:::

::: answer exr:comet-bound
(a) $E/m = -1.34 \times 10^7\ \mathrm{J/kg}$, so the comet is bound. (b) $1.12\ \mathrm{au}$ and $65\ \mathrm{au}$. (c) $a = 33.2\ \mathrm{au}$, $e = 0.966$ and $T = 191$ years.
:::

::: solution exr:comet-bound
(a) $r = 2.244 \times 10^{11}\ \mathrm{m}$. The kinetic term is $\tfrac12 v^2 = 5.780 \times 10^8\ \mathrm{J/kg}$ and the potential term is $-GM_\odot/r = -5.914 \times 10^8\ \mathrm{J/kg}$. Their sum is $E/m = -1.34 \times 10^7\ \mathrm{J/kg}$. It is negative, so by @der:bound-orbit the comet does not escape. The sum is a small difference of two large terms: a speed only 1.2 percent higher makes it positive.

(b) Only the part of $\mathbf{v}$ across the radius counts for $L$: $L/m = rv\sin 60° = 6.607 \times 10^{15}\ \mathrm{m^2/s}$. Divide @eq:turning-points by $m$ and solve the quadratic in $r$. The roots are $1.674 \times 10^{11}\ \mathrm{m} = 1.12\ \mathrm{au}$ and $9.77 \times 10^{12}\ \mathrm{m} = 65.3\ \mathrm{au}$. Because $E$ is a small difference of large terms, the greatest distance carries only about two good digits.

(c) $a = (r_p + r_a)/2 = 33.2\ \mathrm{au}$ and $e = (r_a - r_p)/(r_a + r_p) = 0.966$. The third law with $a$ gives $T = 33.2^{3/2} = 191$ years. The comet goes out past the orbit of Neptune, like a comet of the family of Halley (@fig:halley).
:::

::: answer exr:conic-force-law
$F(r) = -L^2/(mpr^2)$: an attraction toward the focus that falls as $1/r^2$, for every value of $e$.
:::

::: solution exr:conic-force-law
On the orbit $u = 1/r = (1 + e\cos\theta)/p$, so $u'' = -e\cos\theta/p$ and $u'' + u = 1/p$. The Binet equation then says $-m f/(L^2u^2) = 1/p$, so
$$ F = -\frac{L^2u^2}{mp} = -\frac{L^2}{mp\,r^2}. $$
The eccentricity drops out. Every conic about a focus, the circle, the ellipse, the parabola and the hyperbola, needs the same inverse square law. With $p = L^2/(GMm^2)$ from @eq:orbit, $F = -GMm/r^2$, which is gravity. Newton's Proposition 11 is this result for the ellipse [@newton1687].
:::

::: answer exr:eccentricity-vector-satellite
(a) $\mathbf{e} = (0.0684, -0.1370)$, so $e = 0.153$, and the periapsis is at $-63.5°$ from the $x$ axis. (b) $p = 7479\ \mathrm{km}$, $r_p = 6486\ \mathrm{km}$ and $r_a = 8831\ \mathrm{km}$. (c) No: the periapsis is only 115 km above the ground.
:::

::: solution exr:eccentricity-vector-satellite
(a) The orbit is in the $xy$ plane, so $\mathbf{L} = m\,h\,\hat{\mathbf{z}}$ with $h = xv_y - yv_x = 7.0 \times 10^6 \times 7800 = 5.46 \times 10^{10}\ \mathrm{m^2/s}$. Then $\mathbf{v} \times \mathbf{L}/m = h\,(v_y, -v_x, 0)$, and $\mathbf{e} = \frac{h}{GM_\oplus}(v_y, -v_x) - (1, 0) = (1.0684 - 1, -0.1370) = (0.0684, -0.1370)$. Its size is $e = 0.153$, and it points at $\arctan(-0.1370/0.0684) = -63.5°$. The eccentricity vector points at the periapsis, so the satellite is 63.5° past its periapsis. Its radial speed $v_x = +1.00\ \mathrm{km/s}$ is outward, which agrees: after the periapsis, $r$ grows.

(b) $p = h^2/GM_\oplus = 7479\ \mathrm{km}$. Then $r_p = p/(1 + e) = 6486\ \mathrm{km}$ and $r_a = p/(1 - e) = 8831\ \mathrm{km}$.

(c) $r_p - R_\oplus = 115\ \mathrm{km}$. The satellite dips into the thick air once per orbit and loses energy there each time. Its orbit decays fast, and it comes down soon.
:::

::: answer exr:hyperbola-turn
(a) $\theta_\infty = \pm 131.8°$. (b) $\delta = 83.6°$. (c) $e = \sqrt2$.
:::

::: solution exr:hyperbola-turn
(a) $r$ goes to infinity where $1 + e\cos\theta = 0$, so $\cos\theta_\infty = -1/e = -0.667$ and $\theta_\infty = \pm 131.8°$. The body comes in along one asymptote and leaves along the other.

(b) Far away, the incoming body is at the angle $-\theta_\infty$ and moves toward the planet, along $-\hat{\mathbf{r}}$ there. The outgoing body is at $+\theta_\infty$ and moves away, along $+\hat{\mathbf{r}}$. The two radial directions are $360° - 2\theta_\infty$ apart, so the velocity turns by $\delta = 180° - (360° - 2\theta_\infty) = 2\theta_\infty - 180°$. Now write $\theta_\infty = 90° + \beta$. Then $\cos\theta_\infty = -\sin\beta = -1/e$, so $\beta = \arcsin(1/e)$ and $\delta = 2\beta = 2\arcsin(1/e)$. For $e = 1.5$, $\delta = 2 \times 41.8° = 83.6°$.

(c) $\delta = 90°$ needs $\arcsin(1/e) = 45°$, so $e = \sqrt2 = 1.414$. A smaller $e$, a slower or a closer flyby, turns the path more.
:::

::: answer exr:spring-orbit
(a) $U_\text{eff} = L^2/(2mr^2) + \tfrac12 kr^2$, which grows without limit at both ends, so each orbit stays between two turning points. (b) $r_c^4 = L^2/(mk)$. (c) $\omega_r = 2\sqrt{k/m}$, twice the angular speed $\sqrt{k/m}$ on the circle. The orbit is a closed ellipse with its centre at $O$.
:::

::: hint exr:spring-orbit
The force $-kr$ has the potential energy $\tfrac12 kr^2$. Add the barrier $L^2/(2mr^2)$ of @eq:effective-potential. For (c), near a minimum the radial motion is that of a mass on a spring with the stiffness $U_\text{eff}''(r_c)$, so $\omega_r^2 = U_\text{eff}''(r_c)/m$. For the shape, write the equation of motion in $x$ and $y$.
:::

::: solution exr:spring-orbit
(a) For each value of $E$ the line $E$ meets the well at two points, as in @fig:exr-spring-orbit, and no energy lets the body go to infinity.

(b) $U_\text{eff}'(r) = -L^2/(mr^3) + kr = 0$ gives $r_c^4 = L^2/(mk)$.

(c) $U_\text{eff}'' = 3L^2/(mr^4) + k$, which is $3k + k = 4k$ at $r_c$. So $\omega_r = \sqrt{4k/m} = 2\sqrt{k/m}$. On the circle, $\dot\theta = L/(mr_c^2) = \sqrt{k/m}$. The radius makes two full oscillations in each turn, so $r$ is least twice and greatest twice per turn. The least values are half a turn apart, as on an ellipse with its centre at $O$, not at a focus. The equations $m\ddot x = -kx$ and $m\ddot y = -ky$ confirm it: $x$ and $y$ oscillate at the same frequency, and the path that they trace together is an ellipse centred at $O$. The force $-k\mathbf{r}$ and the inverse square law are the only central forces for which every bound orbit closes (Bertrand's theorem, 1873).
:::

::: answer exr:circle-through-centre
(a) $r = 2R\cos\theta$. (b) $F(r) = -8L^2R^2/(mr^5)$, an attraction that falls as $1/r^5$. (c) $v = 2LR/(mr^2)$, which grows without limit as $r$ goes to zero.
:::

::: hint exr:circle-through-centre
The angle in a half circle is a right angle (Thales). With $u = \sec\theta/(2R)$ you need $(\sec\theta)'' = 2\sec^3\theta - \sec\theta$. For the speed, use $v^2 = \dot r^2 + r^2\dot\theta^2 = (L/m)^2 (u'^2 + u^2)$.
:::

::: solution exr:circle-through-centre
(a) $OD$ is a diameter of length $2R$, so the angle $OPD$ is a right angle. In the right triangle $OPD$, $OP = OD\cos\theta$, so $r = 2R\cos\theta$.

(b) $u = \sec\theta/(2R)$ and $u'' = (2\sec^3\theta - \sec\theta)/(2R)$. So $u'' + u = \sec^3\theta/R = 8R^2u^3$. The Binet equation for a general force gives $-mF/(L^2u^2) = 8R^2u^3$, so $F = -8L^2R^2u^5/m = -8L^2R^2/(mr^5)$.

(c) $u' = \sec\theta\tan\theta/(2R)$, and $u'^2 + u^2 = \sec^4\theta/(4R^2) = 4R^2u^4$. So $v = (L/m) \times 2Ru^2 = 2LR/(mr^2)$. Near $O$ the speed and the force both grow without limit. No real force does this, so the model fails before the body comes to $O$.
:::

::: answer exr:phobos-mars
(a) $GM = 4.283 \times 10^{13}\ \mathrm{m^3/s^2}$ and $M = 6.418 \times 10^{23}\ \mathrm{kg}$, about 0.107 of the mass of the Earth. (b) $r = 20\,430\ \mathrm{km}$, about 6.0 radii of Mars. (c) Phobos is inside it, at 2.8 radii of Mars. It rises in the west and sets in the east.
:::

::: solution exr:phobos-mars
(a) @eq:kepler-third-circular gives $GM = 4\pi^2a^3/T^2 = 4\pi^2 (9.379 \times 10^6\ \mathrm{m})^3/(27\,576\ \mathrm{s})^2 = 4.283 \times 10^{13}\ \mathrm{m^3/s^2}$. Divide by $G = \const[4]{G}$ to get $M = 6.418 \times 10^{23}\ \mathrm{kg}$.

(b) A moon that stays above one point goes around once in each turn of Mars, $T = 88\,643\ \mathrm{s}$. Then $r = (GMT^2/4\pi^2)^{1/3} = 2.043 \times 10^7\ \mathrm{m} = 20\,430\ \mathrm{km}$. The radius of Mars is $3396\ \mathrm{km}$, so this is 6.0 radii of Mars.

(c) Phobos is at $9379\ \mathrm{km}$, 2.8 radii of Mars, well inside that orbit. So it goes around faster than Mars turns, and it overtakes the ground below it. Seen from Mars it rises in the west and sets in the east, against the motion of the Sun and the stars. It goes around the sky once in $1/(1/27\,576 - 1/88\,643)\ \mathrm{s} = 40\,040\ \mathrm{s}$, about 11 hours.
:::

::: answer exr:binary-speeds
(a) $a_1 = 4.40 \times 10^6\ \mathrm{km}$, $a_2 = 6.60 \times 10^6\ \mathrm{km}$ and $a = 1.100 \times 10^7\ \mathrm{km} = 0.0735\ \mathrm{au}$. (b) $3.32$ masses of the Sun. (c) Star 1 has 1.99 and star 2 has 1.33 masses of the Sun. Star 1, the slower one, is the heavier.
:::

::: solution exr:binary-speeds
(a) Each star goes around its circle once in $T = 4.00\ \mathrm{d} = 345\,600\ \mathrm{s}$, so $a_1 = v_1T/(2\pi) = 4.40 \times 10^9\ \mathrm{m}$ and $a_2 = v_2T/(2\pi) = 6.60 \times 10^9\ \mathrm{m}$. The stars are on opposite sides of $C$, so the distance between them is $a = a_1 + a_2 = 1.100 \times 10^{10}\ \mathrm{m}$.

(b) @eq:kepler-third-law gives $G(m_1 + m_2) = 4\pi^2a^3/T^2 = 4.40 \times 10^{20}\ \mathrm{m^3/s^2}$. Divide by $GM_\odot = \const[4]{GM_sun}$: the total mass is $3.32\,M_\odot$.

(c) The centre of mass gives $m_1a_1 = m_2a_2$, so $m_1/m_2 = a_2/a_1 = v_2/v_1 = 1.5$. Then $m_1 = 3.32\,M_\odot \times 1.5/2.5 = 1.99\,M_\odot$ and $m_2 = 1.33\,M_\odot$. The heavier star moves on the smaller circle, at the lower speed.
:::

::: answer exr:reboost
(a) $\Delta v_1 = 0.563\ \mathrm{m/s}$ and $\Delta v_2 = 0.563\ \mathrm{m/s}$, together $1.13\ \mathrm{m/s}$, half an orbit apart (46.5 min). (b) $v\,\delta r/(4r) = 0.564\ \mathrm{m/s}$ for each burn, $1.13\ \mathrm{m/s}$ in total: $0.56\ \mathrm{m/s}$ for each kilometre, as the rule says.
:::

::: solution exr:reboost
(a) With $r_1 = 6795\ \mathrm{km}$, $r_2 = 6797\ \mathrm{km}$ and $GM_\oplus = \const[4]{GM_E}$, the circular speed is $v = 7659\ \mathrm{m/s}$. @eq:hohmann gives $\Delta v_1 = 0.563\ \mathrm{m/s}$ and $\Delta v_2 = 0.563\ \mathrm{m/s}$, so the sum is $1.13\ \mathrm{m/s}$. The two burns are half a period of the transfer ellipse apart, $46.5\ \mathrm{min}$. The two burns differ only in the fifth digit, because the two circles are nearly the same.

(b) Put $r_2 = r + \delta r$ and $r_1 = r$. Then $2r_2/(r_1 + r_2) = (2r + 2\delta r)/(2r + \delta r) \approx 1 + \delta r/(2r)$, and its square root is about $1 + \delta r/(4r)$. So $\Delta v_1 \approx v\,\delta r/(4r)$. The second burn gives the same to first order. Each burn is $7659\ \mathrm{m/s} \times 2\ \mathrm{km}/(4 \times 6795\ \mathrm{km}) = 0.564\ \mathrm{m/s}$, and the sum $v\,\delta r/(2r)$ is $1.13\ \mathrm{m/s}$. That is $0.56\ \mathrm{m/s}$ for each kilometre of rise, the rule of @sec:iss.
:::

::: answer exr:drag-speeds-up
(a) $\mathrm{d}r/\mathrm{d}t = -2Fr/(mv)$. (b) $\mathrm{d}v/\mathrm{d}t = F/m$. (c) Gravity has the part $2F$ along the motion on the spiral, twice the drag. (d) $F/m = 3.9 \times 10^{-7}\ \mathrm{m/s^2}$, about $4.0 \times 10^{-8}$ of $g$, and the speed grows by $0.034\ \mathrm{m/s}$ a day.
:::

::: hint exr:drag-speeds-up
(a) Differentiate $E = -GMm/(2r)$ with respect to $t$ and set the result equal to $-Fv$. Use $GM = v^2r$ on the circle. (b) Differentiate $v = \sqrt{GM/r}$. (c) On the spiral the velocity points a little inward, at the small angle $\lvert\dot r\rvert/v$ to the circle.
:::

::: solution exr:drag-speeds-up
(a) $\mathrm{d}E/\mathrm{d}t = (GMm/2r^2)\,\dot r = -Fv$. With $GM = v^2r$ this gives $\dot r = -2Fr/(mv)$. The orbit shrinks.

(b) $v = \sqrt{GM/r}$, so $\dot v = -(v/2r)\,\dot r = -(v/2r)(-2Fr/(mv)) = F/m$. The speed grows at the rate at which the drag by itself would slow the body. The kinetic energy grows by $Fv$ each second while the potential energy falls by $2Fv$, so the total falls by $Fv$, the power of the drag.

(c) The velocity points inward from the circle at the small angle $\gamma = \lvert\dot r\rvert/v = 2Fr/(mv^2)$. Gravity, of size $mv^2/r$, points to the centre, so its part along the velocity is $(mv^2/r)\gamma = 2F$, forward. The net force along the motion is $2F - F = F$, forward. Gravity does work on the body as it spirals inward, and the drag takes only half of that work.

(d) At $r = 6795\ \mathrm{km}$ the speed is $v = 7659\ \mathrm{m/s}$, and $\lvert\dot r\rvert = 60\ \mathrm{m}/86\,400\ \mathrm{s} = 6.9 \times 10^{-4}\ \mathrm{m/s}$. From (a), $F/m = \lvert\dot r\rvert v/(2r) = 3.9 \times 10^{-7}\ \mathrm{m/s^2}$. In one day the speed grows by $3.9 \times 10^{-7}\ \mathrm{m/s^2} \times 86\,400\ \mathrm{s} = 0.034\ \mathrm{m/s}$.
:::

::: answer exr:mars-lab-speeds
(a) $r_p = 1.381\,38\ \mathrm{au}$ and $r_a = 1.666\,00\ \mathrm{au}$. (b) $v_p = 26.50\ \mathrm{km/s}$ and $v_a = 21.97\ \mathrm{km/s}$. (c) $v_p/v_a = 1.2060 = r_a/r_p$. (d) About $1\ \mathrm{m/s}$.
:::

::: solution exr:mars-lab-speeds
(a) $r_p = a(1 - e) = 1.381\,38\ \mathrm{au}$ and $r_a = a(1 + e) = 1.666\,00\ \mathrm{au}$.

(b) With $GM_\odot = \const[6]{GM_sun}$ and $1\ \mathrm{au} = \const[7]{au}$, @eq:vis-viva gives $v_p = 26.50\ \mathrm{km/s}$ and $v_a = 21.97\ \mathrm{km/s}$.

(c) The ratio of the speeds is $1.2060$, and $r_a/r_p = (1 + e)/(1 - e) = 1.2060$. At both points the velocity is at right angles to the radius, so the law of areas gives $r_pv_p = r_av_a$, as @eq:apsides says.

(d) At the perihelion $v_p^2 = (GM/a)(1 + e)/(1 - e)$, so $\delta v_p/v_p = \delta e/(1 - e^2)$. With $\delta e = 0.000\,04$ this is $4 \times 10^{-5}$ of $v_p$, about $1.1\ \mathrm{m/s}$. The uncertainty of $a$, 1 part in a million, adds only $0.02\ \mathrm{m/s}$.
:::

::: answer exr:pendulum-lab-areas
(a) The rate is $\tfrac12(x\dot y - y\dot x) = \tfrac12 AB\omega$, and a tenth of the period $2\pi/\omega$ sweeps $\pi AB/10$. (b) With the fitted sizes the model gives $12.42$, $24.83$, $13.86$ and $46.04\ \mathrm{cm^2}$. All four measured areas agree within one standard deviation and within 1 percent. (c) $9.1$, $6.1$, $14.5$ and $11.3\ \mathrm{cm}$.
:::

::: solution exr:pendulum-lab-areas
(a) The area swept about $O$ in a short time $\mathrm{d}t$ is half the cross product of $\mathbf{r}$ and $\mathrm{d}\mathbf{r}$, so the rate is $\tfrac12(x\dot y - y\dot x)$. With $\dot x = -A\omega\sin\omega t$ and $\dot y = B\omega\cos\omega t$ this is $\tfrac12 AB\omega(\cos^2\omega t + \sin^2\omega t) = \tfrac12 AB\omega$, a constant. A tenth of the period, $2\pi/(10\omega)$, sweeps $\tfrac12 AB\omega \times 2\pi/(10\omega) = \pi AB/10$.

(b) With the fitted sizes of the table, the predicted areas are $12.42$, $24.83$, $13.86$ and $46.04\ \mathrm{cm^2}$. The record gives $12.38 \pm 0.57$, $24.81 \pm 0.47$, $13.99 \pm 0.57$ and $46.24 \pm 1.09\ \mathrm{cm^2}$. Each differs from its prediction by less than one standard deviation and by less than 1 percent. The planned sizes give $12.57$, $25.13$, $14.14$ and $47.12\ \mathrm{cm^2}$, 1.2 to 2.3 percent too much. A launch by hand does not give the planned loop exactly. So always use the $A$ and $B$ of the fit in step 2.

(c) A focus is at the distance $\sqrt{A^2 - B^2}$ from the centre: $\sqrt{9.96^2 - 3.97^2}\ \mathrm{cm} = 9.1\ \mathrm{cm}$, then $6.1\ \mathrm{cm}$, $14.5\ \mathrm{cm}$ and $11.3\ \mathrm{cm}$. The record has the centre within 2 mm of the rest point, so the data rule out a focus by a factor of 30 or more.
:::
