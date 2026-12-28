---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter.

## Building a packet from waves

::: exercise exr:wpk-beats (Beats of two matter waves) {level=1 kind=computation}
Two plane waves of equal size have the wavelengths $\qty{0.500}{nm}$ and $\qty{0.510}{nm}$. (a) Find the distance between two peaks of the density of their sum, @eq:wpk-two-waves. (b) How many crests of the mean wave fit between two peaks? (c) The second wavelength is changed to $\qty{0.505}{nm}$. What happens to the distance of (a)?
:::

::: exercise exr:wpk-neutron-velocities (The velocities of a neutron) {level=2 kind=computation}
A neutron has the wavelength $\qty{0.180}{nm}$. (a) Find its speed. (b) Find the phase velocity of its wave from @eq:wpk-free, and from @eq:dbw-phase-velocity with the rest energy counted. (c) A pulse of such neutrons flies $\qty{10.0}{m}$ from a chopper to a detector. How long does it take, and which of the velocities did you use?
:::

::: exercise exr:wpk-relativistic-group (The group velocity with relativity) {level=3 kind=derivation}
A free particle of mass $m$ has $E^2 = (pc)^2 + (mc^2)^2$, so its wave has $\omega(k) = \sqrt{c^2k^2 + (mc^2/\hbar)^2}$. (a) Show that $v_\mathrm{g} = \mathrm{d}\omega/\mathrm{d}k$ equals the speed $v = pc^2/E$ of the particle, and that $v_\mathrm{p}v_\mathrm{g} = c^2$. (b) For $\hbar k \ll mc$, show that $\omega \approx mc^2/\hbar + \hbar k^2/2m$. (c) Compare $v_\mathrm{g}$ and $v_\mathrm{p}$ from (b) with @eq:wpk-free. Explain why the two phase velocities differ so much while the group velocities agree.
:::

## Width in space and width in wave number

::: exercise exr:wpk-gauss-check (A narrow packet) {level=1 kind=computation}
An electron of $\qty{100}{eV}$ is in a Gaussian packet with $\Delta x = \qty{0.25}{nm}$. (a) Find $\Delta k$. (b) Compare $\Delta k$ with the mean wave number of @ex:wpk-electron-100. (c) Find the spread $\hbar\,\Delta k$ of the momentum.
:::

::: exercise exr:wpk-triangle (The triangle packet) {level=2 kind=derivation}
Take $\psi = C(1 - |x|/b)$ for $|x| < b$ and $\psi = 0$ outside, with $b > 0$. (a) Find $C$ so that $\psi$ is normalized. (b) Show that $(\Delta x)^2 = b^2/10$. (c) Use @eq:wpk-dk-derivative to show that $(\Delta k)^2 = 3/b^2$. (d) Find $\Delta x\,\Delta k$ and compare it with @eq:wpk-width-bound.
:::

::: exercise exr:wpk-exponential (A packet with a sharp peak) {level=3 kind=derivation}
Take $\psi = C e^{-|x|/b}$ with $b > 0$. (a) Find $\Delta x$. (b) Find $\Delta k$. (c) Find the product $\Delta x\,\Delta k$, and say which feature of $\psi$ makes it larger than that of the triangle.
:::

## Heisenberg's relation

::: exercise exr:wpk-billiard (A billiard ball) {level=1 kind=computation}
The centre of a billiard ball of $\qty{0.17}{kg}$ is known to $\Delta x = \qty{1.0}{\micro m}$. (a) Find the least spread of its speed. (b) How far would a ball with that speed travel in a billion years? (c) Does the relation limit a game of billiards?
:::

::: exercise exr:wpk-electron-slit (Electrons through a slit) {level=2 kind=computation}
Electrons of $\qty{100}{eV}$ pass a slit $\qty{1.0}{\micro m}$ wide, and a screen stands $\qty{0.50}{m}$ behind it. (a) Find their wavelength. (b) Find the angle of the first dark places. (c) Find the distance between the two first dark places on the screen. (d) Find $p_y \approx h/a$ and compare it with $p$.
:::

::: exercise exr:wpk-gamma-microscope (A microscope with gamma rays) {level=2 kind=estimation}
Heisenberg's microscope uses gamma rays of the wavelength $\qty{10}{pm}$ and a lens with the half-angle $\alpha = 30^\circ$. (a) Find the energy of one photon in keV. (b) Estimate $\Delta x$ and $\Delta p_x$ from @eq:wpk-microscope. (c) Estimate the speed that the recoil can give the electron. (d) Could the electron stay in a hydrogen atom, bound by $\qty{13.6}{eV}$?
:::

## The spreading of a free packet

::: exercise exr:wpk-sodium (A cold atom) {level=1 kind=computation}
A sodium atom of mass $\qty{23.0}{u}$ is released from a trap in a Gaussian packet with $\sigma_0 = \qty{1.0}{\micro m}$. (a) Find $\tau$ and the time to double. (b) Find its width after $\qty{10}{ms}$.
:::

::: exercise exr:wpk-electron-beam (An electron on its way to a screen) {level=2 kind=computation}
An electron of $\qty{100}{eV}$ starts in a Gaussian packet with $\sigma_0 = \qty{1.0}{nm}$ along its path and flies $\qty{0.50}{m}$ to a screen. (a) Find the time of flight and $\tau$. (b) Find the width of the packet along the path when it arrives. (c) Divide by the speed to find the spread of the time of arrival.
:::

