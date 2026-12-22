---
title: Problems
---

## Prisms and gratings

::: exercise exr:spc-newton-band (The size of Newton's band) {level=2 kind=data}
Newton's band of colours, @fig:spc-exr-newton-band, fell on a wall 22 feet, or 264 inches, from the prism. The hole in the shutter was a quarter of an inch wide, and the prism stood close to it [@newton1672]. (a) Light of a single colour makes a round image of the Sun, as wide as the band. Each point of the hole sends a cone of sunlight as wide as the angle of the Sun. Find this angle, in minutes of arc, from the breadth of the band less the width of the hole. Compare it with the angle of the Sun, about half a degree. (b) The band is a row of such round images, one for each colour. Find the angle by which the prism turns violet light more than red light. (c) Newton expected a round spot. By what factor did the length of the band exceed its breadth?
:::

::: figure fig:spc-exr-newton-band {fig=a1-05-exr-newton-band width=1}
Newton's band of colours on the wall, to scale, from the sizes in his letter [@newton1672]. On his wall the band stood upright; here it lies flat, with violet on the left. The dashed circles are the round images that only violet light and only red light would make (@exr:spc-newton-band).
:::

::: exercise exr:spc-grating-angles (Six lines from one lamp) {level=1 kind=data}
A lamp is seen through a grating of 500 lines per millimetre, with its light falling square onto the grating. @fig:spc-exr-grating-angles gives the angles of six lines on one side of the straight beam, measured from it. (a) Take every line to be in the first order and find its wavelength from @eq:spc-grating. (b) Three of your wavelengths lie in the infrared, yet those lines look violet, blue and green. Show that they are the second order of the first three lines. (c) Which element is in the lamp? Compare with @fig:spc-element-strips.
:::

::: figure fig:spc-exr-grating-angles {fig=a1-05-exr-grating-angles width=1}
The lines of a lamp seen through a grating of 500 lines per millimetre, on one side of the straight beam, with the angle of each line from that beam (@exr:spc-grating-angles). The angles are a model of a measurement: they are computed from wavelengths in air of the NIST Atomic Spectra Database [@kramida2026] and rounded to 0.01°.
:::

::: exercise exr:spc-echelle (A coarse grating in a high order) {level=3 kind=computation}
A grating for high resolution, an echelle, has only 31.6 lines per millimetre but is used at large angles, near $\theta = \qty{63}{°}$. Take the light to fall square onto it, as @eq:spc-grating assumes; a real echelle is tilted, which changes the numbers but not the idea. (a) Which order of H-alpha, $\qty{656.279}{nm}$ in air, leaves nearest to $\qty{63}{°}$, and at what angle? (b) The beam lights $\qty{100}{mm}$ of the grating. Find the resolving power and the smallest difference of wavelength that it separates at H-alpha. (c) A line shifted by $\Delta\lambda$ belongs to a source that moves along the line of sight with the speed $v = c\,\Delta\lambda/\lambda$ (@eq:spc-radial-velocity). Which speed matches the $\Delta\lambda$ of part (b)? (d) Which wavelengths of the orders $m - 1$ and $m + 1$ leave at the same angle as H-alpha? Why does an echelle spectrograph need a second element that spreads the light at right angles to the first?
:::

## The glow of hot bodies

::: exercise exr:spc-three-curves (Three stars by their curves) {level=1 kind=data}
@fig:spc-exr-three-curves shows the spectra of three stars A, B and C, each scaled to the same peak height. Take each star as a black body. (a) Read the wavelength of each peak. (b) Find the temperature of each star from @eq:spc-wien. (c) Which star looks reddish, which white and which bluish? (d) A square metre of which star sends out the most power, and how many times as much as a square metre of the coolest star? Can you read this from the figure?
:::

::: figure fig:spc-exr-three-curves {fig=a1-05-exr-three-curves width=1}
The spectra of three stars A, B and C, taken as black bodies and each scaled so that its peak has the height 1, against the wavelength, with a grid line every 100 nm (@exr:spc-three-curves). The strip of colour marks the visible band.
:::

::: exercise exr:spc-giant (A giant at the temperature of the Sun) {level=1 kind=computation}
A giant star has the same surface temperature as the Sun, $\qty{5772}{K}$, and 10 times its radius. Take both as black bodies. (a) Do the two stars have the same colour? Where does the spectrum of each peak? (b) Compare the power that a square metre of the giant sends out with that of a square metre of the Sun. (c) How many times as luminous as the Sun is the giant? (d) A second star is as luminous as the giant but has the radius of the Sun. Find its temperature, and say where its spectrum peaks.
:::

::: exercise exr:spc-sun-from-flux (The temperature of the Sun from its flux) {level=2 kind=computation}
Above the air, sunlight brings the flux $F = \qty{1361}{W/m^2}$ to the Earth at the mean distance of $\qty{1}{au}$ [@kopp2011]. (a) The power of the Sun that crosses a sphere of radius $\qty{1}{au}$ also crosses the surface of the Sun. Show that each square metre of the surface sends out $M = F\,(\mathrm{au}/R_\odot)^2$, and compute $M$ with $\mathrm{au} = \const{au}$ and $R_\odot = \const{R_sun}$. (b) Find the effective temperature of the Sun from @eq:spc-stefan. (c) Over the eleven-year cycle of the activity of the Sun, $F$ changes by about 0.1 percent [@kopp2011]. By how many kelvin does the effective temperature change?
:::

::: exercise exr:spc-stefan-program (Adding up Planck's curve) {level=3 kind=computation}
Write a short program, or a spreadsheet, that adds up $\pi B_\lambda$ of @eq:spc-planck in strips $\qty{1}{nm}$ wide, each with the value at its middle. (a) For $T = \qty{5772}{K}$, add the strips from $\qty{10}{nm}$ to $\qty{100}{\mu m}$, and compare the sum with $\sigma T^4$ of @eq:spc-stefan. (b) What fraction of the power of a black body at $\qty{5772}{K}$ lies in the visible band, from $\qty{400}{nm}$ to $\qty{700}{nm}$? (c) Find the same fraction for a lamp filament, taken as a black body at $\qty{2800}{K}$. (d) What do (b) and (c) say about a filament lamp as a source of light for the eye?
:::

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
@ex:spc-sun-edge finds the period of the Sun from the shifts of its two edges. The Earth goes around the Sun in the same sense as the Sun turns. Take the axis of the Sun at right angles to the line of sight. (a) The Earth moves at $v_\mathrm{E}$ across the line to the Sun, at the distance $d = \qty{1}{au}$. Show that this motion adds $+v_\mathrm{E} R_\odot/d$ to the radial velocity of one edge and $-v_\mathrm{E} R_\odot/d$ to the other. (b) Show that $v_\mathrm{E} R_\odot/d = 2\pi R_\odot/(\qty{1}{yr})$, and find it in km/s. (c) Show that the edges give the period $T_\mathrm{syn}$ of the turn of the Sun as seen from the moving Earth, and that the period $T_\mathrm{sid}$ against the stars follows from $1/T_\mathrm{sid} = 1/T_\mathrm{syn} + 1/(\qty{1}{yr})$. (d) Take $T_\mathrm{syn} = \qty{25.2}{d}$. Find $T_\mathrm{sid}$.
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
