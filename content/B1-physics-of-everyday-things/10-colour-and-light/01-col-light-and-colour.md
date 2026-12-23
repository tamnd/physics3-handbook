---
title: Light and colour
---

Hold an old CD in a beam of sunlight, and a band of colours sweeps across the wall as you tilt it. A glass of water on a sunny sill throws a small band of colours onto the floor. In each band the colours come in the same order: red, orange, yellow, green, blue and violet. Nobody added paint to the sunlight. The colours were in it all along, mixed so well that the mix looks white. What, then, is a colour, and where does it live: in the light, or in the eye?

## Wavelength and colour

Light is a wave, a wave of electric and magnetic fields that runs through empty space at $\const{c}$. E3 builds it up from the fields (@sec:lit-em-wave). Here we need only two of its numbers. The wavelength $\lambda$ is the length of one cycle along the beam. The frequency $f$ is the number of cycles that pass each second. As for sound in @eq:mus-wave-speed, they are tied by the speed:
$$ f = \frac{c}{\lambda} . $$ {#eq:col-frequency}
The eye sees light with wavelengths from about $\qty{380}{nm}$ to about $\qty{750}{nm}$. A nanometre is a millionth of a millimetre. A thousand waves of green light, at $\qty{500}{nm}$ each, span half a millimetre, about five sheets of paper.

Each wavelength on its own gives the eye one colour, the colour of a pure line in @fig:col-spectrum. The longest waves look red and the shortest look violet. The names cover ranges, and their edges are a matter of taste. In this chapter red runs from $\qty{620}{nm}$ to $\qty{750}{nm}$, green from $\qty{495}{nm}$ to $\qty{570}{nm}$ and blue from $\qty{450}{nm}$ to $\qty{495}{nm}$.

::: figure fig:col-spectrum {fig=b1-10-spectrum width=1}
The visible spectrum on an axis of wavelength from $\qty{350}{nm}$ to $\qty{800}{nm}$. The band from $\qty{380}{nm}$ to $\qty{750}{nm}$ is split into the ranges named violet, blue, green, yellow, orange and red, with the wavelengths of their edges. A second scale gives the frequency, from $\qty{7.9e14}{Hz}$ at the violet end to $\qty{4.0e14}{Hz}$ at the red end. Beyond the ends lie the ultraviolet and the infrared, which the eye does not see.
:::

By @eq:col-frequency the red end at $\qty{750}{nm}$ has $f = \qty{4.0e14}{Hz}$, and the violet end at $\qty{380}{nm}$ has $\qty{7.9e14}{Hz}$. The ratio is 1.97, a little less than 2. So all the colours we see fit in less than one octave, in the language of the last chapter, while the ear hears about ten.

## The light of the Sun

Split sunlight with a prism, and every colour of @fig:col-spectrum is there, with no gaps that the eye can see. To find how much of each colour there is, a spectrometer measures the power that falls on a square metre in each nanometre of wavelength. @fig:col-sun plots this spectrum from the data set `solar-g173`. Its two curves are the standard spectra of the ASTM, one above the air and one on the ground [@astm2003].

::: figure fig:col-sun {fig=b1-10-sun width=1}
The spectrum of sunlight against the wavelength from $\qty{280}{nm}$ to $\qty{1200}{nm}$, from the data set `solar-g173`, in watts on each square metre for each nanometre. The upper curve is the light above the air. The lower curve is the light on the ground with the Sun $\qty{48}{°}$ from the point overhead. The band of visible light is shaded. Dips in the lower curve near $\qty{760}{nm}$, $\qty{940}{nm}$ and $\qty{1130}{nm}$ are marked with the gases that absorb there.
:::

Above the air the spectrum peaks at $\qty{451}{nm}$, in the blue, at $\qty{2.14}{W/m^2}$ in each nanometre. It falls slowly toward the red and the infrared. Of the $\qty{1348}{W/m^2}$ above the air, 46 percent lies in the visible band, 48 percent in the infrared and 6 percent in the ultraviolet. On the ground the total is about $\qty{1000}{W/m^2}$, and the shape has changed. Ozone high in the air removes almost all the light below $\qty{300}{nm}$. Oxygen cuts a narrow notch at $\qty{760}{nm}$, and water vapour cuts wide bands in the infrared. The blue end has lost more than the red end, for a reason that @sec:col-scattering explains.

Sunlight is white because it holds all the visible wavelengths in roughly equal amounts. White is not one wavelength. It is the name the eye gives to a broad mix with nothing much missing.

## Three kinds of cone

At the back of the eye, the retina holds two kinds of cells that catch light. The rods are many and sensitive, and they work in dim light, but they cannot tell one colour from another. That is why a garden at night looks grey. The cones work in daylight, and they come in three kinds, called L, M and S for long, middle and short waves.

@fig:col-cones shows how strongly each kind of cone responds to light of each wavelength, from the data set `cone-fundamentals` [@cie2006]. The S cones peak at $\qty{445}{nm}$, the M cones at $\qty{545}{nm}$ and the L cones at $\qty{570}{nm}$. The curves are broad, and the L and M curves overlap over most of the spectrum.

::: figure fig:col-cones {fig=b1-10-cones width=1}
The relative sensitivity of the three kinds of cone against the wavelength, from the data set `cone-fundamentals`. Each curve is scaled so that its peak is 1. The S curve peaks at $\qty{445}{nm}$, the M curve at $\qty{545}{nm}$ and the L curve at $\qty{570}{nm}$. The S curve falls to almost nothing above $\qty{550}{nm}$, while the L and M curves overlap over most of the visible band.
:::

A cone does not know the wavelength of the light it catches. It reports one number: how strongly it is excited. Light at $\qty{580}{nm}$ excites the L cones to 0.97 of their peak and the M cones to 0.65. Light at $\qty{540}{nm}$ gives 0.88 and 1.00. The brain compares the three reports and names a colour from them, and this is called **colour vision**. So colour is a response of the eye and the brain to a mix of light. The light carries the wavelengths, and the eye makes the colour.

## Two lights that look the same

If the eye has only three numbers to go on, two different spectra that give the same three numbers must look the same. Such a pair is called a **metamer**. @fig:col-metamer shows one. On the left is a pure yellow line at $\qty{580}{nm}$. On the right is a mix of a green line at $\qty{540}{nm}$ and a red line at $\qty{630}{nm}$, with no yellow light in it.

::: figure fig:col-metamer {fig=b1-10-metamer width=1}
Two lights that look the same yellow. (a) A single line at $\qty{580}{nm}$ with a power of 1, and below it the responses of the L, M and S cones as bars. (b) A line at $\qty{540}{nm}$ with a power of 0.586 and a line at $\qty{630}{nm}$ with a power of 1.131, and below it their responses. The L bars are equal at 0.97, the M bars are equal at 0.65, and the S bars are both too small to see. The responses come from the data set `cone-fundamentals`.
:::

::: example ex:col-metamer (Yellow from green and red)
A yellow line at $\qty{580}{nm}$ has a power of 1. What powers of a green line at $\qty{540}{nm}$ and a red line at $\qty{630}{nm}$ give the same L and M responses?

*Estimate.* The yellow line excites L more than M. Green excites M a little more than L, and red excites almost only L. So we need some of each, with a little more red than green.

*Solution.* Read the sensitivities from the data. At $\qty{580}{nm}$, L is 0.9694 and M is 0.6533. At $\qty{540}{nm}$ they are 0.8810 and 0.9952, and at $\qty{630}{nm}$ they are 0.4007 and 0.0621. With the powers $a$ of green and $b$ of red, the two responses must match:
$$ 0.8810\,a + 0.4007\,b = 0.9694 , \qquad 0.9952\,a + 0.0621\,b = 0.6533 . $$
The second line gives $a = 0.6565 - 0.0624\,b$. Put it into the first, and $0.5784 + 0.3457\,b = 0.9694$, so $b = 1.131$ and $a = 0.586$.

*Check.* The L response of the mix is $0.8810 \times 0.586 + 0.4007 \times 1.131 = 0.9695$, and the M response is $0.9952 \times 0.586 + 0.0621 \times 1.131 = 0.6534$. Both match. The S cones see 0.0030 from the mix and 0.0001 from the yellow line. Blue light at $\qty{445}{nm}$ gives them 0.99, so both are far too small to notice.
:::

The mix carries 1.72 units of power against 1 for the line, but it looks the same yellow. No instrument that reads wavelengths would call the two lights alike. The eye cannot tell them apart. Every screen in your house depends on this, as a later section of the chapter shows. White works the same way: sunlight and a mix of a few lines can both look white.

::: check chk:col-light
1. Find the frequency of green light at $\qty{530}{nm}$.
2. A light excites the S cones strongly and the L and M cones weakly. Roughly what wavelength does it have, and what colour does it look?
3. Can a single wavelength ever look white? Give a reason from @fig:col-cones.
:::
