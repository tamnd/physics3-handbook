---
title: From series to transform
---

A clap, a click and a single beat of a drum do not repeat. They have no period, so @eq:fou-series does not apply to them. The way out is to pretend that they repeat after a long time $T$, and then to let $T$ grow without limit. The lines of the spectrum come closer and closer, and in the limit they fill a smooth curve: the Fourier transform.

## A train of pulses {#sec:fou-pulse-train}

Take one pulse $p(t)$ that is zero outside $-T/2 < t < T/2$, and repeat it with the period $T$. In one period the train is the pulse itself, so @eq:fou-coefficients gives
$$ Tc_n = \int_{-T/2}^{T/2} p(t)\,e^{-i2\pi nt/T}\,\mathrm{d}t = \int_{-\infty}^{\infty} p(t)\,e^{-i2\pi f t}\,\mathrm{d}t \quad \text{at } f = \frac{n}{T} . $$
The last integral does not depend on $T$. It is one function of the frequency $f$, and the numbers $Tc_n$ are its values at the frequencies $n/T$, which are $1/T$ apart. @fig:fou-pulse-train shows this for a [rectangular pulse]{.idx} of width $t_w$. As $T$ grows from $2t_w$ to $8t_w$, the bars come closer together, but they stay under the same curve.

::: figure fig:fou-pulse-train {fig=m2-09-pulse-train width=1}
Trains of rectangular pulses of width $t_w$ with the periods $T = 2t_w$, $4t_w$ and $8t_w$ (left), and their spectra $Tc_n$ at the frequencies $n/T$ (right), under the dashed curve $t_w\operatorname{sinc}(ft_w)$. Watch the bars fill the curve as the period grows.
:::

When $T$ grows without limit, the train becomes one pulse, and the sum @eq:fou-series, written as $\sum_n Tc_n\,e^{i2\pi nt/T}\,(1/T)$, becomes an integral over $f$ with the step $\mathrm{d}f = 1/T$.

