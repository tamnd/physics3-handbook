---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter.

## An equation for matter waves

::: exercise exr:sch-plane-check (A plane wave of an electron) {level=1 kind=computation}
A free electron has a plane wave with $k = \qty{1.00e10}{m^{-1}}$. (a) Find its wavelength. (b) Find $\omega$ from @eq:sch-free and the energy of the electron in electronvolts. (c) Find the phase velocity $\omega/k$ and the speed $p/m_\mathrm{e}$ of the electron. (d) How long does the value of $\Psi$ at one place take to turn once?
:::

::: exercise exr:sch-linear (Sums and squares) {level=2 kind=derivation}
(a) Show that $\Psi = Ae^{i(kx - \omega t)} + Ae^{i(-kx - \omega t)}$ solves @eq:sch-free when $\hbar\omega = \hbar^2k^2/(2m)$. (b) Write $\Psi$ as a product of a function of $x$ and a function of $t$, and find its density $|\Psi|^2$. Where is the density zero? (c) Show that the square of the plane wave @eq:sch-plane is a plane wave that does not solve @eq:sch-free. By what factor is its frequency wrong?
:::

::: exercise exr:sch-klein-gordon (The equation that Schrödinger set aside) {level=3 kind=derivation}
A free particle has $E^2 = (pc)^2 + (mc^2)^2$ at any speed. (a) Put $E \to i\hbar\,\partial/\partial t$ and $p \to -i\hbar\,\partial/\partial x$ into this relation, and write the equation for $\Psi$ that results. (b) Find the condition under which a plane wave solves it, and show that $\omega$ may be positive or negative. (c) Put $\Psi = e^{-imc^2t/\hbar}\,\phi(x, t)$ into the equation of (a). Assume that $\phi$ changes slowly in time compared with the factor in front, and show that $\phi$ obeys @eq:sch-free. (d) How many conditions at the start does the equation of (a) need, compared with @eq:sch-free?
:::

## The meaning of the wave function

::: exercise exr:sch-normalize-exp (A sharp peak) {level=1 kind=computation}
At one time a particle has $\Psi = Ne^{-|x|/b}$ with $b > 0$. (a) Find $N$. (b) Find the probability of finding the particle with $|x| < b$. (c) Find $\langle x\rangle$.
:::

::: exercise exr:sch-ramp (A ramp between two walls) {level=2 kind=computation}
At one time a particle has $\Psi = Nx$ for $0 < x < L$ and $\Psi = 0$ outside. (a) Find $N$. (b) Find $\langle x\rangle$ and the probability that the particle is found in the right half. (c) Why can this not be the wave function of a particle held by infinite walls at $x = 0$ and $x = L$?
:::

::: exercise exr:sch-node-gauss (A node in the middle) {level=3 kind=computation}
At one time a particle has $\Psi = Nx\,e^{-x^2/(2b^2)}$ with $b > 0$. (a) Find $N^2$. (b) Find $\langle x\rangle$, and the density at that place. (c) Find the places where the particle is found most often. (d) Find the probability that $|x| < b$. Take $\mathrm{erf}(1) = 0.8427$, where $\mathrm{erf}(z) = (2/\sqrt{\pi})\int_0^ze^{-s^2}\,\mathrm{d}s$.
:::

## Stationary states

::: exercise exr:sch-phase-period (Turning that cannot be seen) {level=1 kind=computation}
The lowest state of hydrogen has $E = \qty{-13.6}{eV}$, and the next one $\qty{-3.4}{eV}$. (a) How long does $\Psi$ of the lowest state take to turn once? (b) Count the rest energy $\qty{511}{keV}$ of the electron in $E$ and find the time again. (c) Find the period of the density of a sum of the two states. Which of the three times can be measured, and how?
:::

::: exercise exr:sch-step-tail (Two steps) {level=2 kind=computation}
An electron with $E = \qty{2.0}{eV}$ meets a step. (a) Find $1/\kappa$ for a step of $\qty{3.0}{eV}$ and for a step of $\qty{6.0}{eV}$. (b) For each step, find the depth at which $|\psi|^2$ has fallen to a hundredth of its value at the face. (c) A proton with $E = \qty{2.0}{eV}$ meets the step of $\qty{3.0}{eV}$. Find its $1/\kappa$, and compare it with the size of an atom.
:::

::: exercise exr:sch-oscillator-check (A Gaussian in a spring) {level=2 kind=derivation}
A particle of mass $m$ on a spring has $U = \frac{1}{2}m\omega^2x^2$. (a) Put $\psi = e^{-x^2/(2b^2)}$ into @eq:sch-tise. Show that it is a solution for one value of $b$ and find it. (b) Find the energy of this state. (c) Compare the result with the zero-point energy of a spring in Chapter 12 (@eq:wpk-zero-point).
:::

