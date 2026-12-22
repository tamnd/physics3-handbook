---
title: Three waves
---

Flip a switch on and off in a steady rhythm, and the voltage behind it is a square wave. Charge and discharge a capacitor with a steady current, and its voltage is a triangle wave. In a bamboo garden fountain the pipe fills slowly and then tips out its water in a moment. Its level is close to a sawtooth. Signal generators offer the same three waves. We find their series in this section and ask how many terms each one needs for a good copy. The answer depends on the corners and the jumps of the wave.

## The square wave

The series of the square wave is @eq:fsr-square-series. Its partial sums in @fig:fsr-opening a get closer to the wave as you add terms, but slowly, because the coefficients fall only as $1/n$. Put $t = T/4$, where the wave is $A$ and $\sin n\omega t$ is $1, -1, 1, \dots$ for $n = 1, 3, 5, \dots$. The series gives
$$ A = \frac{4A}{\pi}\left(1 - \frac{1}{3} + \frac{1}{5} - \frac{1}{7} + \dots\right) , \qquad \text{so} \qquad 1 - \frac{1}{3} + \frac{1}{5} - \dots = \frac{\pi}{4} . $$
This sum converges, but slowly: the first 100 terms give $\pi/4$ to only 0.3 percent. At the jump itself, at $t = 0$, each sine is zero, so the series gives 0, halfway between $-A$ and $A$. At a jump a Fourier series converges to the mean of the values on the two sides.

## The triangle and the sawtooth

::: example ex:fsr-triangle (Why the triangle wave has only odd harmonics)
The triangle wave has its peak $A$ at $t = 0$ and falls in a straight line to $-A$ at $t = T/2$, as in @fig:fsr-even-odd a. Which harmonics does it have, and how large are they?

*Symmetry.* The wave is even, so it has only cosines. It also has half-wave symmetry: half a period later it is the same shape upside down, $s(t + T/2) = -s(t)$. So it has only odd harmonics, by @sec:fsr-coefficients. Its mean is zero.

*Coefficients.* The slope of the wave is $-4A/T$ on $0 < t < T/2$ and $+4A/T$ on $-T/2 < t < 0$. This slope is a square wave of the amplitude $4A/T$, upside down, with the series @eq:fsr-square-series. The derivative of $a_n\cos n\omega t$ is $-n\omega\,a_n\sin n\omega t$. Set it equal to the harmonic $n$ of the slope, $-(4A/T)(4/(n\pi))\sin n\omega t$, with $\omega T = 2\pi$:
$$ a_n = \frac{8A}{n^2\pi^2} \quad (n \text{ odd}) , \qquad s(t) = \frac{8A}{\pi^2}\left(\cos\omega t + \frac{1}{9}\cos 3\omega t + \frac{1}{25}\cos 5\omega t + \dots\right) . $$ {#eq:fsr-triangle-series}

*Check.* At $t = 0$ each cosine is 1, and the wave is $A$. So $1 + 1/9 + 1/25 + \dots = \pi^2/8 = 1.2337$. The first three terms give 1.1511, already within 7 percent. @exr:fsr-triangle-direct finds $a_n$ from @eq:fsr-coefficients directly.
:::

The sawtooth rises in a straight line from $-A$ to $A$ over a period and then jumps back: $s = 2At/T$ on $-T/2 < t < T/2$. It is odd, so it has only sines. It has no half-wave symmetry, so it has all the harmonics. Integration by parts (@exr:fsr-sawtooth) gives
$$ b_n = (-1)^{n+1}\,\frac{2A}{n\pi} , \qquad s(t) = \frac{2A}{\pi}\left(\sin\omega t - \frac{1}{2}\sin 2\omega t + \frac{1}{3}\sin 3\omega t - \dots\right) . $$ {#eq:fsr-sawtooth-series}
@fig:fsr-three-waves shows the three waves with the partial sums $S_1$ and $S_9$.

::: figure fig:fsr-three-waves {fig=f3-14-three-waves width=1}
The three waves (grey) with only the first harmonic (dashed) and the partial sum $S_9$ (accent), over one and a half periods. (a) The square wave and (c) the sawtooth jump, and the sums keep ripples and an overshoot at each jump. (b) The triangle has corners but no jumps, and $S_9$ is within $0.04\,A$ of it everywhere.
:::

## Corners, jumps and the rate of convergence

The three series fall at different rates. The square wave and the sawtooth have coefficients of the size $1/n$, the triangle $1/n^2$. On a log-log plot a power of $n$ is a straight line, and its slope is the power. @fig:fsr-decay a shows the slopes $-1$ and $-2$. You can read the rate from the shape:

- a signal with a jump has coefficients that fall as $1/n$;
- a signal with no jump but with a corner, a jump in its slope, has coefficients that fall as $1/n^2$;
- each further step of smoothness gives one more power of $1/n$. A signal with no corner in any derivative, such as a sum of a few sines, has coefficients that fall faster than any power.

You met the reason in @ex:fsr-triangle. When you differentiate a signal, the harmonic $n$ grows by the factor $n\omega$. The slope of the triangle is a square wave, with sizes that fall as $1/n$, so the triangle itself has $1/n^2$.

::: figure fig:fsr-decay {fig=f3-14-decay width=1}
How fast the series converge, on log-log axes. (a) The size $\sqrt{a_n^2 + b_n^2}$ of the coefficients against $n$: the square wave (blue) and the sawtooth (green) fall as $1/n$, the triangle (orange) as $1/n^2$. (b) The rms error of $S_N$, as a fraction of the rms value of the wave, from @eq:fsr-parseval: it falls as $N^{-1/2}$ for the two waves with jumps, and as $N^{-3/2}$ for the triangle.
:::

The shape also sets how fast the error of a partial sum falls. Take the rms error, the square root of the mean of $(s - S_N)^2$ over a period. @sec:fsr-power finds it from the coefficients that the sum leaves out. For the square wave it is 20 percent of the rms value of the wave at $N = 9$ and 6.4 percent at $N = 99$: a hundred terms give poor accuracy. For the triangle it is 1.3 percent at $N = 9$ and 0.041 percent at $N = 99$. A real circuit makes no true jump, but a fast step still needs many harmonics. An amplifier loses those above its bandwidth, and the step comes out less steep, often with ripples, as in @sec:fsr-gibbs.

::: check chk:fsr-three-waves
1. Use @eq:fsr-triangle-series to find $S_3$ of the triangle wave at $t = 0$ for $A = 1$, and its error.
2. A signal has the coefficients $b_n = 1/n^3$. Does it have a jump? A corner?
3. The sawtooth is shifted down by $A$, so that it rises from $-2A$ to 0. Which coefficient changes?
:::
