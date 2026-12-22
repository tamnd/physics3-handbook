---
title: Problems
---

## Line spectra

::: exercise exr:spc-paschen (The first line of Paschen) {level=1 kind=computation}
A hydrogen atom falls from the level $n = 4$ to the level $n = 3$. (a) Use @eq:spc-levels to find the energy of the photon in electronvolts. (b) Find its wavelength in vacuum. (c) NIST gives this line, Paschen $\alpha$, at $\qty{1875.13}{nm}$ in air [@kramida2026]. Does the model agree, to the three figures of $\qty{13.6}{eV}$? (d) Can the eye see this line?
:::

::: exercise exr:spc-ionization (Pulling the electron off) {level=2 kind=computation}
(a) The Lyman series ends where the electron falls from far away, $n = \infty$, to the level 1. Find the wavelength of this limit from @eq:spc-levels and @eq:spc-photon-energy. (b) A photon of $\qty{80}{nm}$ meets a hydrogen atom in its ground state. Can it free the electron? If so, with what kinetic energy does the electron leave? (c) A cloud of cool hydrogen, with every atom in its ground state, lies in front of a hot star. Explain why it gives dark lines of the Lyman series but no dark Balmer lines. (d) How much energy must an atom take up from its ground state before it can absorb H$\alpha$?
:::

::: exercise exr:spc-mystery-lamp (A lamp of two gases) {level=2 kind=data}
@fig:spc-exr-mystery-lamp shows the visible lines of a lamp that holds two of the elements of @fig:spc-element-strips. (a) Read the wavelengths of the lines to about $\qty{2}{nm}$. (b) Which two elements are in the lamp? Name the lines that decide it. (c) A friend says that the yellow line near $\qty{588}{nm}$ shows sodium. What do the other lines say?
:::

::: figure fig:spc-exr-mystery-lamp {fig=a1-05-exr-mystery-lamp width=0.8}
The visible lines of a lamp that holds two gases, with wavelengths in air from the NIST Atomic Spectra Database [@kramida2026], on an axis with a tick every $\qty{10}{nm}$ (@exr:spc-mystery-lamp).
:::

::: exercise exr:spc-kirchhoff-cloud (Three views of one star) {level=1 kind=context}
A hot star sits inside a cloud of thin gas, cooler than the star, with a gap on one side, @fig:spc-exr-kirchhoff-cloud. Three observers look along the arrows. What kind of spectrum does each of them see? Which of Kirchhoff's laws of spectra applies in each case?
:::

::: figure fig:spc-exr-kirchhoff-cloud {fig=a1-05-exr-kirchhoff-cloud width=0.8}
A hot star in a cloud of thin gas, a sketch not to scale. Observer 1 looks at the star through the cloud, observer 2 at the cloud beside the star, with dark sky behind it, and observer 3 at the star through a gap in the cloud (@exr:spc-kirchhoff-cloud).
:::

## The lines of the Sun

::: exercise exr:spc-sodium-lamp (Photons from a street lamp) {level=2 kind=computation}
A sodium street lamp sends out light with the power $\qty{18}{W}$, nearly all of it in the D lines. Take the energy of each photon from @ex:spc-sodium-photon. (a) How many photons does the lamp send out each second? (b) You stand $\qty{10}{m}$ from the lamp, which sends its light evenly in all directions. How many of its photons enter your eye each second through a pupil $\qty{5}{mm}$ across? (c) Why does the light of the lamp look smooth and not grainy?
:::

::: exercise exr:spc-helium-mass (Helium by number and by mass) {level=3 kind=derivation}
Astronomers give the abundance of an element on a log scale: 12 plus the logarithm to base 10 of the number of its atoms for each atom of hydrogen. Hydrogen itself has 12. Asplund and co-workers give helium the abundance 10.914 [@asplund2021]. (a) How many helium atoms are there for each hydrogen atom? How many hydrogen atoms for each helium atom? (b) An atom of helium has 3.971 times the mass of an atom of hydrogen. Find the ratio $Y/X$ of the mass fractions. (c) With $Z = 0.0139$ and $X + Y + Z = 1$, find $X$ and $Y$, and compare them with the values of @sec:spc-sun-lines. (d) What fraction of the atoms of the Sun is hydrogen, if you leave out the heavier elements?
:::

## Lab: a DVD spectroscope

::: exercise exr:spc-lab-grating (A grating of 1000 lines) {level=1 kind=computation}
In the spectroscope of @lab:spc-dvd-spectroscope you replace the DVD with a transmission grating of 1000 lines per millimetre. (a) At what angle $\alpha$ must the light of the slit meet the grating, so that $\qty{550}{nm}$ leaves along the normal in the first order? (b) At what angles do $\qty{400}{nm}$ and $\qty{700}{nm}$ leave? How many pixels apart do they fall in the model phone, with $f = 3000$ pixels? (c) Does the second order of violet light at $\qty{380}{nm}$ overlap the first order of red light at $\qty{750}{nm}$?
:::

::: exercise exr:spc-lab-helium (Helium in the spectroscope) {level=2 kind=data}
@fig:spc-exr-lab-helium shows a row of the photo of a helium lamp, taken with the spectroscope of the sample record of @lab:spc-dvd-spectroscope. (a) Use the calibration of the sample record to find the wavelengths of the four lines, with their uncertainties. (b) NIST gives the brightest visible lines of He I at $\qty{447.148}{nm}$, $\qty{501.568}{nm}$, $\qty{587.562}{nm}$ and $\qty{667.815}{nm}$ in air [@kramida2026]. Match each line, and say which agree within two standard deviations. (c) Why does the last line read long? (d) In one photo of a helium lamp beside a low-pressure sodium lamp, could you tell the yellow line of helium from the D lines?
:::

::: figure fig:spc-exr-lab-helium {fig=a1-05-exr-lab-helium width=1}
A simulated row of the photo of a helium lamp through the spectroscope of the sample record, not a measurement: the brightness against the pixel $x$, with the readings of the four brightest lines (@exr:spc-lab-helium).
:::

::: exercise exr:spc-lab-doppler (A Doppler shift in pixels) {level=3 kind=estimation}
A source with the radial velocity $v_\mathrm{r}$, much less than $c$, shifts a line of wavelength $\lambda$ by $\lambda v_\mathrm{r}/c$ (@eq:spc-radial-velocity). (a) What radial velocity shifts H$\alpha$ at $\qty{656.279}{nm}$ by one pixel of the sample record? (b) How many pixels does a radial velocity of $\qty{2}{km/s}$ shift H$\alpha$? (c) The Earth moves on its orbit at $\qty{29.8}{km/s}$. How far does this speed shift H$\alpha$, in pixels? Estimate how many photos, each read to 1 pixel, would measure this shift to a third of itself, and how far the phone may turn between them.
:::
