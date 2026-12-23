---
title: The centre of the galaxy
---

The rotation curve weighs the galaxy in shells, but it says little about the innermost parsec. There the gas moves in a tangle of streams, and a few clouds are not enough to weigh anything. Single stars near the centre do better. A star on a closed orbit weighs whatever it circles, as the planets weigh the Sun. What lies at the centre of the galaxy?

## Looking through the dust

The centre is in Sagittarius, $\qty{8.2}{kpc}$ away, behind the dust of the whole inner disk. In visible light the dust takes more than 30 magnitudes [@fritz2011], so we see nothing at all. In the $K$ band at $\qty{2.2}{\micro m}$ it takes 2.4 magnitudes, so about one photon in nine gets through. Radio waves pass the dust with no loss.

In February 1974 Bruce Balick and Robert Brown pointed the radio interferometer at Green Bank, in West Virginia, at the centre. They found a tiny, bright source, less than an arcsecond across [@balick1974]. It is now called Sgr A*, said "Sagittarius A star". @fig:mwy-centre-zoom zooms in on it, from the whole galaxy down to the orbits of the stars around it.

::: figure fig:mwy-centre-zoom {fig=a1-10-centre-zoom width=1}
Four views of the centre of the Galaxy, each a zoom into the small square of the one before. First the Galaxy, a sketch with the Sun. Then the central parsec, crowded with stars; it shows the crowding and is not a map. Then the orbits of the S-stars [@gillessen2017], and last the orbit of S2 around Sgr A*. The bars give the scale at $\qty{8.3}{kpc}$.
:::

Sgr A* sits still at the centre. Against the far quasars, it moves only as the Sun moves around it [@reid2020]. Its own motion is at most a few kilometres a second, as @exr:mwy-sgr-motion shows. A body as light as a star would be tugged to and fro by the stars around it. So Sgr A* must be far heavier than any star.

## The stars around Sgr A*

From 1992 a group from Garching, in Germany, took infrared images of the centre. They used the NTT first and then the VLT, both in Chile [@gillessen2017]. From 1995 a group from Los Angeles did the same with the Keck telescopes on Hawaii [@ghez2008]. At $\qty{8.3}{kpc}$ an arcsecond spans 8300 au, and within one arcsecond of Sgr A* both groups found a few dozen stars. They are now called the S-stars, and they move fast across the sky.

In 2002 one of them, S2, passed close to Sgr A* and swung around it. Rainer Schödel and the Garching group could fit a whole orbit, with a period of 15.2 years [@schoedel2002]. More than 25 years of data now give the orbit of @fig:mwy-s2-orbit. S2 moves on an ellipse with a period of 16.0 years and a semi-major axis of 0.125 arcseconds. Sgr A* sits at one focus [@gillessen2017; @gravity2020].

::: figure fig:mwy-s2-orbit {fig=a1-10-s2-orbit width=1}
The orbit of the star S2 around Sgr A* on the sky, north up and east to the left [@gillessen2017]. The dots are the positions measured from 1992 to 2016, hollow with the NTT and filled with the VLT. The curve is the Kepler ellipse of the fitted orbit. The orbit is tilted to us, so Sgr A* is at a focus of the true orbit, not of the ellipse on the sky. The box on the right enlarges the pericentre, where the error bars show. The bar is $50\ \mathrm{mas}$, 415 au at $\qty{8.3}{kpc}$.
:::

## Kepler's law in solar units

