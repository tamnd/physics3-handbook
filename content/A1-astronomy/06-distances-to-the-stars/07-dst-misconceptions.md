---
title: Misconceptions about the distances of the stars
---

The distances of the stars are far outside daily life, and wrong ideas about them are common. Each box below names one, says why it fails and points to the section that settles it.

::: misconception mis:dst-same-distance (The stars are all at the same distance)
"The stars sit on one dome, all at the same distance." The sky looks like a dome because the eye cannot judge the distance of a point of light. The parallaxes say otherwise. Proxima Centauri is $\qty{1.30}{pc}$ away and Sirius $\qty{2.64}{pc}$ [@reyle2021], while Deneb is about $\qty{430}{pc}$ away [@vanleeuwen2007]. Even the stars of Orion lie between 77 and 714 pc, @fig:dst-mis-constellations. The parallax of @sec:dst-parallax measures each distance on its own.
:::

::: misconception mis:dst-light-year-time (A light-year is a time)
"A light-year is a long time." It is a distance: the path of light in a year of 365.25 days. That is $\const[4]{c} \times 365.25 \times \qty{86400}{s} = \qty{9.461e15}{m}$, and one parsec is 3.26 light-years. Proxima Centauri is 4.25 light-years away, so its light left it 4.25 years before it reaches us. The time is a consequence of the distance, not the meaning of the word, @sec:dst-parsec.
:::

::: misconception mis:dst-parallax-visible (You can see the parallax with your eyes)
"With sharp eyes and patience you could watch the near stars shift over the year." The largest parallax of any star, that of Proxima Centauri, is $\qty{0.768}{″}$ [@reyle2021]. The eye splits two points about $\qty{60}{″}$ apart (@sec:tel-resolution), 78 times more. Even the whole swing over the year, twice the parallax, is 39 times too small. Every parallax is smaller than the blur of the air, about $\qty{1}{″}$ (@sec:tel-resolution). Even with telescopes the first parallax came only in 1838 [@fraknoi2022, Section 19.2], @sec:dst-parallax.
:::

::: misconception mis:dst-error-distance (A larger parallax error means a farther star)
"A star whose parallax has twice the error is twice as far away." The error of a parallax comes from the instrument and the light of the star, not from the distance. In the Hipparcos catalogue Mizar has the error $\qty{0.00171}{″}$ at 26 pc, and Antares $\qty{0.00100}{″}$ at 170 pc [@vanleeuwen2007]. Mizar has the larger error but is 6.5 times nearer. What grows with the distance is the relative error $\sigma_\varpi/\varpi$: 4.5 percent for Mizar and 17 percent for Antares, @sec:dst-gaia.
:::

::: misconception mis:dst-bright-near (Bright stars are near and faint stars far)
"The brightest stars of the sky are the nearest, and the faint ones are far away." The apparent magnitude mixes the light of a star with its distance, @eq:dst-distance-modulus. Proxima Centauri, the nearest star, has $m_V = 11.13$ and needs a telescope [@reyle2021]. Deneb, more than 300 times as far away as Proxima, has $m_V = 1.25$ [@esa1997]. Six of the 22 brightest stars lie beyond 100 pc, @fig:dst-absolute-apparent and @sec:dst-luminosity.
:::

::: misconception mis:dst-constellations (A constellation is a group of stars)
"The stars of a constellation are close together in space." A constellation is a pattern of directions, seen from one place. The three stars of the belt of Orion look side by side, but Mintaka is about 212 pc away, Alnitak about 226 pc and Alnilam about 606 pc [@vanleeuwen2007], @fig:dst-mis-constellations. Five stars of the Big Dipper do lie between 24 and 27 pc, but Dubhe and Alkaid, at its two ends, are farther. The parallax of @sec:dst-parallax gives each of these distances. Seen from another star, the patterns would change.
:::

::: figure fig:dst-mis-constellations {fig=a1-06-mis-constellations width=1}
Two constellations seen side on: the distance of each star from its Hipparcos parallax [@vanleeuwen2007] against its place on the sky, with east on the left. The bars span the distances for the parallax plus and minus its standard error. (a) The nine bright stars of Orion lie between 77 and 714 pc. (b) Five stars of the Big Dipper lie between 24 and 27 pc, with Alkaid at 32 pc and Dubhe at 38 pc. The size of a dot grows with the brightness of the star.
:::
