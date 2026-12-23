---
title: Problems
---

Give each answer with the number of significant figures of the data. Take the flux of the Sun at 1 au as $F_\oplus = \qty{1361}{W/m^2}$ and the pupil of the dark-adapted eye as $\qty{7}{mm}$, unless the problem gives other values. Leave out the light that the air absorbs unless the problem asks for it, and treat the angles in the problems on telescopes as small.

## Flux and luminosity

::: exercise exr:tel-mercury (Sunlight on Mercury) {level=1 kind=computation}
Mercury is $\qty{0.307}{au}$ from the Sun at perihelion and $\qty{0.467}{au}$ at aphelion, @fig:tel-exr-mercury-orbit. (a) Find the flux of the Sun at each of the two points. (b) By what factor does the sunlight on Mercury change along its orbit? (c) How many times the flux at the Earth does Mercury receive at perihelion?
:::

::: figure fig:tel-exr-mercury-orbit {fig=a1-04-exr-mercury-orbit width=0.5}
The orbit of Mercury to scale, with the Sun at a focus: $\qty{0.307}{au}$ from the Sun at perihelion and $\qty{0.467}{au}$ at aphelion [@standish1992] (@exr:tel-mercury).
:::

::: exercise exr:tel-solar-panel (Solar panels on the way out) {level=2 kind=computation}
The solar panels of a spacecraft give $\qty{400}{W}$ at 1 au, square on to the Sun. (a) What do they give at the aphelion of Mars, $\qty{1.666}{au}$ from the Sun? (b) At what distance from the Sun do they give $\qty{40}{W}$? (c) These panels give $\qty{400}{W}$ from each $\qty{1.00}{m^2}$ at 1 au. What area of them does a craft need for $\qty{400}{W}$ at the mean distance of Jupiter, $\qty{5.203}{au}$?
:::

::: exercise exr:tel-torch (A torch is not a star) {level=3 kind=derivation}
A torch sends the power $P = \qty{1.0}{W}$ of light evenly into a cone of half angle $\alpha = \qty{10}{°}$, @fig:tel-exr-torch. At the distance $r$ the light falls on a cap of the sphere of radius $r$ about the torch. (a) Show that the area of the cap is $2\pi r^2 (1 - \cos\alpha)$, and so that the flux on it is $F = P / (2\pi r^2 (1 - \cos\alpha))$. Does it still fall as $1/r^2$? (b) Find the flux at $\qty{2.0}{m}$. Compare it with the flux of a lamp that sends the same power evenly in all directions. (c) Show that the cone of half angle $\qty{180}{°}$ gives back @eq:tel-inverse-square.
:::

::: figure fig:tel-exr-torch {fig=a1-04-exr-torch width=0.5}
A torch sends its light into a cone of half angle $\alpha$ about the dashed axis. At the distance $r$ the light falls on a cap of the sphere of radius $r$ about the torch (@exr:tel-torch). The cone is drawn wider than in the problem.
:::

## Magnitudes

::: exercise exr:tel-rigel-betelgeuse (Rigel and Betelgeuse) {level=1 kind=computation}
In the Bright Star Catalogue Rigel has $m_V = 0.12$ and $m_B = 0.09$, and Betelgeuse has $m_V = 0.50$ and $m_B = 2.35$ [@hoffleit1991], @fig:tel-orion. (a) Which star gives more flux in $V$, and by what factor? (b) The same for the band $B$. (c) A red giant like Betelgeuse can fade. If its $m_V$ grows by 1.2, by what factor does its flux in $V$ fall?
:::

::: exercise exr:tel-occultation (A double star behind the Moon) {level=2 kind=data}
As the Moon moves east among the stars, its edge can pass in front of a star and cut off its light. @fig:tel-exr-occultation is a model light curve of a double star that looks like one star of $m_V = 1.91$. The light falls to 0.880 of the total when the edge covers the first star, and to 0 when it covers the second, 4.4 s later. (a) Find the magnitude of each star. (b) Find the ratio of their fluxes. (c) The Moon moves $\qty{0.549}{″}$ a second against the stars. How far apart are the two stars along the direction of its motion?
:::

