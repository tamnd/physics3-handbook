---
title: De Broglie's idea
---

By 1923 light had two faces. It made fringes like a wave, and it gave its energy and momentum to electrons in lumps, like a particle (Chapters 4 and 5). Louis de Broglie, a doctoral student in Paris, turned the argument round. If waves of light act as particles, then particles of matter should act as waves. This section states his relation and computes the wavelengths that it gives.

## A wavelength for every particle

A photon of wavelength $\lambda$ carries the momentum $p = h/\lambda$ (@eq:pho-momentum). In his thesis of 1924 de Broglie proposed that the same relation holds for an electron and for every other particle [@debroglie1925]. A particle with the momentum $p$ and the energy $E$ has a wave with the wavelength and the frequency
$$
\lambda = \frac{h}{p}, \qquad \nu = \frac{E}{h}.
$$ {#eq:dbw-de-broglie}
Such a wave is called a **matter wave**, and $\lambda$ is the **de Broglie wavelength** of the particle. The relations hold for a free particle at any speed, with the momentum and the energy of relativity (@eq:fst-momentum, @eq:fst-energy). In 1924 nothing showed what the wave was made of. De Broglie had no experiment, only the analogy with light and a clue from Bohr's orbits, which Section 6 follows.

The Planck constant is small, so a wavelength is large only when the momentum is tiny. A baseball of $\qty{0.145}{kg}$ at $\qty{40}{m/s}$ has $p = \qty{5.8}{kg.m/s}$ and $\lambda = \qty{1.1e-34}{m}$. That is $10^{-19}$ of the size of a proton. No slit or crystal can be made with spacings so small, so the wave of a ball never shows. An electron has a mass $10^{29}$ times smaller, and its wavelength can be as large as the spacing of atoms. @fig:dbw-wavelength-momentum puts the electron, the neutron, a molecule and the ball on one line.

::: figure fig:dbw-wavelength-momentum {fig=q1-11-wavelength-momentum width=1 interactive=wavelength-ruler alt="A graph on logarithmic axes of the wavelength in metres, from 10 to the minus 36 to 10 to the minus 4, against the momentum in kilogram metres per second, from 10 to the minus 28 to 10 to the 0. A straight line falls from upper left to lower right. Dots on the line mark an electron at 54 eV, 0.167 nm, a neutron at room temperature, 0.180 nm, a C60 molecule at 220 metres per second, 2.5 pm, and a baseball at 40 metres per second, 1.1 times 10 to the minus 34 m. A grey horizontal band from 0.1 to 0.5 nm is labelled spacing of atoms in a crystal."}
De Broglie's relation, @eq:dbw-de-broglie, on logarithmic axes: all particles lie on one line. The electron of Davisson and Germer and a neutron at room temperature have wavelengths like the spacing of atoms in a crystal (grey band). A crystal can therefore diffract them. The wavelength of a ball is far below anything that can be measured.
:::

## Electrons accelerated through a voltage

An electron that starts at rest and falls through the voltage $V$ gains the kinetic energy $K = eV$. While $K$ is small compared with $m_\mathrm{e}c^2 = \qty{511}{keV}$, its momentum is $p = \sqrt{2m_\mathrm{e}K}$ (@eq:fst-pc-from-k). That gives the following theorem.

::: theorem thm:dbw-electron-wavelength (The wavelength of an accelerated electron) {lean="none: the algebra from K = eV and p = sqrt(2mK) is a target of the Lean list of Q1 that is not written yet"}
An electron starts at rest and is accelerated through the voltage $V$, with $eV \ll m_\mathrm{e}c^2$. Its de Broglie wavelength is
$$
\lambda = \frac{h}{\sqrt{2m_\mathrm{e}eV}} = \frac{\qty{1.226}{nm}}{\sqrt{V/(\qty{1}{V})}}.
$$ {#eq:dbw-electron-wavelength}
:::

The number in the numerator is $h/\sqrt{2m_\mathrm{e}e \times \qty{1}{V}}$. So an electron of $\qty{150}{V}$ has a wavelength of $\qty{0.100}{nm}$, and the wavelength halves when the voltage grows four times. Davisson and Germer wrote the same rule as $\lambda = (150/V)^{1/2}$ in units of the ångström, which is $\qty{0.1}{nm}$ [@davisson1927b].

::: example ex:dbw-electron-54 (An electron of 54 eV)
Find the speed, the momentum and the wavelength of an electron accelerated through $\qty{54}{V}$.

The kinetic energy is $K = \qty{54}{eV} = \qty{8.652e-18}{J}$, far below $m_\mathrm{e}c^2$. The speed is $v = \sqrt{2K/m_\mathrm{e}} = \qty{4.36e6}{m/s}$, which is 1.5 percent of the speed of light. The momentum is $p = m_\mathrm{e}v = \qty{3.97e-24}{kg.m/s}$. Then
$$
\lambda = \frac{h}{p} = \frac{\qty{6.626e-34}{J.s}}{\qty{3.970e-24}{kg.m/s}} = \qty{0.167}{nm}.
$$
@eq:dbw-electron-wavelength gives the same, $\qty{1.226}{nm}/\sqrt{54} = \qty{0.167}{nm}$. This is close to the spacing of atoms in nickel, about $\qty{0.25}{nm}$, so a crystal of nickel should act as a grating for such electrons.
:::

A neutron at room temperature is the other case of @fig:dbw-wavelength-momentum. Take the kinetic energy $k_\mathrm{B}T$ at $\qty{293}{K}$. A neutron of that energy moves at $\qty{2.20}{km/s}$ and has $\lambda = h/\sqrt{2m_\mathrm{n}k_\mathrm{B}T} = \qty{0.180}{nm}$. Section 5 shows how such neutrons are diffracted by crystals.

## Fast electrons

An electron microscope accelerates electrons through 100 to $\qty{300}{kV}$. Then $eV$ is not small compared with $m_\mathrm{e}c^2$, and the momentum follows from @eq:fst-pc-from-k with $K = eV$:
$$
\lambda = \frac{hc}{\sqrt{K^2 + 2Km_\mathrm{e}c^2}} = \frac{h}{\sqrt{2m_\mathrm{e}eV\left(1 + \dfrac{eV}{2m_\mathrm{e}c^2}\right)}}.
$$ {#eq:dbw-relativistic}
The bracket is the correction of relativity. It shortens the wavelength, because a fast electron has more momentum than $\sqrt{2m_\mathrm{e}K}$.

::: example ex:dbw-300kv (Electrons of 300 kV)
Find the wavelength of an electron accelerated through $\qty{300}{kV}$, with and without the correction.

Without it, @eq:dbw-electron-wavelength gives $\qty{1.226}{nm}/\sqrt{300000} = \qty{2.239}{pm}$. The bracket of @eq:dbw-relativistic is $1 + \qty{300}{keV}/(2 \times \qty{511.0}{keV}) = 1.2935$. Its square root is 1.1373, so
$$
\lambda = \frac{\qty{2.239}{pm}}{1.1373} = \qty{1.969}{pm}.
$$
The simple rule is 14 percent too long. At $\qty{54}{V}$ the same correction changes the wavelength by 3 parts in $10^5$.
:::

## The phase and group velocities

A harmonic wave has the phase velocity $v_\mathrm{p} = \omega/k = \nu\lambda$ (@eq:dsp-phase-velocity). For a matter wave, @eq:dbw-de-broglie gives $v_\mathrm{p} = (E/h)(h/p) = E/p$. With $E = \gamma m c^2$ and $p = \gamma m v$,
$$
v_\mathrm{p} = \frac{E}{p} = \frac{c^2}{v}.
$$ {#eq:dbw-phase-velocity}
This is larger than $c$ for every particle with mass. The crests of the wave outrun the particle. They carry no energy and no signal, so relativity is not broken.

A particle that we can locate is a packet of waves with a small spread of wavelengths. The packet moves with the group velocity $v_\mathrm{g} = \mathrm{d}\omega/\mathrm{d}k$ (@eq:dsp-group-velocity). With $\omega = 2\pi E/h$ and $k = 2\pi p/h$, this is $\mathrm{d}E/\mathrm{d}p$. Differentiate $E^2 = (pc)^2 + (mc^2)^2$ (@eq:fst-energy-momentum): $2E\,\mathrm{d}E = 2pc^2\,\mathrm{d}p$. So
$$
v_\mathrm{g} = \frac{\mathrm{d}E}{\mathrm{d}p} = \frac{pc^2}{E} = v,
$$ {#eq:dbw-group-velocity}
the speed of the particle, by @eq:fst-velocity. The packet goes where the particle goes, @fig:dbw-phase-group. The product $v_\mathrm{p}v_\mathrm{g}$ is $c^2$ at every speed. Chapter 12 builds such packets.

::: figure fig:dbw-phase-group {fig=q1-11-phase-group width=0.9 alt="A graph of velocity divided by c, from 0 to 5, against the speed of the particle divided by c, from 0 to 1. A falling curve labelled phase velocity comes down from 5 at 0.2 and reaches 1 at the right end. A straight rising line from the origin labelled group velocity reaches 1 at the right end. A horizontal dashed line at 1 is labelled c."}
The phase velocity $c^2/v$ and the group velocity $v$ of a matter wave, @eq:dbw-phase-velocity and @eq:dbw-group-velocity. The crests move faster than light, and the packet moves with the particle. The two curves meet at $c$, the limit that a particle with mass never reaches.
:::

::: check chk:dbw-de-broglie
1. A proton and an electron have the same speed of $\qty{1e6}{m/s}$. Which has the longer wavelength, and how many times longer?
2. Through what voltage must an electron fall to have a wavelength of $\qty{0.100}{nm}$?
3. An electron of $\qty{54}{eV}$ has the phase velocity $c^2/v$. How many times the speed of light is that?
:::
