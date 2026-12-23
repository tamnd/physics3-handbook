---
title: The galaxy turns
---

The planets go around the Sun, held by its pull. The stars of the disk feel the pull of the whole galaxy, mostly toward its centre. If they stood still, they would fall in. So the Sun, too, must go around the centre, and fast. How can we measure the speed of the Sun, when everything we could measure it against moves with it?

## The speed of the Sun

The radio source Sgr A* marks the centre of the galaxy, and @sec:mwy-centre shows why. Far quasars, at the edge of the visible universe, show no motion on the sky at all. Against them, Sgr A* drifts along the plane of the galaxy by $6.411\ \mathrm{mas}$ each year [@reid2020]. Sgr A* itself sits still at the centre, so this drift is the motion of the Sun, seen in reverse. By @eq:dst-tangential, at the distance of $\qty{8.15}{kpc}$ that Reid and Brunthaler used, the drift is a speed of
$$ v = 4.74\,\mu d = 4.74 \times 0.006411 \times 8150 = \qty{247.7}{km/s} , $$
with $\mu$ in arcseconds a year and $d$ in parsecs.

The Sun also moves a little against the stars around it, by about $\qty{12}{km/s}$ in the direction of the turn [@schoenrich2010]. Take that away, and the stars near the Sun go around the centre at about $\qty{235}{km/s}$. This is the circular speed $v_0$ at the radius of the Sun.

Gaia found the same speed in a second way. A body that moves on a circle at the speed $v$ has the acceleration $v^2/R$ toward the centre. Over nearly three years Gaia saw the far quasars shift in a pattern that the acceleration of the solar system makes. The acceleration is $\qty{2.32e-10}{m/s^2}$, toward a point close to the centre of the galaxy [@gaia2021]. With $R_0 = \qty{8.2}{kpc} = \qty{2.53e20}{m}$,
$$ v = \sqrt{a R_0} = \sqrt{\qty{2.32e-10}{m/s^2} \times \qty{2.53e20}{m}} = \qty{242}{km/s} , $$
close to the first value. Other methods give values from 229 to $\qty{238}{km/s}$ [@eilers2019; @blandhawthorn2016]. We take $v_0 = \qty{230}{km/s}$ at $R_0 = \qty{8.2}{kpc}$ in this chapter, close to the curve of @fig:mwy-rotation-curve below.

::: example ex:mwy-sun-orbit (The year of the galaxy)
How long does the Sun take to go once around the centre?

The orbit is a circle of radius $R_0 = \qty{8.2}{kpc} = \qty{2.53e17}{km}$. At $v_0 = \qty{230}{km/s}$,
$$ T = \frac{2\pi R_0}{v_0} = \frac{2\pi \times \qty{2.53e17}{km}}{\qty{230}{km/s}} = \qty{6.9e15}{s} = \qty{2.2e8}{yr} . $$
In the 4.6 billion years since it formed, the Sun has gone around about 21 times.
:::

@fig:mwy-orbit shows the galaxy from above, with the orbit of the Sun.

::: figure fig:mwy-orbit {fig=a1-10-orbit width=1 interactive=mwy-galaxy}
A sketch of the galaxy from above, to scale: the bar, four spiral arms and a short arm near the Sun. The arms are drawn as simple spirals, not as a map. The disk turns clockwise in this view, and the Sun goes around once in about 220 million years. In the moving version you run the clock and follow a star at another radius, and the stars of one arm wind up as the disk turns.
:::

## A wheel or a whirlpool?

Does the whole disk turn at one rate, like a wheel? Then the speed would grow in proportion to $R$, and a star at twice the radius of the Sun would go twice as fast. Or does it turn like the planets around the Sun, with most of the mass at the centre? Then by @eq:circular-speed the speed would fall as $1/\sqrt{R}$. To tell, we need the speed of the disk at other radii. But the dust hides the stars of the disk beyond a few kiloparsecs. We need something that shines through dust and shows its speed. The gas of the disk does both.

## The 21 cm line

Most of the gas between the stars is hydrogen, and most of its atoms are in their lowest state. The electron and the proton each spin, and each is a tiny magnet. Their spins point either the same way or opposite ways, and the state with the spins the same way has a little more energy, $\qty{5.87e-6}{eV}$. When an atom flips from one to the other, it sends out a photon of that energy, at the frequency $\qty{1420.406}{MHz}$ and the wavelength $\qty{21.1}{cm}$ [@gould1994]. This is the **21 cm line** of hydrogen. @fig:mwy-21cm shows the flip.

One atom flips by itself only about once in 11 million years [@gould1994]. But a line of sight across the disk passes so many atoms that the line is strong. Hendrik van de Hulst predicted it in 1944 [@vandehulst1945]. Harold Ewen and Edward Purcell first saw it on 25 March 1951 [@ewen1951; @camras2021]. Lex Muller and Jan Oort saw it in the Netherlands a few weeks later [@muller1951]. Radio waves of 21 cm pass through the dust as if it were not there, so the line comes to us from the whole disk.

::: figure fig:mwy-21cm {fig=a1-10-21cm width=1}
(a) The spin flip of hydrogen, not to scale. With the spins of the electron and the proton the same way, the atom has a little more energy than with them opposite. The flip sends out a photon of $\qty{21}{cm}$. (b) A model spectrum of the line toward $l = \qty{30}{°}$, for gas that follows a flat rotation curve, with more gas in the arms. The peaks come from the arms on the line of sight and from the tangent point. The line ends near $v_\mathrm{t}$.
:::

The gas moves, so the line is shifted by @eq:spc-radial-velocity. A radio telescope pointed along the plane gets the line from all the gas on the line of sight, each cloud at its own radial velocity. The model spectrum of @fig:mwy-21cm(b) has several peaks. Some come from the arms that the line of sight crosses, where the gas is dense. The last comes from near the tangent point, where much gas shares nearly the same velocity.

