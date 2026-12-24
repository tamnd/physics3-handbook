---
title: Problems
---

Give each answer with the number of significant figures of the data. Unless the problem gives other values, take these:

- the cosmology: $H_0 = \qty{67.4}{km/s/Mpc}$, $1/H_0 = \qty{14.5e9}{yr}$, $c/H_0 = \qty{14.5e9}{ly}$ and $T_0 = \qty{2.7255}{K}$;
- the Sun: $L_\odot = \qty{3.83e26}{W}$, $R_\odot = \qty{6.96e8}{m}$ and $M_\odot = \qty{1.99e30}{kg}$;
- the units: $\qty{1}{pc} = \qty{3.086e16}{m}$, $\qty{1}{ly} = \qty{9.461e15}{m}$ and $\qty{1}{yr} = \qty{3.156e7}{s}$.

## Why is the night dark?

::: exercise exr:bbg-shells (A shell of the solar neighbourhood) {level=1 kind=computation}
Near the Sun there is about $n = 0.1$ star in each cubic parsec. Take every star to be like the Sun. (a) By @eq:bbg-shell-flux, find the flux from a shell $\qty{1}{pc}$ thick, in $\mathrm{W/m^2}$. (b) Would such a shell give more, less or the same flux if it lay $\qty{1000}{pc}$ away instead of $\qty{10}{pc}$? (c) How many such shells would it take to give as much flux as the Sun, $\qty{1361}{W/m^2}$? (d) Find the mean free path of @eq:bbg-mean-free-path for this density, in light-years. Compare it with the size of the Milky Way, about $\qty{1e5}{ly}$.
:::

::: exercise exr:bbg-fuel (Not enough fuel) {level=2 kind=estimation}
A sky covered with stars like the Sun would fill space with the radiation of a black body at $\qty{5772}{K}$. (a) The energy of black body radiation in each cubic metre is $4\sigma T^4/c$. Find it for $T = \qty{5772}{K}$. (b) Take one star like the Sun in each cube $\qty{4000}{ly}$ on a side, as in @ex:bbg-covered. Find the mass of stars in each cubic metre, and its energy $mc^2$. (c) Even if the stars turned all their mass into light, could they fill the sky with light? By what factor do they fall short? (d) What does this say about Olbers's paradox?
:::

## Expanding space

::: exercise exr:bbg-grid-speeds (The view from any galaxy) {level=1 kind=computation}
Four galaxies A, B, C and D lie on a line, $\qty{10}{Mpc}$ apart today. In the next 145 million years the scale factor grows by 1 percent. @fig:bbg-exr-grid shows the line. (a) By how much does the distance from A to B grow in that time? And from A to D? (b) Find the speeds of B, C and D seen from A, in km/s. (c) Find the speeds of A, B and D seen from C. (d) Show that both observers find the same Hubble constant, and compare it with $H_0$.
:::

::: figure fig:bbg-exr-grid {fig=a1-12-exr-grid width=0.8}
Four galaxies $\qty{10}{Mpc}$ apart today (top), and the same four after the scale factor has grown by 1 percent (bottom). The growth is drawn larger than 1 percent.
:::

::: exercise exr:bbg-lyman (A galaxy from the dawn) {level=1 kind=computation}
The Lyman alpha line of hydrogen has the rest wavelength $\qty{121.6}{nm}$. The James Webb Space Telescope finds it in a galaxy at $\qty{1580}{nm}$ (@fig:bbg-exr-lyman). (a) Find the redshift $z$. (b) Find the scale factor when the light left. (c) What was the distance between two far galaxies then, if they are $\qty{1}{Mpc}$ apart today? (d) The galaxy's red line of hydrogen has the rest wavelength $\qty{656.3}{nm}$. Where would it be seen today?
:::

