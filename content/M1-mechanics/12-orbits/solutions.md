---
title: Solutions
---

## Check yourself

::: answer chk:keplers-laws
1. $a = (r_p + r_a)/2 = 10\,000\ \mathrm{km}$ and $e = (r_a - r_p)/(r_a + r_p) = 0.3$. Then $b = a\sqrt{1 - e^2} = 9539\ \mathrm{km}$ and $p = a(1 - e^2) = 9100\ \mathrm{km}$.
2. $T = a^{3/2}$ in years when $a$ is in astronomical units: $17.9^{3/2} = 75.7$ years. The measured mean period is close to 76 years.
3. By @eq:kepler-third-circular, $T^2/a^3 = 4\pi^2/(GM)$, so $M$ is inversely proportional to $T^2/a^3$. The star has one quarter of the mass of the Sun.
4. A circle with the Sun moved off its centre by the right amount gets every effect of first order in $e$ right, as the unequal speeds and the unequal distances. The ellipse differs from that circle only at the order $e^2 \approx 0.009$, by its flattening. Turned into directions seen from the Earth, effects of this order are a few minutes of arc: too small for data good to 10 minutes, but larger than the errors of Tycho's data.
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