## The tangent points

Which peak belongs to which radius? @fig:mwy-tangent shows the geometry. We look along the plane at the galactic longitude $l$, the angle from the direction of the centre. The gas at the radius $R$ moves on a circle at $v_\mathrm{c}(R)$. We take the speeds relative to the stars around the Sun, which go around at $v_0$.

::: figure fig:mwy-tangent {fig=a1-10-tangent width=0.8}
The geometry of the tangent point, to scale for $l = \qty{30}{°}$. The line of sight from the Sun S passes the point P at the radius $R$, where the gas moves at right angles to CP, at the angle $\alpha$ to the line of sight. At the tangent point T, at $R = R_0 \sin l$, the gas moves along the line of sight, and its radial velocity is the largest on that line.
:::

::: derivation der:mwy-radial-velocity (The radial velocity of the gas)
Let the line of sight at longitude $l$ meet the circle of radius $R$ at the point P. The velocity of the gas at P is at right angles to the radius CP, and the velocity of the Sun at right angles to the radius CS. Call $\alpha$ the angle between the line of sight and the velocity at P. The part of $v_\mathrm{c}(R)$ along the line of sight is $v_\mathrm{c}(R)\cos\alpha$, and that of the Sun is $v_0 \sin l$. The distance of C from the line of sight is $R_0 \sin l$, and also $R \cos\alpha$, so $\cos\alpha = R_0 \sin l / R$. The radial velocity is the difference:
$$ v_\mathrm{r} = v_\mathrm{c}(R)\,\frac{R_0 \sin l}{R} - v_0 \sin l = R_0 \sin l \left( \frac{v_\mathrm{c}(R)}{R} - \frac{v_0}{R_0} \right) . $$ {#eq:mwy-radial-velocity}
:::

For $l$ between $0°$ and $90°$, the line of sight passes inside the orbit of the Sun. The inner gas goes around in less time, so $v_\mathrm{c}/R$ grows inward and $v_\mathrm{r}$ is largest where $R$ is smallest. That is the tangent point, where the line of sight just touches a circle, at $R = R_0 \sin l$. There the gas moves straight along the line of sight, and @eq:mwy-radial-velocity gives
$$ v_\mathrm{c}(R_0 \sin l) = v_\mathrm{t} + v_0 \sin l , $$ {#eq:mwy-tangent}
where $v_\mathrm{t}$ is the largest radial velocity in the spectrum, at the high edge of the line. Each longitude gives one point of the curve. The same holds between $270°$ and $360°$, with the signs turned over.

::: example ex:mwy-tangent (One point of the curve)
Toward $l = 30°$, the 21 cm line ends at $v_\mathrm{t} = \qty{112}{km/s}$ [@mccluregriffiths2016]. Find the radius of the tangent point and the circular speed there.

The tangent point is at $R = R_0 \sin l = \qty{8.2}{kpc} \times 0.5 = \qty{4.1}{kpc}$. By @eq:mwy-tangent,
$$ v_\mathrm{c} = \qty{112}{km/s} + \qty{230}{km/s} \times 0.5 = \qty{227}{km/s} . $$
At half the radius of the Sun, the gas goes around at nearly the same speed as the Sun.
:::

## The rotation curve

The speed against the radius is the **rotation curve**. @fig:mwy-rotation-curve shows it. Inside the orbit of the Sun it comes from the tangent points, and outside it from the motions of about 23 000 red giants that Gaia and the APOGEE survey measured [@eilers2019]. Neither guess was right. From 5 kpc to 25 kpc the speed falls only from about 230 to about $\qty{200}{km/s}$, by $\qty{1.7}{km/s}$ for each kiloparsec [@eilers2019]. The curve is nearly flat.

::: figure fig:mwy-rotation-curve {fig=a1-10-rotation-curve width=1}
The rotation curve of the Milky Way. Grey dots: the circular speed at the tangent points of the 21 cm line, from $l = \qty{19}{°}$ to $\qty{67}{°}$ [@mccluregriffiths2016], with $R_0 = \qty{8.2}{kpc}$ and $v_0 = \qty{230}{km/s}$. Black dots: the speeds from the red giants of Gaia and APOGEE, with their errors [@eilers2019]. Dashed: the speed if all the mass sat inside the orbit of the Sun, by @eq:circular-speed. At $\qty{25}{kpc}$ the measured speed is 1.5 times that, so the mass inside $\qty{25}{kpc}$ is 2.3 times the mass inside the orbit of the Sun.
:::

A flat curve means that the disk does not turn like a wheel. A star at twice the radius of the Sun goes at the same speed on a path twice as long. So it takes twice as long to go around. The inner disk laps the outer disk, and the arms wind up and are made again. But the curve does not fall like that of the planets either. If most of the mass sat at the centre, the speed at 25 kpc would be $\sqrt{8.2/25} = 0.57$ of the speed at the Sun. That is about $\qty{130}{km/s}$, not the $\qty{200}{km/s}$ that is measured. The flat curve says that the mass goes on growing with the radius, far beyond the stars we see. @sec:mwy-dark-matter weighs it.

::: check chk:mwy-rotation
1. Why does the 21 cm line reach us from the far side of the disk, while visible light does not?
2. Find the period of a star on a circle of radius 16.4 kpc at 230 km/s, and compare it with that of the Sun.
3. Toward $l = 60°$ the line ends at $v_\mathrm{t} = \qty{40}{km/s}$. Find the radius of the tangent point and $v_\mathrm{c}$ there.
4. A galaxy turns like a wheel. How does the period of a star depend on its radius?
:::
