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
