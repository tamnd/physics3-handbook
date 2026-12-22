---
title: The milestone check
---

Five beads on a cord carry most of the ideas of this book. They swing in normal modes, and with more and more beads they lead to the wave equation. They also show the dispersion relation of a real chain. These three steps are the milestone of the book, and this page puts them together with the numbers of @lab:chn-beaded-string. Do each step on paper before you read the result. If a step is difficult, read the section in brackets again.

The numbers of the lab are simulated readings, not a measurement. Put the numbers of your own run in their place.

## The modes of the chain

The lab has $N = 5$ beads of mass $m = \qty{20.6}{g}$ on a cord with the tension $F_\mathrm{T} = \qty{2.481}{N}$, between clamps $D = \qty{1.200}{m}$ apart. So the spacing is $a = D/6 = \qty{0.200}{m}$. Each length of cord acts as a link with $\kappa = F_\mathrm{T}/a = \qty{12.41}{N/m}$, and $\omega_0 = \sqrt{\kappa/m} = \qty{24.54}{rad/s}$ (@sec:chn-matrix).

The eigenvectors of the matrix of the chain are sines, and mode $n$ has the angular frequency of @eq:chn-omega-n (@sec:chn-sine-modes). For five beads, $f_n = (\omega_0/\pi)\sin(n\pi/12)$, with $\omega_0/\pi = \qty{7.81}{Hz}$. Bead $j$ of mode $n$ moves in proportion to $\sin(jn\pi/6)$, so mode $n$ changes sign $n - 1$ times along the chain.

## The limit to the wave equation

Make the beads lighter and closer, with $\mu = m/a$ and $\kappa a$ fixed. The second difference of @eq:weq-chain becomes $a^2$ times the second derivative, and the chain becomes the wave equation @eq:weq-wave with $v^2 = \kappa a/\mu$ (@sec:weq-continuum). For the beaded cord $\kappa a = F_\mathrm{T}$, so $v = \sqrt{F_\mathrm{T}/\mu}$ as in @eq:weq-speed.

For the lab, $\mu = \qty{0.103}{kg/m}$ and $v = \qty{4.91}{m/s}$. This is also $a\omega_0$. A smooth string with the same $\mu$ and $F_\mathrm{T}$ has the modes $f_n = nv/(2D) = n \times \qty{2.05}{Hz}$.

## The dispersion relation against the measurement

Mode $n$ is a standing wave with the wave number $k_n = n\pi/D$ of @eq:chn-k-n. The chain gives $\omega = 2\omega_0|\sin(ka/2)|$ (@eq:chn-dispersion), and the string gives the line $\omega = vk$ (@eq:chn-long-wave). The two agree for $ka \ll 1$. The chain has a cut-off at $k = \pi/a$, where $f = \omega_0/\pi = \qty{7.81}{Hz}$ (@eq:chn-cut-off).

| $n$ | $k_n a$ | measured $f_n$ (Hz) | chain $f_n$ (Hz) | string $nv/2D$ (Hz) |
| --- | --- | --- | --- | --- |
| 1 | 0.524 | 2.023(2) | 2.022(6) | 2.05 |
| 2 | 1.047 | 3.900(9) | 3.906(12) | 4.09 |
| 3 | 1.571 | 5.510(18) | 5.523(18) | 6.14 |
| 4 | 2.094 | 6.766(27) | 6.765(22) | 8.18 |
| 5 | 2.618 | 7.508(34) | 7.545(24) | 10.2 |

Each measured frequency agrees with the chain within one combined uncertainty (@fig:chn-lab-results). Mode 1 is 1.1 percent below the string, as @eq:weq-chain-speed gives for $ka = 0.524$. Mode 5 is 27 percent below the string, close to the cut-off. The ratios $f_n/f_1$ agree with $\sin(n\pi/12)/\sin(\pi/12)$ within 0.6 percent. They test the shape of the curve without the tension and the mass.

## Check yourself

1. Why do the ratios $f_n/f_1$ not depend on $F_\mathrm{T}$ or $m$?
2. Put eleven beads of half the mass on the same cord, at half the spacing, with the same tension. Find $f_5$ and compare it with the string.
3. For which wavelength does a harmonic wave on the chain of the lab move 1 percent more slowly than on the string?

Answers. 1. The factor $\omega_0/\pi$ is the same for all the modes, so it cancels, and only $N$ is left in the ratio. 2. Now $\omega_0$ is twice as large, and $f_5 = 2 \times \qty{7.81}{Hz} \times \sin(5\pi/24) = \qty{9.51}{Hz}$. This is 7 percent below the string, against 27 percent for five beads. 3. From @eq:weq-chain-speed, $(ka)^2/24 = 0.01$ gives $ka = 0.490$, so $\lambda = 2\pi/k = 12.8a = \qty{2.57}{m}$.
