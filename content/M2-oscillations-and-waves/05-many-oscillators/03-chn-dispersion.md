---
title: The dispersion relation of a lattice
---

Go back to the five nuts on the cord between two chairs. When you shake the end faster, the next steady shape has more arches, and each arch is shorter. Each frequency has its own wavelength. In this section we write @eq:chn-omega-n as a rule that joins the two. The rule does not depend on the length of the chain or on its ends. So the modes of all chains of the same masses and springs lie on one curve. This curve tells us which waves a chain can carry.

## The wave number

Block $j$ sits at $x_j = ja$, and the chain has the length $L = (N + 1)a$. So the shape @eq:chn-sine-shape of mode $n$ is
$$ u_{nj} = \sin kx_j, \qquad k = \frac{n\pi}{L} = \frac{n\pi}{(N + 1)a}. $$ {#eq:chn-k-n}
Mode $n$ is a sine curve with $n$ half waves on the length $L$, so its wavelength is $\lambda_n = 2L/n$, and $k = 2\pi/\lambda_n$.

::: definition def:chn-wave-number (Wave number)
The **wave number** of a sine curve in space with the wavelength $\lambda$ is
$$ k = \frac{2\pi}{\lambda}. $$
It is the change of phase per metre along the curve, in radians per metre (rad/m).
:::

The wave number is to space what the angular frequency is to time. A cosine $\cos\omega t$ goes through $\omega$ radians of phase in one second, and $\sin kx$ goes through $k$ radians in one metre. A large $k$ is a short wave. @fig:chn-wave-number marks $k$ and $\lambda$ on a mode.

::: figure fig:chn-wave-number {fig=m2-05-wave-number width=1}
Mode 3 of a chain of ten masses, at one instant. The dots are the blocks, and the curve through them is $\sin kx$ with $k = 3\pi/L$. One wavelength $\lambda = 2L/3$ is marked, and the phase $kx$ grows by $ka$ from one block to the next.
:::

## The dispersion relation

The angle $\theta = n\pi/(N + 1)$ of @der:chn-sine-modes is $ka$, the phase step from one block to the next. So @eq:chn-omega-n is
$$ \omega = 2\omega_0\left|\sin\frac{ka}{2}\right|, \qquad \omega_0 = \sqrt{\frac{\kappa}{m}}. $$ {#eq:chn-dispersion}
The bars of the absolute value keep $\omega$ positive when @sec:chn-symmetry uses negative $k$ for waves that travel to the left.

::: definition def:chn-dispersion-relation (Dispersion relation)
The **dispersion relation** of a medium gives the angular frequency $\omega$ of the waves of the medium as a function of their wave number $k$.
:::

@eq:chn-dispersion holds for any [sine wave on the chain]{.idx key="chain of beads!dispersion of"}, and not only for the modes of one length. It contains $\kappa$, $m$ and $a$, but not $N$ or $L$. The ends only choose which wave numbers fit: a chain with fixed ends has its modes at $k = n\pi/L$. @fig:chn-dispersion draws the curve, with the five modes of a chain of five masses on it.

::: figure fig:chn-dispersion {fig=m2-05-dispersion width=0.9}
The dispersion relation @eq:chn-dispersion of a chain, $\omega/\omega_0$ against $ka$ from 0 to $\pi$. The dots are the five modes of a chain of five masses, at $ka = n\pi/6$. The dashed line $\omega = vk$ of long waves leaves the curve at large $k$. The horizontal line marks the cut-off frequency $2\omega_0$, and the vertical line the edge $k = \pi/a$.
:::

The name comes from optics. Glass [disperses]{.idx key="dispersion"} white light into colours, because light waves of different wavelengths move through glass at different speeds. @sec:dsp-packets shows that waves on any medium whose dispersion relation is not a straight line spread out in the same way.

## Long waves

For a wave that is many spacings long, $ka$ is small, and $\sin(ka/2) \approx ka/2$. Then @eq:chn-dispersion is a straight line:
$$ \omega \approx vk, \qquad v = a\sqrt{\frac{\kappa}{m}}. $$ {#eq:chn-long-wave}
The crests of a sine wave move at $\omega/k$, so all [long waves]{.idx key="chain of beads!long waves on"} move at the same speed $v$. For the beaded string, $\kappa = F_\mathrm{T}/a$ and the mass per length is $\mu = m/a$, so $v = a\sqrt{F_\mathrm{T}/(am)} = \sqrt{F_\mathrm{T}/\mu}$, the speed on a smooth string (@eq:weq-speed). A long wave does not feel the beads. @sec:weq-continuum lets $a$ go to zero and finds the wave equation of the string.

::: example ex:chn-ten-nuts (Ten nuts at 20 N)
Ten nuts of \qty{10}{g} are tied \qty{10}{cm} apart on a cord with the tension \qty{20}{N}, between posts \qty{1.10}{m} apart. Find the speed of long waves, the frequencies of modes 1 and 10, and the highest frequency that the cord can carry.

*Estimate.* The cord has $\mu = \qty{0.10}{kg/m}$, so long waves move at about $\sqrt{\qty{20}{N}/\qty{0.10}{kg/m}} = \qty{14}{m/s}$, and mode 1 has $f_1 \approx v/(2L) = \qty{6.4}{Hz}$.

*Solution.* $\kappa = F_\mathrm{T}/a = \qty{200}{N/m}$ and $\omega_0 = \sqrt{\qty{200}{N/m}/\qty{0.010}{kg}} = \qty{141.4}{rad/s}$. So $v = a\omega_0 = \qty{14.1}{m/s}$. The ends are fixed, and @eq:chn-omega-n with $N = 10$ gives
$$ f_1 = \frac{\omega_0}{\pi}\sin\frac{\pi}{22} = \qty{6.41}{Hz}, \qquad f_{10} = \frac{\omega_0}{\pi}\sin\frac{10\pi}{22} = \qty{44.6}{Hz}. $$
A smooth cord of the same mass per length would give $f_1 = \qty{6.43}{Hz}$ and $f_{10} = 10f_1 = \qty{64.3}{Hz}$. The highest frequency is $2\omega_0/(2\pi) = \qty{45.0}{Hz}$. Mode 10 is \qty{1}{\%} below it.
:::

@fig:chn-long-wave sets the frequencies of this cord beside those of the smooth cord. The low modes of the two agree, and the high modes of the chain fall below the straight line of the smooth cord. The program `chain` gives the ratio $\omega_1/(\pi v/L)$ as 0.97450 for three masses, 0.99660 for ten and 0.99984 for fifty. So a chain with more masses on the same length is closer to a string.

::: figure fig:chn-long-wave {fig=m2-05-long-wave width=1 interactive=chn-dispersion-limit}
(a) The frequencies $f_n$ of the ten nuts of @ex:chn-ten-nuts (dots) and of a smooth cord with the same length, mass per length and tension (open circles on the straight line $nv/(2L)$). The dashed line marks the highest frequency, \qty{45.0}{Hz}. (b) The ratio $\omega_1/(\pi v/L)$ against $N$ from the program `chain`, for chains of the same length: it rises toward 1. On the site, a slider grows $N$ with the length fixed.
:::

## The cut-off frequency

The sine in @eq:chn-dispersion is never larger than 1, so no wave on the chain has a frequency above $2\omega_0$.

::: definition def:chn-cut-off (Cut-off frequency)
The **cut-off frequency** of a chain of masses $m$ and springs $\kappa$ is the highest angular frequency of its waves,
$$ \omega_\mathrm{max} = 2\sqrt{\frac{\kappa}{m}}. $$ {#eq:chn-cut-off}
:::

Shake the end of a long chain faster than $\omega_\mathrm{max}$, and [the motion does not travel]{.idx key="cut-off frequency!drive above"}. Try the motion $y_j = A(-r)^j\cos\omega t$, in which each block moves opposite to its neighbour with $r$ times its swing. @eq:chn-chain then gives $-m\omega^2 = \kappa(-r - 2 - 1/r)$, or
$$ \frac{\omega^2}{\omega_0^2} = 2 + r + \frac{1}{r}. $$
The right side is at least 4, so this motion exists only at or above the cut-off. Of the two roots, the one with $r < 1$ dies out away from the drive. At $\omega = 2.5\,\omega_0$, $r + 1/r = 4.25$ and $r = 0.25$: each block swings a quarter as far as the one before. @fig:chn-above-cutoff shows this from the program `chain`, which drives the end of a chain of 400 masses.

::: figure fig:chn-above-cutoff {fig=m2-05-above-cutoff width=0.8}
The steady amplitude of the first 12 blocks of a long chain whose end is driven with the amplitude 1, from the program `chain`, on a logarithmic scale. At $\omega = \omega_0$ and $1.8\,\omega_0$, below the cut-off, a wave travels and every block swings with the amplitude 1. At $2.5\,\omega_0$, above the cut-off, the amplitude falls by the factor 0.25 from each block to the next, on the line of the formula, down to block 7, where it is $6 \times 10^{-5}$. Further out the program reaches the limit of its precision, so the figure leaves those blocks out.
:::

The cut-off sets the highest frequency of sound in a solid. The atoms of a [crystal]{.idx key="crystal!vibrations of"} are masses, and the forces between neighbours act as springs.

::: example ex:chn-lattice (The highest frequency of a crystal)
A model of a line of atoms has $m = \qty{1.0e-25}{kg}$, about 60 times the mass of a hydrogen atom, and $\kappa = \qty{10}{N/m}$. Find its cut-off frequency.

*Estimate.* A light atom on a weak bond moves fast. One atom on one bond has $\sqrt{\kappa/m} = \sqrt{10^{26}}\,\mathrm{s^{-1}} = \qty{1e13}{rad/s}$.

*Solution.* @eq:chn-cut-off gives $\omega_\mathrm{max} = 2\sqrt{\qty{10}{N/m}/\qty{1.0e-25}{kg}} = \qty{2.0e13}{rad/s}$, and $f_\mathrm{max} = \omega_\mathrm{max}/(2\pi) = \qty{3.2e12}{Hz}$, about 3 terahertz. Infrared light has frequencies of this size. No sound wave in the crystal can have a higher frequency, and C1 Solid State Physics measures such cut-offs in real crystals.
:::

## Aliasing

At the edge of the curve, $k = \pi/a$, the wavelength is $2a$, and each block moves opposite to its neighbours. That is the shortest wave that the chain can show. A sine curve with a shorter wavelength can be drawn through the blocks, but it gives nothing new. A wave with the wave number $k' = 2\pi/a - k$ has at block $j$ the value
$$ \cos k'ja = \cos(2\pi j - kja) = \cos kja, $$
because $\cos$ has the period $2\pi$. The two waves have the same displacements at every block, as @fig:chn-aliasing shows, and so they are the same motion of the chain. In the same way $k + 2\pi/a$ repeats $k$. Only the wave numbers from 0 to $\pi/a$ give different motions. The repeated modes of @sec:chn-sine-modes are this effect.

::: definition def:chn-aliasing (Aliasing)
**Aliasing** is the fact that a wave with a wave number above $\pi/a$, seen only at points a distance $a$ apart, has the same values as a wave with $k$ between 0 and $\pi/a$.
:::

::: figure fig:chn-aliasing {fig=m2-05-aliasing width=1 interactive=chn-aliasing}
Two cosine curves through the same blocks: the wavelength $4a$ (solid, $ka = \pi/2$) and the wavelength $4a/3$ (dashed, $ka = 3\pi/2$). The blocks cannot tell which wave they carry. On the site, a slider moves $k$ past $\pi/a$, and the blocks move as for the smaller wave number.
:::

So the dispersion relation of a chain needs only the range $0 \le k \le \pi/a$. Chapter 9 meets the same effect in time: a signal [sampled]{.idx key="sampling"} at a set rate cannot show frequencies above half that rate. At the edge the crests move at $\omega/k = 2\omega_0 a/\pi = 0.637\,v$, but the pattern carries no energy along the chain. @sec:dsp-chain finds the speed of the energy from the slope of the curve.

::: check chk:chn-dispersion
A chain has $\omega_0 = \qty{100}{rad/s}$ and $a = \qty{2.0}{cm}$. (a) Find $\omega$ for $\lambda = \qty{40}{cm}$ and for $\lambda = \qty{4.0}{cm}$. (b) Which wavelength above $2a$ gives the same block displacements as $\lambda = \qty{3.0}{cm}$?
:::