::: figure fig:tel-exr-occultation {fig=a1-04-exr-occultation width=0.8}
A model light curve of a double star as the edge of the Moon covers it, in units of the total light (@exr:tel-occultation). The light steps down to 0.880 when the first star is covered, and to 0 when the second is covered 4.4 s later. A model, not a measurement.
:::

::: exercise exr:tel-sun-moon (The Sun and the full Moon) {level=2 kind=computation}
JPL Horizons gives the Sun the mean magnitude $m_V = -26.74$ over 2027, and the full Moon $m_V = -12.86$ at its brightest that year [@horizons2026]. (a) How many times as much light in $V$ does the Sun give as the brightest full Moon? (b) Venus reaches $m_V = -4.57$ in 2027. How many times as bright as Venus is the full Moon? (c) How far from the Sun would you have to be for the Sun to look as bright as the full Moon does from the Earth?
:::

::: exercise exr:tel-many-stars (Many faint stars) {level=3 kind=derivation}
(a) Show that $N$ equal stars of magnitude $m_{X,1}$, too close to be seen apart, have the magnitude $m_X = m_{X,1} - 2.5 \log_{10} N$ together. (b) The faintest galaxies of @fig:tel-ladder are near magnitude 31. How many sources of that magnitude, together, would look like one star of magnitude 6? Leave out the difference between the AB and $V$ scales. (c) A star cluster holds 1000 stars of $m_V = 11$, too close to be seen apart, and no brighter stars. What is its magnitude? Can the eye see it in a dark sky?
:::

## Gathering light

::: exercise exr:tel-exit-pupil (The exit pupil of binoculars) {level=1 kind=computation}
The light that leaves the eyepiece of binoculars is a parallel beam, the exit pupil, of the diameter $d = D/M$, where $D$ is the diameter of the objective and $M$ the magnification, @fig:tel-exr-exit-pupil. (a) Find $d$ for binoculars 7 × 50 and 10 × 50. (b) An older observer has a pupil of $\qty{5}{mm}$ in the dark. What fraction of the light of the 7 × 50 binoculars enters the eye? (c) Find the gain in magnitudes of each pair over this observer's eye.
:::

::: figure fig:tel-exr-exit-pupil {fig=a1-04-exr-exit-pupil width=0.9}
One half of a pair of binoculars, not to scale (@exr:tel-exit-pupil). Parallel light of diameter $D$ enters the objective, meets at a focus, and leaves the eyepiece as a parallel beam of diameter $d$, the exit pupil. The pupil of the eye is here smaller than the beam, so the outer part of the light misses it.
:::

::: exercise exr:tel-limit-dark-sky (City and country) {level=2 kind=computation}
In the lab of @sec:tel-dark-sky-lab a reader finds the limiting magnitude 5.0 in a city and 6.5 at a dark site. The reader then uses a telescope of $\qty{15}{cm}$ aperture whose mirrors pass 80 percent of the light. (a) Find the gain of this telescope over the eye, with the losses. (b) Find the limiting magnitude with the telescope at each site. (c) By what factor would the aperture have to grow to give in the city the limit that the same telescope gives at the dark site?
:::

::: exercise exr:tel-moon-sensor (The Moon on a camera sensor) {level=2 kind=computation}
A telescope of $\qty{20}{cm}$ aperture has the focal length $f = \qty{2000}{mm}$. A camera at its focus has a sensor $\qty{23.5}{mm}$ by $\qty{15.6}{mm}$ with pixels $\qty{3.76}{\mu m}$ wide, @fig:tel-exr-sensor. (a) Use @eq:tel-image-scale to find the image scale in arcseconds per millimetre and in arcseconds per pixel. (b) The full Moon is $\qty{31.1}{′}$ across that night. How large is its image, and does it fit on the sensor? (c) Compare the size of a pixel with the diffraction limit of the telescope at $\qty{550}{nm}$.
:::

::: figure fig:tel-exr-sensor {fig=a1-04-exr-sensor width=0.9}
The camera sensor of @exr:tel-moon-sensor to scale, $\qty{23.5}{mm}$ by $\qty{15.6}{mm}$, with a square of 5 by 5 pixels of $\qty{3.76}{\mu m}$ enlarged 600 times.
:::

## Resolution

