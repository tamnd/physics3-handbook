---
title: Misconceptions about light and telescopes
---

Many wrong ideas about light and telescopes sound right, because they come from everyday life. Each box below names a common idea, says why it fails and points to the section that settles it.

::: misconception mis:tel-magnify (A telescope is there to magnify)
"The best telescope is the one that magnifies the most." The eyepiece sets the magnification, and a new eyepiece can raise it as far as one likes. So it says little about the telescope, and a high magnification also enlarges the blur of the air [@fraknoi2022, Section 6.1]. The stars stay points of light at any magnification. The main jobs of a telescope are to gather light and to split fine detail. A mirror $\qty{8.4}{m}$ wide gathers 1.44 million times as much light as an eye with a pupil $\qty{7}{mm}$ wide. By @eq:tel-gain it shows stars 15.4 magnitudes fainter, @sec:tel-light-gathering.
:::

::: misconception mis:tel-magnitude-bigger (A bigger magnitude means a brighter star)
"A star of magnitude 2 is brighter than a star of magnitude 1." The scale of magnitudes runs the other way. By @eq:tel-magnitude-difference a larger magnitude means a smaller flux, and the brightest stars have negative magnitudes. Sirius has the visual magnitude $-1.46$ and Polaris $2.02$ [@hoffleit1991]. Polaris has the larger number, but Sirius sends us $10^{0.4 \times 3.48} = 24.7$ times as much light, @sec:tel-magnitudes.
:::

::: misconception mis:tel-twinkle (Stars twinkle because their light pulses)
"A star twinkles because it flickers like a flame." The light of a star is steady, and the twinkling comes from the air. Cells of air from a few centimetres to a metre or two across drift in the wind. They are warmer or cooler than the air around them, so they bend the light a little. A star is so far away that its light reaches the eye as one thin beam. The moving cells bend this beam into the eye and out of it. A planet shows a small disc, and many beams from it reach the eye. When one misses, the others still arrive, so a planet shines more steadily, @fig:tel-mis-twinkle. Above the air the stars do not twinkle [@fraknoi2022, Sections 6.2 and 6.5]. The same cells blur the images of large telescopes on the ground, @sec:tel-resolution.
:::

::: figure fig:tel-mis-twinkle {fig=a1-04-mis-twinkle width=0.9}
(a) The light of a star reaches the eye as one thin beam. Moving cells of air bend it, and at some moments it misses the eye (dashed): the star twinkles. (b) A planet shows a small disc, and many beams reach the eye. When one misses, the others still arrive. Not to scale.
:::

::: misconception mis:tel-space-closer (Telescopes go to space to be closer to the stars)
"A telescope in space sees better because it is nearer to the stars." Hubble orbits $\qty{483}{km}$ above the ground [@nasahubble2026]. The nearest star beyond the Sun, Alpha Centauri, is 4.4 light-years away, $\qty{4.16e13}{km}$ [@fraknoi2022]. So the orbit brings Hubble nearer by one part in $9 \times 10^{10}$, @fig:tel-mis-closer. Even JWST at L2, $\qty{1.5e6}{km}$ away, gains less than one part in 20 million. Telescopes go to space to get above the air, which absorbs most bands (@sec:tel-across-spectrum), blurs the images and glows in the infrared.
:::

::: figure fig:tel-mis-closer {fig=a1-04-mis-closer width=0.9}
Distances from the ground on a log scale. Hubble is at $\qty{483}{km}$, the Moon at $\qty{384400}{km}$, and the point L2, where JWST orbits, at $\qty{1.5e6}{km}$. The Sun is at $\qty{1}{au}$ and Alpha Centauri at 4.4 light-years.
:::

::: misconception mis:tel-inverse-distance (Starlight falls off with the distance)
"A star twice as far away looks half as bright." The light of a star spreads over a sphere, whose area grows with the square of its radius. So by @eq:tel-inverse-square the flux falls as $1/r^2$. A star twice as far away sends a quarter of the flux, not half. In magnitudes it is $2.5\log_{10} 4 = 1.505$ fainter, twice the $0.753$ that a fall as $1/r$ would give. Ten times as far means a hundredth of the flux, 5 magnitudes fainter, @sec:tel-flux-and-luminosity.
:::

::: misconception mis:tel-radio-sound (Radio telescopes listen to sound)
"A radio telescope listens to the sounds of space." Sound is a wave of pressure in a medium. In air at $\qty{20}{°C}$ it travels at $\qty{343}{m/s}$ (@sec:stw-air-columns), and it cannot cross empty space. Radio waves are electromagnetic waves, like light with longer wavelengths, and they cross empty space at $c$ (@sec:emw-spectrum). A radio telescope measures the electric field of the wave, @fig:tel-mis-radio-sound. A radio set turns a signal coded on the wave into sound in its loudspeaker. The radio waves from space carry no such code, and turned into sound they would be a hiss of static [@fraknoi2022, Section 6.4].
:::

::: figure fig:tel-mis-radio-sound {fig=a1-04-mis-radio-sound width=0.9}
(a) Sound is a wave of pressure in the air: the air is squeezed and stretched, and the wave moves at $\qty{343}{m/s}$. (b) A radio wave is an electromagnetic wave: an electric field that changes in empty space and moves at $c$. Not to scale.
:::
