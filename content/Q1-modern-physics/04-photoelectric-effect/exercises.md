---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter.

## What the experiments show

::: exercise exr:pho-stop-energy (A reading of a phototube) {level=1 kind=computation}
The current of a phototube stops at $V = \qty{-2.1}{V}$, and at large positive $V$ the meter reads $\qty{0.40}{\micro A}$. Find the largest kinetic energy of the electrons in joules, their largest speed, and the number of electrons that leave the cathode each second.
:::

::: exercise exr:pho-half-current (Where the current is half) {level=2 kind=derivation}
In the model of @der:pho-retarding, find the value of $x$ at which the current is half the saturation current, to three figures. Use bisection or try values. At which voltage is this for potassium in light of $\qty{404.7}{nm}$, where $V_0 = \qty{0.76}{V}$? Show also that the slope $\mathrm{d}(I/I_\mathrm{s})/\mathrm{d}x$ is zero at $x = 1$.
:::

::: exercise exr:pho-efficiency (Electrons per photon) {level=2 kind=computation}
In @fig:pho-iv-intensity, light of $\qty{404.7}{nm}$ and $\qty{100}{\micro W}$ gives the saturation current $\qty{2.0}{\micro A}$. How many photons fall on the cathode each second, and what fraction of them frees an electron that reaches the anode?
:::

## Why waves fail

::: exercise exr:pho-delay-sodium (The delay for sodium) {level=2 kind=computation}
Sodium has the density $\qty{968}{kg/m^3}$, the molar mass $\qty{22.99}{g/mol}$ and the work function $\qty{2.75}{eV}$. Find the delay of @eq:pho-delay in light of $\qty{1e-3}{W/m^2}$, as in @ex:pho-delay.
:::

## Einstein's equation

::: exercise exr:pho-thresholds (Three thresholds) {level=1 kind=computation}
Find the threshold wavelengths of potassium, calcium and silver, with the work functions $\qty{2.30}{eV}$, $\qty{2.87}{eV}$ and $\qty{4.26}{eV}$. Which of them send out electrons in the violet line of mercury, $\qty{404.7}{nm}$?
:::

::: exercise exr:pho-two-points (The slope from two lines) {level=2 kind=computation}
A cathode gives $V_0 = \qty{1.10}{V}$ in light of $\qty{365.0}{nm}$ and $V_0 = \qty{0.54}{V}$ in light of $\qty{435.8}{nm}$. Find the slope of the line of $V_0$ against $\nu$, the value of $h$ that it gives with $e = \const{e}$, and the work function. Why does the value of $h$ differ from the exact one by more than one percent, when each $V_0$ is given to $\qty{0.01}{V}$?
:::

::: exercise exr:pho-entropy-count (A gas of photons) {level=2 kind=derivation}
Light of $\qty{500}{nm}$ with the total energy $\qty{1e-15}{J}$ fills a box. By @eq:pho-entropy, how many independent quanta does it behave like? Find also the change of its entropy when it is put into half the volume. Show where the probability $(\mathcal{V}/\mathcal{V}_0)^n$ comes from for $n$ independent molecules.
:::

::: exercise exr:pho-two-photon (Two photons for one electron) {level=3 kind=context}
A pulsed laser of $\qty{800}{nm}$ falls on potassium, $\phi = \qty{2.30}{eV}$. By @law:pho-einstein, no electrons should leave. With short and intense pulses, electrons do leave. Explain why, find the largest kinetic energy that they can have, and say which condition of the law fails. How should the current depend on the intensity of the light?
:::

## Millikan's measurement of $h/e$

