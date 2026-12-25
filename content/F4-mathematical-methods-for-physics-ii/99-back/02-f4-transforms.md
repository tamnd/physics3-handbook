---
title: Tables of transforms
---

This page collects the transforms of Chapters 3 to 5 in one place, with the rules that turn a problem about a signal into algebra. The last column names the equation or section where the book finds each line, so you can go back to the reason when you need it. Books put the factor $2\pi$ and the sign in the exponent in different places. Check the convention of another table before you take a line from it.

## The Fourier transform

This book writes the transform and its inverse as
$$ \tilde{f}(\omega) = \int_{-\infty}^{\infty} f(t)\,e^{-i\omega t}\,\mathrm{d}t , \qquad f(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty}\tilde{f}(\omega)\,e^{i\omega t}\,\mathrm{d}\omega , $$
as in @eq:ftr-transform and @eq:ftr-inverse. The same pair works in space, with $x$ in place of $t$ and $q$ in place of $\omega$.

| $f(t)$ | $\tilde{f}(\omega)$ | Where |
| --- | --- | --- |
| $\delta(t)$ | $1$ | @eq:dlt-flat |
| $1$ | $2\pi\,\delta(\omega)$ | @sec:dlt-fourier |
| $e^{i\omega_0 t}$ | $2\pi\,\delta(\omega - \omega_0)$ | @sec:dlt-fourier |
| $\cos\omega_0 t$ | $\pi\,\delta(\omega - \omega_0) + \pi\,\delta(\omega + \omega_0)$ | @eq:dlt-cosine |
| $1$ for $\lvert t\rvert < \tau/2$, $0$ outside | $\tau\operatorname{sinc}(\omega\tau/2)$, with $\operatorname{sinc}x = \sin x/x$ | @eq:ftr-rect |
| $e^{-t^2/2\sigma^2}$ | $\sigma\sqrt{2\pi}\,e^{-\sigma^2\omega^2/2}$ | @eq:ftr-gaussian |
| $e^{-\gamma t}e^{i\omega_0 t}$ for $t \ge 0$, $0$ before | $1/\bigl(\gamma + i(\omega - \omega_0)\bigr)$ | @eq:ftr-decay |
| $\sum_n\delta(t - nT_\mathrm{s})$ | $\omega_\mathrm{s}\sum_m\delta(\omega - m\omega_\mathrm{s})$, with $\omega_\mathrm{s} = 2\pi/T_\mathrm{s}$ | @eq:dlt-comb-transform |

| Signal | Transform | Where |
| --- | --- | --- |
| $a f + b g$ | $a\tilde{f} + b\tilde{g}$ | @sec:ftr-rules |
| $f(t - t_0)$ | $e^{-i\omega t_0}\,\tilde{f}(\omega)$ | @eq:ftr-shift |
| $f(t)\cos\omega_0 t$ | $\tfrac{1}{2}\tilde{f}(\omega - \omega_0) + \tfrac{1}{2}\tilde{f}(\omega + \omega_0)$ | @eq:ftr-modulation |
| $f(at)$, with $a > 0$ | $\tilde{f}(\omega/a)/a$ | @eq:ftr-scaling |
| $f^{(n)}(t)$ | $(i\omega)^n\,\tilde{f}(\omega)$ | @eq:ftr-derivative |
| $(f * g)(t) = \int f(t')\,g(t - t')\,\mathrm{d}t'$ | $\tilde{f}(\omega)\,\tilde{g}(\omega)$ | @eq:ftr-convolution-rule |
| a real $f$ | $\tilde{f}(-\omega) = \overline{\tilde{f}(\omega)}$ | @eq:ftr-real |

Four facts go with the tables.

- The energy is the same in the time and in the frequency: $\int\lvert f\rvert^2\,\mathrm{d}t = (1/2\pi)\int\lvert\tilde{f}\rvert^2\,\mathrm{d}\omega$ (@eq:ftr-parseval).
- A short pulse has a wide spectrum. The rms widths obey $\Delta t\,\Delta\omega \ge \tfrac{1}{2}$, with equality for the Gaussian (@eq:ftr-width-rule). For a Gaussian the full widths at half maximum give $\Delta t_{1/2}\,\Delta\nu_{1/2} = 0.441$ (@eq:ftr-fwhm-product).
- Far from a screen, the amplitude of the light is the transform of what the screen lets through, $\tilde{a}(k\sin\theta)$ (@eq:ftr-fraunhofer). A slit of width $d$ gives $I_0\operatorname{sinc}^2(\pi d\sin\theta/\lambda)$ (@eq:ftr-slit). A round opening of diameter $D$ gives the Airy pattern $I_0\bigl(2J_1(v)/v\bigr)^2$ with $v = \pi D\sin\theta/\lambda$, and its first dark ring at $\sin\theta_1 = 1.22\,\lambda/D$ (@eq:bsl-airy, @eq:bsl-rayleigh).
- Samples every $T_\mathrm{s}$ hold the whole signal when its spectrum is zero for $\lvert\omega\rvert \ge \omega_\mathrm{max}$ and $\omega_\mathrm{s} > 2\omega_\mathrm{max}$ (@sec:ftr-sampling).

