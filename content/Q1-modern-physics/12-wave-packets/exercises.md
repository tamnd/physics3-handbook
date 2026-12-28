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