::: exercise exr:pho-table-two (Millikan's pairs of lines) {level=2 kind=data}
Millikan's Table II gives nine slopes in units of $10^{-15}\ \mathrm{V/Hz}$, each from two lines measured on the same day. They are 4.11, 4.14, 4.10, 4.12, 4.24, 3.98, 4.04, 4.24 and 4.21 (file `table2.csv` of the data set `millikan1916`). Find their mean, their standard deviation and the standard error of the mean. Does the mean agree with the slope $(4.171 \pm 0.057) \times 10^{-15}\ \mathrm{V/Hz}$ of @xp:pho-millikan?
:::

::: exercise exr:pho-collector (Which work function?) {level=2 kind=computation}
A tube has an emitter of caesium and a collector of an unknown metal. The current stops at the potential of the emitter $P_\mathrm{s} = \qty{-1.34}{V}$ in light of $\qty{404.7}{nm}$ and $P_\mathrm{s} = \qty{-2.13}{V}$ in light of $\qty{546.1}{nm}$. Find $h$ from the two points, and the work function that the line gives. Caesium has $\phi = \qty{2.14}{eV}$. Whose work function is the one of the line, and what is the contact potential?
:::

::: exercise exr:pho-end-series (The end of the current) {level=2 kind=derivation}
Put $x = 1 - \varepsilon$ in $I/I_\mathrm{s} = 1 - x + x\ln x$ (@eq:pho-retarding) and expand in powers of $\varepsilon$ up to $\varepsilon^4$, with the series of $\ln(1 - \varepsilon)$ (math3:N1, Chapter 16). Compare the series with the exact value at $\varepsilon = 0.1$ and $0.3$. Why does a plot of $\sqrt{I}$ against the potential end on a straight line?
:::

::: exercise exr:pho-drop-line (Leave out one line) {level=2 kind=data}
Fit the five intercepts of @xp:pho-millikan without the line 4047, which has the largest residual. Find the slope, its standard error and $h$. Does the slope change by more than its uncertainty? Why is the standard error smaller than that of the fit to all six lines?
:::

## Photons: counting light

::: exercise exr:pho-radio (The photons of a radio station) {level=1 kind=computation}
A radio station sends out $\qty{100}{kW}$ at $\qty{100}{MHz}$. Find the energy of one photon in joules and in electronvolts, and the number of photons each second. Why does a radio receiver not show single photons?
:::

::: exercise exr:pho-sail (A sail of sunlight) {level=2 kind=computation}
A square sail of $\qty{100}{m}$ by $\qty{100}{m}$ with a mass of $\qty{100}{kg}$ faces the Sun at the distance of the Earth. It reflects all the light straight back. With $\qty{1366}{W/m^2}$, find the force on the sail and its acceleration. Show that the same force follows from the photon flux of @ex:pho-sun-photons and the momentum of each photon.
:::

::: exercise exr:pho-pmt-pulse (The pulse of a photomultiplier) {level=1 kind=computation}
A photomultiplier has 8 dynodes with $\delta = 5$. Find its gain, the charge of the pulse of one photon, and the height of the pulse across $\qty{50}{\ohm}$ if it lasts $\qty{4}{ns}$. How large must $\delta$ be for a gain of $10^7$ with 12 dynodes?
:::

::: exercise exr:pho-faint-star (Counting a faint star) {level=3 kind=estimation}
A telescope brings $\qty{1e-16}{W}$ of light of $\qty{500}{nm}$ from a star to a photomultiplier. The photomultiplier has a quantum efficiency of 0.25 and 100 dark counts each second. The counts follow the Poisson distribution, and the dark rate is known exactly. How long must you count to measure the rate of the star to 1 percent? How long would it take with no dark counts?
:::

## Photocells, solar cells and the eye

::: exercise exr:pho-other-gaps (Gallium arsenide and germanium) {level=2 kind=data}
Gallium arsenide has $E_\mathrm{g} = \qty{1.42}{eV}$ and germanium $E_\mathrm{g} = \qty{0.67}{eV}$. The table of `solar-am0` gives, above each gap, $2.435 \times 10^{21}$ and $5.031 \times 10^{21}$ photons per square metre and second. Find the threshold wavelength, the largest current per square centimetre and the ultimate efficiency of each in sunlight above the air, $\qty{1366}{W/m^2}$. Compare with silicon in @ex:pho-silicon-limit, and say why germanium, with the most photons, has the smallest efficiency of the three.
:::

::: exercise exr:pho-grain (Grain in a dim photo) {level=1 kind=computation}
A pixel with a quantum efficiency of 0.6 receives 250 photons on average in one exposure. Find the mean number of electrons and their scatter in percent. How many photons must the pixel receive on average for a scatter of 1 percent?
:::

::: exercise exr:pho-seeing-width (The width of the seeing curve) {level=3 kind=computation}
For @eq:pho-seeing with $n = 1$ and $n = 6$, find the mean numbers $a$ at which $P_n = 0.2$, $0.6$ and $0.8$, by trying values. Find the ratio of $a$ at 0.8 to $a$ at 0.2 for each $n$. This ratio is the width of the curve on a logarithmic axis. Explain why it does not depend on the fraction of the photons that the eye absorbs. Explain also why Hecht, Shlaer and Pirenne could find $n$ without knowing that fraction.
:::

## Lab: Planck's constant from LEDs

::: exercise exr:pho-led-two (Two LEDs) {level=1 kind=data}
From the sample record of @lab:pho-led-planck, find $h$ from the red and the violet LEDs only, with their turn-on voltages and peak wavelengths. How far is it from the exact value?
:::

::: exercise exr:pho-led-three-ma (Turn-on at three milliamperes) {level=2 kind=data}
Find the turn-on voltage of the violet LED of the sample record at $\qty{3}{mA}$. Use the two readings on each side, as for the red LED in @lab:pho-led-planck. By how much does it differ from the value at $\qty{1}{mA}$? Compare with the change that @eq:pho-led-model gives, with $n = 3$, $R_\mathrm{s} = \qty{12}{\ohm}$ and $k_\mathrm{B}T/e = \qty{25.69}{mV}$.
:::