## The Laplace transform

The Laplace transform starts at $0^-$, an instant before $t = 0$, so a kick at $t = 0$ counts (@eq:lpl-definition):
$$ F(s) = \int_{0^-}^{\infty} f(t)\,e^{-st}\,\mathrm{d}t . $$
For a signal that is zero before $t = 0$, $F(i\omega) = \tilde{f}(\omega)$, as long as the imaginary axis lies inside the half plane where $F$ exists (@sec:lpl-transform).

| $f(t)$ for $t > 0$ | $F(s)$ | Exists for | Where |
| --- | --- | --- | --- |
| $\delta(t)$ | $1$ | all $s$ | @sec:lpl-transform |
| $\delta(t - d)$, with $d > 0$ | $e^{-sd}$ | all $s$ | @sec:lpl-shifts |
| $1$ | $1/s$ | $\operatorname{Re}s > 0$ | @eq:lpl-exp |
| $t^n$ | $n!/s^{n + 1}$ | $\operatorname{Re}s > 0$ | @eq:lpl-power |
| $e^{-at}$ | $1/(s + a)$ | $\operatorname{Re}s > -a$ | @eq:lpl-exp |
| $t\,e^{-at}$ | $1/(s + a)^2$ | $\operatorname{Re}s > -a$ | @eq:lpl-times-t |
| $\cos\omega t$ | $s/(s^2 + \omega^2)$ | $\operatorname{Re}s > 0$ | @eq:lpl-trig |
| $\sin\omega t$ | $\omega/(s^2 + \omega^2)$ | $\operatorname{Re}s > 0$ | @eq:lpl-trig |
| $e^{-at}\cos\omega t$ | $(s + a)/\bigl((s + a)^2 + \omega^2\bigr)$ | $\operatorname{Re}s > -a$ | @eq:lpl-s-shift |
| $e^{-at}\sin\omega t$ | $\omega/\bigl((s + a)^2 + \omega^2\bigr)$ | $\operatorname{Re}s > -a$ | @eq:lpl-s-shift |

| Signal | Transform | Where |
| --- | --- | --- |
| $e^{-at}f(t)$ | $F(s + a)$ | @eq:lpl-s-shift |
| $f(t - d)\,\Theta(t - d)$, with $d \ge 0$ | $e^{-sd}\,F(s)$ | @eq:lpl-t-shift |
| $t\,f(t)$ | $-F'(s)$ | @eq:lpl-times-t |
| $f'(t)$ | $s\,F(s) - f(0^-)$ | @eq:lpl-derivative |
| $f''(t)$ | $s^2F(s) - s\,f(0^-) - f'(0^-)$ | @eq:lpl-second |
| $(h * x)(t) = \int_0^t h(t - u)\,x(u)\,\mathrm{d}u$ | $H(s)\,X(s)$ | @eq:lpl-convolution |

Four facts go with these tables too.

- A system at rest with input $X$ gives the output $Y = H(s)\,X(s)$. The transfer function $H$ is the transform of the impulse response $h$ (@eq:lpl-h).
- A fraction with simple poles $p_k$ splits as $\sum A_k/(s - p_k)$, with $A_k = P(p_k)/Q'(p_k)$ by the cover-up rule, so each pole gives a mode $A_k e^{p_k t}$ (@eq:lpl-fractions, @eq:lpl-cover-up).
- The final value is $\lim_{s \to 0} s\,Y(s)$, but only if all the poles of $sY$ lie in the left half plane. The value at $t = 0^+$, an instant after the start, is $\lim_{s \to \infty} s\,Y(s)$ (@eq:lpl-final-value).
- In a circuit at rest a resistor, a coil and a capacitor have the impedances $R$, $sL$ and $1/(sC)$, and they combine like resistances (@eq:lpl-impedance).