## The particle in a box

::: exercise exr:sch-box-levels (A narrow box) {level=1 kind=computation}
An electron is held in a box of width $\qty{0.50}{nm}$. (a) Find $E_1$, $E_2$ and $E_3$ in electronvolts. (b) Find the wavelength of the photon emitted in a jump from $n = 3$ to $n = 1$. In which part of the spectrum is it?
:::

::: exercise exr:sch-box-widths (The widths of the box states) {level=2 kind=derivation}
(a) Show that the state $\psi_n$ of a box has $\langle x\rangle = L/2$ and $(\Delta x)^2 = L^2\left(\frac{1}{12} - \frac{1}{2n^2\pi^2}\right)$. Use $\int_0^\pi u^2\sin^2(nu)\,\mathrm{d}u = \pi^3/6 - \pi/(4n^2)$. (b) With $\Delta p_x = n\pi\hbar/L$, find $\Delta x\,\Delta p_x$ for $n = 1$ and $n = 2$, and compare with @eq:wpk-heisenberg. (c) What does $\Delta x$ become for large $n$? Compare it with the classical ball that is equally likely to be anywhere in the box.
:::

::: exercise exr:sch-box-quarter (The left quarter) {level=2 kind=computation}
(a) Show that the probability of finding a particle in the state $\psi_n$ in the left quarter of a box, $0 < x < L/4$, is $\frac{1}{4} - \sin(n\pi/2)/(2n\pi)$. (b) Evaluate it for $n = 1$, 2 and 3. (c) What is its limit for large $n$, and which principle of Chapter 8 does it show?
:::

::: exercise exr:sch-box-sloshing (An electron that sloshes) {level=3 kind=computation}
An electron in a box of width $\qty{1.0}{nm}$ is in the state @eq:sch-two-states. (a) Find the period of its motion. (b) Find the least and the largest values of $\langle x\rangle$. (c) Find the probability of finding the electron in the left half as a function of the time, and its least and largest values. (d) Find the frequency at which the charge swings, and the wavelength of light of that frequency.
:::

## Finite wells and tunnelling

::: exercise exr:sch-well-count (How many levels) {level=1 kind=computation}
Use the count rule of @sec:sch-finite-well for an electron. How many levels has (a) a well $\qty{0.50}{nm}$ wide and $\qty{5.0}{eV}$ deep, (b) a well $\qty{2.0}{nm}$ wide and $\qty{5.0}{eV}$ deep, (c) a well $\qty{1.0}{nm}$ wide and $\qty{20}{eV}$ deep?
:::

::: exercise exr:sch-shoot-run (Run the shooting program) {level=2 kind=computation}
Type the function `shoot(E)` of @sec:sch-finite-well into Python. (a) Find the second level of the well by halving the interval from $\qty{0.8}{eV}$ to $\qty{1.3}{eV}$ forty times, and compare it with $\qty{1.077}{eV}$. (b) Halve the step $h$ and double the number of steps. How does the result change? (c) Make the well $\qty{0.50}{nm}$ wide and find its lowest level. Compare it with the lowest level of a box of the same width.
:::

::: exercise exr:sch-barrier-energy (A little more energy) {level=2 kind=computation}
The electron of @ex:sch-tunnel-electron has $\qty{1.5}{eV}$ in place of $\qty{1.0}{eV}$, at the same barrier, $\qty{2.0}{eV}$ high and $\qty{1.0}{nm}$ wide. (a) Find $\kappa$ and $\kappa a$, and check that @eq:sch-tunnel applies. (b) Find $T$. (c) By what factor did half an electronvolt raise $T$?
:::

::: exercise exr:sch-stm-gap (Holding the gap) {level=1 kind=computation}
The current of a tunnelling microscope with a tungsten tip, $\phi = \qty{4.5}{eV}$, is held fixed within 2 percent. Within what distance is the gap held? Compare it with the size of an atom, about $\qty{0.25}{nm}$.
:::

::: exercise exr:sch-gamow-u238 (The half-life of uranium) {level=3 kind=computation}
$^{238}\mathrm{U}$ decays to $^{234}\mathrm{Th}$, $Z_\mathrm{d} = 90$, with $Q = \qty{4.270}{MeV}$. Use Gamow's model of @sec:sch-finite-well with the same rule for $R$ and the alpha energy equal to $Q$. Find $R$, $b$, $2G$ and the half-life, and compare it with the measured $4.468 \times 10^9$ years [@kondev2021].
:::

## Boxes in nature: dyes and quantum dots

::: exercise exr:sch-dye-ten (A longer dye) {level=1 kind=computation}
A cyanine dye of Kuhn has $N = 10$ π electrons and a box of 10 bonds of $\qty{0.139}{nm}$. (a) Find $E_1$ and the jump from the top filled level to the lowest empty one. (b) Find the wavelength of its band. Which colour does it absorb?
:::

