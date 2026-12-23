---
title: Problems
---

Give each answer with the number of significant figures of the data. Take $\qty{1}{au} = \const{au}$, $F_\oplus = \qty{1361}{W/m^2}$, $L_\odot = \qty{3.828e26}{W}$, $R_\odot = \qty{6.957e8}{m}$, $M_\odot = \qty{1.988e30}{kg}$, $GM_\odot = \qty{1.3271e20}{m^3/s^2}$ and $T_\mathrm{eff} = \qty{5772}{K}$ for the Sun, and $\qty{1}{yr} = \qty{3.156e7}{s}$, unless the problem gives other values.

## The solar constant

::: exercise exr:str-langley (Back to zero air mass) {level=2 kind=data}
On a clear morning on a high mountain, a radiometer turned to the Sun reads the fluxes of @fig:str-exr-langley at four air masses $X$. It gives $\qty{1067}{W/m^2}$ at $X = 1.20$, $\qty{1008}{W/m^2}$ at 1.50, $\qty{916}{W/m^2}$ at 2.00 and $\qty{758}{W/m^2}$ at 3.00. The air dims the beam by the same factor for each air mass, so $F = F_0 e^{-\tau X}$. (a) Plot $\ln F$ against $X$, or use the figure, and find $\tau$ and $F_0$. (b) What fraction of the light above the air reaches the ground when the Sun is overhead? (c) $F_0$ comes out below $\qty{1361}{W/m^2}$. Give two reasons from @sec:str-solar-constant.
:::

::: figure fig:str-exr-langley {fig=a1-07-exr-langley width=0.8}
The flux of sunlight on a mountain at four air masses, on a log scale of flux (@exr:str-langley). The dashed line is to be drawn back to zero air mass.
:::

