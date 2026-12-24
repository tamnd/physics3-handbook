---
title: Transits
---

The wobble gives the mass of a planet, or its lower limit, but nothing of its size. A planet that passes in front of its star gives the size. Chapter 3 watched Venus cross the face of the Sun as a small black disc. Seen from far away, the Sun would only grow a little dimmer for a few hours. Such a dip in the light of a star is the sign that most known planets were found by.

## The depth

When a planet crosses the face of its star, as seen from us, we call it a *transit*. The planet blocks the light from a part of the disk of the star. Take the disk to be equally bright all over, and the planet to lie fully inside it. Then the share of the light blocked is the ratio of the two areas, $\pi R_\mathrm{p}^2/(\pi R_\star^2)$. This share is the **transit depth**:
$$ \delta = \frac{\Delta F}{F} = \left( \frac{R_\mathrm{p}}{R_\star} \right)^2 . $$ {#eq:exo-depth}
Finding planets from such dips is the **transit method**. The depth gives the ratio of the radii, and the radius of the star comes from its spectrum and its luminosity, by @eq:str-luminosity-radius. Then the radius of the planet follows.

::: example ex:exo-depths (Jupiter and the Earth across the Sun)
Find the depth of a transit of Jupiter and of the Earth across the Sun, seen from far away.

Jupiter has $R_\mathrm{p} = \qty{7.149e7}{m}$, and the Sun $R_\star = \qty{6.957e8}{m}$. So $R_\mathrm{p}/R_\star = 0.1028$ and $\delta = 0.0106$, about 1 percent. The Earth has $R_\mathrm{p} = \qty{6.371e6}{m}$, so $R_\mathrm{p}/R_\star = 0.00916$ and $\delta = 8.4 \times 10^{-5}$. That is 84 parts in a million: the Sun dims by less than a ten-thousandth.
:::

The guesses of the Predict box were a half, a tenth, a hundredth and a ten-thousandth. Jupiter gives a hundredth, and the Earth less than a ten-thousandth. From the ground, the air makes stars flicker by more than that, so a transit of an Earth needs a telescope in space. @fig:exo-depth draws the depth against the ratio of the radii.

::: figure fig:exo-depth {fig=a1-13-depth width=0.8}
The transit depth against the ratio of the radii $R_\mathrm{p}/R_\star$, on logarithmic axes, with the Earth, Neptune and Jupiter in front of the Sun. The line has a slope of 2.
:::

## The shape of the dip

A transit has four moments, called contacts, shown in @fig:exo-transit. At the first contact the edge of the planet touches the edge of the star, and the light starts to fall. At the second the planet lies fully inside the disk, and the dip reaches its floor. At the third the planet touches the far edge from inside, and at the fourth it leaves. The light rises back to its level.

::: figure fig:exo-transit {fig=a1-13-transit width=1 interactive=exo-transit}
Top: a planet crosses the disk of its star, at the four contacts 1 to 4. The impact parameter $b$ is the distance of its path from the centre, in units of $R_\star$. Bottom: the light curve, with the depth $\delta$ and the duration from the first to the fourth contact. In the moving figure the reader sets $R_\mathrm{p}/R_\star$, $b$ and the limb darkening.
:::

The planet moves at the speed $2\pi a/P$ along its orbit. If it crosses the middle of the disk, it travels $2(R_\star + R_\mathrm{p})$ from the first to the fourth contact. A path that misses the middle by $b R_\star$ is shorter, as a chord of a circle is shorter than its diameter [@winn2010]. For $R_\mathrm{p}$ and $R_\star$ much smaller than $a$, the duration of the transit is
$$ T_{14} = \frac{P R_\star}{\pi a} \sqrt{(1 + k)^2 - b^2} , \qquad k = \frac{R_\mathrm{p}}{R_\star} . $$ {#eq:exo-duration}
For the Earth across the Sun, with $b = 0$, this gives 13 hours. For Jupiter, with $k = 0.103$, it gives 33 hours, once every 12 years.

The edge of the star is darker than its middle, by @eq:str-limb. So the planet blocks less light near the edge and more near the middle. A real dip has no flat floor. It is rounded, and slightly deeper in the middle than @eq:exo-depth says (@fig:exo-limb). A fit to a light curve allows for this limb darkening. It finds $k$, $b$ and $a/R_\star$ together from the depth, the length and the shape of the dip.

::: figure fig:exo-limb {fig=a1-13-limb width=0.8}
The light curve of a transit with $R_\mathrm{p}/R_\star = 0.1$ across a disk of uniform brightness (dashed) and across a disk darkened toward its edge by @eq:str-limb (solid). The darkened disk gives a rounded dip, deeper in the middle.
:::

## The chance of a transit

Most planets never transit, because their orbits are not lined up with our line of sight. How likely is it that one does? The planet passes in front of the disk only if we lie within the angle $R_\star/a$ of the plane of its orbit. Seen from the star, all the places from which a transit is seen form a band around the sky, as wide as $R_\star/a$ on each side of the plane. For orbits turned at random, the chance of a transit is the share of the whole sphere that the band covers:
$$ p = \frac{R_\star}{a} . $$ {#eq:exo-chance}
Neglect the small width that the planet adds to the band. @fig:exo-chance draws $p$ against the size of the orbit.

::: example ex:exo-chance (Does the Earth transit?)
An observer far away has an orbit of the Earth turned at random. Find the chance that the observer sees the Earth transit the Sun.

$$ p = \frac{\qty{6.957e8}{m}}{\qty{1.496e11}{m}} = 0.0047 , $$
about 1 in 215. For a hot Jupiter at $\qty{0.05}{au}$ from a star like the Sun, the chance is 1 in 11.
:::

::: figure fig:exo-chance {fig=a1-13-chance width=0.8}
The chance of a transit, $R_\star/a$, against the radius of the orbit for a star like the Sun, on logarithmic axes. The marks give a hot Jupiter at $\qty{0.05}{au}$, Mercury, the Earth and Jupiter.
:::

## Kepler and TESS

The chance is low, so a search must watch many stars at once, and for a long time. The first transit was found in 1999, in the star HD 209458. Its planet was known from its wobble, and two teams saw its light drop by about 1.5 percent [@charbonneau2000; @henry2000]. The mission Kepler of NASA, launched in 2009, stared at one field of 115 square degrees in Cygnus and Lyra for four years [@borucki2010]. It measured the light of about 150 000 stars every 30 minutes. Kepler found more than 2600 confirmed planets, many of them smaller than the Earth.

Kepler's stars were faint and far, which made the planets hard to study further. The satellite TESS, launched in 2018, looks at bright stars nearby instead [@ricker2015]. Its four cameras watch a strip of 24 by 96 degrees for 27 days, and then turn to the next strip. In two years they covered most of the sky (@fig:exo-fields). The light curve that opens this chapter is from TESS.

::: figure fig:exo-fields {fig=a1-13-fields width=1}
The sky in galactic coordinates, with the field of Kepler in Cygnus and Lyra, and the 26 strips that TESS was planned to watch in its first two years [@ricker2015]. The strips overlap near the poles of the ecliptic, where TESS watched the same stars for up to a year.
:::

## Density

A transit gives two more things. First, the shape of the dip gives $a/R_\star$, and the period gives the mass of the star by Kepler's third law. Put $M = 4\pi^2 a^3/(G P^2)$ into $\rho = M/(\tfrac43 \pi R^3)$, @eq:kep-density:
$$ \rho_\star = \frac{3\pi}{G P^2} \left( \frac{a}{R_\star} \right)^3 . $$ {#eq:exo-star-density}
The light curve alone weighs the star, by its density. For HD 209458, with $a/R_\star = 8.76$ and $P = \qty{3.525}{d}$, it gives $\qty{1020}{kg/m^3}$ [@torres2008]. That is 0.73 of the density of the Sun, as the star's spectrum predicts.

Second, a planet that transits has $i$ close to $\qty{90}{°}$. Its wobble then gives its true mass, not only the minimum. The mass and the radius together give the density of the planet, and so a first clue to what it is made of.

::: example ex:exo-radius (A planet from a dip)
TESS sees a dip of 1.2 percent in a star of $0.90$ solar radii. Its wobble has $K$ for a mass of 0.80 Jupiter masses. Find the radius and the density of the planet.

By @eq:exo-depth, $R_\mathrm{p}/R_\star = \sqrt{0.012} = 0.1095$, and
$$ R_\mathrm{p} = 0.1095 \times 0.90 \times \qty{6.957e8}{m} = \qty{6.86e7}{m} , $$
which is 0.96 of the radius of Jupiter. The mass is $0.80 \times \qty{1.898e27}{kg} = \qty{1.52e27}{kg}$. By @eq:kep-density,
$$ \rho = \frac{\qty{1.52e27}{kg}}{\tfrac43 \pi\, (\qty{6.86e7}{m})^3} = \qty{1120}{kg/m^3} , $$
less than the $\qty{1330}{kg/m^3}$ of Jupiter. The planet is a gas giant, made mostly of hydrogen and helium.
:::

For HD 209458 b, the radius is 1.36 times that of Jupiter and the mass 0.69 times [@torres2008]. Its density is only $\qty{340}{kg/m^3}$, half that of Saturn. Heat from its star, $\qty{0.047}{au}$ away, has puffed it up. A planet of the size of the Earth with a density near $\qty{5500}{kg/m^3}$ is made of rock and iron. One near $\qty{2000}{kg/m^3}$ must hold much water or gas.

::: check chk:exo-transits
1. A planet of 2 Earth radii transits a star of 0.5 solar radii. Find the depth.
2. A planet has a period of 10 days around a star like the Sun, at $\qty{0.09}{au}$. Find the chance that it transits, and its duration for $b = 0$.
3. Why does a fit to a real transit need to know about limb darkening?
4. A dip has a depth of 1 percent, and the star has a density of $\qty{1400}{kg/m^3}$. What else must you know to find the density of the planet?
:::
