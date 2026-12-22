---
title: The complex Fourier series
---

Hum a steady note into a phone that draws the sound as a curve. One shape comes again and again, from one edge of the screen to the other. Chapter 8 wrote the shape of a string on $0 \le x \le L$ as a sum of sines, because each sine was a mode of the string. The curve of your note has no fixed ends. With its period $T$ it needs both cosines and sines, and it may have a mean value as well. The neatest way to hold all of them is the turning arrow $e^{i\omega t}$ of Chapter 1, which carries a cosine and a sine at once (@eq:sho-complex).

## The series {#sec:fou-series}

Let $x(t)$ repeat with the period $T$, so that $x(t + T) = x(t)$, and write
$$ \omega_1 = \frac{2\pi}{T} , \qquad f_1 = \frac{1}{T} $$
for the angular frequency and the frequency of the fundamental. The oscillations that repeat with the period $T$ are $e^{in\omega_1 t}$ for every whole number $n$, positive, negative or zero.

::: definition def:fou-complex-series (Complex Fourier series)
The **complex Fourier series** of a signal $x(t)$ of period $T$ is
$$ x(t) = \sum_{n=-\infty}^{\infty} c_n e^{in\omega_1 t} , $$ {#eq:fou-series}
with the complex coefficients
$$ c_n = \frac{1}{T}\int_0^T x(t)\,e^{-in\omega_1 t}\,\mathrm{d}t . $$ {#eq:fou-coefficients}
The coefficient $c_n$ has the units of $x$. The integral may run over any interval of length $T$.
:::

The coefficient formula comes from the same step as in @sec:stw-coefficients: multiply by one term and integrate over a period, so that all the other terms drop out. The step works because the exponentials are [orthogonal]{.idx key="orthogonality!of complex exponentials"}.

::: derivation der:fou-orthogonality (Orthogonality of the exponentials)
For a whole number $j \ne 0$, $e^{ij\omega_1 t}$ goes round the unit circle $j$ times in one period, and
$$ \frac{1}{T}\int_0^T e^{ij\omega_1 t}\,\mathrm{d}t = \frac{e^{ij\omega_1 T} - 1}{ij\omega_1 T} = \frac{e^{i2\pi j} - 1}{i2\pi j} = 0 . $$
For $j = 0$ the integrand is $1$ and the mean is $1$. Put $j = n - m$:
$$ \frac{1}{T}\int_0^T e^{in\omega_1 t}\,e^{-im\omega_1 t}\,\mathrm{d}t = \begin{cases} 1 & n = m , \\ 0 & n \ne m . \end{cases} $$ {#eq:fou-orthogonality}
Multiply @eq:fou-series by $e^{-im\omega_1 t}$ and take the mean over a period. Each term with $n \ne m$ gives zero and the term $n = m$ gives $c_m$, which is @eq:fou-coefficients.
:::

## Real signals {#sec:fou-real-signals}

A sound pressure or a height of the sea is a real number, but the terms of @eq:fou-series are complex. The imaginary parts must cancel. Take the complex conjugate of @eq:fou-coefficients: for real $x$, the conjugate of $e^{-in\omega_1 t}$ is $e^{in\omega_1 t}$, so
$$ c_{-n} = \overline{c_n} . $$ {#eq:fou-conjugate}
The terms $n$ and $-n$ are then conjugates of each other, and their sum is twice the real part of one of them. The mean $c_0$ is real, and
$$ x(t) = c_0 + \sum_{n=1}^{\infty} \operatorname{Re}\left(2c_n\,e^{in\omega_1 t}\right) . $$ {#eq:fou-real-series}
Compare this with @eq:sho-complex: the number $2c_n$ is the [complex amplitude]{.idx} of the harmonic $n$. The harmonic has the amplitude $2\lvert c_n\rvert$ and the frequency $nf_1$. Each term of @eq:fou-real-series is an arrow of length $2\lvert c_n\rvert$ that turns $n$ times in each period. The arrows put head to tail give a point in the plane, and its real part is the signal, as in @fig:fou-phasor-sum. The negative $n$ are not new frequencies. They are the mirror images that make the sum real.

::: figure fig:fou-phasor-sum {fig=m2-09-phasor-sum width=1 interactive=fou-phasor-sum}
The square wave as a sum of turning arrows. (a) At one tenth of a period, the arrows $2c_ne^{in\omega_1 t}$ of the harmonics 1, 3, 5 and 7, put head to tail. The real part of the last tip is the sum of the four terms. (b) The sum of the four terms over one period, on the square wave. Follow the dot in (b) back to the tip in (a).
:::

::: definition def:fou-spectrum (Spectrum)
The **spectrum** of a periodic signal is the set of the sizes $\lvert c_n\rvert$ of its Fourier coefficients, drawn as bars at the frequencies $nf_1$. In the two-sided spectrum $n$ runs over all whole numbers; for a real signal the bars at $-nf_1$ and $nf_1$ have the same height by @eq:fou-conjugate. The one-sided spectrum of a real signal shows the amplitudes $2\lvert c_n\rvert$ of the harmonics, for $n \ge 1$.
:::

The spectrum keeps the sizes and drops the phases $\arg c_n$. The ear does much the same: two sounds with the same harmonics and different phases sound alike to most listeners [@helmholtz1885].

::: example ex:fou-square-wave (The coefficients of a square wave)
A square wave has the value $A$ for $0 < t < T/2$ and $-A$ for $T/2 < t < T$. Find its coefficients and its harmonics.

The mean is zero, so $c_0 = 0$. For $n \ne 0$, with $\omega_1 T = 2\pi$ and $e^{-in\pi} = (-1)^n$, the two halves of @eq:fou-coefficients give
$$ \int_0^{T/2} e^{-in\omega_1 t}\,\mathrm{d}t = \frac{1 - (-1)^n}{in\omega_1} , \qquad \int_{T/2}^{T} e^{-in\omega_1 t}\,\mathrm{d}t = \frac{(-1)^n - 1}{in\omega_1} . $$
The first has the sign $+A$ and the second $-A$, so
$$ c_n = \frac{A}{T}\,\frac{2\left(1 - (-1)^n\right)}{in\omega_1} = \frac{A\left(1 - (-1)^n\right)}{i\pi n} = \begin{cases} -\dfrac{2iA}{\pi n} & n \text{ odd} , \\ 0 & n \text{ even} . \end{cases} $$
The even harmonics are missing, and the odd ones fall as $1/n$: $\lvert c_1\rvert = 2A/\pi = 0.637A$, $\lvert c_3\rvert = 0.212A$, $\lvert c_5\rvert = 0.127A$. The complex amplitude of the harmonic $n$ is $2c_n = -4iA/(\pi n)$, and $\operatorname{Re}(-ie^{in\omega_1 t}) = \sin n\omega_1 t$. So
$$ x(t) = \frac{4A}{\pi}\left(\sin\omega_1 t + \frac{\sin 3\omega_1 t}{3} + \frac{\sin 5\omega_1 t}{5} + \dots\right) , $$
the series that Chapter 8 found for the same wave on a string, @eq:stw-square-coefficients with $h = A$. The fundamental has the amplitude $4A/\pi = 1.27A$, larger than the height $A$ of the wave itself; the higher harmonics pull the sum back down to $A$.
:::

@fig:fou-square-saw puts the spectrum of the square wave next to that of a [sawtooth]{.idx key="sawtooth wave"}, which rises steadily and then drops. For the sawtooth $A(2t/T - 1)$ on $0 < t < T$, the same steps give $c_n = iA/(\pi n)$ for every $n \ne 0$. The sawtooth has one jump in each period and the square wave has two, so both spectra fall as $1/n$, as @rem:stw-convergence says for a jump. What tells them apart is which harmonics are there. The square wave is the same after half a period with its sign changed, $x(t + T/2) = -x(t)$, and this removes every [even harmonic]{.idx key="harmonic!even"}.

::: figure fig:fou-square-saw {fig=m2-09-square-saw width=1}
Two signals of period $T$ and their two-sided spectra $\lvert c_n\rvert/A$ for $-9 \le n \le 9$: (a) the square wave, (b) the sawtooth. Compare which bars are missing in each spectrum, and how fast the bars fall.
:::

## Parseval's identity and the power in each harmonic {#sec:fou-parseval}

The mean of $x^2$ over a period measures how strong a signal is. For a sound it is proportional to the mean power that the sound carries, and for a voltage across a resistor it is proportional to the heat. Put @eq:fou-series in for one factor $x$ and its conjugate for the other, and use @eq:fou-orthogonality. Every product of two different terms has the mean zero, and
$$ \frac{1}{T}\int_0^T \lvert x(t)\rvert^2\,\mathrm{d}t = \sum_{n=-\infty}^{\infty} \lvert c_n\rvert^2 . $$ {#eq:fou-parseval}
This is [Parseval's identity]{.idx} for the complex series (math3:N8). For a real signal the terms $n$ and $-n$ are equal, so the harmonic $n \ge 1$ holds the share $2\lvert c_n\rvert^2$ of the mean square, which is $\tfrac12(2\lvert c_n\rvert)^2$, the mean square of a cosine of amplitude $2\lvert c_n\rvert$. The mean power splits into the harmonics with no cross terms, however the phases lie.

For the square wave the mean of $x^2$ is $A^2$, and the harmonic $n$ holds $2\lvert c_n\rvert^2 = 8A^2/(\pi^2n^2)$. The fundamental has the share $8/\pi^2 = 0.811$ of the power, the harmonics up to 3 have $0.901$, up to 5 have $0.933$ and up to 7 have $0.950$. @fig:fou-parseval shows the shares. The sum of all of them is 1, which is the sum $1 + 1/9 + 1/25 + \dots = \pi^2/8$ of @sec:stw-parseval again. For the sawtooth, whose mean square is $A^2/3$, the fundamental has $2(A/\pi)^2/(A^2/3) = 6/\pi^2 = 0.608$, less than for the square wave, because the sawtooth has the even harmonics too.

::: figure fig:fou-parseval {fig=m2-09-parseval width=0.8}
The share of the mean power of the square wave in each odd harmonic (bars), and the share in all the harmonics up to $n$ (dots). Note how much of the power the fundamental holds, and how slowly the last few percent come in.
:::

::: check chk:fou-complex-series
1. A signal is $x(t) = 2 + 3\cos(\omega_1 t) + 4\sin(2\omega_1 t)$. Find $c_0$, $c_1$, $c_{-1}$, $c_2$ and $c_{-2}$ without an integral.
2. For the signal of question 1, find the mean of $x^2$ from @eq:fou-parseval.
3. A real signal has $c_3 = \qty{1.0}{mV} - i\,\qty{1.0}{mV}$. What is $c_{-3}$, and what are the amplitude and the frequency of its third harmonic if $T = \qty{5}{ms}$?
:::