::: exercise exr:tel-headlights (Two headlights) {level=1 kind=computation}
The headlights of a car are $\qty{1.4}{m}$ apart. (a) At night the pupil is $\qty{7}{mm}$ across. From how far away could the eye resolve the two lights at $\qty{550}{nm}$, if it reached the diffraction limit? (b) The normal eye resolves about one minute of arc. From how far away does it resolve them? (c) Which answer is nearer to what you see, and why?
:::

::: exercise exr:tel-radio-dish (A radio telescope as sharp as Hubble) {level=2 kind=computation}
Hydrogen in the Galaxy sends out radio waves of wavelength $\qty{21}{cm}$. (a) What diameter would a single dish need to resolve the angle that Hubble resolves at $\qty{500}{nm}$, @ex:tel-hubble? (b) What angle, in minutes of arc, does a dish of $\qty{100}{m}$ resolve at $\qty{21}{cm}$? (c) Radio astronomers make images sharper than Hubble's. How, by @eq:tel-interferometer?
:::

::: exercise exr:tel-seeing-ao (Why adaptive optics works in the infrared) {level=2 kind=estimation}
At a good site the Fried parameter is $r_0 = \qty{10}{cm}$ at $\lambda = \qty{500}{nm}$. In the model of Fried, $r_0$ grows as $\lambda^{6/5}$. (a) Find $r_0$ at $\qty{2.2}{\mu m}$. (b) Find the seeing $\lambda/r_0$ at both wavelengths, and compare it with the diffraction limit of a telescope of $\qty{10}{m}$ at each. (c) A deformable mirror needs about one actuator for each patch of size $r_0$ on the mirror. Estimate the number of patches on the $\qty{10}{m}$ mirror at both wavelengths. Why is adaptive optics easier in the infrared?
:::

::: exercise exr:tel-airy-grid (The Airy pattern by computer) {level=3 kind=computation}
Write a short program that finds the pattern of a round opening by adding waves, as in M2 (@sec:itf-huygens). (a) Place points on a square grid of step $D/20$ and keep those inside a circle of diameter $D$, @fig:tel-exr-airy-grid. Check that there are 317. (b) In a direction at the angle $\theta$ to the axis, the wave from a point at the height $y$ has the extra path $y\sin\theta$. Add the waves $\exp(2\pi i\,y\sin\theta/\lambda)$ of all the points, square the size of the sum, and divide by its value at $\theta = 0$. Plot the result against $u = D\sin\theta/\lambda$ from 0 to 3. (c) Find the first zero and the height of the first bright ring, and compare them with 1.22 and 0.0175 from @eq:tel-airy. Repeat with the step $D/40$. (d) Use a square of side $D$ instead of the circle, and compare its first zero with @eq:itf-gap-zero.
:::

::: figure fig:tel-exr-airy-grid {fig=a1-04-exr-airy-grid width=0.9}
The method of @exr:tel-airy-grid, not to scale. (a) A square grid of step $D/20$ on a round opening of diameter $D$, 317 points, each a source of waves. (b) The opening seen edge on: the rays to a far screen at the angle $\theta$ from the centre and from a point at the height $y$ differ in path by $y\sin\theta$.
:::

## Telescopes across the spectrum

::: exercise exr:tel-balloon (Hard X-rays from a balloon) {level=2 kind=computation}
A balloon lifts an X-ray telescope to $\qty{40}{km}$, where the pressure is $\qty{287}{Pa}$, @fig:tel-exr-balloon. The mass attenuation coefficient of air is $\qty{0.3538}{cm^2/g}$ at $\qty{30}{keV}$ and $\qty{0.1541}{cm^2/g}$ at $\qty{100}{keV}$ [@hubbell2004]; $\qty{1}{cm^2/g} = \qty{0.1}{m^2/kg}$. (a) Find the column of air above the balloon. (b) What fraction of the photons of $\qty{30}{keV}$, and of $\qty{100}{keV}$, that come from the zenith reach the telescope? (c) A source stands $\qty{30}{°}$ above the horizon. Its light crosses $1/\sin\qty{30}{°} = 2$ times as much air. What fraction of its photons of $\qty{30}{keV}$ reaches the telescope? (d) What fraction of the photons of $\qty{30}{keV}$ from the zenith would reach the ground at sea level?
:::