The third law of M1 links the period $T$ and the semi-major axis $a$ of an orbit to the total mass $m_1 + m_2$ (@eq:kepler-third-law). Chapter 3 divided it by the law for the Earth and found @eq:kep-third-years for the bodies that go around the Sun. Keep the mass in the law this time. With $P = T$ in years, $a$ in astronomical units and $M = m_1 + m_2$ in solar masses, the constants cancel again:
$$ M = \frac{a^3}{P^2} . $$ {#eq:mwy-kepler-solar}
The mass of the star itself is far too small to count here.

::: example ex:mwy-sgr-mass (The mass of Sgr A*)
S2 has $P = \qty{16.0}{yr}$ and a semi-major axis of $0.125$ arcseconds on the sky. Take the distance $\qty{8.3}{kpc}$, and find the mass that it circles.

At $8300$ parsecs an arcsecond spans 8300 au, so
$$ a = 0.125 \times 8300 = \qty{1040}{au} . $$
By @eq:mwy-kepler-solar,
$$ M = \frac{1040^3}{16.0^2} = 4.4 \times 10^6\,M_\odot . $$
Sgr A* has the mass of more than four million suns.
:::

The orbit lies at a slant to the sky, so the ellipse that we see is squashed. The fit finds the slant from where the focus sits inside the ellipse that we see. The true semi-major axis then follows, as @sec:mwy-s2-lab does in more detail. The mass grows as the cube of the distance that turns arcseconds into au. So an error of one percent in the distance gives an error of three percent in the mass.

Other S-stars confirm the answer. @fig:mwy-s-stars shows the orbits of several of them. They are tilted every way, but they share one focus. A fit to 17 of them gives $4.28 \times 10^6\,M_\odot$ [@gillessen2017], and the four best orbits give $4.30 \times 10^6\,M_\odot$ [@gravity2022].

::: figure fig:mwy-s-stars {fig=a1-10-s-stars width=1 interactive=mwy-s2}
The orbits of ten S-stars on the sky, from their fitted elements, north up and east to the left [@gillessen2017]. They are tilted every way, but all go around one point, Sgr A*. The right panel enlarges the middle, with the three stars of the shortest periods: S55 (12.8 years), S2 (16.0 years, in colour) and S38 (19.2 years). At $\qty{8.3}{kpc}$ one arcsecond is 8300 au. In the moving figure you set the year, from 2000 to 2030, and watch six of the stars go around, with the distance and the speed of S2.
:::

## The speed along the line of sight

The spectrum of S2 gives its radial velocity by @eq:spc-radial-velocity, and @fig:mwy-s2-rv shows it over the orbit. In May 2018 S2 passed its pericentre, at about 120 au from Sgr A*, at about $\qty{7700}{km/s}$ [@gravity2018; @gravity2020]. Within a few months its radial velocity swung from $\qty{4000}{km/s}$ away from us to $\qty{2000}{km/s}$ toward us.

::: figure fig:mwy-s2-rv {fig=a1-10-s2-rv width=1}
The radial velocity of S2, positive away from us [@gillessen2017]. The dots are the values measured from 2000 to 2016, hollow with Keck and filled with the VLT. The curve is the velocity of the fitted orbit. After 2016.5 it is dashed: it predicted the swing of 2018, which GRAVITY then measured [@gravity2018]. At each pericentre the velocity swings within months from $\qty{4000}{km/s}$ away from us to $\qty{2000}{km/s}$ toward us.
:::

The radial velocity is measured in kilometres a second, and the motion on the sky in arcseconds a year. The fit of the orbit must make both agree, and that fixes the distance in kilometres. The GRAVITY instrument at the VLT gave $8.18$ and later $\qty{8.28}{kpc}$ in this way [@gravity2019; @gravity2021]. This is a distance to the centre that rests on no standard candle.

At pericentre, S2 shows one more shift. Its light is redder by about $\qty{200}{km/s}$ than its motion would give on its own [@gravity2018]. General relativity predicts this. Light that climbs out of the pull of the mass loses energy, a shift of $GM/(rc) = \qty{107}{km/s}$ at $r = \qty{120}{au}$. And a moving clock runs slow, which adds $v^2/(2c) = \qty{101}{km/s}$ at $v = \qty{7770}{km/s}$. Together they make the $\qty{200}{km/s}$ that was measured.

Relativity also makes the orbit turn. After each pass the ellipse of S2 is turned forward by 12 minutes of arc, as @fig:mwy-precession shows. The GRAVITY group measured this turn in 2020, and it matches the prediction [@gravity2020].

::: figure fig:mwy-precession {fig=a1-10-precession width=0.5}
A sketch of the turning of the orbit of S2 in general relativity. Each orbit is turned forward from the one before, in the sense of the motion, and the third is in colour. For S2 the turn is 12 minutes of arc in each orbit; here it is drawn 100 times larger. The dashed lines run from Sgr A* through the apocentres.
:::

## A black hole

Four million solar masses lie inside the pericentre of S2, a sphere of radius 120 au. That is $5 \times 10^{15}$ solar masses in each cubic parsec. Near the Sun there is about one star in every ten cubic parsecs. No cluster of stars could be packed so tightly for long, since its stars would collide or be flung out [@schoedel2002]. The only body we know that is so heavy and so small is a black hole. Sgr A* is a **supermassive black hole**, millions of times heavier than the black holes left by stars.

::: example ex:mwy-rs-angle (How large Sgr A* looks)
Find the Schwarzschild radius of Sgr A* for the mass of @ex:mwy-sgr-mass, $M = 4.4 \times 10^6\,M_\odot$, and the angle it spans at $\qty{8.3}{kpc}$.

By @eq:die-schwarzschild-radius, $R_\mathrm{S}$ grows in proportion to the mass, and it is $\qty{2.95}{km}$ for the Sun. So
$$ R_\mathrm{S} = 4.4 \times 10^6 \times \qty{2.95}{km} = \qty{1.3e7}{km} = \qty{0.087}{au} . $$
At $8300$ parsecs, 1 au spans $1/8300$ of an arcsecond, so the angle is
$$ \theta = \frac{0.087}{8300} = 1.0 \times 10^{-5}\ \mathrm{arcsec} . $$
That is about 10 millionths of an arcsecond, the width of a coin $\qty{2}{cm}$ across on the Moon.
:::

A black hole casts a dark shadow, ringed by light, about 5.2 times its Schwarzschild radius across (@sec:die-black-holes). For Sgr A* that is about 54 millionths of an arcsecond. In 2022 the Event Horizon Telescope measured a ring of $51.8 \pm 2.3$ millionths of an arcsecond, @fig:die-eht [@eht2022]. @fig:mwy-angles sets these angles beside the others of this section.

::: figure fig:mwy-angles {fig=a1-10-angles width=1}
The angles of the Galactic centre on one log scale, from a millionth of an arcsecond to $10^4$ arcseconds. Above, in black, are sizes on the sky at $\qty{8.3}{kpc}$: the Schwarzschild radius and the shadow of Sgr A* [@eht2022], S2 at pericentre and its orbit, and the full Moon. Below, in colour, are the finest angles that the telescopes resolve or measure. Here µas is a millionth and mas a thousandth of an arcsecond.
:::

The Nobel Prize in Physics for 2020 went in part to Reinhard Genzel and Andrea Ghez, who led the two groups. It was given "for the discovery of a supermassive compact object at the centre of our galaxy" [@nobel2020].

::: check chk:mwy-centre
1. Why do the S-stars have to be watched in the infrared, and Sgr A* found in radio?
2. A star circles Sgr A* with $a = \qty{2000}{au}$. Find its period, with $M = 4.3 \times 10^6\,M_\odot$.
3. The distance to the centre turns out 2 percent larger than assumed. By what percent does the mass of Sgr A* change?
4. How does the radial velocity of S2 fix the distance to the centre?
:::
