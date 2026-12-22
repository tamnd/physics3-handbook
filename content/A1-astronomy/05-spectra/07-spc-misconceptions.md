---
title: Misconceptions about spectra
---

Almost all that astronomers receive from a star is its light. So a wrong idea about the light leads to a wrong idea about the star, and some wrong ideas about light are common. Each box below names one, says why it fails, and points to the section that settles it.

::: misconception mis:spc-red-hot (Red stars are hot and blue stars cool)
"Red means hot and blue means cold, as on a tap." For a glowing body it runs the other way. Betelgeuse is red and has the colour index $B - V = 1.85$. Rigel is bluish white and has $B - V = -0.03$ [@hoffleit1991]. Which one is hotter? By Wien's law, @eq:spc-wien, the peak of a black body moves to shorter wavelengths as it gets hotter. So the red star is the cooler one, and the blue star the hotter, @sec:spc-blackbody. The red and blue marks on a tap are a code for people, not a law of light.
:::

::: misconception mis:spc-line-gap (The dark lines are gaps with no light)
"A dark line is a place in the spectrum where the star sends no light at all." But the lines are dark only beside the bright light around them. Even at the centre of the D2 line of sodium, the flux of the Sun is 4.5 percent of the continuum. At the centre of D1 it is 5.3 percent [@kurucz2005], @fig:spc-mis-line-depth. Why, then, is there a line? The gas above the surface of the Sun takes light out at these wavelengths. It sends part of it out again, but it is cooler than the layers below, so it sends out less, @sec:spc-sun-lines.
:::

::: figure fig:spc-mis-line-depth {fig=a1-05-mis-line-depth width=0.8}
The sodium D lines in the Kitt Peak atlas of the Sun seen as a star, at its full step of $\qty{0.0005}{nm}$ [@kurucz2005]: the flux divided by the continuum against the wavelength in air. The dots mark the bottoms of the two lines, 0.045 for D2 at $\qty{588.995}{nm}$ and 0.053 for D1 at $\qty{589.592}{nm}$. Neither line reaches zero.
:::

::: misconception mis:spc-colour-makeup (The colour of a star tells its make-up)
"A blue star is made of other elements than a red one." But the colour of a hot body comes from its temperature, @sec:spc-blackbody. An iron poker in a fire glows red, then orange, then yellowish white as it heats, and it stays iron all the time. To learn the make-up, look at the lines, not at the colour of the glow. Each element has its own wavelengths, so the lines of hydrogen, sodium and iron are found by their places in the spectrum, @sec:spc-lines.
:::

::: misconception mis:spc-doppler-colour (A star that moves away looks redder)
"A star that moves away from us looks redder, and one that comes nearer looks bluer." The Doppler shift does multiply every wavelength by $1 + z$. But for a star $z$ is small, and the glow of a star is a broad curve. At $\qty{100}{km/s}$, close to the radial velocity of Barnard's star, $z = 3.3 \times 10^{-4}$. The peak of a 5772 K black body then moves from $\qty{502.0}{nm}$ to $\qty{502.2}{nm}$, @fig:spc-mis-doppler-colour. The eye cannot see that. The shift shows in the narrow lines, measured with a spectrograph, @sec:spc-doppler.
:::

::: figure fig:spc-mis-doppler-colour {fig=a1-05-mis-doppler-colour width=1}
The glow of a black body at 5772 K by Planck's law, each curve divided by its own peak, against the wavelength. The curve of a source moving away at $\qty{100}{km/s}$ lies on the curve at rest: its peak moves by $\qty{0.2}{nm}$. Only a redshift of 0.1, as for a far galaxy, moves the peak by $\qty{50}{nm}$, from $\qty{502}{nm}$ to $\qty{552}{nm}$. The shaded band is the visible light.
:::

::: misconception mis:spc-hot-gas (A hot gas always gives a continuous spectrum)
"Anything hot glows with all the colours." A hot solid, a liquid or a dense gas does. But a hot thin gas does not: it gives bright lines on a dark ground, at the wavelengths of its atoms. You can see this in the street. A sodium street lamp of the old kind gives the yellow D lines and little else, @fig:spc-predict. A neon sign gives the red lines of neon. This is one of Kirchhoff's three laws, @sec:spc-lines.
:::

::: misconception mis:spc-black-body (Black bodies are black)
"A black body is a black object." The name says only that the body takes in all the light that falls on it and reflects none. It still glows, by its own temperature. Then why does it look black? At room temperature, $\qty{300}{K}$, its glow peaks near $\qty{9.7}{\mu m}$ in the infrared by @eq:spc-wien. The eye cannot see this glow, so the body looks black. The Sun glows close to a black body at 5772 K, and it is the brightest thing in the sky, @sec:spc-blackbody.
:::