::: exercise exr:sch-dye-fit (The line of the cyanines) {level=2 kind=data}
Use the four bands of the data set `cyanine-dyes`, $\qty{313}{nm}$, $\qty{416}{nm}$, $\qty{519}{nm}$ and $\qty{625}{nm}$ for $k = 0$ to 3. (a) Find the box length that each band asks for with $N = 2k + 6$. (b) Fit a straight line $L = L_0 + sk$ by least squares, and give $L_0$, $s$ and the residuals. (c) Predict the band of the next dye, $k = 4$.
:::

::: exercise exr:sch-dot-colour (Dots for two colours) {level=1 kind=computation}
Use the fit @eq:sch-yu of Yu and co-workers. (a) Find the diameters of dots of cadmium selenide with their first peaks at $\qty{520}{nm}$ and at $\qty{600}{nm}$. (b) How far above the gap of $\qty{1.74}{eV}$ does each peak lie?
:::

::: exercise exr:sch-polyene-gap (A box with a gap) {level=3 kind=data}
In a polyene with $N$ π electrons, take Kuhn's box $L = (N + 1)l$ with $l = \qty{0.1405}{nm}$. Bond alternation adds a fixed gap $E_\mathrm{g}$ to the jump of @eq:sch-dye. (a) Show that the jump of the box by itself falls as $1/(N + 1)$. (b) Find $E_\mathrm{g}$ from β-carotene, $N = 22$, with its band at $\qty{451}{nm}$. (c) Predict the bands of butadiene, $N = 4$, and of dehydrolycopene, $N = 30$, and compare them with Kuhn's table, $\qty{217}{nm}$ and $\qty{504}{nm}$ [@kuhn1949].
:::

## Two more results, and the step to Q2

::: exercise exr:sch-oscillator-first (The first excited state of a spring) {level=2 kind=derivation}
(a) Show that $\psi_1 = x\,e^{-x^2/(2b^2)}$ with $b^2 = \hbar/(m\omega)$ solves @eq:sch-tise for $U = \frac{1}{2}m\omega^2x^2$, and find its energy. (b) How many nodes has $\psi_1$? (c) Check that the result agrees with @eq:sch-oscillator.
:::

::: exercise exr:sch-radial (Waves that depend only on the distance) {level=2 kind=derivation}
Let $\psi$ depend only on $r = \sqrt{x^2 + y^2 + z^2}$. (a) Use $\partial r/\partial x = x/r$ to show that $\partial^2\psi/\partial x^2 = (x^2/r^2)\,\psi'' + (1/r - x^2/r^3)\,\psi'$, where the primes are derivatives with respect to $r$. (b) Add the three terms along $x$, $y$ and $z$, and show that the sum is $\psi'' + (2/r)\psi'$. (c) Show that this equals $(1/r)\,\mathrm{d}^2(r\psi)/\mathrm{d}r^2$.
:::

::: exercise exr:sch-h-shells (Where the electron of hydrogen is) {level=1 kind=computation}
Use @eq:sch-h-radial and $\int_X^\infty u^2e^{-u}\,\mathrm{d}u = (X^2 + 2X + 2)\,e^{-X}$. (a) Show that the probabilities add up to 1. (b) Find the probability of finding the electron farther than $a_0$ and farther than $2a_0$ from the proton.
:::

::: exercise exr:sch-he-ion (The helium ion) {level=1 kind=computation}
The ion He⁺ has one electron around a nucleus of charge $2e$. (a) Find the length $a$ and the energy of its lowest state from @sec:sch-oscillator-hydrogen. (b) The reduced mass of the electron is $m_\mathrm{e}/(1 + m_\mathrm{e}/m_\mathrm{He})$ with $m_\mathrm{He}/m_\mathrm{e} = 7294.3$ for the nucleus. Find the energy that frees the electron, and compare it with the measured $\qty{54.418}{eV}$ [@kramida2026].
:::

## Lab: the colour of carrots

::: exercise exr:sch-lab-extract (How much pigment came out) {level=2 kind=data}
In the simulated sample record of @lab:sch-carrot-colour, $A_1 = 0.529$ at the peak, across $\qty{6.5}{cm}$ of oil. (a) Use the absorbance 2592 of $\qty{1}{g}$ in $\qty{100}{mL}$ across $\qty{1}{cm}$ to find the mass of β-carotene in $\qty{100}{mL}$ of the oil in the glass. (b) The glass holds $\qty{255}{mL}$, and its pigment came from one teaspoon of $\qty{5}{mL}$. Find the mass in $\qty{100}{mL}$ of the orange oil. (c) What fraction of the $\qty{4.1}{mg}$ in the carrot went into the oil?
:::
