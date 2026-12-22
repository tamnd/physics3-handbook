---
title: Exercises
---

## Transforms of pulses

::: exercise exr:ftr-predict-check {level=1 kind=computation}
Go back to @fig:ftr-predict and to your prediction. Each burst is $f(t) = \cos(\omega_0 t)$ for $|t| < \tau/2$ and zero outside, with $\omega_0/2\pi = \qty{1.0}{kHz}$. (a) Use @eq:ftr-rect and the modulation rule @eq:ftr-modulation to write the transform of a burst. (b) Find the first zeros on each side of \qty{1.0}{kHz} for $\tau = \qty{2.0}{ms}$ and for $\tau = \qty{20}{ms}$. (c) Which burst holds the wider band, and by what factor? Was your prediction right?
:::

::: exercise exr:ftr-train-lines {level=1 kind=computation}
A generator gives pulses of \qty{5.0}{V} that last \qty{2.0}{\mu s}, one every \qty{10}{\mu s}. (a) Find the spacing of the lines, the mean $c_0$ and the size of $c_1$. (b) Which lines are missing? (c) What becomes of the spacing and of $c_0$ when the period is \qty{20}{\mu s}?
:::

::: exercise exr:ftr-two-sided {level=1 kind=computation}
(a) Compute the transform of $f(t) = e^{-|t|/\tau}$. (b) Check your answer by the inverse transform, with @eq:ctr-cos-integral. (c) At what $\omega$ has $\tilde{f}$ fallen to half its peak?
:::

::: exercise exr:ftr-sinc-integral {level=2 kind=derivation}
Show that $\int_{-\infty}^{\infty}\sin x/x\,\mathrm{d}x = \pi$, the integral used in @ex:ftr-rectangle. Integrate $e^{iz}/z$ along the real axis from $-R$ to $-r$, round the small half circle of radius $r$ above $0$, along the axis from $r$ to $R$, and back along the large half circle of radius $R$. (a) Why is the integral round this closed path zero? (b) Show that the large half circle gives nothing as $R$ grows, by Jordan's lemma @eq:ctr-jordan. (c) Show that the small half circle, run from $-r$ to $r$ clockwise, gives $-i\pi$ as $r$ shrinks. (d) Conclude. @fig:ftr-exr-sinc-path shows the path.
:::

::: figure fig:ftr-exr-sinc-path {fig=f4-03-exr-sinc-path width=0.8}
The path of @exr:ftr-sinc-integral in the plane of $z$, drawn with $r = 0.5$ and $R = 3$: the real axis from $-R$ to $-r$ and from $r$ to $R$, the small half circle $C_r$ above $0$, run clockwise, and the large half circle $C_R$, run counterclockwise (ink, with arrows). The point $0$ (open circle), where $e^{iz}/z$ fails, lies outside the region the path encloses.
:::

::: exercise exr:ftr-doppler {level=2 kind=estimation}
In a sodium lamp the atoms move at random, and each one sees its frequency shifted by $\nu_0 v/\const{c}$, with $v$ its speed along the line of sight. The spread of $v$ is a Gaussian with the rms value $\sqrt{k_\mathrm{B}T/m}$, so the line becomes a Gaussian too. (a) Estimate the rms speed of a sodium atom, of the mass \qty{22.99}{u}, at \qty{500}{K}, and the shift of the frequency of the D2 line that goes with it. (b) The full width at half maximum of a Gaussian is $2\sqrt{2\ln 2}$ times its rms value. Find the width of the line and compare it with the natural width of @ex:ftr-sodium. (c) Which of the two lines of @fig:ftr-exp-lorentz and @fig:ftr-gauss-path does the line of the lamp look like?
:::

::: exercise exr:ftr-gauss-ode {level=3 kind=derivation}
Derive the transform of a Gaussian a second way. (a) Differentiate @eq:ftr-transform under the integral sign to show that $t f(t)$ has the transform $i\,\mathrm{d}\tilde{f}/\mathrm{d}\omega$. (b) The Gaussian $f = e^{-t^2/2\sigma^2}$ obeys $f' = -tf/\sigma^2$. Take the transform of both sides, and find a first-order equation for $\tilde{f}(\omega)$. (c) Solve it with $\tilde{f}(0) = \sigma\sqrt{2\pi}$, and compare with @eq:ftr-gaussian.
:::

## The rules

::: exercise exr:ftr-rules-practice {level=1 kind=computation}
The pulse $g(t) = e^{-t^2/2}$, with $t$ in seconds, has the transform $\tilde{g}(\omega) = \sqrt{2\pi}\,e^{-\omega^2/2}$. Use the rules of @sec:ftr-rules to find the transforms of (a) $g(t - 3)$, (b) $g(2t)$, (c) $g(t)\cos 10t$ and (d) $t\,g(t)$.
:::

::: exercise exr:ftr-mains-filter {level=2 kind=data}
A digital voltmeter takes the mean of its input over $\tau = \qty{20}{ms}$, one period of the mains. @fig:ftr-exr-filter shows the size $|\tilde{g}|$ of the factor that this mean puts on each frequency. (a) Read from the figure the frequencies that the meter removes. (b) Compute the factor at \qty{5}{Hz}, \qty{10}{Hz} and \qty{25}{Hz} with @ex:ftr-running-mean, and check your values on the figure. (c) Why does a meter in a country with mains at \qty{60}{Hz} average over a different time, and over what time?
:::