::: figure fig:bbg-exr-lyman {fig=a1-12-exr-lyman width=0.8}
The rest wavelengths of Lyman alpha ($\qty{121.6}{nm}$) and H alpha ($\qty{656.3}{nm}$), and Lyman alpha as observed at $\qty{1580}{nm}$. The wavelength axis is logarithmic, with the ultraviolet, visible and infrared bands.
:::

::: exercise exr:bbg-faster (Faster than light?) {level=2 kind=computation}
A galaxy is $\qty{20e9}{ly}$ away today. (a) Find its speed of recession by @eq:bbg-hubble-parameter, as a multiple of $c$. (b) A friend says this breaks relativity. Explain why it does not. (c) Light that it sends out today, toward us, at first gets farther from us. Explain why. (d) We see the galaxy all the same, at $z = 2.6$, by light that left it 11.3 billion years ago. How old was the universe then, and what was the scale factor?
:::

## A hot past

::: exercise exr:bbg-box-energy (The growing box) {level=2 kind=computation}
A box with mirror walls holds black body radiation at $\qty{3000}{K}$. It grows with the universe by a factor of 1100 in each direction. (a) Find the temperature at the end. (b) The energy in each cubic metre is $4\sigma T^4/c$. Find it at the start and at the end, and the ratio of the two. (c) By what factor does the number of photons in each cubic metre fall? Use the two factors to find the factor by which the energy of each photon falls.
:::

::: exercise exr:bbg-equality (When radiation ruled) {level=2 kind=computation}
Today the density of radiation is about 1/3500 of the density of matter. (a) By @eq:bbg-density-ratio, at what scale factor were the two equal? Find $z$ there. (b) At what $z$ was radiation 10 times denser than matter? (c) Find the temperature of the radiation at that time.
:::

## The cosmic microwave background

::: exercise exr:bbg-penzias (Far out in the tail) {level=2 kind=computation}
Penzias and Wilson measured at $\lambda = \qty{7.35}{cm}$, far from the peak (@fig:bbg-exr-penzias). (a) Find $hc/(\lambda k_\mathrm{B} T)$ for the CMB at that wavelength. Is it large or small? (b) By @eq:spc-planck, find the ratio of $B_\lambda$ at $\qty{7.35}{cm}$ to $B_\lambda$ at the peak, $\qty{1.063}{mm}$. (c) Why was the signal so weak at 7.35 cm, and why was it found there all the same?
:::

::: figure fig:bbg-exr-penzias {fig=a1-12-exr-penzias width=0.8}
The spectrum of a black body at $\qty{2.725}{K}$, per unit wavelength and relative to its peak at $\qty{1.063}{mm}$. The second dot marks $\qty{7.35}{cm}$, the wavelength of Penzias and Wilson.
:::

::: exercise exr:bbg-cmb-energy (How much does the background weigh?) {level=2 kind=computation}
(a) Find the energy in each cubic metre of the CMB today, $4\sigma T_0^4/c$. (b) Divide it by $c^2$ to get a mass density. (c) The mean density of matter today is $\qty{2.69e-27}{kg/m^3}$. How many times larger is it? (d) The text says that radiation is about 1/3500 of matter. Which part of the radiation is missing from your answer?
:::

::: exercise exr:bbg-dipole-year (The Earth in the dipole) {level=1 kind=computation}
The Earth goes around the Sun at $\qty{29.8}{km/s}$. (a) By @eq:bbg-dipole, find the change in the dipole that this motion makes, in millikelvins. (b) Over a year the motion of the Earth turns around. How does the dipole that a satellite near the Earth sees change during the year? (c) COBE saw this yearly change. Why is it a good test of the instrument?
:::

## The first three minutes