::: exercise exr:wpk-best-width (The best starting width) {level=3 kind=derivation}
A free particle of mass $m$ must be found within as small a width as possible after a fixed time $T$. (a) Find the starting width $\sigma_0$ of a Gaussian packet that makes $\sigma(T)$ smallest, and show that then $\sigma(T) = \sqrt{2}\,\sigma_0$. (b) Find $\sigma_0$ and $\sigma(T)$ for an electron with $T = \qty{1.0}{ns}$. (c) Find them for a grain of $\qty{1.0e-15}{kg}$ with $T = \qty{1.0}{s}$.
:::

## Estimates with the uncertainty relation

::: exercise exr:wpk-muonic (Hydrogen with a muon) {level=1 kind=estimation}
A muon has the charge of the electron and the rest energy $\qty{105.66}{MeV}$, 207 times that of the electron. In muonic hydrogen it takes the place of the electron. (a) Use @eq:wpk-h-radius to estimate the radius and the energy of the ground state, with the proton held fixed. (b) Compare the radius with the radius of the proton, $\qty{0.84}{fm}$.
:::

::: exercise exr:wpk-lyman-width (The width of the Lyman alpha line) {level=2 kind=computation}
The level 2p of hydrogen decays to 1s with the rate $A = \qty{6.265e8}{s^{-1}}$ and emits light of $\qty{121.567}{nm}$ [@kramida2026]. (a) Find the lifetime. (b) Find the natural width in frequency and in energy. (c) Find the natural width in wavelength. (d) Find the Doppler width of the line from a gas of hydrogen atoms at $\qty{300}{K}$ by @eq:bhr-doppler-width, with $m_\mathrm{a}c^2 = \qty{938.8}{MeV}$, and compare the two widths.
:::

::: exercise exr:wpk-bouncing (A neutron above a mirror) {level=3 kind=estimation}
A slow neutron falls onto a flat horizontal mirror that reflects it. A classical neutron could rest on the mirror with no energy. (a) Estimate the height $z$ of the lowest state and its energy from the least value of $mgz + \hbar^2/(2mz^2)$. (b) Q2 solves the problem exactly and finds the lowest energy $\qty{1.41}{peV}$. Compare. (c) Find the height at which a classical neutron with the exact energy would turn back.
:::

## Shull's neutrons through a slit

::: exercise exr:wpk-cold-slit (Cold neutrons through a wide slit) {level=1 kind=computation}
Neutrons with $\lambda = \qty{2.0}{nm}$ pass a slit $\qty{0.10}{mm}$ wide. (a) Find the angle of the first dark places, in radians and in seconds of arc. (b) Find the distance between the two first dark places $\qty{5.0}{m}$ behind the slit. (c) Find the full width of the central peak at half height there, by @eq:wpk-slit-width.
:::

::: exercise exr:wpk-shull-momentum (Behind Shull's narrowest slit) {level=2 kind=computation}
Neutrons with $\lambda = \qty{0.443}{nm}$ pass a slit $\qty{4.1}{\micro m}$ wide. (a) Find their momentum and speed. (b) Find the full width $\Delta\theta$ of the central peak at half height, in radians and in seconds of arc. (c) Find the full width of the sideways speed at half height. (d) Find $a\,\Delta p_y/h$. (e) How far apart are the two points of half height $\qty{2.0}{m}$ behind the slit?
:::

::: exercise exr:wpk-half-width (The factor 0.886) {level=3 kind=derivation}
(a) Show that the half height of @eq:wpk-slit-pattern lies where $\sin u/u = 1/\sqrt{2}$. (b) Find this $u$ to four digits. (c) Show that the full width at half height is $\Delta\theta = 0.886\,\lambda/a$. (d) What fraction of the distance between the two first zeros is this width?
:::

## Lab: short tones and narrow slits

::: exercise exr:wpk-burst-40 (A burst of 40 ms) {level=1 kind=computation}
A burst of $\qty{1000}{Hz}$ lasts $\qty{40}{ms}$. (a) How many cycles does it hold? (b) Find the frequencies of the first zeros of its spectrum. (c) Find the full width of its spectrum at half height.
:::

::: exercise exr:wpk-lab-lambda (The wavelength from one slit) {level=2 kind=data}
For the slit of one sheet in @tbl:wpk-lab-slits, take $D_3 = (75 \pm 1)\ \mathrm{mm}$, $a = (0.100 \pm 0.005)\ \mathrm{mm}$ and $L = (2.00 \pm 0.01)\ \mathrm{m}$, three separate measurements. (a) Find $\lambda$ from @eq:wpk-lab-d3. (b) Find its error. (c) Compare it with the label, $(650 \pm 10)\ \mathrm{nm}$. (d) Which error is largest, and how could you make it smaller?
:::

::: exercise exr:wpk-gauss-burst (A burst with a Gaussian envelope) {level=3 kind=derivation}
The power of a burst rises and falls in time as a Gaussian with the standard deviation $\sigma_t$. Its power spectrum is then a Gaussian with $\sigma_f = 1/(4\pi\sigma_t)$ (@sec:fou-bound). (a) Show that the product of the full widths at half height of the power in time and in frequency is $2\ln 2/\pi = 0.441$. (b) A rectangular burst of length $T$ has its power $T$ wide in time. Compare its product with that of (a). (c) Why is the product of the Gaussian smaller?
:::
