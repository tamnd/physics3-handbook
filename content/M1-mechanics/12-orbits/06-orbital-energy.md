---
title: Orbital energy
---

Suppose that you must send a satellite from one orbit to another, and each kilogram of fuel counts. You do not want the whole curve. You want to know how fast the satellite moves now, how fast it must move after the burn, and what the difference costs. For this you need only the energy. One number, the semi-major axis, fixes the energy of an orbit, and the energy gives the speed at each point. From that one result come the speed needed to escape, and the cheapest way to move between two orbits. An odd rule comes from it too: to catch up, slow down.

## Energy and the size of the orbit {#sec:energy-size}

In Section 12.3 the turning points of a bound orbit are the two roots of the quadratic @eq:turning-points. The sum of the roots of $Er^2 + GMm\,r - L^2/(2m) = 0$ is $-GMm/E$. The roots are $r_p$ and $r_a$, and $r_p + r_a = 2a$.

::: derivation der:orbit-energy-axis (The energy fixes the semi-major axis)
From the sum of the roots, $2a = r_p + r_a = -GMm/E$, so
$$ E = -\frac{GMm}{2a}. $$ {#eq:orbit-energy-axis}
:::

Again only $a$ enters, not the eccentricity and not the angular momentum. All the ellipses with the same $a$ have the same energy, as they have the same period by @eq:kepler-third-law. For a circle, $a = r_0$, and @eq:orbit-energy-axis gives the energy $-GMm/(2r_0)$ of Section 12.3. In a system of two bodies, $GMm$ is $Gm_1m_2$ and the energy is that of the motion about the barycentre.

Now put @eq:orbit-energy-axis into the energy $\tfrac12 mv^2 - GMm/r$ of @eq:orbit-energy and solve for the speed.

::: derivation der:vis-viva (The vis-viva equation)
Set $\tfrac12 mv^2 - GMm/r = -GMm/(2a)$. Divide by $\tfrac12 m$:
$$ v^2 = GM\left( \frac{2}{r} - \frac{1}{a} \right). $$ {#eq:vis-viva}
:::

This is the **vis-viva equation**. Its name is Latin for "living force", the old name of $mv^2$. It gives the speed at each distance $r$ of an orbit from $a$ only. @fig:same-a-orbits shows three orbits with the same $a$ and the one curve of speed that they share. On a circle, $r = a$ and it gives $v^2 = GM/a$, the circular speed. At the periapsis and the apoapsis it gives the two extreme speeds. Comet Halley has $q = 0.575\ \mathrm{au}$ and $a = 17.93\ \mathrm{au}$. @eq:vis-viva gives $55.1\ \mathrm{km/s}$ at the perihelion and $0.90\ \mathrm{km/s}$ at the aphelion. The ratio of the two speeds is $61$, the ratio of the distances, as the law of areas requires.

::: figure fig:same-a-orbits {fig=m1-12-same-a-orbits width=1.0 alt="Two panels. Left: a circle and two ellipses, e = 0.5 and e = 0.8, all with the same semi-major axis and one focus F; the more eccentric ellipse reaches closer to F and farther from it. Right: one falling curve of speed against distance, v over v_c against r over a. Dots on it mark where each orbit is nearest and farthest: the circle at the single point 1, 1, the ellipse e = 0.5 between 0.5 and 1.5, and e = 0.8 between 0.2 and 1.8."}
Three orbits with the same semi-major axis $a$ about one focus $F$. (a) The circle $e = 0$ and the ellipses $e = 0.5$ and $e = 0.8$ have the same energy $-GMm/(2a)$ and the same period. (b) @eq:vis-viva gives one curve of the speed $v$ against the distance $r$ for all three, with $v_c = \sqrt{GM/a}$. Each orbit uses the part of the curve between its $r_p$ and its $r_a$ (dots). The more eccentric orbit goes faster at its periapsis and slower at its apoapsis.
:::

Before you use these formulas, check their units. A formula of physics that has the wrong units is wrong, whatever its numbers.

::: derivation der:orbit-units (The units of the orbit formulas)
From $F = Gm_1m_2/r^2$, the constant $G$ has the unit $\mathrm{N\,m^2/kg^2} = \mathrm{m^3\,kg^{-1}\,s^{-2}}$. So $GM$ has the unit $\mathrm{m^3/s^2}$. Then $a^3/(GM)$ has the unit $\mathrm{s^2}$, the square of a time, as in @eq:kepler-third-law. And $GM/r$ has the unit $\mathrm{m^2/s^2}$, the square of a speed, as in @eq:circular-speed and @eq:vis-viva.
:::

::: lean der:orbit-units
Lean checks this derivation with the dimensions length L, mass M and time T of Physlib. A force times an area over the square of a mass, $(\mathrm{M\,L\,T^{-2}})\,\mathrm{L^2}/\mathrm{M^2}$, has the dimension $\mathrm{L^3\,M^{-1}\,T^{-2}}$ of $G$. Times a mass, this is $\mathrm{L^3\,T^{-2}}$, the dimension of $GM$. A length cubed over that is $\mathrm{T^2}$, and $\mathrm{L^3\,T^{-2}}$ over a length is $(\mathrm{L/T})^2$. Lean works with dimensions, not with SI units, so the names $\mathrm{N}$, $\mathrm{m}$, $\mathrm{kg}$ and $\mathrm{s}$ are not in its statement.
:::

## Escape {#sec:escape}

In Section 12.3 an orbit with $E < 0$ is bound, and an orbit with $E \ge 0$ goes out to infinity. With $E = \tfrac12 mv^2 - GMm/r$, the condition $E \ge 0$ is $v^2 \ge 2GM/r$. This is the escape speed $v_\text{esc} = \sqrt{2GM/r}$ of @der:escape-speed in Chapter 11. It holds for every direction of launch, as long as the path does not hit the body, and the effective potential shows why.

::: derivation der:orbit-escape-energy (An orbit with zero or positive energy escapes)
Take $E \ge 0$ and $L \ne 0$. By @eq:effective-potential, $U_\text{eff}(r) < 0$ for all $r > L^2/(2GMm^2)$. There $\tfrac12 m\dot r^2 = E - U_\text{eff}(r) > 0$, so $\dot r$ is never zero. A body that moves outward beyond this distance never turns back, and $r$ grows without limit. By @eq:eccentricity-energy, $E \ge 0$ gives $e \ge 1$: the orbit is a parabola or a hyperbola. On a circle of radius $r$, @eq:circular-speed gives $v_c^2 = GM/r$, so
$$ v_\text{esc} = \sqrt2\,v_c. $$ {#eq:escape-circular}
:::

So escape is a matter of energy, not of aim. At the surface of the Earth the escape speed is $11.18\ \mathrm{km/s}$. The International Space Station moves at $7.66\ \mathrm{km/s}$ at $r = 6795\ \mathrm{km}$, where the escape speed is $10.83\ \mathrm{km/s}$. A craft that leaves the station needs only $3.17\ \mathrm{km/s}$ more, along its motion. In speed, once you are in orbit you have most of the way to escape behind you.

Around the Sun the same rule holds. At $1\ \mathrm{au}$ the escape speed from the Sun is $42.1\ \mathrm{km/s}$, and the Earth already moves at $29.8\ \mathrm{km/s}$. A probe that leaves the Earth along the motion of the Earth needs only $12.3\ \mathrm{km/s}$ more, relative to the Earth and far from it, to leave the Solar System. @fig:escape-speeds draws both cases.

::: figure fig:escape-speeds {fig=m1-12-escape-speeds width=1.0 alt="Two graphs of speed against distance from the centre, each with two falling curves: the circular speed v_c and, higher by a factor root 2, the escape speed. Left, around the Earth: a shaded band for the Earth, and at the space station, close outside it, dots at 7.66 and 10.83 km/s with an arrow of 3.17 km/s between them. Right, around the Sun: at the Earth, 1 au, dots at 29.8 and 42.1 km/s with an arrow of 12.3 km/s between them."}
The circular speed $v_c$ and the escape speed $v_\text{esc} = \sqrt2\,v_c$ (coloured) against the distance $r$ from the centre. (a) Around the Earth (shaded). The space station moves at $7.66\ \mathrm{km/s}$ and needs only $3.17\ \mathrm{km/s}$ more to escape. (b) Around the Sun. The Earth moves at $29.8\ \mathrm{km/s}$, and a probe that leaves along this motion needs $12.3\ \mathrm{km/s}$ more.
:::

## The Hohmann transfer {#sec:hohmann}

A satellite on a circle of radius $r_1$ must move to a circle of radius $r_2 > r_1$ around the same body. Its engine can change its speed in short burns. What is the cheapest way, with the least total change of speed? In 1925 Walter Hohmann proposed the answer for most cases [@hohmann1960]. Use an ellipse that touches the inner circle at its periapsis and the outer circle at its apoapsis, as in @fig:hohmann-transfer. This is the **Hohmann transfer**.

::: figure fig:hohmann-transfer {fig=m1-12-hohmann-transfer width=0.6 interactive=hohmann-transfer alt="A dot at the centre with two circles around it, a small one and one two and a half times as large. A coloured half ellipse goes from the point P on the right of the small circle, over the top, to the point A on the left of the large circle; the other half of the ellipse is dashed. A short arrow at P points up, along the motion, and a shorter arrow at A points down, also along the motion."}
A Hohmann transfer from a circle of radius $r_1$ to a circle of radius $r_2 = 2.5\,r_1$. A burn $\Delta v_1$ along the motion at $P$ puts the craft on the transfer ellipse (coloured), with the periapsis $P$ and the apoapsis $A$. Half an orbit later, a second burn $\Delta v_2$ at $A$ makes the orbit a circle again. On the web page you set $r_2/r_1$; the ellipse, the two burns and the time of flight change with it.
:::

The transfer ellipse has $r_p = r_1$ and $r_a = r_2$, so its semi-major axis is $a_t = (r_1 + r_2)/2$. The vis-viva equation gives its speeds at $P$ and $A$. On the two circles the speeds are $\sqrt{GM/r_1}$ and $\sqrt{GM/r_2}$. Each burn makes up a difference:
$$ \Delta v_1 = \sqrt{\frac{GM}{r_1}}\left( \sqrt{\frac{2r_2}{r_1 + r_2}} - 1 \right), \qquad \Delta v_2 = \sqrt{\frac{GM}{r_2}}\left( 1 - \sqrt{\frac{2r_1}{r_1 + r_2}} \right). $$ {#eq:hohmann}
Both burns are along the motion. The flight takes half the period of the ellipse, $t = \pi\sqrt{a_t^3/(GM)}$.

::: example ex:hohmann-geo (From a low orbit to the geostationary orbit)
A satellite is on a circle 300 km above the ground, at $r_1 = 6678\ \mathrm{km}$. It must reach the geostationary orbit of Section 12.7, at $r_2 = 42\,164\ \mathrm{km}$. Find the two burns and the time of flight. Use $GM_\oplus = \const[4]{GM_E}$.

The circular speeds are $7.726\ \mathrm{km/s}$ and $3.075\ \mathrm{km/s}$. The transfer ellipse has $a_t = 24\,421\ \mathrm{km}$. @eq:vis-viva gives its speeds:
$$ v_P = \sqrt{GM_\oplus\left( \frac{2}{r_1} - \frac{1}{a_t} \right)}, \qquad v_A = \sqrt{GM_\oplus\left( \frac{2}{r_2} - \frac{1}{a_t} \right)}, $$
which are $10.152\ \mathrm{km/s}$ and $1.608\ \mathrm{km/s}$. So $\Delta v_1 = 2.426\ \mathrm{km/s}$, $\Delta v_2 = 1.467\ \mathrm{km/s}$, and the total is $3.893\ \mathrm{km/s}$. The flight takes $\pi\sqrt{a_t^3/(GM_\oplus)} = 18\,990\ \mathrm{s}$, 5.3 hours. @fig:hohmann-geo draws the flight to scale.

At $A$ the craft is slowest, and still the second burn is the smaller one, because the circular speed is small there too. A real launch to the geostationary orbit also turns the plane of the orbit to the equator, and this costs more.
:::

::: figure fig:hohmann-geo {fig=m1-12-hohmann-geo width=0.5 alt="The Earth to scale at the centre, with a circle close outside it for the low orbit 300 km up and a large circle, more than six times as wide, for the geostationary orbit. A half ellipse in colour goes from the right side of the low orbit, over the top, to the left side of the large circle. An arrow along the orbit at the start of the half ellipse is the first burn, Delta v_1, and a shorter arrow at its end is the second burn, Delta v_2."}
The transfer of @ex:hohmann-geo to scale, from a run of the program sims/M1/hohmann. The craft goes once around the low orbit and makes the first burn of $2.426\ \mathrm{km/s}$. It coasts for $18\,990\ \mathrm{s}$ along the half ellipse, and it makes the second burn of $1.467\ \mathrm{km/s}$ at $42\,164\ \mathrm{km}$. The lengths of the arrows are in proportion to the burns.
:::

Two such burns also take a probe from the Earth to Mars. Now the Sun is the centre, and the circles have the radius $1\ \mathrm{au}$ and $1.524\ \mathrm{au}$. @eq:hohmann gives $\Delta v_1 = 2.95\ \mathrm{km/s}$ and $\Delta v_2 = 2.65\ \mathrm{km/s}$, relative to the circular speeds around the Sun. The flight takes 259 days. Mars must be at the end of the ellipse when the probe gets there. In 259 days Mars moves through $136^\circ$ of its orbit, so at the launch it must be $44^\circ$ ahead of the Earth. That happens once in each synodic period of 780 days. This is why missions to Mars leave in windows about 26 months apart.

## To catch up, slow down {#sec:catch-up}

Go back to your answers to the Predict box of the opening. A satellite on a circle of radius $r$ fires its engine forward and gains a small speed $\delta v$. By @eq:vis-viva its new orbit has a larger $a$. The point of the burn is the periapsis of the new ellipse. Half an orbit later the satellite is at the apoapsis, about $4r\,\delta v/v$ higher than before, and slower than before by about $3\,\delta v$. Its period is longer too. So a satellite that speeds up to catch a craft ahead of it on the same circle ends up higher, slower and farther behind.

To catch up, do the opposite and burn backward. The new orbit is smaller, with a shorter period. After a whole number of turns the satellite is back at the point of the burn, ahead of where it would have been. There it burns forward by the same amount and is back on the circle. @fig:catch-up shows one turn of such a phasing orbit.

::: figure fig:catch-up {fig=m1-12-catch-up width=0.55 alt="A circle, the common orbit, with a dot A on its right side and a dot B a little farther along it, counterclockwise. A coloured ellipse touches the circle at A from inside and dips below it on the left. A short arrow at A points backward, against the motion. A small mark on the left shows the dip of the ellipse below the circle."}
Catching up on a circular orbit. The target $B$ is ahead of the chaser $A$ on the same circle. $A$ burns backward and drops onto the smaller ellipse (coloured), with the apoapsis at the point of the burn. Its period is shorter, so after one turn it meets $B$ there. The depth of the ellipse is drawn 100 times too large.
:::

::: example ex:catch-up (Closing a gap of 50 km)
A cargo craft is on the circular orbit $r = 6778\ \mathrm{km}$, $50\ \mathrm{km}$ behind a space station on the same orbit. It must meet the station after one turn. Find the burn.

The circular speed is $v = \sqrt{GM_\oplus/r} = 7.669\ \mathrm{km/s}$, and the period is $T = 5553.5\ \mathrm{s}$. The station covers 50 km in $6.52\ \mathrm{s}$, so the phasing orbit must have the period $T' = T - 6.52\ \mathrm{s}$. By @eq:kepler-third-law, $a \propto T^{2/3}$, so
$$ a' = r\left( \frac{T'}{T} \right)^{2/3}, $$
which is $5.31\ \mathrm{km}$ less than $r$. With @eq:vis-viva at the point of the burn, the speed there is $v' = \sqrt{GM_\oplus(2/r - 1/a')}$, $3.0\ \mathrm{m/s}$ less than $v$. So the craft burns backward by $3.0\ \mathrm{m/s}$, dips $10.6\ \mathrm{km}$ below the circle half a turn later, and meets the station after one turn. There it burns forward by $3.0\ \mathrm{m/s}$.
:::

::: check chk:orbital-energy
1. Two satellites have the same $a$. One is on a circle, the other on an ellipse with $e = 0.5$. Which has more energy? Which has the longer period?
2. A body is at $r = a$ on an ellipse. Show that its speed there is the circular speed at $r = a$, whatever $e$ is.
3. Find the escape speed from the surface of the Moon, with $GM = 4.905 \times 10^{12}\ \mathrm{m^3/s^2}$ and $R = 1737\ \mathrm{km}$.
4. A Hohmann transfer goes inward, from $r_2$ to $r_1 < r_2$. Are the two burns forward or backward?
:::