::: exercise exr:bbg-helium-energy (Stars fall short) {level=2 kind=estimation}
Take the Milky Way to have shone at $3 \times 10^{10}$ times the luminosity of the Sun for 10 billion years. Its ordinary matter is about $6 \times 10^{10}$ solar masses. (a) Find the energy it has sent out. (b) Making helium from hydrogen releases $0.00685$ of the mass as energy (@eq:str-mass-defect). What mass of helium has the galaxy made? (c) What share of its ordinary matter is that? Compare it with $Y_\mathrm{p} = 0.245$. (d) What does this say about where most of the helium came from?
:::

::: exercise exr:bbg-np-freeze (The ratio before the freeze) {level=1 kind=computation}
(a) Find the ratio $n/p$ of @eq:bbg-np-equilibrium at $k_\mathrm{B} T = \qty{1}{MeV}$, $\qty{0.8}{MeV}$ and $\qty{0.7}{MeV}$. (b) Find the temperature in kelvins for $k_\mathrm{B} T = \qty{0.7}{MeV}$, with $k_\mathrm{B} = \qty{8.617e-5}{eV/K}$. (c) In @fig:bbg-np-ratio the ratio levels off at $n/p = 0.18$ some 10 seconds after the start. Free neutrons decay with a mean life of $\qty{878.4}{s}$, and each one becomes a proton. Deuterium forms about 190 seconds later. What is the ratio then? Take the number of neutrons to fall as $e^{-t/\tau}$.
:::

::: exercise exr:bbg-helium-ratio (From the ratio to the share) {level=1 kind=computation}
@fig:bbg-exr-helium shows @eq:bbg-helium-fraction. (a) Read off $Y$ for $n/p = 1/5$, $1/6$ and $1/7$, and check each with the formula. (b) Solve the formula for $n/p$ in terms of $Y$. (c) Find the ratio $n/p$ that gives the measured $Y_\mathrm{p} = 0.245$. One neutron for how many protons is that?
:::

::: figure fig:bbg-exr-helium {fig=a1-12-exr-helium width=0.5}
The mass fraction of helium against the ratio of neutrons to protons when deuterium forms, $Y = 2x/(1 + x)$. The dots mark $n/p = 1/5$, $1/6$ and $1/7$, and the thin line the measured $Y_\mathrm{p} = 0.245$.
:::

::: exercise exr:bbg-deuterium (Weighing the ordinary matter) {level=2 kind=computation}
Near the measured value, the share of deuterium left by the first minutes is $\mathrm{D/H} = 2.6 \times 10^{-5} \, (6/\eta_{10})^{1.6}$, where $\eta_{10}$ is the number of nucleons for each $10^{10}$ photons [@steigman2012]. (a) Find $\eta_{10}$ for the measured $\mathrm{D/H} = 2.527 \times 10^{-5}$ [@cooke2018]. (b) The density of ordinary matter is $\Omega_\mathrm{b} h^2 = \eta_{10}/273.9$. Find it. (c) The CMB gives $\Omega_\mathrm{b} h^2 = 0.02237$ [@planck2020]. By how many percent do the two differ? (d) By how many percent does $\mathrm{D/H}$ change if $\eta_{10}$ grows by 10 percent?
:::

## The age and the fate

::: exercise exr:bbg-ages (Room for the oldest stars) {level=2 kind=data}
@fig:bbg-exr-ages shows the Hubble time for three values of the Hubble constant. (a) Find $1/H_0$ in billions of years for $H_0 = 67.4$, 70 and $\qty{73}{km/s/Mpc}$. (b) In the Planck model the age is 0.951 of the Hubble time. Take the same factor for all three, and find the three ages. (c) A globular cluster is $13.3 \pm 0.5$ billion years old. Which of the three ages leave room for it? (d) Why does a larger Hubble constant make the problem of the oldest stars harder?
:::

::: figure fig:bbg-exr-ages {fig=a1-12-exr-ages width=0.5}
The Hubble time for three values of $H_0$, beside the age of the universe in the Planck model and the age of an old globular cluster. The thin mark on a bar is at 0.951 of its length.
:::

