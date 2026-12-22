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

## The Doppler shift

::: exercise exr:spc-earth-orbit (The Earth moves too) {level=1 kind=computation}
The Earth goes around the Sun at $\qty{29.8}{km/s}$ (@ex:sky-orbit-speed). A far star lies in the plane of the orbit, in the direction of the long arrow of @fig:spc-exr-earth-orbit. (a) At which of the places A to D does the Earth move straight towards the star, and at which straight away from it? (b) By how much does the motion of the Earth shift the line H$\alpha$ of the star, at $\qty{656.28}{nm}$, at those two places? (c) The star moves away from the Sun at $\qty{20.0}{km/s}$. What radial velocity does an observer on the Earth measure at A, B, C and D? (d) Why must astronomers correct every measured radial velocity for the motion of the Earth?
:::

::: figure fig:spc-exr-earth-orbit {fig=a1-05-exr-earth-orbit width=0.5}
The orbit of the Earth around the Sun, seen from the north, with the Earth at four places a quarter of a year apart and the arrow of its velocity at each. The long arrow points to a far star in the plane of the orbit. Not to scale (@exr:spc-earth-orbit).
:::

::: exercise exr:spc-resolving-speed (The smallest speed a spectrograph sees) {level=1 kind=computation}
A spectrograph of resolving power $R$ separates two lines whose wavelengths differ by $\lambda/R$ (@sec:spc-prism-grating). (a) Show that the radial velocity that shifts a line by $\lambda/R$ is $c/R$, the same for every line. (b) Find it for $R = 1000$ and for $R = 100\,000$. (c) What resolving power does it take to separate the two edges of the Sun in @ex:spc-sun-edge, whose lines H$\alpha$ differ by $\qty{0.0088}{nm}$?
:::

::: exercise exr:spc-galaxy-lines (Two lines of a galaxy) {level=2 kind=computation}
The lines K and H of ionized calcium are at $\qty{393.366}{nm}$ and $\qty{396.847}{nm}$ in air at rest [@kramida2026]. In the spectrum of a galaxy they are at $\qty{399.27}{nm}$ and $\qty{402.80}{nm}$, read to $\qty{0.01}{nm}$. (a) Find the redshift from each line. (b) Find the radial velocity from each line by @eq:spc-radial-velocity. (c) What uncertainty in the speed does the reading to $\qty{0.01}{nm}$ give? Do the two lines agree? (d) Where do you expect the line H$\alpha$ of this galaxy, at rest at $\qty{656.28}{nm}$?
:::

::: exercise exr:spc-binary (Weighing a double star by its lines) {level=2 kind=data}
@fig:spc-exr-binary gives the radial velocities of the two stars of a double star, from the shifts of their lines over eight days. The readings are simulated. (a) Read the period $P$, the radial velocity $\gamma$ of the pair as a whole, and the half swings $K_\mathrm{A}$ and $K_\mathrm{B}$ of the two stars. (b) Both stars go around their common centre of mass. Which star is heavier, and by what factor (@ex:binary-masses)? (c) Take the orbits to be circles seen edge on. Each star moves on a circle of radius $K P/(2\pi)$. Find the distance $a$ between the two stars in au. (d) Find the two masses by Kepler's third law in the form of @ex:binary-masses. (e) How far apart, in nanometres, are the two lines H$\alpha$ when the two stars move fastest along the line of sight?
:::

::: figure fig:spc-exr-binary {fig=a1-05-exr-binary width=1}
The radial velocities of the two stars A and B of a double star against the time, simulated with an uncertainty of $\qty{3}{km/s}$ for each reading, with the curves that fit them. The dashed horizontal line is the radial velocity of the pair as a whole (@exr:spc-binary).
:::

::: exercise exr:spc-sun-synodic (The Earth follows the edge of the Sun) {level=3 kind=derivation}
@ex:spc-sun-edge finds the period of the Sun from the shifts of its two edges. The Earth goes around the Sun in the same sense as the Sun turns. Take the axis of the Sun at right angles to the line of sight. (a) The Earth moves at $v_\mathrm{E}$ across the line to the Sun, at the distance $d = \qty{1}{au}$. Show that this motion adds $+v_\mathrm{E} R_\odot/d$ to the radial velocity of one edge and $-v_\mathrm{E} R_\odot/d$ to the other. (b) Show that $v_\mathrm{E} R_\odot/d = 2\pi R_\odot/(\qty{1}{yr})$, and find it in km/s. (c) Show that the edges give the period $P_\mathrm{syn}$ of the turn of the Sun as seen from the moving Earth, and that the period $P_\mathrm{sid}$ against the stars follows from $1/P_\mathrm{sid} = 1/P_\mathrm{syn} + 1/(\qty{1}{yr})$. (d) Take $P_\mathrm{syn} = \qty{25.2}{d}$. Find $P_\mathrm{sid}$.
:::
