---
title: The coefficients
---

A piece of red glass in front of a lamp lets the red light through and stops the other colours. To find the coefficients of the series @eq:fsr-series we need such a filter for harmonics. It must pass a single harmonic of the signal and stop the rest. An integral can do it. Over one period, the product of two different harmonics has the mean zero, so only the harmonic you ask for leaves something behind. And often the shape of a signal tells you, before you integrate, that many coefficients are zero.

## Orthogonality

Take two harmonics, $\sin m\omega t$ and $\sin n\omega t$, with $m \ne n$. By the product formula of @chk:fsr-ready,
$$ \sin m\omega t\,\sin n\omega t = \tfrac{1}{2}\left[\cos(m - n)\omega t - \cos(m + n)\omega t\right] . $$
Each cosine on the right makes a whole number of cycles in the period $T$, so its integral over the period is zero. The integral of the product is zero too. If $m = n$, the first cosine is $\cos 0 = 1$, and the integral is $T/2$. The same steps work for two cosines and for a sine with a cosine. For whole numbers $m, n \ge 1$,
$$ \int_0^T \cos m\omega t\,\cos n\omega t\,\mathrm{d}t = \int_0^T \sin m\omega t\,\sin n\omega t\,\mathrm{d}t = \frac{T}{2}\,\delta_{mn} , \qquad \int_0^T \sin m\omega t\,\cos n\omega t\,\mathrm{d}t = 0 , $$ {#eq:fsr-orthogonality}
with $\delta_{mn} = 1$ if $m = n$ and 0 if not. The harmonics are orthogonal on one period. The word is borrowed from Chapter 1. The integral of a product plays the part of a dot product of two signals, and two different harmonics are at a right angle. @fig:fsr-orthogonality shows the areas. The product $\sin x\,\sin 2x$, with $x = \omega t$, has as much area above the axis as below it, and the two cancel. The square $\sin^2 x$ is never below the axis, and its mean is $1/2$.

::: figure fig:fsr-orthogonality {fig=f3-14-orthogonality width=1}
Orthogonality as areas, with $x = \omega t$ over one period. (a) $\sin x$ and $\sin 2x$ (grey) and their product (accent). The areas above the axis (accent tint) and below it (grey tint) are the same, so the integral is zero. (b) $\sin^2 x$ is never below the axis. Its mean is $1/2$ (dashed), and its integral over the period is $\pi$.
:::

## The formulas for the coefficients

Multiply @eq:fsr-series by $\cos m\omega t$ and integrate over one period. By @eq:fsr-orthogonality, each term of the sum gives zero, except the term with $n = m$, which gives $a_m T/2$. The constant gives zero too, since $\cos m\omega t$ has the mean zero. The sines work in the same way. So
$$ a_n = \frac{2}{T}\int_0^T s(t)\cos n\omega t\,\mathrm{d}t , \qquad b_n = \frac{2}{T}\int_0^T s(t)\sin n\omega t\,\mathrm{d}t . $$ {#eq:fsr-coefficients}
For $n = 0$ the first formula gives $a_0$, twice the mean of $s$. This is why the series has the constant $a_0/2$: it is the mean of the signal over a period. Any interval of the length $T$ gives the same integrals, for example from $-T/2$ to $T/2$.

You can read the second formula in words. The coefficient $b_n$ is twice the mean of the product $s(t)\sin n\omega t$, so it measures how well the signal keeps step with the harmonic. If the two go up and down together, the product is mostly positive and $b_n$ is large. If they have nothing in common, the product averages out. @fig:fsr-square-products shows this for a square wave.

::: figure fig:fsr-square-products {fig=f3-14-square-products width=1}
The product of a square wave (dashed) of the amplitude $A = 1$ with $\sin n\omega t$, over one period (accent), with the area tinted. (a) For $n = 1$ the product is never negative. (b) For $n = 2$ each half of the period has a lobe above and a lobe below, and they cancel. (c) For $n = 3$ two of the three lobes of each half cancel, and one third of the area of (a) is left.
:::

::: example ex:fsr-square-coefficients (The coefficients of a square wave)
A square wave has $s = A$ for $0 < t < T/2$ and $s = -A$ for $T/2 < t < T$. Find its Fourier coefficients.

*Estimate.* The wave is $+A$ when $\sin\omega t$ is positive, and $-A$ when it is negative. So $b_1$ is positive, and a little larger than $A$, since a sine of the amplitude $A$ fits inside the square.

*Integral.* With @eq:fsr-coefficients, and the integral of $\sin n\omega t$, which is $-\cos n\omega t/(n\omega)$,
$$ b_n = \frac{2A}{T}\left[ \int_0^{T/2} \sin n\omega t\,\mathrm{d}t - \int_{T/2}^{T} \sin n\omega t\,\mathrm{d}t \right] = \frac{2A}{n\pi}\left(1 - \cos n\pi\right) . $$
Here $\omega T = 2\pi$, and $\cos n\pi$ is $-1$ for odd $n$ and $+1$ for even $n$. So
$$ b_n = \begin{cases} \dfrac{4A}{n\pi} & n \text{ odd} , \\ 0 & n \text{ even} , \end{cases} \qquad s(t) = \frac{4A}{\pi}\left( \sin\omega t + \frac{1}{3}\sin 3\omega t + \frac{1}{5}\sin 5\omega t + \dots \right) . $$ {#eq:fsr-square-series}
The same steps with $\cos n\omega t$ give $a_n = 0$ for each $n$. The first coefficients are $b_1 = 1.273A$, $b_3 = 0.424A$ and $b_5 = 0.255A$.

*Check.* $b_1 = 4A/\pi = 1.27A$ is a little larger than $A$, as estimated. @fig:fsr-square-products gives $b_2 = 0$ and $b_3 = b_1/3$ from the areas.
:::

This series is the **square-wave series**. It has only odd harmonics, and only sines. You could have known this before you integrated, from the shape of the wave.

## Even and odd signals

A signal is even if $s(-t) = s(t)$: its graph is its own mirror image in the vertical axis. It is odd if $s(-t) = -s(t)$: a half turn about the origin leaves its graph the same. @fig:fsr-even-odd shows one of each. Cosines are even and sines are odd. The product of an even and an odd signal is odd, and an odd signal has the integral zero from $-T/2$ to $T/2$. So:

- an even signal has $b_n = 0$ for each $n$, and its series has only cosines;
- an odd signal has $a_n = 0$ for each $n$, including the mean, and its series has only sines.

::: figure fig:fsr-even-odd {fig=f3-14-even-odd width=1}
(a) The triangle wave with its peak at $t = 0$ is even: the points at $\pm 0.3\,T$ have the same height. Its series has only cosines. (b) The square wave of @ex:fsr-square-coefficients is odd: the points at $\pm 0.3\,T$ have opposite values. Its series has only sines.
:::

Another symmetry removes the even harmonics. A signal has half-wave symmetry if $s(t + T/2) = -s(t)$: the second half of each period is the first half upside down. The harmonic $n$ changes by $\cos n\pi = (-1)^n$ in half a period, so an even harmonic cannot follow this rule. A signal with half-wave symmetry has only odd harmonics. The square wave and the triangle wave have it.

Whether a signal is even or odd depends on where you put $t = 0$. Move the square wave by a quarter of a period, and it becomes even, with only cosines. The harmonic amplitudes $A_n$ do not change, but the phases do.

## The complex form

By Euler's formula, @eq:vec-euler, $\cos\theta = (e^{i\theta} + e^{-i\theta})/2$ and $\sin\theta = (e^{i\theta} - e^{-i\theta})/(2i)$. Put these into @eq:fsr-series and collect the terms of each exponential:
$$ s(t) = \sum_{n=-\infty}^{\infty} c_n e^{in\omega t} , \qquad c_n = \frac{1}{T}\int_0^T s(t)\,e^{-in\omega t}\,\mathrm{d}t . $$ {#eq:fsr-complex-series}
For $n \ge 1$, $c_n = (a_n - ib_n)/2$ and $c_{-n} = (a_n + ib_n)/2$, and $c_0 = a_0/2$. For a real signal, $c_{-n}$ is the complex conjugate of $c_n$, and $\lvert c_n \rvert = A_n/2$. The orthogonality of @eq:fsr-orthogonality becomes one rule: the mean of $e^{im\omega t}e^{-in\omega t}$ over a period is 1 if $m = n$, and 0 if not. Each harmonic is now a pair of arrows that turn in opposite directions, as in @fig:fsr-phasors, and their sum stays on the real axis. One formula has taken the place of two, which is why M2, Chapter 9 uses this form for the Fourier transform. For the square wave it gives $c_n = -2iA/(n\pi)$ for odd $n$.

::: figure fig:fsr-phasors {fig=f3-14-phasors width=0.5}
A harmonic as two complex terms. The arrow $c_1 e^{i\omega t}$ turns counterclockwise, and the arrow $c_{-1}e^{-i\omega t}$ is its mirror image in the real axis and turns clockwise. Their sum (accent) lies on the real axis, $2\lvert c_1 \rvert\cos(\omega t + \arg c_1)$.
:::

::: check chk:fsr-coefficients
1. Find $a_0$ for a signal that is \qty{5}{V} for the first quarter of each period and zero for the rest.
2. Is $s(t) = t^2$ on $-T/2 < t < T/2$, repeated, even, odd or neither? Which coefficients are zero?
3. A signal has $c_3 = 0.2 - 0.1i$. Find $a_3$, $b_3$ and the harmonic amplitude $A_3$.
:::
