---
title: A tour of the Solar System
---

What is in the Solar System? The orbits and the masses of the last sections give its plan in astronomical units and kilograms. Eight planets fall into two families. Between them and beyond them lie swarms of small bodies, and the swarms carry marks of the third law. At the end comes the question of what a planet is, which astronomers settled by a vote in 2006.

## Rocky planets and giants

What is a planet made of? Its mass comes from its moons or from a passing spacecraft, @sec:kep-weighing. Its radius comes from its angular size and its distance in metres. The two give the mean density,
$$ \rho = \frac{M}{\tfrac43\pi R^3} , $$ {#eq:kep-density}
with $R$ the mean radius. The density answers the question, because rock, iron, ice and gas differ widely in density.

::: example ex:kep-jupiter-density (The density of Jupiter)
Jupiter has the mass $M = \qty{1.898e27}{kg}$ from its moons and the mean radius $R = \qty{69911}{km}$ [@jplplanphys2026]. Find its mean density and compare it with water, $\qty{1000}{kg/m^3}$.

The volume is $\tfrac43\pi(\qty{6.9911e7}{m})^3 = \qty{1.431e24}{m^3}$, so by @eq:kep-density
$$ \rho = \frac{\qty{1.898e27}{kg}}{\qty{1.431e24}{m^3}} = \qty{1326}{kg/m^3} . $$
Jupiter is only a third denser than water, though it is 318 times as heavy as the Earth.
:::

@fig:kep-densities puts the planets on one plot. Mercury, Venus, the Earth and Mars, the rocky planets, have $\qty{3900}{kg/m^3}$ to $\qty{5500}{kg/m^3}$. The rocks of the crust of the Earth have about $\qty{2700}{kg/m^3}$ to $\qty{3300}{kg/m^3}$. So the rocky planets must hold something denser inside: cores of iron, and rock squeezed by its own weight. The Earth, at $\qty{5513}{kg/m^3}$, is the densest of the planets. Jupiter, Saturn, Uranus and Neptune, the giants, have $\qty{690}{kg/m^3}$ to $\qty{1640}{kg/m^3}$. They are mostly hydrogen and helium, the lightest gases, which is why a body 318 times as heavy as the Earth can be less dense. Saturn, at $\qty{687}{kg/m^3}$, is less dense than water. The dwarf planets Ceres, Pluto and Eris, at about $\qty{1850}{kg/m^3}$ to $\qty{2300}{kg/m^3}$, are mixtures of rock and ice.

::: figure fig:kep-densities {fig=a1-03-densities width=0.8}
The mean density of the planets, the dwarf planets Ceres, Pluto and Eris (open circles) and the Moon. It is plotted against the mean radius on a logarithmic scale [@jplplanphys2026; @jplsatphys2026]. The rocky planets lie high on the left, the giants low on the right. Only Saturn lies below the dotted line of water.
:::

The two families also sit in two places. The rocky planets lie within $\qty{1.7}{au}$ of the Sun. The giants lie from $\qty{5}{au}$ to $\qty{30}{au}$. Why the split? Near the young Sun it was too warm for water to freeze, and only rock and metal could gather into planets. Further out, ice added to the solid matter, and the cores grew large enough to pull in the gas around them.

## The asteroid belt

Between Mars and Jupiter is a gap in the order of the planets. On 1 January 1801 Giuseppe Piazzi found Ceres in it, at $\qty{2.77}{au}$. Pallas, Juno and Vesta followed by 1807, and today the asteroids with orbits good enough to carry a number are 895 910 [@sbdb2026ast]. Of these, 853 636, or 95 percent, have semi-major axes between $\qty{2.0}{au}$ and $\qty{3.3}{au}$: this is the **asteroid belt**. Ceres is by far the largest of them. With @eq:kep-density and its radius of $\qty{470}{km}$ and density of $\qty{2160}{kg/m^3}$, its mass is $\qty{9.4e20}{kg}$, about one eightieth of the mass of the Moon.

@fig:kep-kirkwood counts the numbered asteroids in steps of $\qty{0.01}{au}$ of the semi-major axis. The belt is a broad hump with up to 12 762 asteroids in a step, cut by narrow gaps. The step from $\qty{2.50}{au}$ to $\qty{2.51}{au}$ has 158 asteroids, and the steps next to it have thousands. In 1866, when fewer than a hundred asteroids were known, Daniel Kirkwood saw that they avoid certain distances. There the period is a simple fraction of the period of Jupiter, and the next year he put the rule in his book [@kirkwood1867]. By the third law, a body with the period $T$ has
$$ a = a_\mathrm{J}\left(\frac{T}{T_\mathrm{J}}\right)^{2/3} , $$ {#eq:kep-resonance}
with $a_\mathrm{J} = \qty{5.203}{au}$ and $T_\mathrm{J}$ the semi-major axis and the period of Jupiter. An asteroid at the gap of 3:1 goes around the Sun three times while Jupiter goes around once. It has $T/T_\mathrm{J} = 1/3$, so $a = \qty{5.203}{au} \times (1/3)^{2/3} = \qty{2.50}{au}$. The other gaps fall at the ratios 5:2, 7:3 and 2:1, at $\qty{2.82}{au}$, $\qty{2.96}{au}$ and $\qty{3.28}{au}$.

::: figure fig:kep-kirkwood {fig=a1-03-kirkwood width=1}
The number $N$ of numbered asteroids in each step of $\qty{0.01}{au}$ of the semi-major axis $a$. The data come from the JPL Small-Body Database on 22 December 2026 [@sbdb2026ast]. The dashed lines mark the periods in a simple ratio to the period of Jupiter, @eq:kep-resonance. The asteroid makes 3, 5, 7 and 2 turns in 1, 2, 3 and 1 turns of Jupiter.
:::

Why a gap? An asteroid at the 3:1 ratio meets Jupiter at the same few points of its orbit, again and again. The small pulls of Jupiter then add up instead of cancelling, as the pushes on a swing add up when they come once each swing. Over a million years they stretch the orbit until it crosses the orbit of Mars or the Earth. Then the asteroid is thrown out of the belt. Many of the meteorites that fall on the Earth come from the gap of 3:1. At the 1:1 ratio the effect is the other way round. About ten thousand numbered asteroids, the Trojans, share the orbit of Jupiter, $\qty{60}{°}$ ahead of it and behind it.

## The Kuiper belt and beyond

Pluto, found by Clyde Tombaugh in 1930, was long the only known body beyond Neptune. In 1992 David Jewitt and Jane Luu found a second one, 1992 QB1, at about $\qty{41}{au}$ [@jewitt1993]. Hundreds more followed. The database holds 788 numbered bodies with semi-major axes between $\qty{30}{au}$ and $\qty{50}{au}$, the **Kuiper belt**, and many more without numbers. Pluto is one of the largest of them. Its orbit has $e = 0.25$ and comes inside the orbit of Neptune at its perihelion, $\qty{29.6}{au}$. Why do the two never meet? Pluto goes around the Sun twice while Neptune goes around three times. This ratio of 3:2 keeps Pluto far from Neptune whenever it crosses Neptune's orbit. Here a ratio of periods protects an orbit instead of clearing it.

Further out the orbits stretch. Sedna, found in 2003, comes no closer than $\qty{76}{au}$ and goes out to about $\qty{1000}{au}$, with a period of 12 700 years (@exr:kep-sedna). And the comets with the longest periods come from much further still. In 1950 Jan Oort studied the orbits of the comets that enter the region of the planets for the first time. They fall in from 50 000 to 150 000 au, from all directions [@oort1950]. Oort proposed a cloud of a hundred thousand million comets around the Sun, now called the **Oort cloud**. The passing stars stir it, and now and then they send a comet inward. No body in the Oort cloud has been seen there; the cloud is known from the comets that leave it.

How far out does the system reach? @fig:kep-scales draws the Solar System to scale in four steps. Each panel is 30 to 100 times larger than the one before. Light from the Sun takes 8 minutes to reach the Earth and 4 hours to reach Neptune. It takes 1.6 years to reach the outer edge of the Oort cloud. The nearest star, Proxima Centauri, is 268 000 au away, less than three times as far.

::: figure fig:kep-scales {fig=a1-03-scales width=1}
The Solar System to scale, with each panel 30 to 100 times larger than the one before. (a) The rocky planets and the asteroid belt. (b) The giants, the Kuiper belt and Pluto, whose orbit comes inside the orbit of Neptune. (c) The orbit of Sedna, from $\qty{76}{au}$ to $\qty{1010}{au}$ [@sbdb2026kep]. (d) The Oort cloud, from about $\qty{2000}{au}$ to $\qty{100000}{au}$; both edges are uncertain. The orbits are drawn in one plane.
:::

## What is a planet?

In 2005 Eris was found beyond Pluto and turned out to be about as large. If Pluto was a planet, Eris had to be one, and many more would follow. In August 2006 the International Astronomical Union voted on a definition [@iau2006]. A planet is a body that meets three conditions. (a) It goes around the Sun. (b) It has enough mass for its own gravity to pull it into a nearly round shape. (c) It has cleared the neighbourhood of its orbit. A body that meets (a) and (b) but not (c), and is not a moon, is a **dwarf planet**. Everything else that goes around the Sun, from the asteroids to the comets, is a small Solar System body.

Condition (c) is the one that removed Pluto. Each of the eight planets is far heavier than all the other bodies near its orbit put together. Its pull has swept them up or thrown them out. Pluto shares its zone with the rest of the Kuiper belt, and Neptune, not Pluto, controls the orbits there. Ceres, the largest body of the asteroid belt, is one body among hundreds of thousands in its zone. So today there are eight planets and five dwarf planets, Ceres, Pluto, Haumea, Makemake and Eris, with more likely to be named. The definition is a decision about words, not a discovery. But it follows a real division, which @fig:kep-densities and @fig:kep-scales show. A few large bodies move on well-spaced, nearly circular orbits, and swarms of small ones fill the space between them.

::: check chk:kep-solar-system
1. A planet has twice the radius of the Earth and eight times its mass. Is it more likely rocky or a small giant?
2. Where would the gap of 4:1 with Jupiter be?
3. Why do the gaps of Kirkwood show in a plot of the semi-major axes, but hardly in a photo of the asteroids on the sky?
4. Which of the three conditions of 2006 does Ceres meet?
:::
