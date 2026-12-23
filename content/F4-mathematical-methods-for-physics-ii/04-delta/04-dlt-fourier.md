---
title: The delta and the transform
---

What spectrum does a click have? A click is the shortest sound there is, and Chapter 3 says that the shortest pulse has the widest spectrum. In the limit the click is a delta, and its spectrum should be as wide as can be. This section shows that it is flat and finds when a real tap is short enough to count as a click. It then turns the rule round, so that a flat spectrum gives back a delta.

## The flat spectrum of a delta

The transform @eq:ftr-transform of a kick $J\,\delta(t)$ follows from the sifting rule @eq:dlt-sift with $f = e^{-i\omega t}$:
$$ \int_{-\infty}^{\infty} J\,\delta(t)\,e^{-i\omega t}\,\mathrm{d}t = J . $$ {#eq:dlt-flat}
The spectrum is the same at every frequency, as white light holds every colour. A kick at the time $t_0$ has $J\,e^{-i\omega t_0}$, by the shift rule @eq:ftr-shift: the same size at every frequency, with a phase that turns.

A real push of length $\tau$ has a flat spectrum only up to frequencies of about $1/\tau$. Below them every part of the push arrives nearly in phase, and the transform is close to the area $J$. Above them the phases spread round the circle and the transform falls. So a push counts as a kick when $\tau$ is short next to the periods of the motions that the body can make.

::: example ex:dlt-click (When is a tap a click?)
The taps of @ex:dlt-tap have the impulse $J = \qty{0.010}{N s}$ and the shape of half a sine. The rubber end lasts $\tau = \qty{1.0}{ms}$ and the lead $\tau = \qty{0.10}{ms}$. Up to what frequency is each spectrum flat within $1\,\%$? What fraction of $J$ does each give at \qty{880}{Hz}, the note of the glass?

*Estimate.* The spectrum is flat up to some fraction of $1/\tau$. That is some hundreds of hertz for the rubber end and some kilohertz for the lead. The glass at \qty{880}{Hz} should hear the lead as a click but not the rubber.

*Solution.* The force $F_0\sin(\pi t/\tau)$ for $0 < t < \tau$, with $F_0 = \pi J/2\tau$, has the transform
$$ \tilde{F}(\omega) = J\,\frac{\pi^2\cos(\omega\tau/2)}{\pi^2 - \omega^2\tau^2}\,e^{-i\omega\tau/2} , $$
which is $J$ at $\omega = 0$ and first zero at $\omega\tau = 3\pi$, the frequency $1.5/\tau$. Solving $|\tilde{F}|/J = 0.99$ numerically gives $\omega\tau = 0.6510$, so the spectrum is flat within $1\,\%$ up to $0.6510/2\pi\tau$: \qty{103.6}{Hz} for the rubber end and \qty{1036}{Hz} for the lead. At \qty{880}{Hz} the factor $|\tilde{F}|/J$ is $0.443$ for the rubber end and $0.993$ for the lead.

*Check.* The lead tap is ten times shorter, so every frequency scales by ten, as the scaling rule @eq:ftr-scaling says. The rubber end gives the note of the glass less than half the push of the lead. A soft tap sounds dull because it starts the high notes weakly (@fig:dlt-click).
:::

::: figure fig:dlt-click {fig=f4-04-click width=1 interactive=click}
The flat spectrum of a narrow pulse. (a) Taps of the impulse \qty{0.010}{N s} shaped as half a sine, \qty{1.0}{ms}, \qty{0.30}{ms} and \qty{0.10}{ms} long, with the peaks \qty{15.7}{N}, \qty{52.4}{N} and \qty{157}{N}. (b) The size of their spectra $|\tilde{F}|$ in \unit{mN s} against the frequency up to \qty{5}{kHz}. The shorter the tap, the farther the spectrum stays flat at \qty{10}{mN s}. The dashed line marks \qty{880}{Hz}, where the three give $0.443$, $0.936$ and $0.993$ of $J$. In the moving figure, the slider sets the length of the tap.
:::

## A flat spectrum gives a delta

Turn the rule round. If the transform of $\delta(t)$ is $1$, the inverse transform @eq:ftr-inverse of $1$ must be $\delta(t)$:
$$ \frac{1}{2\pi}\int_{-\infty}^{\infty} e^{i\omega t}\,\mathrm{d}\omega = \delta(t) , \qquad \int_{-\infty}^{\infty} e^{ikx}\,\mathrm{d}k = 2\pi\,\delta(x) . $$ {#eq:dlt-plane-waves}
The integral does not converge in the ordinary sense, since $e^{ikx}$ does not die away. Cut it off at $|k| < K$. The result is $2\sin(Kx)/x$, a sinc with the peak $2K$, zeros $\pi/K$ apart and the area $2\pi$ for every $K$ (@fig:dlt-sinc). As $K$ grows the peak grows and narrows while the area stays, so the cut-off integral is $2\pi$ times a narrow pulse of area $1$. Its ripples do not shrink in height, but they swing faster and faster, and their integral against a smooth function tends to zero.

::: figure fig:dlt-sinc {fig=f4-04-sinc width=1}
A flat spectrum gives a delta. (a) The cut-off integral $\int_{-K}^{K}e^{ikx}\,\mathrm{d}k = 2\sin(Kx)/x$ for $K = 5$, $10$ and $20$, with the peaks $10$, $20$ and $40$. (b) Its running area from $-\infty$ to $x$, in units of $2\pi$. Each curve rises from $0$ to $1$ with ripples, more steeply for larger $K$.
:::

@eq:dlt-plane-waves says that plane waves of all wave numbers, added with equal weight, cancel everywhere but at one point. It gives the transforms of signals that never end. A pure tone $e^{i\omega_0 t}$ has the transform $2\pi\,\delta(\omega - \omega_0)$, and a cosine has
$$ \cos\omega_0 t \quad\longrightarrow\quad \pi\,\delta(\omega - \omega_0) + \pi\,\delta(\omega + \omega_0) . $$ {#eq:dlt-cosine}
A line of a spectrum is a delta, the limit of the narrow peaks of longer and longer bursts in Chapter 3. A constant $1$ has the transform $2\pi\,\delta(\omega)$, all at zero frequency. The same integral shows that plane waves of different frequencies are orthogonal: $\int e^{i(\omega - \omega')t}\,\mathrm{d}t = 2\pi\,\delta(\omega - \omega')$.

## The comb

A row of kicks, one every $T_\mathrm{s}$, is a comb:
$$ \sum_{n = -\infty}^{\infty}\delta(t - nT_\mathrm{s}) = \frac{1}{T_\mathrm{s}}\sum_{m = -\infty}^{\infty}e^{im\omega_\mathrm{s}t} , \qquad \omega_\mathrm{s} = \frac{2\pi}{T_\mathrm{s}} . $$ {#eq:dlt-comb}
The right side is the Fourier series of the comb (F3, Chapter 14). The comb has the period $T_\mathrm{s}$, and over one period it holds one delta, so every coefficient is $(1/T_\mathrm{s})\int\delta(t)\,e^{-im\omega_\mathrm{s}t}\,\mathrm{d}t = 1/T_\mathrm{s}$. Each term of the series has the transform $2\pi\,\delta(\omega - m\omega_\mathrm{s})$, so the transform of the comb is
$$ \sum_{n}\delta(t - nT_\mathrm{s}) \quad\longrightarrow\quad \omega_\mathrm{s}\sum_{m}\delta(\omega - m\omega_\mathrm{s}) . $$ {#eq:dlt-comb-transform}
A comb in time is a comb in frequency. The teeth $T_\mathrm{s}$ apart in time give teeth $2\pi/T_\mathrm{s}$ apart in frequency: the closer the kicks, the farther apart the lines (@fig:dlt-comb).

::: figure fig:dlt-comb {fig=f4-04-comb width=1}
The comb and its transform. (a) Kicks one every $T_\mathrm{s}$ (arrows of height $1$), against $t/T_\mathrm{s}$. (b) Their transform: lines of weight $\omega_\mathrm{s} = 2\pi/T_\mathrm{s}$ at the multiples of $\omega_\mathrm{s}$, against $\omega/\omega_\mathrm{s}$. (c) and (d) The same for kicks twice as far apart: the lines are twice as close and half as strong.
:::

The comb explains sampling. Samples of $f$ at the steps $T_\mathrm{s}$ are the product $f(t)\sum_n\delta(t - nT_\mathrm{s}) = \sum_n f(nT_\mathrm{s})\,\delta(t - nT_\mathrm{s})$. A product in time is a convolution of the transforms over $2\pi$, the twin of @eq:ftr-convolution-rule. Convolving $\tilde{f}$ with the comb @eq:dlt-comb-transform puts a copy of $\tilde{f}$ at each tooth:
$$ \int\sum_n f(nT_\mathrm{s})\,\delta(t - nT_\mathrm{s})\,e^{-i\omega t}\,\mathrm{d}t = \frac{1}{2\pi}\,\omega_\mathrm{s}\sum_m\tilde{f}(\omega - m\omega_\mathrm{s}) = \frac{1}{T_\mathrm{s}}\sum_m\tilde{f}(\omega - m\omega_\mathrm{s}) . $$
Times $T_\mathrm{s}$, this is @eq:ftr-copies of Chapter 3, now found in one line: the copies of the spectrum are the teeth of the comb.

::: check chk:dlt-fourier
1. What is the transform of $\delta(t - \qty{2}{ms})$, and what is its size at \qty{1}{kHz}?
2. What is the transform of $\sin\omega_0 t$?
3. A comb has the teeth \qty{0.50}{ms} apart. How far apart are the lines of its transform, in hertz?
:::