::: exercise exr:bbg-sn (A far supernova) {level=2 kind=computation}
A type Ia supernova at $z = 0.5$ peaks at the apparent magnitude $m = 23.03$. Take its absolute magnitude at the peak to be $M = -19.3$. (a) Find its distance modulus, and its distance by @eq:dst-distance-modulus in megaparsecs. (This is the luminosity distance, the one that the flux gives.) (b) In a universe of matter only the luminosity distance is $d = 2 (c/H_0)(1 + z)(1 - 1/\sqrt{1 + z})$, with $c/H_0 = \qty{4448}{Mpc}$. Find it at $z = 0.5$, and the magnitude that the supernova would have there. (c) By how many magnitudes is the real supernova fainter? @fig:bbg-exr-sn shows the three models.
:::

::: figure fig:bbg-exr-sn {fig=a1-12-exr-sn width=0.8}
The distance modulus against the redshift for the Planck model, a universe of matter only and an empty universe, all with $H_0 = \qty{67.4}{km/s/Mpc}$. The dot is a supernova at $z = 0.5$ with the distance modulus 42.33.
:::

::: exercise exr:bbg-doubling (The far future) {level=1 kind=computation}
When dark energy rules, the scale factor grows as $a \propto e^{H_\Lambda t}$, with $H_\Lambda = H_0 \sqrt{\Omega_\Lambda}$ and $\Omega_\Lambda = 0.685$. (a) Find $1/H_\Lambda$ in billions of years. (b) Find the time in which $a$ doubles. (c) By what factor does the distance between two far galaxies grow in 50 billion years? In 100 billion years?
:::

::: exercise exr:bbg-program (The age by program) {level=3 kind=computation}
Write a short program that integrates the growth of the scale factor back from today. In units where $H_0 = 1$ the rate is $\dot a = a \sqrt{\Omega_\mathrm{m}/a^3 + \Omega_\Lambda + (1 - \Omega_\mathrm{m} - \Omega_\Lambda)/a^2}$. (a) Step backward in time from $a = 1$ until $a$ falls below $10^{-4}$, and find the age in units of $1/H_0$. (b) Run it for matter only, $\Omega_\mathrm{m} = 1$ and $\Omega_\Lambda = 0$, and check that you get $2/3$. (c) Run it for $\Omega_\mathrm{m} = 0.315$ and $\Omega_\Lambda = 0.685$, and give the age in years. (d) Find the time since $\dot a$ was smallest.
:::

## Lab: the temperature of the universe

::: exercise exr:bbg-sensitive (How sensitive is the peak?) {level=2 kind=data}
(a) For the intensity per unit of frequency, the peak of a black body lies at $\nu_\mathrm{max} = \qty{58.79}{GHz/K} \times T$. Find it at $T = \qty{2.725}{K}$, in GHz and as a wavenumber in $\mathrm{cm^{-1}}$. Which FIRAS point lies nearest? (b) At a fixed $h\nu/k_\mathrm{B}T$, @eq:bbg-planck-nu grows as $T^3$. By how many percent does the peak intensity grow if $T$ rises from $\qty{2.725}{K}$ to $\qty{2.735}{K}$? (c) The peak is about 383.5 megajanskys per steradian, and its uncertainty 18 kilojanskys per steradian. How many times the uncertainty is the change of (b)?
:::

::: exercise exr:bbg-chi2-errors (If the errors were wrong) {level=2 kind=data}
The lab finds $\chi^2 = 45.1$ for 42 degrees of freedom, with $T$ uncertain by $\qty{8}{\micro K}$. (a) Find $\chi^2$ for each degree of freedom. (b) Suppose every uncertainty in the table were doubled. What would the lowest $\chi^2$ be, and the uncertainty of $T$? (c) Suppose instead every uncertainty were halved. Find the lowest $\chi^2$ for each degree of freedom, and say what it would tell you about the fit. (d) Why can no fit of these points find the error of the thermometer?
:::
