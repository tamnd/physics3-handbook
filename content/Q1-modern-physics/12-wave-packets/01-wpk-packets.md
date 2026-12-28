---
title: Building a packet from waves
---

A plane wave $e^{i(kx - \omega t)}$ has one wave number $k$, and so one momentum. Its density $|\psi|^2 = 1$ is the same everywhere on the line, so a particle in this state could be found anywhere. A real electron leaves a cathode and is found in a detector. This section builds such a localized wave from plane waves and finds the speed at which it moves.

## The reduced Planck constant

With the wave number $k = 2\pi/\lambda$ and the angular frequency $\omega = 2\pi\nu$, de Broglie's relations (@eq:dbw-de-broglie) take a shorter form:
$$
p = \hbar k, \qquad E = \hbar\omega, \qquad \hbar = \frac{h}{2\pi} = \qty{1.0546e-34}{J.s}.
$$ {#eq:wpk-hbar}
The constant $\hbar$ is read "h-bar". It saves a factor $2\pi$ in almost every formula of this chapter. A wave with the wave number $k$ belongs to the momentum $\hbar k$, and the momentum points along $x$ when $k$ is positive.

## Two waves and their beats

Add two plane waves of equal size at $t = 0$, with the wave numbers $k_1$ and $k_2 = k_1 + \delta k$. Write $\bar{k}$ for their mean. Then
$$
e^{ik_1x} + e^{ik_2x} = 2\cos\!\left(\frac{\delta k\,x}{2}\right)e^{i\bar{k}x}, \qquad |\psi|^2 = 2\bigl(1 + \cos(\delta k\,x)\bigr).
$$ {#eq:wpk-two-waves}
The fast wave $e^{i\bar{k}x}$ sits inside a slow envelope. The density has peaks a distance $2\pi/\delta k$ apart, the beats of M2 in space (@eq:dsp-two-wave-sum). Two waves with close wave numbers make long beats, @fig:wpk-sum-waves (a).

::: figure fig:wpk-sum-waves {fig=q1-12-sum-waves width=1 interactive=wpk-sum alt="Two graphs side by side, each of a wave against the position from minus 1.5 to 1.5 in units of 2 pi over delta k. Graph a: the sum of two waves, an oscillation whose size swells and shrinks inside a dashed envelope; it has three swellings, at minus 1, 0 and 1. Graph b: the sum of five waves, a tall narrow burst of oscillation at 0 and again at minus 1 and 1, with small ripples between them."}
Sums of plane waves at $t = 0$; the real part is drawn. (a) Two waves of equal size whose wave numbers differ by $\delta k$. The envelope (dashed) repeats every $2\pi/\delta k$. (b) Five waves, $\delta k$ apart, with sizes that fall off from the middle one. The bursts are narrower, and they still repeat every $2\pi/\delta k$. The position is in units of $2\pi/\delta k$.
:::

More waves make narrower peaks. Take five waves spaced $\delta k$ apart, with sizes that fall off from the middle. Their bursts in @fig:wpk-sum-waves (b) are much narrower than the beats of two. They still repeat every $2\pi/\delta k$, because at those places all five waves are back in step. A single burst needs waves at every wave number in a band, with no gaps. The sum then becomes an integral.

## The Fourier integral

A wave $\psi(x)$ on a line is a sum of plane waves with the amplitudes $\phi(k)$:
$$
\psi(x) = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\infty}\phi(k)\,e^{ikx}\,\mathrm{d}k, \qquad \phi(k) = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\infty}\psi(x)\,e^{-ikx}\,\mathrm{d}x.
$$ {#eq:wpk-fourier}
This is the Fourier transform of M2 and F4 (@eq:fou-transform; @eq:ftr-transform), written in space with the wave number in place of the frequency. The factor $1/\sqrt{2\pi}$ in front of both integrals shares the $2\pi$ of @eq:ftr-inverse equally between them. With that choice, Parseval's identity (@eq:ftr-parseval; math3:N8, Chapter 3) has no factors:
$$
\int_{-\infty}^{\infty}|\psi(x)|^2\,\mathrm{d}x = \int_{-\infty}^{\infty}|\phi(k)|^2\,\mathrm{d}k.
$$ {#eq:wpk-parseval}
So when $\psi$ is normalized, $\phi$ is normalized too. By Born's rule, $|\psi|^2\,\mathrm{d}x$ is the probability of finding the particle in $\mathrm{d}x$ (@law:dbw-born-rule). In the same way, $|\phi(k)|^2\,\mathrm{d}k$ is the probability that a measurement of the momentum gives a value between $\hbar k$ and $\hbar(k + \mathrm{d}k)$. Quantum mechanics takes this as a rule, and Q2 states it for every state. In this chapter we use it and test its results.

A **packet of matter waves** is a wave $\psi$ whose amplitudes $\phi(k)$ are large only near one wave number $k_0$. Its density $|\psi|^2$ is then large only in a limited region. The narrower the band of wave numbers, the wider the region, as the beats of two close waves already showed.

## The Gaussian packet

One packet can be worked out by hand, and it turns out to be the best in a sense that Section 2 makes exact.

::: theorem thm:wpk-gaussian (The transform of a Gaussian packet) {lean="none: Mathlib has the Gaussian integral and the Fourier transform of a Gaussian; the link to this normalized packet is a target of the Lean list of Q1 that is not written yet"}
Let $\sigma > 0$ and let $k_0$ be any real number. The packet
$$
\psi(x) = \left(2\pi\sigma^2\right)^{-1/4}e^{-x^2/(4\sigma^2)}\,e^{ik_0x}
$$ {#eq:wpk-gauss-x}
has the amplitudes
$$
\phi(k) = \left(\frac{2\sigma^2}{\pi}\right)^{1/4}e^{-\sigma^2(k - k_0)^2}.
$$ {#eq:wpk-gauss-k}
Both are normalized. The density $|\psi|^2$ is a normal distribution with the mean 0 and the standard deviation $\sigma$. The density $|\phi|^2$ is a normal distribution with the mean $k_0$ and the standard deviation $1/(2\sigma)$.
:::

To see it, put @eq:wpk-gauss-x into the second integral of @eq:wpk-fourier. The exponent is $-x^2/(4\sigma^2) - i(k - k_0)x$. Complete the square in $x$, and use $\int e^{-a(x + b)^2}\,\mathrm{d}x = \sqrt{\pi/a}$, which holds for a complex shift $b$ too (math3:N2, Chapter 10). With $a = 1/(4\sigma^2)$ the integral is $2\sigma\sqrt{\pi}\,e^{-\sigma^2(k - k_0)^2}$. The constants in front then give @eq:wpk-gauss-k. The squares are $|\psi|^2 \propto e^{-x^2/(2\sigma^2)}$ and $|\phi|^2 \propto e^{-(k - k_0)^2/(2(1/2\sigma)^2)}$, two normal distributions.

The factor $e^{ik_0x}$ is a plane wave of the momentum $\hbar k_0$. The Gaussian in front gives it a place. Its transform is a Gaussian centred on $k_0$, so the packet holds momenta near $\hbar k_0$ and no others. A narrow packet has a wide transform, and a wide packet a narrow one: the widths $\sigma$ and $1/(2\sigma)$ go in opposite directions. In @fig:wpk-opening (c) and (d), $\sigma = \qty{1}{nm}$ and $k_0 = 2\pi/\qty{0.2}{nm}$.

## The group velocity

Each plane wave moves on its own. The wave with the wave number $k$ has the frequency $\omega(k) = E/\hbar$, where $E$ is the energy that belongs to the momentum $\hbar k$. The packet at time $t$ is
$$
\psi(x, t) = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\infty}\phi(k)\,e^{i(kx - \omega(k)t)}\,\mathrm{d}k.
$$ {#eq:wpk-packet-t}
Only wave numbers near $k_0$ count. Near $k_0$, write $\omega(k) \approx \omega_0 + v_\mathrm{g}(k - k_0)$ with $v_\mathrm{g} = \mathrm{d}\omega/\mathrm{d}k$ at $k_0$, the first two terms of the Taylor series (@eq:dsp-taylor). The phase becomes $kx - \omega t \approx k(x - v_\mathrm{g}t) + (k_0v_\mathrm{g} - \omega_0)t$. The last term is the same for every $k$ and comes out of the integral as a factor of size 1. So
$$
\psi(x, t) \approx e^{i(k_0v_\mathrm{g} - \omega_0)t}\,\psi(x - v_\mathrm{g}t, 0), \qquad v_\mathrm{g} = \left.\frac{\mathrm{d}\omega}{\mathrm{d}k}\right|_{k_0}.
$$ {#eq:wpk-group}
The density $|\psi|^2$ moves without change of shape at the group velocity $v_\mathrm{g}$. The term of the Taylor series that we dropped, $\frac{1}{2}\omega''(k - k_0)^2$, makes the packet spread, and Section 4 keeps it.

For a free particle that is slow compared with light, $E = p^2/(2m)$. With @eq:wpk-hbar this gives the frequency of each wave:
$$
\omega(k) = \frac{\hbar k^2}{2m}, \qquad v_\mathrm{g} = \frac{\hbar k_0}{m} = \frac{p}{m} = v, \qquad v_\mathrm{p} = \frac{\omega}{k_0} = \frac{\hbar k_0}{2m} = \frac{v}{2}.
$$ {#eq:wpk-free}
The packet moves with the speed $v$ of the particle, as the result of relativity in Chapter 11 said (@eq:dbw-group-velocity). @fig:wpk-dispersion reads the two velocities from the graph of $\omega(k)$. The group velocity is the slope of the tangent at $k_0$. The phase velocity is the slope of the line from the origin to the point.

::: figure fig:wpk-dispersion {fig=q1-12-dispersion width=1 alt="Two graphs of the angular frequency against the wave number, each with a marked point at the wave number k0. Graph a, labelled light: a straight line through the origin; the tangent at the point and the line from the origin to it are the same line, labelled v p equals v g equals c. Graph b, labelled electron: a parabola that starts flat at the origin; a dashed tangent at the point, labelled v g equals v, is steeper than a dotted line from the origin to the point, labelled v p equals v over 2."}
The angular frequency against the wave number. (a) Light in empty space, $\omega = ck$. The line from the origin and the tangent coincide, so the phase and the group velocities are both $c$. (b) A free electron, $\omega = \hbar k^2/2m$. The tangent at $k_0$ (dashed) has the slope $v_\mathrm{g} = v$. The line from the origin (dotted) has half that slope, $v_\mathrm{p} = v/2$.
:::

The crests move at $v/2$, half as fast as the packet. They appear at the front of the packet, drift back through it, and fade out at the rear, @fig:wpk-moving-packet. Chapter 11 found the phase velocity $c^2/v$, faster than light (@eq:dbw-phase-velocity). Both answers are right, because each counts the energy from a different zero. Chapter 11 took the total energy, with the rest energy $mc^2$ in it. Here $E$ is only the kinetic energy. A constant $C$ added to the energy adds $C/\hbar$ to every $\omega(k)$. It multiplies $\psi$ by the factor $e^{-iCt/\hbar}$ of size 1, which changes the phase velocity but not the slope $\mathrm{d}\omega/\mathrm{d}k$ nor the density $|\psi|^2$. No experiment sees the phase of a single matter wave, so the phase velocity has no measured value. The group velocity is the speed at which the particle is found to move.

::: figure fig:wpk-moving-packet {fig=q1-12-moving-packet width=1 alt="Two rows, one above the other, each showing the real part of a wave packet against the position, inside a dashed bell-shaped envelope. In the upper row, labelled t equals 0, the envelope is centred at 0 and one crest at 0 is marked with a dot. In the lower row, labelled t equals t1, the envelope is centred further right at a position marked v t1, and the marked crest is at half that distance. Vertical dotted lines at 0 and at v t1 run through both rows."}
A free electron packet at $t = 0$ and at a later time $t_1$, with the envelope (dashed) and the real part of $\psi$. The centre of the envelope moves the distance $vt_1$. A marked crest moves only $vt_1/2$, so it falls back from the centre. The packet also widens a little, the effect of Section 4.
:::

::: example ex:wpk-electron-100 (A packet of 100 eV)
An electron packet has the mean kinetic energy $\qty{100}{eV}$. Find its group velocity, its mean wave number and its phase velocity.

The kinetic energy is $K = \qty{1.602e-17}{J}$. The speed is $v = \sqrt{2K/m_\mathrm{e}} = \qty{5.93e6}{m/s}$, which is the group velocity. The momentum is $p = m_\mathrm{e}v = \qty{5.40e-24}{kg.m/s}$, so
$$
k_0 = \frac{p}{\hbar} = \frac{\qty{5.403e-24}{kg.m/s}}{\qty{1.0546e-34}{J.s}} = \qty{5.12e10}{m^{-1}},
$$
and the wavelength is $2\pi/k_0 = \qty{0.123}{nm}$. The phase velocity of @eq:wpk-free is $v/2 = \qty{2.97e6}{m/s}$. With the rest energy counted it would be $c^2/v = 50.5\,c$. Either way, a detector $\qty{0.50}{m}$ away sees the packet arrive after $\qty{0.50}{m}/v = \qty{84.3}{ns}$.
:::

Light in empty space has $\omega = ck$, a straight line through the origin. Every plane wave of a light pulse moves at $c$, so the phase and the group velocities agree, and the pulse keeps its shape (@sec:dsp-no-spreading). An electron is different, because its $\omega(k)$ bends.

::: check chk:wpk-packets
1. Two plane waves have the wave numbers $\qty{10.0}{nm^{-1}}$ and $\qty{10.5}{nm^{-1}}$. How far apart are the peaks of their density?
2. In an electron packet, do the crests move faster or slower than the packet? Which way do they drift through it?
3. A Gaussian packet has $\sigma = \qty{0.5}{nm}$. What is the standard deviation of its wave numbers?
:::
