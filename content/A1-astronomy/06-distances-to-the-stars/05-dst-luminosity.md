---
title: The true brightness of a star
---

Sirius is the brightest star of the night sky, with $m_V = -1.46$. Rigel, in Orion, has $m_V = 0.18$ in the Hipparcos catalogue [@esa1997] and looks 1.6 magnitudes fainter. Yet Rigel is about 100 times farther away. Brought to the distance of Sirius, it would outshine it by more than 8 magnitudes. An apparent magnitude mixes two things, the light that a star sends out and its distance. With the distances of the parallax, this section separates the two.

## Absolute magnitude

To compare the light of stars, put them all at one distance. The astronomers' choice is 10 parsecs. The **absolute magnitude** $M_X$ of a star in the band $X$ is the apparent magnitude $m_X$ that it would have at $\qty{10}{pc}$, with nothing between it and us that dims its light. It belongs to the star, like the luminosity of @sec:tel-flux-and-luminosity, and it does not depend on where we stand.

The distance of 10 parsecs is a convention. Any fixed distance would do, and 10 pc gives absolute magnitudes in the same range as the apparent magnitudes of the stars we see. Like $m_X$, the absolute magnitude runs backwards: a star with the smaller $M_X$ sends out more light in the band $X$.

## The distance modulus