::: definition def:fou-transform (Fourier transform)
The **Fourier transform** of a signal $x(t)$ is
$$ X(f) = \int_{-\infty}^{\infty} x(t)\,e^{-i2\pi ft}\,\mathrm{d}t , $$ {#eq:fou-transform}
and the signal comes back from it by the [inverse transform]{.idx key="Fourier transform!inverse"}
$$ x(t) = \int_{-\infty}^{\infty} X(f)\,e^{i2\pi ft}\,\mathrm{d}f . $$ {#eq:fou-inverse}
$X(f)$ has the units of $x$ times seconds. For a real signal, $X(-f) = \overline{X(f)}$.
:::

The transform with $f$ has no factors of $2\pi$ in front of the integrals; books that use $\omega$ put a $1/(2\pi)$ in front of one of them. [Parseval's identity]{.idx key="Parseval's identity!for the Fourier transform"} carries over to the transform, as a sum over $n$ becomes an integral over $f$ [@bracewell2000]:
$$ \int_{-\infty}^{\infty} \lvert x(t)\rvert^2\,\mathrm{d}t = \int_{-\infty}^{\infty} \lvert X(f)\rvert^2\,\mathrm{d}f . $$ {#eq:fou-plancherel}
So $\lvert X(f)\rvert^2$ is the energy of the signal per unit of frequency. A plot of it is the [power spectrum]{.idx}, or more exactly the energy spectrum, of the pulse.

For the rectangular pulse of height 1 from $-t_w/2$ to $t_w/2$,
$$ X(f) = \int_{-t_w/2}^{t_w/2} e^{-i2\pi ft}\,\mathrm{d}t = \frac{\sin\pi ft_w}{\pi f} = t_w\operatorname{sinc}(ft_w) , \qquad \operatorname{sinc}u = \frac{\sin\pi u}{\pi u} . $$ {#eq:fou-rect}
The transform has the value $t_w$, the area of the pulse, at $f = 0$, and its first zeros at $f = \pm 1/t_w$. A short pulse has a wide transform. This is the first hint of @sec:fou-uncertainty.

## The Gaussian {#sec:fou-gaussian}

One pulse has the same shape as its transform. Take the Gaussian
$$ x(t) = e^{-\pi t^2/t_0^2} , $$
with a time $t_0$ that sets its width. Its area is $t_0$, because $\int e^{-\pi u^2}\,\mathrm{d}u = 1$ (math3:N8).

::: derivation der:fou-gaussian (The transform of a Gaussian)
Differentiate @eq:fou-transform with respect to $f$:
$$ X'(f) = \int_{-\infty}^{\infty} (-i2\pi t)\,e^{-\pi t^2/t_0^2}\,e^{-i2\pi ft}\,\mathrm{d}t . $$
The factor $t\,e^{-\pi t^2/t_0^2}$ is $-(t_0^2/2\pi)$ times the derivative of $e^{-\pi t^2/t_0^2}$. Integrate by parts; the boundary terms vanish, and the derivative of $e^{-i2\pi ft}$ is $-i2\pi f$ times itself. So
$$ X'(f) = i t_0^2 \int_{-\infty}^{\infty} \frac{\mathrm{d}}{\mathrm{d}t}\left(e^{-\pi t^2/t_0^2}\right) e^{-i2\pi ft}\,\mathrm{d}t = i t_0^2 \cdot i2\pi f\,X(f) = -2\pi t_0^2 f\,X(f) . $$
The solution of this equation is $X(f) = X(0)\,e^{-\pi t_0^2f^2}$, and $X(0)$ is the area $t_0$:
$$ e^{-\pi t^2/t_0^2} \quad \longrightarrow \quad X(f) = t_0\,e^{-\pi t_0^2 f^2} . $$ {#eq:fou-gaussian}
:::

The transform is again a Gaussian. In time it falls to $e^{-\pi} = 0.043$ of its peak at $t = t_0$; in frequency it falls to the same fraction at $f = 1/t_0$. A pulse with $t_0 = \qty{2}{ms}$ has a transform that reaches out to $\qty{500}{Hz}$; a pulse with $t_0 = \qty{6}{ms}$ reaches only to $\qty{167}{Hz}$, with a peak three times as tall. @fig:fou-gaussian draws both. The product of the two widths, $t_0 \times 1/t_0$, is 1 for every Gaussian.

::: figure fig:fou-gaussian {fig=m2-09-gaussian width=1}
(a) Two Gaussian pulses of height 1, with $t_0 = \qty{2}{ms}$ and $\qty{6}{ms}$. (b) Their transforms $X(f)$. Compare which pulse is wider in time and which transform is wider in frequency.
:::

## A decaying note {#sec:fou-decaying-note}

A struck string, a bell or a [tuning fork]{.idx} rings at its natural frequency $f_0$ and dies away. Chapter 2 found the motion @eq:dmp-underdamped. For light damping $\omega_\mathrm{d}$ is close to $\omega_0$, and we take the note as
$$ x(t) = e^{-\gamma t/2}\cos 2\pi f_0 t \quad (t \ge 0) , $$
and $x = 0$ before the strike. The amplitude falls as $e^{-\gamma t/2}$ and the energy as $e^{-\gamma t} = e^{-t/\tau}$, with $\tau = 1/\gamma$ of @eq:dmp-tau.

::: derivation der:fou-lorentzian (The spectrum of a decaying note)
Write the cosine as $\tfrac12(e^{i2\pi f_0t} + e^{-i2\pi f_0t})$. The transform of the first half is
$$ \frac12\int_0^{\infty} e^{(-\gamma/2 + i2\pi(f_0 - f))t}\,\mathrm{d}t = \frac{1/2}{\gamma/2 + i2\pi(f - f_0)} , $$
because the exponential tends to zero as $t$ grows. The second half gives the same with $f_0$ replaced by $-f_0$. Near $f = f_0$ the second half is about $1/(8\pi if_0)$ in size, while the first reaches $1/\gamma$. When $Q = 2\pi f_0/\gamma$ is large, the second half is small, and
$$ \frac{\lvert X(f)\rvert^2}{\lvert X(f_0)\rvert^2} = \frac{(\gamma/2)^2}{(\gamma/2)^2 + 4\pi^2(f - f_0)^2} . $$ {#eq:fou-note-spectrum}
:::

With $\omega - \omega_0 = 2\pi(f - f_0)$, @eq:fou-note-spectrum is the Lorentzian @eq:rsn-lorentzian of Chapter 3. A struck oscillator rings with the spectrum of its own resonance curve. The power spectrum falls to half its peak where $2\pi\lvert f - f_0\rvert = \gamma/2$, so its [full width at half height]{.idx} is
$$ \frac{\gamma}{2\pi} = \frac{1}{2\pi\tau} = \frac{f_0}{Q} . $$ {#eq:fou-note-width}
This is $\Delta\omega/2\pi$ of @eq:rsn-width, now read from a note that dies away instead of from a drive. Two warnings about the words. The width is that of the power spectrum $\lvert X\rvert^2$, not of $\lvert X\rvert$, which is wider by the factor $\sqrt{3}$. And the time in @eq:fou-note-width is the decay time $\tau$ of the energy. The amplitude takes $2\tau$ to fall by the factor $e$. In terms of that time the width is $1/(\pi \cdot 2\tau)$, and @eq:dmp-q reads $Q = \omega_0\tau = \pi f_0 \cdot 2\tau$.

@fig:fou-lorentzian shows two notes at $\qty{100}{Hz}$, one with $\gamma = \qty{4}{s^{-1}}$ and one with $\gamma = \qty{12}{s^{-1}}$. The note that dies three times faster has a line three times wider: $\qty{1.91}{Hz}$ against $\qty{0.64}{Hz}$. The dots are the power spectrum that the program of @sim:fou-fourier finds from the samples of the slower note; they lie on the Lorentzian.

::: figure fig:fou-lorentzian {fig=m2-09-lorentzian width=1}
Two notes at $f_0 = \qty{100}{Hz}$ that die away at different rates. (a) The bands between the envelopes of the two notes. (b) Their power spectra, each divided by its peak, with the full width at half height marked. The dots are computed by the program of @sim:fou-fourier for the slower note. Compare the decay time in (a) with the width in (b).
:::

::: example ex:fou-string-line (The width of the line of a guitar string)
The open G string of @ex:dmp-guitar sounds at $f_0 = \qty{196}{Hz}$ with $Q = 1000$. Find the width of its line in a spectrum, and compare it with the step of $\qty{11.7}{Hz}$ to the next note, $\mathrm{G}\sharp$.

By @eq:fou-note-width the width is $f_0/Q = \qty{196}{Hz}/1000 = \qty{0.196}{Hz}$. Check it from the decay: $\tau = Q/\omega_0 = 1000/(2\pi \times \qty{196}{Hz}) = \qty{0.812}{s}$, and $1/(2\pi\tau) = 1/(2\pi \times \qty{0.812}{s}) = \qty{0.196}{Hz}$. The line is 60 times narrower than the step of a semitone, so the pitch of the note is sharp. To see a line this narrow, a spectrum must be computed over a few seconds of the note, about as long as the note lasts; @sec:fou-dft makes this precise.
:::

::: check chk:fou-transform
1. A rectangular pulse is $\qty{2}{ms}$ long. At which frequencies is its transform zero?
2. A Gaussian pulse has its transform fall to $0.043$ of the peak at $\qty{250}{Hz}$. What is its $t_0$?
3. A tuning fork at $\qty{440}{Hz}$ rings for a long time, with its amplitude falling by the factor $e$ in $\qty{8.0}{s}$. Find the width of its line and its $Q$.
:::