::: figure fig:tel-exr-balloon {fig=a1-04-exr-balloon width=0.8}
A balloon carries a telescope to $\qty{40}{km}$. The light from the zenith crosses the column of air above the balloon once. The light from a source $\qty{30}{°}$ above the horizon crosses twice as much air. Not to scale.
:::

::: exercise exr:tel-which-band (Which telescope?) {level=1 kind=context}
For each kind of light, find the energy of one photon, $E = hc/\lambda$, and say whether a telescope on the ground can observe it or where it must go instead. Use @fig:tel-atmos-opacity, @fig:tel-xray-depth and @fig:tel-telescopes-spectrum. (a) The radio line of hydrogen at $\qty{21.106}{cm}$. (b) The ultraviolet line of hydrogen called Lyman alpha, at $\qty{121.567}{nm}$. (c) The glow of cold dust at $\qty{850}{\mu m}$. (d) The X-ray line of iron at $\qty{6.4}{keV}$: find also its wavelength.
:::

## Lab: how dark is your sky?

::: exercise exr:tel-lab-dusk (A dusk record from Ho Chi Minh City) {level=2 kind=data}
A reader in Ho Chi Minh City runs the dusk part of @lab:tel-dark-sky on 8 March 2027, a day of new Moon, with sunset at 18:04. The record below is simulated: it is the model dusk of the lab read by the model phone, @fig:tel-exr-lab-dusk.

| minutes after sunset | 0 | 4 | 8 | 12 | 16 | 20 | 24 | 28 | 32 | 36 | 40 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $E_\mathrm{v}$ (lx) | 453 | 223 | 97 | 37 | 14 | 5 | 1 | 0 | 0 | 0 | 0 |

(a) From the readings at 0 and 20 minutes, find how many minutes the light takes to fall a factor of 10. (b) The Sun sets with its centre $\qty{0.83}{°}$ below the horizon and goes down $\qty{14.7}{°}$ an hour. How far below the horizon is the Sun when the phone reaches its floor? (c) In Hanoi on 7 January the light falls a factor of 10 in 11.0 minutes, and the Sun goes down $\qty{13.0}{°}$ an hour. For each city, find how many degrees the Sun goes down while the light falls a factor of 10. What does this show? (d) How many factors of 10 lie between the floor of the phone, 0.5 lx, and a moonless night sky, 0.002 lx?
:::

::: figure fig:tel-exr-lab-dusk {fig=a1-04-exr-lab-dusk width=0.9}
The simulated record of @exr:tel-lab-dusk: the illuminance read by the model phone every 4 minutes after sunset in Ho Chi Minh City on 8 March 2027, on a log axis. From 28 minutes on the phone reads 0 (open circles), below its floor of 0.5 lx (dotted).
:::

::: exercise exr:tel-lab-dipper (The Little Dipper from Hanoi) {level=2 kind=computation}
A reader in Hanoi looks at the Little Dipper at 21:00 on 4 June 2027, a night of new Moon. The reader sees $\delta$ UMi (4.36), at an altitude of $\qty{23.1}{°}$, but not $\eta$ UMi (4.95), at $\qty{32.4}{°}$. Take $k = 0.28$. (a) Find the airmass and the dimming of each of the two stars. (b) Between which two magnitudes does the limit at the zenith lie? (c) What range would the reader give with no correction for the air? (d) Polaris stands at $\qty{20.4}{°}$. How much brighter would it look at the zenith, in magnitudes and as a ratio of fluxes?
:::

::: exercise exr:tel-lab-count (Two counts in Orion) {level=1 kind=computation}
A reader in a city counts 10 stars in the box of Orion of @lab:tel-dark-sky, and a friend at a dark place counts 44. The box is high in the sky for both, so leave out the air. (a) Find the two limits from the count table. (b) How many times less flux does the faintest star of the friend send than the faintest star of the reader? (c) The friend looks again with binoculars of aperture $\qty{50}{mm}$. Take the pupil of the eye in the dark as $\qty{7}{mm}$. What limit does the friend reach by @eq:tel-gain? (d) Why does the count table not help the friend with the binoculars?
:::
