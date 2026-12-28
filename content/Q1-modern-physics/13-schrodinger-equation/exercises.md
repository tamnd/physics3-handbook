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
