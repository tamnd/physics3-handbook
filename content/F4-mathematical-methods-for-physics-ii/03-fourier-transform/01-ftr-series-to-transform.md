---
title: From series to transform
---

A clap happens once. Which frequencies does it hold? For a signal that repeats, F3, Chapter 14 gave the answer: a sum of harmonics, one line at each whole multiple of its frequency. A clap or a flash has no period, so we borrow one. We repeat the pulse every $T$, find the lines of this train, and let $T$ grow without bound. As the period grows, the lines crowd together. In the limit they merge into one smooth function of the frequency, the transform of the pulse.

## The lines of a pulse train

F3, Chapter 14 wrote a signal of period $T$ as a series of complex exponentials,
$$ f(t) = \sum_{n = -\infty}^{\infty} c_n\,e^{i\omega_n t} , \qquad \omega_n = \frac{2\pi n}{T} , $$ {#eq:ftr-series}
with the coefficients
$$ c_n = \frac{1}{T}\int_{-T/2}^{T/2} f(t)\,e^{-i\omega_n t}\,\mathrm{d}t . $$ {#eq:ftr-coefficients}
The lines stand at the angular frequencies $\omega_n$, with the spacing $2\pi/T$ between neighbours. For a real signal $c_{-n}$ is the complex conjugate of $c_n$, and each pair $c_n e^{i\omega_n t} + c_{-n}e^{-i\omega_n t}$ is one real cosine of the frequency $\omega_n$.

Now take a pulse $p(t)$ that is zero outside $|t| < \tau/2$, and repeat it every $T$, with $T > \tau$. On one period, from $-T/2$ to $T/2$, the train is the pulse itself, and the pulse is zero outside that period. So the integral of @eq:ftr-coefficients may run over all $t$:
$$ T c_n = \int_{-\infty}^{\infty} p(t)\,e^{-i\omega_n t}\,\mathrm{d}t = \tilde{p}(\omega_n) , \qquad \tilde{p}(\omega) = \int_{-\infty}^{\infty} p(t)\,e^{-i\omega t}\,\mathrm{d}t . $$ {#eq:ftr-lines}
This is the step that makes the limit work. The function $\tilde{p}(\omega)$ belongs to the pulse and to nothing else, because the period $T$ does not enter it. The train only decides where $\tilde{p}$ is sampled: at the points $\omega_n$, spaced $2\pi/T$ apart. A longer period puts the samples closer together and makes each line smaller, as $1/T$, but $T c_n$ at a given frequency stays the same.

::: example ex:ftr-pulse-train (The lines of a pulse train)
A pulse generator gives rectangular pulses of the height $1$ and the length $\tau = \qty{1.0}{ms}$, one every $T = \qty{4.0}{ms}$. Find the frequencies and the sizes of the first five lines $c_0$ to $c_4$, and say what changes when the period doubles.

*Estimate.* The signal is on a quarter of the time, so its mean, $c_0$, is $0.25$. The lines stand at the multiples of $1/T = \qty{250}{Hz}$.

*Solution.* For the rectangle, @eq:ftr-lines gives
$$ \tilde{p}(\omega) = \int_{-\tau/2}^{\tau/2} e^{-i\omega t}\,\mathrm{d}t = \frac{e^{-i\omega\tau/2} - e^{i\omega\tau/2}}{-i\omega} = \frac{2\sin(\omega\tau/2)}{\omega} , $$
and $c_n = \tilde{p}(\omega_n)/T$. At $\omega_n = 2\pi n/T$, $\omega_n\tau/2 = n\pi\tau/T = n\pi/4$, so
$$ c_n = \frac{\tau}{T}\,\frac{\sin(n\pi/4)}{n\pi/4} . $$
The lines stand at $0$, \qty{250}{Hz}, \qty{500}{Hz}, \qty{750}{Hz} and \qty{1000}{Hz}, with $c_0 = 0.25$, $c_1 = 0.225079$, $c_2 = 0.159155$, $c_3 = 0.075026$ and $c_4 = 0$. At \qty{1000}{Hz} the line is missing. A whole number of periods of that harmonic fits in the pulse, so its integral over the pulse is zero. With $T = \qty{8.0}{ms}$ the lines stand at the multiples of \qty{125}{Hz}, each half as tall. So $c_2$ of the new train, at \qty{250}{Hz}, is $0.112540$, half of the old $c_1$.

*Check.* $T c_n$ at \qty{250}{Hz} is $\qty{4.0}{ms} \times 0.225079 = \qty{0.900}{ms}$ for the first train and $\qty{8.0}{ms} \times 0.112540 = \qty{0.900}{ms}$ for the second: the same sample of $\tilde{p}$.
:::

## The lines merge

What does the series become when $T$ grows? Put @eq:ftr-lines back into the series @eq:ftr-series. With $1/T = (2\pi/T)/2\pi$, and the spacing of the lines $2\pi/T$,
$$ f(t) = \sum_{n} \frac{1}{T}\,\tilde{p}(\omega_n)\,e^{i\omega_n t} = \frac{1}{2\pi}\sum_{n}\tilde{p}(\omega_n)\,e^{i\omega_n t}\,\frac{2\pi}{T} . $$
The last sum adds the values of $\tilde{p}(\omega)e^{i\omega t}$ at points spaced $2\pi/T$ apart, each times the spacing. That is the sum that defines an integral. As $T$ grows, the next pulse of the train moves off to infinity and the train becomes the single pulse. The sum becomes the integral over all $\omega$ (@fig:ftr-series-transform).

::: figure fig:ftr-series-transform {fig=f4-03-series-transform width=1 interactive=series-to-transform}
From lines to a transform. A rectangular pulse of length $\tau$ repeated with the period (a) $T = 2\tau$, (b) $T = 4\tau$ and (c) $T = 8\tau$: above, the train; below, the lines $Tc_n$ (stems) against the frequency $\omega_n\tau/2\pi$, and the transform $\tilde{p}(\omega)$ of the single pulse (dashed), divided by $\tau$. Each time the period doubles, the lines come twice as close, and their tops stay on the same curve. In the moving figure, the slider sets the period $T$: as $T$ grows, the lines close up and their tops stay on the dashed curve. The dots mark $c_n$ itself, which shrinks as $1/T$.
:::

So a pulse is a sum, over a continuum of frequencies, of exponentials $e^{i\omega t}$, with the weight $\tilde{p}(\omega)\,\mathrm{d}\omega/2\pi$ for the band $\mathrm{d}\omega$. The weight function $\tilde{p}$ is the spectrum of the pulse. Its size $|\tilde{p}(\omega)|$ says how much of each frequency the pulse holds, and its angle the phase of that part.

## The transform and its inverse

The limit has given two formulas. One takes a signal to its spectrum, and the other takes the spectrum back. For a function $f(t)$ of the time, the Fourier transform and its inverse in this book are
$$ \tilde{f}(\omega) = \int_{-\infty}^{\infty} f(t)\,e^{-i\omega t}\,\mathrm{d}t , $$ {#eq:ftr-transform}
$$ f(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty}\tilde{f}(\omega)\,e^{i\omega t}\,\mathrm{d}\omega . $$ {#eq:ftr-inverse}
The transform has the unit of $f$ times a second. A pulse of the voltage has a transform in volt seconds, a density per unit of the angular frequency. For a function of the place $x$, the variable is the wave number $k$, in radians per metre, and $\tilde{f}(k) = \int f(x)\,e^{-ikx}\,\mathrm{d}x$, with the inverse $f(x) = (1/2\pi)\int\tilde{f}(k)\,e^{ikx}\,\mathrm{d}k$.

The transform exists when $\int|f|\,\mathrm{d}t$ is finite, and then $\tilde{f}$ is a continuous function that goes to zero at large $|\omega|$ (math3:N8). The inverse gives $f$ back at each $t$ where $f$ is continuous. At a jump, such as the edge of a rectangle, it gives the mean of the values on the two sides. The Fourier series of F3, Chapter 14 does the same.

For a real signal, the complex conjugate of @eq:ftr-transform is the transform at $-\omega$:
$$ \tilde{f}(-\omega) = \overline{\tilde{f}(\omega)} \quad \text{for a real } f . $$ {#eq:ftr-real}
So $|\tilde{f}|$ is even, and the negative frequencies carry no new information. They are needed all the same. A real cosine is the sum of $e^{i\omega_0 t}$ and $e^{-i\omega_0 t}$, so its transform has a part at $+\omega_0$ and a part at $-\omega_0$. The transform itself is real only when $f$ is also even, as the rectangle centred on $t = 0$ is.

## Conventions

Why does another book give a different transform for the same pulse? Because the sign of the exponent and the place of the $2\pi$ differ from book to book. This book writes an oscillation as $\operatorname{Re}(\tilde{x}\,e^{i\omega t})$, as F3, M2 and E1 do. The transform @eq:ftr-transform keeps that sign: the part of $f$ at the frequency $\omega$ is a multiple of $e^{+i\omega t}$. The table shows the other forms that you will meet.

| Where | Transform | Inverse |
| --- | --- | --- |
| this book, in time | $\int f\,e^{-i\omega t}\,\mathrm{d}t$ | $\frac{1}{2\pi}\int\tilde{f}\,e^{i\omega t}\,\mathrm{d}\omega$ |
| this book, in space | $\int f\,e^{-ikx}\,\mathrm{d}x$ | $\frac{1}{2\pi}\int\tilde{f}\,e^{ikx}\,\mathrm{d}k$ |
| with the frequency $\nu$ | $\int f\,e^{-2\pi i\nu t}\,\mathrm{d}t$ | $\int\tilde{f}\,e^{2\pi i\nu t}\,\mathrm{d}\nu$ |
| quantum mechanics, in time | $\int f\,e^{+i\omega t}\,\mathrm{d}t$ | $\frac{1}{2\pi}\int\tilde{f}\,e^{-i\omega t}\,\mathrm{d}\omega$ |

The form with $\nu$ puts no $2\pi$ in front of either integral, and its transform at $\nu$ is the transform of this book at $\omega = 2\pi\nu$. Quantum mechanics, in Q2, writes a wave as $e^{i(kx - \omega t)}$: the same sign as this book in space, the opposite sign in time. Its transform in time is the transform of this book at $-\omega$, which for a real signal is the complex conjugate by @eq:ftr-real. To read a result of Q2 in time, change $i$ into $-i$. Both forms describe the same real wave, $\cos(kx - \omega t)$, and the sizes $|\tilde{f}|$ are the same in both.

::: check chk:ftr-series-to-transform
1. A train of pulses repeats every \qty{2.0}{ms}. At which frequencies are its lines? Where are they when the period is \qty{20}{ms}?
2. A train of rectangles with $\tau/T = 1/3$ has the coefficient $c_0 = 1/3$. Which lines are missing?
3. The transform of a real pulse is $\tilde{f}(\omega) = 2/(1 + i\omega)$ at $\omega = \qty{1}{rad/s}$. What is it at $\omega = \qty{-1}{rad/s}$?
4. A book writes $\tilde{g}(\nu) = \int g(t)\,e^{-2\pi i\nu t}\,\mathrm{d}t$. How do you get the transform of this book from it?
:::
