---
title: Standing waves on an orbit
---

Bohr's model of 1913 gave the levels of hydrogen from a rule with no reason behind it, the condition $L = n\hbar$ of @eq:bhr-quant. In his thesis de Broglie found a reason for the rule in the wave of the electron [@debroglie1925]. This section follows his argument, and then shows where the picture of a wave on a circle fails.

## A wave that fits the orbit

A wave that runs round a circle meets itself after one turn. If the circumference holds a whole number of wavelengths, each crest falls on a crest, and the wave keeps its shape turn after turn. If not, the crests of one turn fall between those of the last, and after many turns the wave cancels itself. De Broglie therefore asked that the orbit of radius $r$ hold a whole number of wavelengths:
$$
n\lambda = 2\pi r, \qquad n = 1, 2, 3, \ldots
$$ {#eq:dbw-orbit-fit}

::: derivation der:dbw-orbit (Bohr's condition from the wave)
Put the wavelength of the electron, $\lambda = h/(m_\mathrm{e}v)$ from @eq:dbw-de-broglie, into @eq:dbw-orbit-fit:
$$
\frac{nh}{m_\mathrm{e}v} = 2\pi r .
$$
Multiply both sides by $m_\mathrm{e}v/(2\pi)$. The angular momentum of the electron on a circle is $L = m_\mathrm{e}vr$, so
$$
L = m_\mathrm{e}vr = n\,\frac{h}{2\pi} = n\hbar ,
$$
which is Bohr's condition, @eq:bhr-quant. With it come the radii $r_n = n^2a_0$ and the speeds $v_n = v_1/n$ of @eq:bhr-radius and @eq:bhr-speed.
:::

On the orbit $n$ the wavelength is $\lambda_n = 2\pi r_n/n = 2\pi n a_0$. On the smallest orbit $\lambda_1 = 2\pi a_0 = \qty{0.332}{nm}$, the wavelength of an electron at the speed $v_1 = \qty{2.188e6}{m/s}$. Two wavelengths fit on the orbit $n = 2$, three on the orbit $n = 3$, and so on, @fig:dbw-orbit-waves.

What happens between the allowed radii? On a circular orbit the Coulomb force sets the speed, $v = v_1\sqrt{a_0/r}$ by @eq:bhr-force. The wavelength grows as $\sqrt{r}$, and the number of wavelengths on the circle is
$$
N = \frac{2\pi r}{\lambda} = \sqrt{\frac{r}{a_0}} .
$$ {#eq:dbw-orbit-count}
$N$ is a whole number only at $r = n^2a_0$. At $r = 6.25\,a_0$ the circle holds two and a half wavelengths, and the wave meets itself out of step.

::: figure fig:dbw-orbit-waves {fig=q1-11-orbit-waves width=1 interactive=orbit-wave alt="Five small panels in a row. Each shows a dashed circle with a wavy closed or open line around it, the wave on the orbit. In the first four, labelled n equals 1, 2, 3 and 4, the wavy line has 1, 2, 3 and 4 crests and joins itself smoothly. In the fifth, labelled r equals 6.25 a0, the line has two and a half crests, and its two ends meet at the right with a jump from a crest to a trough."}
De Broglie's waves on the orbits of hydrogen, each panel on its own scale. On the orbits $n = 1$ to 4 a whole number of wavelengths fits, and the wave joins itself. At $r = 6.25\,a_0$ it holds $N = 2.5$ wavelengths and meets itself out of step. The moving version lets you change the radius and see the wave close at $r = n^2a_0$.
:::

::: example ex:dbw-orbit-100 (A large orbit)
Find the radius, the speed and the wavelength of the electron on the orbit $n = 100$.

The radius is $r = 100^2a_0 = 10^4 \times \qty{5.292e-11}{m} = \qty{0.529}{\micro m}$, about half a micrometre. The speed is $v_1/100 = \qty{21.9}{km/s}$. The wavelength is $\lambda = 2\pi \times 100 \times a_0 = \qty{33.2}{nm}$. It is one hundredth of the circumference, so the wave is a short ripple on a large circle.
:::

On large orbits the wave is short compared with the orbit, and the electron moves almost like a small ball on a path. This is the limit in which Bohr's frequencies approach those of classical physics (@sec:bhr-bohr-model).

## What the picture gets wrong

The wave on a circle gives the right levels, but it is not how the electron is. Four facts tell against it.

First, the ground state of hydrogen has no orbital angular momentum, $L = 0$, not $\hbar$. In Chapter 10 a beam of hydrogen atoms in the ground state split into two in a field gradient, by the spin and nothing else [@phipps1927]. An orbit with $L = \hbar$ would have split it into three, even without the spin (@sec:stg-spin).

Second, quantum mechanics gives the size of the angular momentum as $\sqrt{l(l+1)}\,\hbar$, with $l = 0, 1, \ldots, n - 1$, not $n\hbar$. Q2 derives it.

Third, the electron has no orbit. Its wave fills a volume around the nucleus, and Born's rule gives the chance of finding it at each place (@eq:dbw-born). @fig:dbw-radial shows the probability of finding the electron at the distance $r$, for the states with $l = n - 1$. Each curve peaks at $r = n^2a_0$, the radius of Bohr's orbit, but it is spread over a wide range of radii.

::: figure fig:dbw-radial {fig=q1-11-radial width=1 alt="A graph of the probability density per unit radius, in units of 1 over a0, from 0 to 0.6, against r over a0 from 0 to 20. Three smooth humps start at zero. The one labelled 1s peaks at 0.54 at r equals a0, the one labelled 2p peaks at 0.20 at 4 a0, and the one labelled 3d peaks at 0.11 at 9 a0; each is lower and wider than the one before. Dashed vertical lines at 1, 4 and 9 are labelled n equals 1, 2 and 3."}
The probability density in $r$ of the states 1s, 2p and 3d of hydrogen, with $\mathrm{d}P/\mathrm{d}r \propto r^{2n}e^{-2r/(na_0)}$. Each peaks at the radius $n^2a_0$ of Bohr's orbit (dashed), but the electron is found over a wide range of distances.
:::

Fourth, the wave is not a wave on a line bent into a circle. It is a standing wave in three dimensions, in the distance from the nucleus and in two angles. Chapter 13 checks the simplest of them with Schrödinger's equation, and Q2 finds them all.

One part of de Broglie's idea survives. Around the axis of the atom the wave must come back to itself after one turn. That makes the component of the angular momentum along the axis a whole number times $\hbar$, the $L_z = m_l\hbar$ of Chapter 10. The condition of fitting a whole number of waves holds for the angle, not for the orbit.

::: check chk:dbw-standing-waves
1. How many wavelengths fit on the orbit $n = 3$, and how long is each?
2. Why does the wave not close on a circle of radius $2a_0$?
3. Which part of de Broglie's picture survives in quantum mechanics, and which part fails?
:::
