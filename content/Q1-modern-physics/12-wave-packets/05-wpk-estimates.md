---
title: Estimates with the uncertainty relation
---

The uncertainty relation is a bound, not a formula for one number. Used with care it still gives the sizes of things. Put a particle in a region of width $\Delta x$, and its momentum must spread by about $\hbar/\Delta x$. That spread carries kinetic energy, and the least total energy fixes the size. This section finds the size of hydrogen, the least energy of a spring and the width of a spectral line in this way.

## How large is an atom?

An electron bound to a proton is found within a distance of about $r$ from it. Take $\Delta x \approx r$, so the momentum spreads by about $\hbar/r$. The mean momentum is zero, since the electron stays put on average. Its mean kinetic energy is then about $\hbar^2/(2m_\mathrm{e}r^2)$, and its potential energy is about $-e^2/(4\pi\varepsilon_0 r)$. The total
$$
E(r) = \frac{\hbar^2}{2m_\mathrm{e}r^2} - \frac{e^2}{4\pi\varepsilon_0 r}
$$ {#eq:wpk-h-energy}
has two parts that pull in opposite ways, @fig:wpk-hydrogen-energy. A small atom has a large kinetic energy, and a large atom has a weak pull. The least energy lies where $\mathrm{d}E/\mathrm{d}r = 0$, at
$$
r = \frac{4\pi\varepsilon_0\hbar^2}{m_\mathrm{e}e^2} = a_0, \qquad E = -\frac{e^2}{8\pi\varepsilon_0 a_0}.
$$ {#eq:wpk-h-radius}
This is the Bohr radius of Chapter 8 (@eq:bhr-radius), now with no rule about orbits.

::: figure fig:wpk-hydrogen-energy {fig=q1-12-hydrogen-energy width=0.8 alt="A graph of energy in electronvolts, from minus 30 to 30, against the distance r in nanometres, from 0 to 0.25. A thin horizontal line marks zero energy. A dashed curve labelled kinetic falls from the top towards zero. A dotted curve labelled potential rises from the bottom towards zero. Their sum, a solid curve, comes down from the top, reaches a minimum at about 0.053 nm and minus 13.6 eV, marked with a dot and labelled a0, and then rises slowly towards zero."}
The estimate @eq:wpk-h-energy for hydrogen. The kinetic energy $\hbar^2/(2m_\mathrm{e}r^2)$ of the spread of momentum grows as the electron is squeezed. The potential energy $-e^2/(4\pi\varepsilon_0 r)$ falls. Their sum has its least value $\qty{-13.6}{eV}$ at $r = a_0 = \qty{0.0529}{nm}$.
:::

::: example ex:wpk-hydrogen (The size and the energy of hydrogen)
Find $a_0$ and $E$ from @eq:wpk-h-radius. Use $\hbar c = \qty{197.327}{eV.nm}$, $m_\mathrm{e}c^2 = \qty{510999}{eV}$ and $e^2/(4\pi\varepsilon_0) = \qty{1.43996}{eV.nm}$.

Multiply the top and the bottom of $a_0$ by $c^2$:
$$
a_0 = \frac{(\hbar c)^2}{m_\mathrm{e}c^2 \times e^2/(4\pi\varepsilon_0)} = \frac{(\qty{197.327}{eV.nm})^2}{\qty{510999}{eV} \times \qty{1.43996}{eV.nm}} = \qty{0.0529}{nm}.
$$
Then $E = -\qty{1.43996}{eV.nm}/(2 \times \qty{0.0529177}{nm}) = \qty{-13.61}{eV}$. Both agree with the measured size and the ionization energy of hydrogen, $\qty{13.6}{eV}$ (@sec:bhr-bohr-model).
:::

The agreement is better than the estimate deserves. Kennard's bound with $\Delta x = r$ gives $\Delta p_x \geq \hbar/(2r)$, a quarter of the kinetic energy. The same steps then give $r = a_0/4$ and $E = \qty{-54.4}{eV}$. The method fixes the scale, not the factor in front. It must give a multiple of $a_0$, because $a_0$ is the only length that $\hbar$, $m_\mathrm{e}$ and $e^2/(4\pi\varepsilon_0)$ can make. In the ground state that Q2 works out, the mean of $p^2$ is exactly $\hbar^2/a_0^2$ and the mean of $1/r$ is $1/a_0$. The guess $p \approx \hbar/r$ happens to hit both.

The estimate also answers the question that Bohr's model left open. A classical electron would spiral into the proton. A wave cannot, because squeezing it raises the kinetic energy as $1/r^2$, faster than the pull lowers the energy as $1/r$. The uncertainty relation keeps atoms from collapsing.

## The least energy of a spring

A particle of mass $m$ on a spring of stiffness $k_\mathrm{s}$ oscillates with $\omega = \sqrt{k_\mathrm{s}/m}$. Classically it can rest at the bottom with no energy. A wave cannot. Take a state with its mean position and mean momentum at zero. Its mean energy is $(\Delta p_x)^2/2m + \frac{1}{2}m\omega^2(\Delta x)^2$, and @thm:wpk-heisenberg gives $\Delta p_x \geq \hbar/(2\Delta x)$. So
$$
E \geq \frac{\hbar^2}{8m(\Delta x)^2} + \frac{1}{2}m\omega^2(\Delta x)^2 \geq \frac{1}{2}\hbar\omega.
$$ {#eq:wpk-zero-point}
The second step finds the least value over $\Delta x$, at $(\Delta x)^2 = \hbar/(2m\omega)$, @fig:wpk-zero-point (a). A mean position or a mean momentum other than zero only adds energy, so the bound holds for every state. Here the estimate is exact. The Gaussian reaches both steps, and Q2 finds $\frac{1}{2}\hbar\omega$ as the lowest level of the oscillator. This least energy is the **zero-point energy**. An oscillator keeps it even at the absolute zero of temperature.

::: figure fig:wpk-zero-point {fig=q1-12-zero-point width=1 alt="Two graphs. Graph a: energy in units of hbar omega, from 0 to 2, against the width delta x in units of x0, from 0 to 3. A dashed curve labelled kinetic falls from the top; a dotted curve labelled potential rises as a parabola; their sum, a solid curve, has a minimum of one half at delta x equal to x0, marked with a dot. Graph b: the energy in units of hbar omega, from 0 to 2, against the position in units of x0, from minus 3 to 3. A parabola is the potential energy of the spring. A horizontal line at one half crosses it at minus and plus 1.41, and a bell-shaped curve sits on that line, centred at 0."}
The zero-point energy of a spring, in units of $\hbar\omega$, with $x_0 = \sqrt{\hbar/(2m\omega)}$. (a) The least energy for a state of width $\Delta x$, @eq:wpk-zero-point: the kinetic part $\hbar^2/(8m(\Delta x)^2)$ and the potential part $\frac{1}{2}m\omega^2(\Delta x)^2$. Their sum is least, $\frac{1}{2}\hbar\omega$, at $\Delta x = x_0$. (b) The potential energy $\frac{1}{2}m\omega^2x^2$, the level $\frac{1}{2}\hbar\omega$ and the density $|\psi|^2$ of the Gaussian ground state, drawn on the level with a scale of its own.
:::

::: example ex:wpk-hcl (The vibration of a molecule of HCl)
In a molecule of H35Cl the two atoms vibrate along the bond with the harmonic wave number $\qty{2990.9}{cm^{-1}}$ [@huber1979]. The reduced mass is $\qty{0.9796}{u}$. Find the zero-point energy and the width $\Delta x$ of the bond length in the ground state.

The angular frequency is $\omega = 2\pi c\tilde{\nu} = 2\pi \times \qty{2.998e10}{cm/s} \times \qty{2990.9}{cm^{-1}} = \qty{5.634e14}{s^{-1}}$. So
$$
\frac{1}{2}\hbar\omega = \frac{\qty{1.0546e-34}{J.s} \times \qty{5.634e14}{s^{-1}}}{2} = \qty{2.971e-20}{J} = \qty{0.185}{eV}.
$$
With $m = \qty{0.9796}{u} = \qty{1.6267e-27}{kg}$, $\Delta x = \sqrt{\hbar/(2m\omega)} = \qty{7.6}{pm}$. That is 6 percent of the bond length of $\qty{127}{pm}$. The zero-point energy is 7 times the thermal energy $k_\mathrm{B}T = \qty{0.026}{eV}$ at room temperature. So nearly every molecule of HCl in the air of a room is in its lowest state, and still vibrates.
:::

For a mass of $\qty{0.10}{kg}$ on a spring of $\qty{10}{N/m}$, $\omega = \qty{10}{s^{-1}}$. The zero-point energy is then $\qty{5.3e-34}{J}$, and $\Delta x = \qty{7.3e-18}{m}$, far below the size of a proton. The thermal energy at room temperature is $10^{13}$ times larger. The zero-point motion of a large spring is real, but heat hides it.

## No electrons in a nucleus

Before the neutron was found in 1932, many physicists thought that a nucleus held protons and electrons. The uncertainty relation rules the electrons out. Squeeze an electron into a nucleus of radius $r = \qty{5}{fm}$, and its momentum spreads by about $p = \hbar/r$. Then $pc = \qty{197.3}{MeV.fm}/\qty{5}{fm} = \qty{39.5}{MeV}$, far above $m_\mathrm{e}c^2$. The kinetic energy is $\sqrt{(pc)^2 + (m_\mathrm{e}c^2)^2} - m_\mathrm{e}c^2 = \qty{39.0}{MeV}$.

Nothing could hold such an electron. With 50 protons, its electric energy at the edge of the nucleus is $-Ze^2/(4\pi\varepsilon_0 r) = \qty{-14.4}{MeV}$, and $\qty{-21.6}{MeV}$ at the centre. The electrons of beta decay leave with a few MeV, not tens of MeV (@sec:dcy-energy). A proton or a neutron with the same momentum has the kinetic energy $(pc)^2/(2mc^2) = \qty{0.83}{MeV}$. That is less than the binding of about $\qty{8}{MeV}$ per nucleon (@sec:rth-protons-neutrons), so nucleons fit and electrons do not. A beta electron is made at the moment of decay. It was never inside.

## Energy and time

A wave $e^{-i\omega t}$ that lasts forever has one frequency, so one energy $E = \hbar\omega$. A state that lasts only a time $\Delta t$ is a packet in time. The theorem $\sigma_t\sigma_f \geq 1/(4\pi)$ of M2 (@sec:fou-bound), with $E = hf$, gives
$$
\Delta E\,\Delta t \geq \frac{\hbar}{2}.
$$ {#eq:wpk-energy-time}
This is the **energy-time uncertainty relation**. Its conditions differ from those of @thm:wpk-heisenberg. $\Delta E$ is the spread of the energy, a standard deviation over many copies. $\Delta t$ is not the spread of a measured time. It is the time over which the state changes by a clear amount, such as the length of a pulse or the lifetime of a level. A clock reads the time, but no measurement on the particle gives $t$ as a result.

An atom in an excited level lives for a mean time $\tau$ and then emits a photon. The chance that it is still excited after the time $t$ is $e^{-t/\tau}$. So the amplitude of its light dies away as $e^{-t/(2\tau)}$, @fig:wpk-natural-width (a). By the Fourier transform the power spectrum of such a wave is a peak of the shape $1/((f - f_0)^2 + (4\pi\tau)^{-2})$. Its full width at half height is
$$
\Delta f = \frac{1}{2\pi\tau}, \qquad \Gamma = h\,\Delta f = \frac{\hbar}{\tau}.
$$ {#eq:wpk-linewidth}
Every line has at least this width, the **natural linewidth**. A level that lives longer gives a sharper line. A line is sharp only if both of its levels live long.

::: figure fig:wpk-natural-width {fig=q1-12-natural-width width=1 alt="Two graphs. Graph a: the amplitude of a light wave against the time in nanoseconds, from 0 to 60, an oscillation that starts at full size at time 0 and dies away between two dashed curves that close in smoothly towards zero. Graph b: the power against the frequency minus f0 in megahertz, from minus 40 to 40, one peak at 0 with long wings. A double arrow across the peak at half its height is labelled 9.8 MHz."}
The natural width of the sodium D2 line, with the lifetime $\tau = \qty{16.2}{ns}$. (a) The amplitude of the light of one atom dies away as $e^{-t/(2\tau)}$, dashed. The oscillation is drawn a million times slower than it is. (b) Its power spectrum, a peak with the full width $\Delta f = 1/(2\pi\tau) = \qty{9.8}{MHz}$ at half height, @eq:wpk-linewidth.
:::

::: example ex:wpk-na-width (The width of the yellow sodium line)
The upper level of the sodium D2 line at $\qty{588.995}{nm}$ decays with the rate $A = \qty{6.16e7}{s^{-1}}$ [@kramida2026]. Find its lifetime, the natural width in frequency and in energy, and the width as a fraction of the frequency.

The lifetime is $\tau = 1/A = \qty{16.2}{ns}$. By @eq:wpk-linewidth,
$$
\Delta f = \frac{1}{2\pi \times \qty{16.234e-9}{s}} = \qty{9.80}{MHz}, \qquad \Gamma = \frac{\hbar}{\tau} = \frac{\qty{6.582e-16}{eV.s}}{\qty{16.234e-9}{s}} = \qty{4.05e-8}{eV}.
$$
The frequency of the line is $f_0 = c/\lambda = \qty{5.090e14}{Hz}$, so $\Delta f/f_0 = 1.93 \times 10^{-8}$. In wavelength the width is $\qty{1.13e-5}{nm}$.
:::

The yellow line of a flame is far wider than that. In a flame at $\qty{2000}{K}$ the atoms move, and the Doppler shift spreads the line over $\qty{3.4}{GHz}$, about 350 times the natural width. Laser light that crosses a thin beam of atoms at right angles avoids most of the Doppler shift, and it can resolve widths close to the natural one.

::: check chk:wpk-estimates
1. Why does the estimate of hydrogen give the right scale but not a reliable factor in front?
2. A spring is made twice as stiff, with the same mass. By what factor does its zero-point energy change?
3. A level lives for $\qty{1}{ns}$. Estimate the natural width of its lines in MHz.
4. Is $\Delta t$ in @eq:wpk-energy-time a standard deviation of measured times?
:::