::: derivation der:dst-distance-modulus (Apparent and absolute magnitude)
A star sends out the power $L_X$ in the band $X$, evenly in all directions, and nothing on the way absorbs or scatters its light. By @eq:tel-inverse-square its flux at the distance $d$ is $F_X = L_X / (4\pi d^2)$, and at $\qty{10}{pc}$ it would be $F_{X,10} = L_X / (4\pi (\qty{10}{pc})^2)$. The magnitudes of the two fluxes are $m_X$ and $M_X$. By @eq:tel-magnitude-difference,
$$ m_X - M_X = -2.5 \log_{10} \frac{F_X}{F_{X,10}} = -2.5 \log_{10} \left( \frac{\qty{10}{pc}}{d} \right)^2 , $$
and the luminosity cancels. Since $-2.5 \times 2 = -5$ and the log of a reciprocal changes sign,
$$ m_X - M_X = 5 \log_{10} \frac{d}{\qty{10}{pc}} . $$ {#eq:dst-distance-modulus}
:::

The difference $m_X - M_X$ is the **distance modulus** of a star. It depends only on the distance: $-5$ at 1 pc, 0 at 10 pc, 5 at 100 pc and 10 at 1000 pc. @fig:dst-modulus plots it on a log scale of distance, where it is a straight line that rises 5 magnitudes for each factor of 10 in distance.

::: figure fig:dst-modulus {fig=a1-06-modulus width=0.8}
The distance modulus $m_V - M_V$ of @eq:dst-distance-modulus against the distance on a log scale, from 1 pc to 10 kpc. Six stars sit on the line at their distances from the parallax: Proxima Centauri [@reyle2021], and Sirius, Vega, Aldebaran, Betelgeuse and Deneb [@vanleeuwen2007]. The bars span the distances for the parallax plus and minus its standard error.
:::

@eq:dst-distance-modulus holds only in space that dims nothing, the condition of @eq:tel-inverse-square. Dust between the stars dims and reddens their light, and near the plane of the Galaxy it takes about 1 magnitude in $V$ for each kiloparsec of path [@carroll2007, Section 12.1]. With a dimming of $A_X$ magnitudes on the way, the star looks fainter by $A_X$, and $m_X - M_X = 5 \log_{10}(d/\qty{10}{pc}) + A_X$. For the stars of this section, all within a few hundred parsecs, the text takes $A_X = 0$. Chapter 10 returns to the dust.

The parallax gives the distance, and with it the absolute magnitude. By @eq:dst-parsec a star of parallax $\varpi$ in arcseconds is at $d = 1/\varpi$ parsecs (@sec:dst-parsec). Put this into @eq:dst-distance-modulus with no dust: $5 \log_{10}(d/\qty{10}{pc}) = -5 \log_{10} \varpi - 5$, and
$$ M_X = m_X + 5 + 5 \log_{10} \varpi , \qquad \varpi \text{ in arcseconds} . $$
A parallax measured with the standard error $\sigma_\varpi$ gives $M_X$ with the standard error $(5/\ln 10)\, \sigma_\varpi / \varpi = 2.17\, \sigma_\varpi/\varpi$ magnitudes. This rule holds when $\sigma_\varpi/\varpi$ is small, say below 0.1. For larger errors $1/\varpi$ itself is biased, @sec:dst-gaia.

::: example ex:dst-sirius (The absolute magnitude of Sirius)
Sirius A has $m_V = -1.46$ and the parallax $\varpi = \qty{0.37921}{″} \pm \qty{0.00158}{″}$ [@reyle2021]. Find its distance, its distance modulus and its absolute magnitude, with the uncertainty from the parallax.

By @eq:dst-parsec, $d = 1/0.37921 = \qty{2.637}{pc}$, or 8.60 light-years. By @eq:dst-distance-modulus,
<!-- phb:allow N002 the check reads log_10 as the natural log here; 5 log_10 0.2637 is -2.894 -->
$$ m_V - M_V = 5 \log_{10} 0.2637 = -2.894 , $$
so $M_V = -1.46 + 2.894 = 1.43$. The relative error of the parallax is $0.00158/0.37921 = 0.0042$, so the error of $M_V$ is $2.17 \times 0.0042 = 0.009$, and $M_V = 1.43 \pm 0.01$. Sirius is nearer than 10 pc, so its modulus is negative: moved out to 10 pc it would fade by 2.89 magnitudes to $m_V = 1.43$, still a bright star.
:::

## The Sun at ten parsecs

The Sun is the one star whose distance we know best. Its apparent magnitude at 1 au and @eq:dst-distance-modulus give its absolute magnitude, and with it a yardstick for all other stars.

::: example ex:dst-sun-absolute (The absolute magnitude of the Sun)
The Sun has $m_V = -26.76$ at 1 au (@sec:tel-magnitudes). One parsec is $648000/\pi$ au, exactly, by the definition of the IAU [@mamajek2015]. Find the absolute magnitude of the Sun in $V$.

In parsecs, $\qty{1}{au} = \pi/648000 = \qty{4.848e-6}{pc}$, so $d/\qty{10}{pc} = 4.848 \times 10^{-7}$. By @eq:dst-distance-modulus,
<!-- phb:allow N002 the check reads log_10 as the natural log here; 5 log_10 4.848e-7 is -31.572 -->
$$ m_V - M_V = 5 \log_{10} \left( 4.848 \times 10^{-7} \right) = -31.572 , $$
and $M_{V,\odot} = -26.76 + 31.572 = 4.81$. Seen from 10 pc, the Sun would be a star of magnitude 4.8. The eye would still see it in a dark sky, where its limit is about magnitude 6 [@fraknoi2022].
:::

The IAU gives the Sun the absolute magnitude 4.74 over all wavelengths, the bolometric magnitude [@mamajek2015]. That number counts the whole light of the Sun, not the band $V$, so it differs from $M_{V,\odot} = 4.81$. A magnitude is complete only with its band, @sec:tel-magnitudes.

## Luminosity from the magnitude and the parallax

The absolute magnitude is a measure of the light that a star sends out. Two stars at the same distance of 10 pc have the flux ratio of their luminosities, by @eq:tel-inverse-square. Then @eq:tel-flux-ratio, with the absolute magnitudes in the place of the apparent ones, gives the luminosity in the band $X$ against that of the Sun:
$$ \frac{L_X}{L_{X,\odot}} = 10^{-0.4 (M_X - M_{X,\odot})} . $$ {#eq:dst-absolute-luminosity}
Both sides belong to one band. $L_X$ is the power that the star sends out in the band $X$, not its whole luminosity, and a red star and a blue star of the same $M_V$ differ in their total power. Chapter 8 adds the light of the other bands. Each $M_X$ also carries the condition of @eq:dst-distance-modulus: no dust, or a known $A_X$.

::: example ex:dst-procyon (The luminosity of Procyon)
Procyon A has $m_V = 0.37$ and $\varpi = \qty{0.28456}{″} \pm \qty{0.00126}{″}$ [@reyle2021]. Find the power it sends out in the band $V$, and compare it with that of the Sun, in two ways. Take the zero point $F_{V,0} = \qty{3.24e-9}{W/m^2}$ and the flux of the Sun in $V$ at 1 au, $\qty{164}{W/m^2}$ (@sec:tel-magnitudes).

From the flux. By @eq:tel-zero-point the flux of Procyon in $V$ is $F_V = \qty{3.24e-9}{W/m^2} \times 10^{-0.4 \times 0.37} = \qty{2.30e-9}{W/m^2}$. Its distance is $d = 1/0.28456 = \qty{3.514}{pc}$, or $3.514 \times 648000/\pi = \qty{7.248e5}{au}$, which is $7.248 \times 10^5 \times \const[4]{au} = \qty{1.084e17}{m}$. By @eq:tel-luminosity,
$$ L_V = 4\pi d^2 F_V = 4\pi \times (\qty{1.084e17}{m})^2 \times \qty{2.30e-9}{W/m^2} = \qty{3.40e26}{W} . $$
The same rule for the Sun gives $L_{V,\odot} = 4\pi \times (\const[4]{au})^2 \times \qty{164}{W/m^2} = \qty{4.61e25}{W}$. The ratio is 7.4.

From the absolute magnitude. By @eq:dst-distance-modulus, $M_V = 0.37 - 5 \log_{10} 0.3514 = 0.37 + 2.27 = 2.64$. By @eq:dst-absolute-luminosity,
$$ \frac{L_V}{L_{V,\odot}} = 10^{-0.4 (2.64 - 4.81)} = 10^{0.868} = 7.4 . $$
Both ways agree: Procyon sends out 7.4 times as much light in $V$ as the Sun. The luminosity goes as $d^2$, so the 0.44 percent error of the parallax gives an error of 0.9 percent in $L_V$.
:::

## The nearest and the brightest stars

The 10 parsec sample is a census of all known stars, white dwarfs and brown dwarfs within 10 pc of the Sun, with the parallaxes of Gaia [@reyle2021]. Its version of 2023 lists 477 of them, in 354 systems. Of the 261 that have a $V$ magnitude in the sample, only 50 are of magnitude 6 or brighter.

@fig:dst-neighbourhood maps the 72 objects of the sample within 5 pc, to scale, as seen from above the plane of the Galaxy. Most of them are M dwarfs, small cool stars too faint for the eye. Only ten are stars of types A to K, like the Sun or hotter. In the whole sample, M stars make up about 61 percent of the stars and brown dwarfs [@reyle2021].

::: figure fig:dst-neighbourhood {fig=a1-06-neighbourhood width=0.8}
The 72 stars, white dwarfs and brown dwarfs within 5 pc of the Sun, to scale, seen from the north pole of the Galaxy [@reyle2021]. Each object sits at its distance from the parallax along its galactic longitude, and its height above or below the plane is left out. The centre of the Galaxy is to the right. The rings mark 1 to 5 pc.
:::

@fig:dst-absolute-apparent sets the absolute magnitude against the apparent one for two groups of stars. The 20 nearest stars and white dwarfs with a known $V$ sit between the lines of 1 pc and 10 pc. Their absolute magnitudes run from 1.43 for Sirius A to 15.56 for Proxima Centauri and 16.60 for Wolf 359. Only three of them, Sirius A, Procyon A and Alpha Centauri A, send out more light in $V$ than the Sun.

::: figure fig:dst-absolute-apparent {fig=a1-06-absolute-apparent width=0.8}
Absolute against apparent magnitude in $V$, with the brighter stars up. Filled dots: the 20 nearest stars and white dwarfs that have a $V$ magnitude [@reyle2021]. Hollow circles: the 22 stars of the sky of $m_V$ 1.5 or brighter, with the parallaxes of Hipparcos [@vanleeuwen2007; @esa1997]. Each sloping line holds the stars at one distance, by @eq:dst-distance-modulus. The dashed line marks the Sun, $M_V = 4.81$. The bars span the absolute magnitudes for the parallax plus and minus its standard error.
:::

The 22 brightest stars of the sky tell the other side of the story. Their apparent magnitudes in the Hipparcos catalogue lie between $-1.44$ and 1.50, but their absolute magnitudes run from 4.4 for Alpha Centauri to $-6.9$ for Rigel and Deneb. Only six of them lie within 10 pc, and six lie beyond 100 pc. Deneb, at 433 pc, sends out about 50000 times as much light in $V$ as the Sun. Proxima sends out about 20000 times less.

From Rigel at $M_V = -6.93$ to Wolf 359 at 16.60 is 23.53 magnitudes, a factor of $10^{0.4 \times 23.53} = 2.6 \times 10^9$ in light. The bright stars of our sky are a few rare giants seen from far away, and a few ordinary stars that happen to be near. The common stars are faint and near, and we see none of them with the eye. Chapter 8 sorts the stars by their absolute magnitude and their colour.

::: check chk:dst-luminosity
1. A star has $m_V = 7.0$ and $M_V = 2.0$. How far away is it?
2. Two stars have the same absolute magnitude. One is at 5 pc and the other at 50 pc. Which looks brighter, and by how many magnitudes?
3. A star has $M_V = -0.2$. How many times as much light in $V$ does it send out as the Sun?
4. Dust between us and a star dims it by $A_V = 1.0$ magnitude, but we forget the dust. Do we find its distance too large or too small?
:::
