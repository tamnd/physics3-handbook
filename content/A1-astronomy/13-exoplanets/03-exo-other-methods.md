---
title: Other ways to find planets
---

The wobble and the transit both favour large planets close to their stars. A planet far out swings its star slowly and rarely transits. Other methods reach other planets: those of dead stars, those far from their star, and those of faint stars across the galaxy. Each one fills a different corner of the census of @sec:exo-census.

## Pulsar timing

The first planets of another star were found around a dead one. A pulsar is a spinning neutron star, the core left by a supernova (@sec:die-neutron-stars), whose beam of radio waves sweeps past us once a turn. Its pulses keep time as well as an atomic clock. The pulsar PSR B1257+12 sends a pulse every 6.2 milliseconds. In 1992 Aleksander Wolszczan and Dale Frail found that its pulses ran early and late in a regular pattern [@wolszczan1992]. When the pulsar lies on the near side of its small circle, each pulse has a shorter way to come, and it arrives early.

The pattern held two periods, of 66.5 and 98.2 days. They are the orbits of two planets of about 4 Earth masses. The pulses run early and late by about 1.3 and 1.4 milliseconds [@konacki2003]. That is the time light takes to cross the radius of each small circle, seen along the line of sight. A third planet, lighter than the Moon, was found later. @fig:exo-pulsar shows the pattern of the two larger planets. Pulsars with planets are rare, and no one expected planets to survive a supernova. They probably formed later, from the debris.

::: figure fig:exo-pulsar {fig=a1-13-pulsar width=1}
How early or late the pulses of PSR B1257+12 arrive, over three years, computed from the two orbits of 66.5 and 98.2 days and redrawn from the published orbits [@konacki2003]. The beat of the two periods makes the pattern change from one cycle to the next.
:::

## Pictures

A picture of a planet must pick out a faint point beside a bright one. Seen from $\qty{10}{pc}$, Jupiter reflects a few billionths of the light of the Sun, and lies only half a second of arc from it. Two tricks make this possible. A coronagraph inside the telescope blocks the light of the star. Adaptive optics, @sec:tel-resolution, undoes the blur of the air. Even so, a planet that only reflects light is too faint. A young giant planet still glows with the heat of its formation. In the infrared it can be one ten-thousandth as bright as its star.

Taking a picture of the planet itself is **direct imaging**. In 2008 Christian Marois and his colleagues photographed three giant planets around the young star HR 8799, $\qty{41}{pc}$ away [@marois2008]. A fourth, closer to the star, followed in 2010 [@marois2010]. All four have masses of 5 to 10 Jupiters and orbit 15 to 70 au from the star (@fig:exo-hr8799). Over the years their motion around the star can be seen. Imaging finds young, heavy planets far from their stars, the opposite of what the wobble and the transit find.

::: figure fig:exo-hr8799 {fig=a1-13-hr8799 width=0.8}
The four planets of HR 8799, labelled b to e, seen by the James Webb Space Telescope at wavelengths from 4.1 to 4.6 micrometres, shown in grey [@balmer2025]. A coronagraph blocks the light of the star, marked by the star symbol. Credit: NASA, ESA, CSA, STScI, W. Balmer (JHU), L. Pueyo (STScI), M. Perrin (STScI); CC BY 4.0. Made grey and averaged in blocks of 3 x 3 pixels; labels replaced.
:::

## Lenses of gravity

Gravity bends light, as general relativity predicts. When a star passes almost exactly in front of a far star, its gravity acts as a lens. It focuses the light of the far star, which brightens for a few weeks and then fades, in a smooth and symmetric curve. A planet of the lens star adds a short spike of a few hours or days. Finding planets in this way is **gravitational microlensing**.

Such lining up is rare, so the surveys watch hundreds of millions of stars toward the crowded middle of the galaxy. In 2005 the light of one star rose and fell over a month, with a spike of one day near its end [@beaulieu2006]. The spike was the sign of a planet of about 5.5 Earth masses, at about $\qty{2.6}{au}$ from a faint red dwarf. @fig:exo-microlens shows a curve of that kind. Microlensing finds planets at 1 to 10 au around stars too faint for the other methods. It even finds planets that drift free, with no star. Each event happens once and is never repeated, so the planet cannot be studied again.

::: figure fig:exo-microlens {fig=a1-13-microlens width=0.8}
A microlensing light curve: the brightening of a far star as a red dwarf with a planet passes in front of it, computed for a lens like that of @beaulieu2006. The short spike near the end of the curve comes from the planet. The inset magnifies the spike.
:::

## Positions on the sky

The wobble of a star moves it across the sky as well as along the line of sight. The star circles at $a_\star$ from the barycentre, by @eq:exo-barycentre. At the distance $d$ its circle has the angular radius
$$ \alpha = \frac{m}{M + m}\, \frac{a}{d} , \qquad \frac{\alpha}{\qty{1}{″}} = \frac{m}{M + m}\, \frac{a/\qty{1}{au}}{d/\qty{1}{pc}} , $$ {#eq:exo-astrometry}
where the second form uses the parsec of @eq:dst-parallax. Seen from $\qty{10}{pc}$, Jupiter moves the Sun on a circle of $0.00095 \times 5.2/10 = \qty{0.00050}{″}$, half a thousandth of a second of arc. The satellite Gaia, @sec:dst-gaia, measures the positions of bright stars to about that precision. Unlike the wobble along the line of sight, the motion on the sky favours planets far out, since $\alpha$ grows with $a$. The full record of Gaia is expected to reveal thousands of giant planets in this way [@perryman2014].

::: check chk:exo-other-methods
1. Why does a pulse of a pulsar arrive early when the pulsar lies on the near side of its small circle?
2. Why is a young giant planet easier to photograph than an old one of the same mass?
3. Why can a planet found by microlensing not be observed again?
4. Find the angular radius of the circle of a star of 1 solar mass, $\qty{20}{pc}$ away, with a planet of 1 Jupiter mass at $\qty{3}{au}$.
:::
