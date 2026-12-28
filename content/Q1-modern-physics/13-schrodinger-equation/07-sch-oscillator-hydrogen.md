---
title: Two more results, and the step to Q2
---

Two systems run through this volume. Planck's oscillator of Chapter 3 had steps of energy that he assumed, and Bohr's atom of Chapter 8 had orbits that he assumed. The Schrödinger equation gives both sets of levels with no extra rule. This section checks the lowest state of each by hand and states the rest. Q2 derives them all.

## The oscillator

A particle of mass $m$ on a spring has $U = \frac{1}{2}m\omega^2x^2$, where $\omega$ is the classical angular frequency. In @exr:sch-oscillator-check the Gaussian $\psi_0 = e^{-x^2/(2b^2)}$ with $b^2 = \hbar/(m\omega)$ solves @eq:sch-tise with the energy $\frac{1}{2}\hbar\omega$. That is the zero-point energy that Chapter 12 found as a bound (@eq:wpk-zero-point), now as an exact level. The other solutions that die away on both sides have the energies
$$
E_n = \left(n + \frac{1}{2}\right)\hbar\omega, \qquad n = 0, 1, 2, \ldots
$$ {#eq:sch-oscillator}
The state $n$ has $n$ nodes, as in the box, @fig:sch-oscillator.

The steps are equal, $\hbar\omega = h\nu$, the steps that Planck assumed in 1900 (@sec:bbr-planck). Only the ladder starts at $\frac{1}{2}h\nu$ in place of zero. A shift of all levels by the same amount changes no jump between them, so the light that an oscillator absorbs or gives out is the same. It adds $\frac{1}{2}h\nu$ to the mean energy at every temperature, and so it changes no heat capacity either. Planck's law and Einstein's solid of Chapter 3 stand as they were.

The levels of the box spread apart as $n^2$, and those of the spring are equal. The difference is in the walls. The walls of the spring move apart as the energy grows, since a particle with more energy climbs higher up the parabola. A wider box has lower levels, so the levels of the spring crowd closer than those of a box with fixed walls. Each wave also reaches a little beyond the points where a classical particle turns, as at the walls of a finite well.

::: figure fig:sch-oscillator {fig=q1-13-oscillator width=0.8 alt="A parabola of the potential energy drawn as a grey curve, against the position x in units of b from minus 4 to 4. Four horizontal lines inside it mark the levels one half, three halves, five halves and seven halves h bar omega, at equal steps. On each line sits a wave with 0, 1, 2 and 3 nodes. Each wave runs a little past the points where its line meets the parabola, which are marked with short ticks."}
The four lowest levels of an oscillator, $(n + \frac{1}{2})\hbar\omega$, each with its wave $\psi_n$ on a scale of its own, against $x$ in units of $b = \sqrt{\hbar/(m\omega)}$. The grey parabola is $U = \frac{1}{2}m\omega^2x^2$. The ticks mark where a classical particle with the energy of the level turns. Each wave reaches a little past them.
:::

::: example ex:sch-hcl (The vibration of HCl)
In @ex:wpk-hcl the bond of a molecule of H³⁵Cl was a spring with the harmonic wave number $\qty{2990.9}{cm^{-1}}$ [@huber1979]. Find the step $\hbar\omega$ and the wavelength that the molecule absorbs in the jump from $n = 0$ to $n = 1$. Compare with the measured band.

The step is $\hbar\omega = hc\tilde{\nu} = \qty{1.23984e-4}{eV.cm} \times \qty{2990.9}{cm^{-1}} = \qty{0.3708}{eV}$, and the lowest level is half of it, $\qty{0.1854}{eV}$. The photon of the jump carries one step, so it has the wave number $\qty{2990.9}{cm^{-1}}$ and the wavelength $\qty{3.343}{\micro m}$, in the infrared. The constants of Huber and Herzberg put the measured band at $\qty{2886}{cm^{-1}}$, $\qty{3.465}{\micro m}$. The spring misses by 3.5 percent. A real bond is softer when it is stretched far, so its steps shrink a little as $n$ grows.
:::

## The hydrogen atom

In hydrogen an electron moves around a proton with the potential energy $U = -e^2/(4\pi\varepsilon_0r)$. Now the wave lives in three dimensions, and the second derivative of @eq:sch-tise becomes the sum of the second derivatives along $x$, $y$ and $z$. For a wave that depends only on the distance $r$ from the proton, this sum is $(1/r)\,\mathrm{d}^2(r\psi)/\mathrm{d}r^2$, @exr:sch-radial. Try the simplest wave that falls off with $r$, $\psi = e^{-r/a}$. Two derivatives give
$$
\frac{1}{r}\frac{\mathrm{d}^2(r\psi)}{\mathrm{d}r^2} = \left(\frac{1}{a^2} - \frac{2}{ar}\right)\psi.
$$ {#eq:sch-h-derivative}
Put this into the equation and divide by $\psi$:
$$
-\frac{\hbar^2}{2m_\mathrm{e}}\left(\frac{1}{a^2} - \frac{2}{ar}\right) - \frac{e^2}{4\pi\varepsilon_0r} = E.
$$ {#eq:sch-h-check}
The right side is a constant, so the two terms with $1/r$ on the left must cancel. That fixes the length, $a = 4\pi\varepsilon_0\hbar^2/(m_\mathrm{e}e^2)$. It is the Bohr radius $a_0 = \qty{0.0529}{nm}$ of @eq:bhr-radius. What is left is the energy, $E = -\hbar^2/(2m_\mathrm{e}a_0^2) = \qty{-13.606}{eV}$. This is Bohr's lowest level, with no orbit and no rule $L = n\hbar$. With the reduced mass of @sec:bhr-reduced-mass in place of $m_\mathrm{e}$ it becomes $\qty{-13.598}{eV}$, the measured energy that frees the electron. For a nucleus of charge $Ze$ the same steps give $a = a_0/Z$ and $E = -Z^2 \times \qty{13.606}{eV}$, the lowest level of @eq:bhr-ions.

The wave says where the electron is found. Normalized, it is $\psi = e^{-r/a_0}/\sqrt{\pi a_0^3}$. A thin shell between $r$ and $r + \mathrm{d}r$ has the volume $4\pi r^2\,\mathrm{d}r$. So the probability of finding the electron in it is
$$
P(r)\,\mathrm{d}r = \frac{4r^2}{a_0^3}\,e^{-2r/a_0}\,\mathrm{d}r.
$$ {#eq:sch-h-radial}
The factor $r^2$ grows and the exponential falls, and their product is largest at $r = a_0$, @fig:sch-hydrogen (a). The Bohr radius survives as the most likely distance, not as an orbit. The electron is found inside $a_0$ in 32 percent of all measurements, and its mean distance is $1.5\,a_0$. The density $|\psi|^2$ itself is largest at the proton.

::: figure fig:sch-hydrogen {fig=q1-13-hydrogen width=1 alt="Two graphs. Graph a: the probability per unit distance against r in units of a0, from 0 to 6. A solid curve starts at zero, rises to a peak at r equal to 1 and falls slowly towards zero. A dashed vertical line at 1 is labelled Bohr orbit, and the area under the curve from 0 to 1 is shaded. Graph b: horizontal lines at minus 13.6, minus 3.4, minus 1.5, minus 0.85 and minus 0.54 electronvolts, labelled n equals 1 to 5, on an energy axis from minus 14 to 0. Beside each line is the number of states, 1, 4, 9, 16 and 25."}
Hydrogen from the Schrödinger equation. (a) The probability per unit distance $P(r)$ of the lowest state, @eq:sch-h-radial. It peaks at the Bohr radius, dashed, and the shaded area, 32 percent, lies inside it. (b) The levels $-\qty{13.606}{eV}/n^2$ that the equation gives, Bohr's levels, with the number of states that share each level when the spin is left out.
:::

## What Q2 adds

The equation gives all the levels of hydrogen, $E_n = -\qty{13.606}{eV}/n^2$, Bohr's levels of @eq:bhr-energy. Only the lowest has a wave that depends only on $r$. The others also depend on two angles, and $n^2$ different waves share the level $n$, @fig:sch-hydrogen (b). Their shapes are the orbitals of chemistry. The lowest state has no orbital angular momentum at all, where Bohr gave it $\hbar$. Q2 solves the equation in three dimensions and labels the waves by the angular momentum and its component along an axis. The space quantization of Chapter 10 then follows.

Q2 also turns the rules of this chapter into a theory. The measured quantities become operators, and their possible values are eigenvalues, as the energy was here. The oscillator is solved by algebra in place of a guess. Tunnelling and scattering are worked out in full, with the factor in front of @eq:sch-gamow. Spin enters the equation, and with it the fine structure of the lines. With many electrons the exclusion principle of Section 6 builds the periodic table, which C1 takes up.

::: check chk:sch-oscillator-hydrogen
1. By how much do two neighbouring levels of an oscillator differ, and why is the lowest level not zero?
2. In the check of hydrogen with $\psi = e^{-r/a}$, which condition fixes $a$, and which gives $E$?
3. At which distance from the proton is the electron of hydrogen found most often, and where is its density $|\psi|^2$ largest?
:::
