---
title: Spectra
---

::: figure fig:spc-opening {fig=a1-05-opening width=1}
The spectrum of the Sun from $\qty{380}{nm}$ to $\qty{700}{nm}$, cut into five rows of $\qty{64}{nm}$ that run from violet at the top left to red at the bottom right. The data are the Kitt Peak atlas of the Sun seen as a star, the flux divided by the continuum, averaged over boxes of $\qty{0.05}{nm}$ [@kurucz2005]. Each box has the colour of its wavelength and is darker by the share of the light that is missing, so a line that takes away all the light would be black. The colours only picture the wavelengths: the true brightness, which falls off towards the violet and the red, is not drawn. The letters are those that Fraunhofer and later workers gave to the darkest lines. The band B near $\qty{687}{nm}$ comes from the oxygen of the Earth's air, not from the Sun.
:::

In 1835 the French philosopher Auguste Comte wrote that we can learn the shapes, the distances, the sizes and the motions of the stars, but never their chemical make-up [@hearnshaw2010]. He was wrong within 24 years. In 1859 Gustav Kirchhoff found sodium in the Sun, because two dark lines in its light sit at the wavelengths of the two bright lines of a sodium flame [@hearnshaw2010].

@fig:spc-opening shows those lines and thousands of others. It spreads the light of the Sun by wavelength, from violet to red, and darkens each wavelength by the share of light that is missing. Look first for the pair marked D near $\qty{589}{nm}$: these are the two lines of sodium. But dark lines cross the colours everywhere, many and close together in the violet and blue, fewer in the red.

So the question of this chapter is: how do astronomers know what a star is made of? The answer is in the lines. Each kind of atom takes light out at its own set of wavelengths, so the dark lines of a star are a fingerprint of the gases in its outer layers. The smooth glow under the lines gives the temperature, and a small shift of all the lines gives the speed of the star towards us or away from us.

We start with the tools: @sec:spc-prism-grating spreads light into a spectrum with a prism and a grating. Then @sec:spc-blackbody reads the temperature of a hot body from the colour of its glow, and its power from the temperature. @sec:spc-lines gives Kirchhoff's three laws of spectra and explains the lines of hydrogen. With them, @sec:spc-sun-lines reads the make-up of the Sun from its dark lines. @sec:spc-doppler measures the speed of a star along the line of sight from the shift of its lines. In the lab of @sec:spc-dvd-lab you build a spectroscope from a piece of a DVD and a phone, and @sec:spc-misconceptions corrects common wrong ideas.

## Goals

After this chapter you can:

- make a spectrum with a grating, and compute the angle of each order from the grating equation;
- describe the spectrum of a hot dense body, find its temperature from the peak with Wien's law, and its power from the Stefan-Boltzmann law;
- state Kirchhoff's three laws of spectra and say when each kind of spectrum appears;
- explain the lines of hydrogen by the levels of the Bohr model, and find an element from its lines;
- measure a radial velocity and a redshift from the shift of a line, and the speed of the edge of the Sun from its two edges;
- build a spectroscope from a piece of a DVD and a phone, calibrate it with the lines of mercury, and see the lines of street lamps.

## Are you ready?

This chapter uses the wavelength and the frequency of light, the Doppler effect of sound, the speed of the Earth on its orbit and the components of a velocity. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:spc-ready
1. Red light has the wavelength $\qty{656}{nm}$ and moves at $c = \const[3]{c}$. Find its frequency. (M2, @eq:weq-omega-vk)
2. A siren of $\qty{1000}{Hz}$ moves away from you at a twentieth of the speed of sound, in still air. What frequency do you hear? (M2, @eq:wsp-doppler)
3. A star moves away from us at $\qty{30}{km/s}$. Find its speed as a fraction of the speed of light. Why does the eye see no change in its colour? (M2, @sec:wsp-light-doppler)
4. The Earth goes once around the Sun in a year, on a nearly round orbit of radius $\qty{1}{au}$. Find its speed in kilometres per second. (@ex:sky-orbit-speed)
5. A star moves at $\qty{50}{km/s}$ in a direction $\qty{60}{°}$ from the line from you to the star. Find the part of its velocity along that line and the part across it. (math3:S19)
:::

## Predict

@fig:spc-predict shows three spectra on one scale of wavelength: the glowing wire of a lamp, a sodium street lamp of the old orange kind, and the Sun.

::: figure fig:spc-predict {fig=a1-05-predict width=0.8}
Three spectra from $\qty{400}{nm}$ to $\qty{700}{nm}$. Top, the glowing wire of a lamp, a model: an unbroken band of colour. Middle, a low-pressure sodium lamp, a model: the two sodium lines at $\qty{588.995}{nm}$ and $\qty{589.592}{nm}$ in air [@kramida2026], which merge into one bright line at this scale. Bottom, the Sun, from the atlas of @fig:spc-opening averaged over boxes of $\qty{0.2}{nm}$ [@kurucz2005].
:::

Before you read on, write down your answers. Why does the wire give every colour, while the sodium lamp gives only one? Why does the light of the Sun have a dark line at the place of the bright line of the lamp? Would a cloud of cool sodium gas in front of the wire change its spectrum, and how? @sec:spc-lines and @sec:spc-sun-lines answer them.