::: exercise exr:str-pouillet (Pouillet's pyrheliometer) {level=2 kind=computation}
A pyrheliometer of the kind of Pouillet has a blackened face of area $\qty{78.5}{cm^2}$ turned square on to the Sun. The water and the box together have the heat capacity $\qty{500}{J/K}$. At noon the water warms by $\qty{4.2}{K}$ in $\qty{5.0}{min}$. (a) Find the flux of sunlight on the ground. (b) The box also loses heat to the air around it while it warms. Does this make the measured flux too high or too low? (c) By what percent was Pouillet's value of $\qty{1230}{W/m^2}$ above the air below today's?
:::

::: exercise exr:str-aperture (An aperture to a fraction of a micrometre) {level=2 kind=computation}
A radiometer has a round precision aperture of area $\qty{0.500}{cm^2}$. (a) Find its diameter, and the power of the sunlight that passes it at $F_\oplus$. (b) The flux must be known to 30 parts in a million from the area by itself. To what fraction, and to how many micrometres, must the diameter be known? (c) The electrical power is measured to $\qty{1}{\micro W}$. What fraction of the power in (a) is that?
:::

::: exercise exr:str-year (Sunlight over the year) {level=2 kind=data}
@fig:str-exr-year shows the flux of sunlight above the air at the distance of the Earth over one year. (a) Read the largest and the smallest flux and their dates. (b) The flux falls as $1/r^2$, and the distance runs from $a(1 - e)$ to $a(1 + e)$. Find the eccentricity $e$ of the Earth's orbit from your readings. (c) The mean of $1/r^2$ over one orbit is $1/(a^2\sqrt{1 - e^2})$. By how many watts per square metre does the mean flux over the year differ from the flux at $\qty{1}{au}$? Compare it with the uncertainty of the TIM.
:::

::: figure fig:str-exr-year {fig=a1-07-exr-year width=0.8}
The flux of sunlight above the air at the Earth's distance through the year, for a constant Sun, against the day of the year (@exr:str-year). The dashed line marks $\qty{1361}{W/m^2}$.
:::

::: exercise exr:str-earth-share (An hour of sunlight) {level=2 kind=estimation}
The Earth takes in $\qty{1.74e17}{W}$ of sunlight (@ex:str-luminosity). Suppose that people use about $\qty{6e20}{J}$ of energy a year, from all sources. (a) For how long must sunlight fall on the Earth to bring that much energy? (b) Name two reasons why far less than this reaches the ground and can be used.
:::

## Size, mass and temperature

::: exercise exr:str-angle-year (The Sun's angle over the year) {level=2 kind=computation}
The angular diameter of the Sun is $\qty{32.52}{′}$ at perihelion, at the distance 0.9833 au, and $\qty{31.45}{′}$ at aphelion, at 1.0167 au. (a) Find the radius of the Sun from each pair of values. Do they agree? (b) Find the eccentricity of the Earth's orbit from the two angles only, without the distances.
:::

::: exercise exr:str-surface-gravity (Gravity at the surface) {level=1 kind=computation}
(a) Find the acceleration of gravity at the surface of the Sun, and compare it with $\qty{9.81}{m/s^2}$. (b) Find the escape speed from the surface, $\sqrt{2GM_\odot/R_\odot}$. (c) What would a person of $\qty{70}{kg}$ weigh there, in newtons?
:::

::: exercise exr:str-hot-star (A hotter star) {level=2 kind=computation}
A star sends out 25 times the luminosity of the Sun from 1.7 times its radius. (a) Find its effective temperature, using $T_\mathrm{eff}$ of the Sun and ratios only. (b) At what wavelength does the curve of a black body at this temperature peak? In what part of the spectrum is that?
:::

::: exercise exr:str-black-earth (The temperature of a black Earth) {level=2 kind=derivation}
A black sphere at the distance $d$ from the Sun takes in the sunlight that falls on its disk and sends out $\sigma T^4$ from all its surface. (a) Show that $T = (F/4\sigma)^{1/4}$, where $F$ is the flux at the sphere, and find $T$ at $\qty{1}{au}$. (b) Show that also $T = T_\mathrm{eff} \sqrt{R_\odot/(2d)}$, and check it with the numbers of the Sun. (c) The Earth reflects 30 percent of the sunlight. Find its temperature then. The mean temperature at the ground is about $\qty{15}{°C}$. What could make up the difference?
:::

## What could power the Sun?

::: exercise exr:str-isochron-fit (Patterson's line) {level=2 kind=data}
Patterson's five meteorites have these lead ratios [@patterson1956]:

| Meteorite | ${}^{206}\mathrm{Pb}/{}^{204}\mathrm{Pb}$ | ${}^{207}\mathrm{Pb}/{}^{204}\mathrm{Pb}$ |
| --- | --- | --- |
| Nuevo Laredo | 50.28 | 34.86 |
| Forest City | 19.27 | 15.95 |
| Modoc | 19.48 | 15.76 |
| Henbury | 9.55 | 10.38 |
| Canyon Diablo | 9.46 | 10.34 |

(a) Fit a straight line to the five points by least squares, and find its slope. (b) With $\lambda_8 = \qty{1.55125e-10}{yr^{-1}}$, $\lambda_5 = \qty{9.8485e-10}{yr^{-1}}$ and $k = 137.88$, evaluate the right side of @eq:str-isochron for $t = 4.4$, 4.5 and 4.6 billion years, and find the age that gives your slope. (c) An error of 1 percent in the slope changes the age by how many million years?
:::

::: exercise exr:str-meteors (A Sun fed by meteors) {level=2 kind=estimation}
Before Helmholtz's contraction, some proposed that meteors falling into the Sun feed it. (a) A kilogram of matter falls from far away onto the surface of the Sun. How much energy does it give, if all its kinetic energy becomes heat? Compare it with coal. (b) How much mass must fall each second, and each year, to keep the Sun shining at $L_\odot$? Compare the yearly mass with the mass of the Moon, $\qty{7.35e22}{kg}$. (c) How much mass would have fallen over 4.57 billion years, in masses of the Sun?
:::

::: exercise exr:str-kh-stars (The Kelvin-Helmholtz time of other stars) {level=2 kind=computation}
Use @eq:str-kh and ratios to the Sun, with $t_\mathrm{KH} = \qty{3.14e7}{yr}$ for the Sun. (a) A massive star has 10 times the mass of the Sun, 5 times its radius and 5000 times its luminosity. Find its $t_\mathrm{KH}$. (b) A small star has 0.2 times the mass of the Sun, 0.2 times its radius and 0.005 times its luminosity. Find its $t_\mathrm{KH}$. (c) Which of the two could gravity feed for longer? Which stars need a fuel that lasts the most?
:::

::: exercise exr:str-condensed (A ball denser at the centre) {level=3 kind=derivation}
A ball of mass $M$ and radius $R$ has the density $\rho(r) = \rho_\mathrm{c}(1 - r/R)$, highest at the centre and zero at the edge. (a) Find its mass $m(r)$ inside the radius $r$, and show that $M = \pi \rho_\mathrm{c} R^3/3$. (b) Build the ball shell by shell as in @der:str-contraction, and show that $U = -\frac{26}{35} G M^2/R$. (c) Compare the factor with $\frac{3}{5}$ for a uniform ball. For how long could the Sun shine at $L_\odot$ by shrinking to this shape, if half of $|U|$ is radiated?
:::

## Fusion in the core

::: exercise exr:str-barrier-heat (Climbing the wall by heat) {level=1 kind=computation}
Two protons must come within $\qty{2}{fm}$ to fuse, where the energy of their repulsion is $\qty{1.15e-13}{J}$ (@eq:str-coulomb-barrier). (a) At what temperature would $k_\mathrm{B} T$ equal this energy? (b) How many times hotter is that than the centre of the Sun, $\qty{1.56e7}{K}$? (c) What lets the Sun fuse hydrogen at its real temperature?
:::

::: exercise exr:str-pp-energy (The energy of a kilogram of hydrogen) {level=2 kind=computation}
The atom of hydrogen-1 has the mass $\qty{1.00782503}{u}$ and the atom of helium-4 $\qty{4.00260325}{u}$, and $\qty{1}{u}$ is worth $\qty{931.494}{MeV}$. (a) Find the energy given out when four atoms of hydrogen become one of helium, in MeV. (b) What fraction of the mass is it? (c) Find the energy from $\qty{1}{kg}$ of hydrogen, in joules, and compare it with the $\qty{3e7}{J/kg}$ of coal.
:::

::: exercise exr:str-ms-lifetimes (Lifetimes on the main sequence) {level=2 kind=estimation}
For stars on the main sequence the luminosity grows roughly as $L \propto M^{3.5}$. Each star burns the same fraction of its mass as the Sun, which lasts $\qty{1.05e10}{yr}$ (@ex:str-lifetime). (a) Show that the lifetime goes as $M^{-2.5}$. (b) Find the lifetimes of stars of 0.5, 2 and 10 solar masses. (c) Which of them could have formed with the first galaxies, more than 13 billion years ago, and still burn hydrogen in its core today?
:::

## Inside the Sun

::: exercise exr:str-model-balance (A model in balance) {level=2 kind=data}
Three rows of the model B16-GS98 [@vinyoles2017] give the pressure $\qty{4.434e13}{Pa}$ at $r = 0.540\,R_\odot$ and $\qty{3.926e13}{Pa}$ at $0.550\,R_\odot$. Between them, at $0.545\,R_\odot$, the mass inside is $0.9175\,M_\odot$ and the density is $\qty{862}{kg/m^3}$. The model takes $R_\odot = \qty{6.9598e8}{m}$ and $M_\odot = \qty{1.989e30}{kg}$. (a) Find $\mathrm{d}P/\mathrm{d}r$ from the two pressures. (b) Find $G m \rho / r^2$ at $0.545\,R_\odot$. (c) Does the model obey @eq:str-hydrostatic? How close?
:::

::: exercise exr:str-photon-walk (Long and short steps) {level=2 kind=computation}
(a) How many steps does a photon need to walk out of the Sun if each step is $\qty{1}{cm}$ long, and how long does that take? (b) Repeat for a step of $\qty{0.1}{mm}$. (c) Models give about 170 000 years. What mean step does that time imply?
:::

::: exercise exr:str-homestake (Argon atoms at Homestake) {level=3 kind=estimation}
The tank at Homestake held $\qty{615}{t}$ of tetrachloroethylene, $\mathrm{C_2Cl_4}$, of molar mass $\qty{165.8}{g/mol}$. Of the chlorine atoms, 24.2 percent are chlorine-37. The measured rate was 2.56 SNU, where one solar neutrino unit is $10^{-36}$ captures for each target atom each second [@cleveland1998]. (a) How many atoms of chlorine-37 were in the tank? (b) How many atoms of argon-37 did the neutrinos make each day? (c) Argon-37 decays with a half-life of 35 days. Why did Davis not wait a year before each count?
:::

::: exercise exr:str-sno (What SNO counted) {level=1 kind=computation}
SNO found the flux of boron-8 neutrinos $\qty{1.76e6}{cm^-2 s^-1}$ by the reaction that sees only electron neutrinos and $\qty{5.09e6}{cm^-2 s^-1}$ by the reaction that sees all kinds [@ahmad2002]. (a) What fraction of the neutrinos reach the Earth as electron neutrinos? (b) What flux arrives as the two other kinds? (c) The model predicts $\qty{5.46e6}{cm^-2 s^-1}$ with an error of 12 percent. Does the Sun make as many neutrinos as the model says?
:::

## The surface and the cycle

::: exercise exr:str-limb-mean (The mean brightness of the disk) {level=3 kind=derivation}
By @eq:str-limb the disk fades from the centre to the edge. (a) A thin ring of the disk at the distance $r$ from the centre has the area $2\pi r\,\mathrm{d}r$. Write $r$ in terms of $\mu = \cos\theta$, and show that $2\pi r\,\mathrm{d}r = -2\pi R_\odot^2\,\mu\,\mathrm{d}\mu$. (b) Show that the mean brightness over the whole disk is $0.8\,I_\mathrm{c}$. (c) A photo of the Sun is read at its centre only, and the result is taken for the whole disk. By what percent is the light of the disk then too high?
:::

::: exercise exr:str-umbra-share (The share of a spot) {level=2 kind=computation}
A large group covers 0.2 percent of the visible disk. Treat all of it as umbra at $\qty{3800}{K}$, on a photosphere at $\qty{5800}{K}$, and leave out the darkening towards the limb. (a) What fraction of its power does a square metre of umbra send out, compared with the photosphere? (b) By what fraction, and by how many watts per square metre of $F_\oplus$, does the group lower the flux at the Earth? (c) Compare it with the largest drop of @sec:str-solar-constant. Why does a real group lower the flux less than this?
:::

::: exercise exr:str-cycle-read (Reading the cycles) {level=2 kind=data}
@fig:str-exr-cycle shows the sunspot number since 1950, smoothed over 13 months. (a) Read the year and the height of each maximum. (b) Find the mean time from one maximum to the next. (c) When would you expect the maximum after that of cycle 25? Why is the guess uncertain by a year or more?
:::

::: figure fig:str-exr-cycle {fig=a1-07-exr-cycle width=0.8}
The sunspot number from 1950 to 2026, smoothed over 13 months, with a grid for reading (@exr:str-cycle-read). Data: WDC-SILSO, Royal Observatory of Belgium, Brussels [@silso2026].
:::

::: exercise exr:str-granule-count (How many granules?) {level=1 kind=estimation}
Take a granule to cover a square $\qty{1000}{km}$ on a side. (a) About how many granules cover the photosphere at any moment? (b) What angle does one granule span from the Earth, in arcseconds? (c) A granule lasts about 8 minutes. About how many granules form on the Sun in a day?
:::

::: exercise exr:str-wind-loss (What the wind takes) {level=2 kind=estimation}
The solar wind carries away about $\qty{1.5e9}{kg}$ each second, and the light about $\qty{4.26e9}{kg}$ each second (@ex:str-mass-loss). (a) What fraction of its mass does the Sun lose to the wind in ten billion years at this rate? (b) And to the light? (c) At $\qty{400}{km/s}$, how long does the wind take to reach the Earth, and how much longer is that than the time of light?
:::

## Lab: the Sun turns

::: exercise exr:str-foreshorten (Squeezed near the limb) {level=2 kind=computation}
A round spot on the equator of the Sun is carried from the central meridian to the limb, @fig:str-exr-foreshorten. Take $B_0 = 0$. (a) Seen from the Earth, its width from east to west shrinks by the factor $\cos\psi$. How wide does it look at $\psi = \qty{30}{°}$, $\qty{60}{°}$ and $\qty{80}{°}$, as a fraction of its width at the centre? (b) On the equator $X = \sin\psi$. A reading of $X$ is uncertain by 0.005. Find the error of $\psi$ in degrees at $\qty{0}{°}$, $\qty{60}{°}$ and $\qty{80}{°}$. (c) Why should the lab leave out spots beyond about $\qty{70}{°}$?
:::

::: figure fig:str-exr-foreshorten {fig=a1-07-exr-foreshorten width=0.8}
A round spot on the equator, drawn at the longitudes $\qty{0}{°}$, $\qty{30}{°}$, $\qty{60}{°}$ and $\qty{80}{°}$ from the central meridian, with the axis of the Sun in the plane of the sky (@exr:str-foreshorten). The spot is drawn far larger than a real one.
:::

::: exercise exr:str-north-group (The northern group) {level=2 kind=data}
The group 13667, north of the equator, lies at these places on the images of 6 to 12 May 2024, with $t$ in days from 4 May at 0 h UT [@sdo2026]:

| $t$ (d) | 2.00 | 4.00 | 6.00 | 8.00 |
| --- | --- | --- | --- | --- |
| $X$ | $-0.765$ | $-0.492$ | $-0.125$ | 0.268 |
| $Y$ | 0.478 | 0.493 | 0.500 | 0.499 |

(a) Find $\phi$ and $\psi$ for each image by @eq:str-lab-lat and @eq:str-lab-lon. (b) Fit a line and find $\omega$, $T_\mathrm{syn}$ and $T_\mathrm{sid}$. (c) The longitudes of the data set, computed with the tilt of the axis, give $\qty{26.4}{d}$ for 13667 and $\qty{26.2}{d}$ for 13664. Does the simple method get the order of the two groups right? Which way does the tilt push each of them?
:::

::: exercise exr:str-tilt (The tilt of the axis) {level=3 kind=derivation}
Let the north pole of the Sun lean away from us, so that the middle of the disk lies at the latitude $B_0 < 0$ on the Sun. A spot at the latitude $\phi$ and the longitude $\psi$ then has
$$ Y = \sin\phi\,\cos B_0 - \cos\phi\,\cos\psi\,\sin B_0 . $$
(a) Show that on the central meridian, $\psi = 0$, the simple latitude $\arcsin Y$ equals $\phi - B_0$. (b) On 8 May 2024 the group 13664 lay at $\phi = \qty{-21.1}{°}$ and $\psi = \qty{9.6}{°}$, with $B_0 = \qty{-3.4}{°}$. Find $Y$ and the simple latitude, and compare with the sample record. (c) Does the tilt make a spot in the north look closer to the equator or farther from it?
:::