::: figure fig:ftr-exr-filter {fig=f4-03-exr-filter width=0.8}
The meter of @exr:ftr-mains-filter. The size $|\operatorname{sinc}(\pi\nu\tau)|$ of the factor of a mean over $\tau = \qty{20}{ms}$ against the frequency $\nu$ from $0$ to \qty{200}{Hz} (ink), with a grid every \qty{10}{Hz} and every $0.1$ of the height.
:::

::: exercise exr:ftr-main-lobe {level=2 kind=computation}
(a) Show with @eq:ftr-parseval that the fraction of the energy of a rectangle that lies in the central lobe of its spectrum, $|\omega| < 2\pi/\tau$, is $(2/\pi)\int_0^\pi(\sin x/x)^2\,\mathrm{d}x$, whatever $\tau$. (b) Compute it with Simpson's rule on six strips, and compare with the value $0.902823$ of a fine sum. (c) A decaying exponential has the same fraction of its energy within $|\omega - \omega_0| < a\gamma$ for what $a$? @fig:ftr-exr-main-lobe shows the integrand.
:::

::: figure fig:ftr-exr-main-lobe {fig=f4-03-exr-main-lobe width=0.8}
The integrand of @exr:ftr-main-lobe. $\operatorname{sinc}^2x$ against $x/\pi$ from $0$ to $3$ (ink), with the central lobe $0 < x < \pi$ shaded and the seven points of Simpson's rule on six strips (dots). The side lobes, beyond $x = \pi$, peak at $0.047$ and $0.016$.
:::

::: exercise exr:ftr-two-pulses {level=2 kind=data}
Two equal pulses of light, one delayed by $t_0$ after the other, enter a spectrometer. @fig:ftr-exr-two-pulses shows the spectrum that it records, against the offset $\nu - \nu_0$ from the carrier. (a) Use @eq:ftr-shift to show that the pair has the energy spectrum $4\cos^2(\omega t_0/2)$ times that of one pulse. (b) Read the spacing of the fringes, and find $t_0$. (c) Read the full width at half maximum of the envelope, and find the full width at half maximum of the intensity of each pulse, if the pulses are Gaussian and limited by their transform.
:::

::: figure fig:ftr-exr-two-pulses {fig=f4-03-exr-two-pulses width=1}
The spectrometer of @exr:ftr-two-pulses. The energy spectrum of the pair of pulses (accent), divided by four times the peak of one pulse, and four times the spectrum of one pulse on the same scale, the envelope of the fringes (dashed), against the offset $\nu - \nu_0$ from \qty{-4}{THz} to \qty{4}{THz}, with a grid every \qty{0.5}{THz} and every $0.1$ of the height.
:::

## Widths

::: exercise exr:ftr-width-estimate {level=1 kind=estimation}
Use the width rule @eq:ftr-width-rule to find the smallest rms bandwidth, in \unit{rad/s} and in \unit{Hz}, of (a) a pulse of a fast link with $\Delta t = \qty{1}{ns}$, (b) a pulse of a medical ultrasound probe with $\Delta t = \qty{0.5}{\mu s}$. (c) The probe works near \qty{5}{MHz}. Is the band of (b) small or large next to that?
:::

::: exercise exr:ftr-triangle-width {level=2 kind=derivation}
The triangle $f(t) = 1 - |t|/a$ for $|t| < a$, zero outside, is the shape of @fig:ftr-convolution. (a) Compute $\Delta t$ from @eq:ftr-rms-widths. (b) Compute $\Delta\omega$ from @eq:ftr-width-from-derivative. (c) Show that $\Delta t\,\Delta\omega = \sqrt{3/10}$ for every $a$, and compare with the Gaussian. @fig:ftr-exr-triangle shows the triangle and its derivative.
:::

::: figure fig:ftr-exr-triangle {fig=f4-03-exr-triangle width=1}
The triangle of @exr:ftr-triangle-width. (a) $f(t) = 1 - |t|/a$ against $t/a$ (ink). (b) Its derivative $af'$ (accent), $+1$ for $-a < t < 0$ and $-1$ for $0 < t < a$, which jumps at $-a$, $0$ and $a$.
:::

::: exercise exr:ftr-wave-packet {level=3 kind=derivation}
A particle on a line is in the state $\psi(x) = e^{-x^2/4s^2}e^{ik_0 x}$. (a) Show that $|\psi|^2$ has the rms width $\Delta x = s$. (b) Find $\tilde{\psi}(k)$ with the rules of @sec:ftr-rules, and show that $\Delta k = 1/(2s)$. (c) With $p = \hbar k$, find $\Delta p$, and the spread of the speed of an electron held in a packet with $s = \qty{0.10}{nm}$, about the size of an atom. @fig:ftr-exr-wave-packet draws the packet.
:::

::: figure fig:ftr-exr-wave-packet {fig=f4-03-exr-wave-packet width=1}
The packet of @exr:ftr-wave-packet, drawn with $k_0 s = 8$. (a) The real part of $\psi$ (ink) and its envelope $\pm e^{-x^2/4s^2}$ (dashed), against $x/s$. (b) $|\tilde{\psi}|^2$, divided by its peak, against $(k - k_0)s$ (accent), with the rms width $\Delta k\,s = 1/2$ marked on each side of the centre (dots, at $e^{-1/2} = 0.607$).
:::
