---
title: Solutions
---

## Check yourself

::: answer chk:ftr-ready
1. $\cos\omega_0 t = \tfrac{1}{2}e^{i\omega_0 t} + \tfrac{1}{2}e^{-i\omega_0 t}$.
2. $\bigl(e^{-i\omega a} - e^{i\omega a}\bigr)/(-i\omega) = 2\sin(\omega a)/\omega$.
3. At the multiples of $1/\qty{4.0}{ms} = \qty{250}{Hz}$, so the lines stand \qty{250}{Hz} apart. A square wave with equal high and low halves has only the odd harmonics, \qty{250}{Hz}, \qty{750}{Hz}, \qty{1250}{Hz} and so on.
4. $1/(\gamma + i\omega)$.
5. $\pi e^{-2} = 0.425168$.
:::

::: answer chk:ftr-series-to-transform
1. At the multiples of \qty{500}{Hz}; with the period \qty{20}{ms}, at the multiples of \qty{50}{Hz}.
2. By @ex:ftr-pulse-train, $c_n = \tfrac{1}{3}\sin(n\pi/3)/(n\pi/3)$, which is zero for $n = \pm 3$, $\pm 6$ and every other nonzero multiple of $3$.
3. By @eq:ftr-real it is the complex conjugate: $2/(1 - i) = 1 + i$, where $2/(1 + i) = 1 - i$ at \qty{1}{rad/s}.
4. $\tilde{g}(\nu)$ is the transform of this book at $\omega = 2\pi\nu$, so $\tilde{f}(\omega) = \tilde{g}(\omega/2\pi)$.
:::

::: answer chk:ftr-pulses
1. $\tilde{f}(0) = \qty{2.0}{V} \times \qty{0.50}{ms} = \qty{1.0e-3}{V s}$, and the first zero is at $1/\tau = \qty{2.0}{kHz}$.
2. The widths go as $1/\sigma$: about \qty{1e9}{rad/s} and \qty{2.5e8}{rad/s}. The pulse of \qty{1}{ns} has the spectrum four times as wide.
3. $1/(\gamma + i\gamma) = (1 - i)/(2\gamma)$, of the size $1/(\gamma\sqrt{2})$.
4. $1/\qty{3.2}{ns} = \qty{3.125e8}{rad/s}$, and in the frequency $\qty{3.125e8}{s^{-1}}/2\pi = \qty{49.7}{MHz}$.
:::

::: answer chk:ftr-rules
1. $e^{-i\omega\times\qty{2}{ms}}\,\tilde{f}(\omega)$; and $\tfrac{1}{2}\tilde{f}(\omega/2)$ for the pulse played twice as fast, $f(2t)$.
2. $(i\omega)^2\tilde{f} = -\omega^2\tilde{f}$.
3. The triangle has the base \qty{2}{ms}. Its transform is the square of the sinc of the rectangle, first zero at \qty{1}{kHz}.
4. $2\pi \times \qty{2.0e-3}{V^2 s} = \qty{1.26e-2}{V^2 s}$, by @eq:ftr-parseval, with $\omega$ in \unit{rad/s}.
:::

::: answer chk:ftr-widths
1. $\Delta\omega \ge 1/(2\Delta t) = \qty{2.5e11}{rad/s}$, and a Gaussian reaches the bound.
2. No: the product is $0.3$, below the bound $0.5$.
3. Its spectrum falls only as $1/\omega$, so $\omega^2|\tilde{f}|^2$ does not fall at large $\omega$, and the integral that defines $\Delta\omega$ grows without bound.
4. By @eq:ftr-fwhm-product, $0.441/\qty{10}{THz} = \qty{44.1}{fs}$.
:::

## Exercises

::: answer exr:ftr-predict-check
(a) $\tilde{f}(\omega) = \tfrac{\tau}{2}\operatorname{sinc}\bigl((\omega - \omega_0)\tau/2\bigr) + \tfrac{\tau}{2}\operatorname{sinc}\bigl((\omega + \omega_0)\tau/2\bigr)$. (b) At \qty{0.5}{kHz} and \qty{1.5}{kHz} for the burst of \qty{2.0}{ms}; at \qty{0.95}{kHz} and \qty{1.05}{kHz} for the burst of \qty{20}{ms}. (c) The short burst, ten times wider.
:::

::: solution exr:ftr-predict-check
(a) The burst is the rectangle of the length $\tau$ times $\cos\omega_0 t$. By @eq:ftr-modulation its transform is half the transform @eq:ftr-rect of the rectangle moved to $+\omega_0$, plus half of it moved to $-\omega_0$:
$$ \tilde{f}(\omega) = \frac{\tau}{2}\operatorname{sinc}\frac{(\omega - \omega_0)\tau}{2} + \frac{\tau}{2}\operatorname{sinc}\frac{(\omega + \omega_0)\tau}{2} . $$

(b) Near $+\omega_0$ the first term dominates. Its first zeros are at $(\omega - \omega_0)\tau/2 = \pm\pi$, so at the frequencies $\nu_0 \pm 1/\tau$. For $\tau = \qty{2.0}{ms}$ that is $\qty{1.0}{kHz} \pm \qty{0.5}{kHz}$, so \qty{0.5}{kHz} and \qty{1.5}{kHz}; for $\tau = \qty{20}{ms}$, $\qty{1.0}{kHz} \pm \qty{0.05}{kHz}$, so \qty{0.95}{kHz} and \qty{1.05}{kHz}. Each burst holds a whole number of periods, $2\nu_0\tau$ is a whole number, and the second term is zero at the same points, so these are exact zeros of the sum.

(c) Neither burst holds only \qty{1.0}{kHz}: switching a tone on and off spreads it over a band. The central lobe of the short burst is \qty{1.0}{kHz} wide and that of the long one \qty{0.1}{kHz}: the burst ten times shorter has the band ten times wider. Only a tone that lasts forever has a single frequency.
:::

::: answer exr:ftr-train-lines
(a) \qty{100}{kHz}, $c_0 = \qty{1.0}{V}$ and $|c_1| = \qty{0.935}{V}$. (b) The lines at the nonzero multiples of \qty{500}{kHz}. (c) \qty{50}{kHz} and $c_0 = \qty{0.50}{V}$.
:::

::: solution exr:ftr-train-lines
(a) The lines stand at the multiples of $1/T = 1/\qty{10}{\mu s} = \qty{100}{kHz}$. As in @ex:ftr-pulse-train, with the height $\qty{5.0}{V}$ and $\tau/T = 0.2$,
$$ c_n = \qty{5.0}{V} \times 0.2 \times \frac{\sin(0.2n\pi)}{0.2n\pi} , $$
so $c_0 = \qty{1.0}{V}$, the mean of the signal, and $c_1 = \qty{1.0}{V} \times \sin(\pi/5)/(\pi/5) = \qty{1.0}{V} \times 0.935489 = \qty{0.935}{V}$.

(b) $c_n = 0$ when $0.2n\pi$ is a nonzero multiple of $\pi$, so for $n = 5$, $10$ and so on: the lines at \qty{500}{kHz}, \qty{1}{MHz}, \qty{1.5}{MHz} and the further multiples of \qty{500}{kHz}, the frequencies of which a whole number of periods fits in the pulse.

(c) With $T = \qty{20}{\mu s}$ the lines come \qty{50}{kHz} apart, and the mean halves to $c_0 = \qty{0.50}{V}$. $Tc_n$ at each frequency stays as it was, by @eq:ftr-lines.
:::

::: answer exr:ftr-two-sided
(a) $\tilde{f}(\omega) = 2\tau/(1 + \omega^2\tau^2)$. (b) The inverse gives $e^{-|t|/\tau}$ back. (c) At $\omega = \pm 1/\tau$.
:::

::: solution exr:ftr-two-sided
(a) Split the integral at $0$:
$$ \tilde{f}(\omega) = \int_{-\infty}^{0} e^{t/\tau - i\omega t}\,\mathrm{d}t + \int_0^\infty e^{-t/\tau - i\omega t}\,\mathrm{d}t = \frac{1}{1/\tau - i\omega} + \frac{1}{1/\tau + i\omega} = \frac{2/\tau}{1/\tau^2 + \omega^2} = \frac{2\tau}{1 + \omega^2\tau^2} . $$
It is real and even, as the pulse is.

(b) The inverse @eq:ftr-inverse is $(1/2\pi)\int\tilde{f}\,e^{i\omega t}\,\mathrm{d}\omega$. The odd part $i\sin\omega t$ of the exponential gives zero, since $\tilde{f}$ is even. Write $\tilde{f} = (2/\tau)/(\omega^2 + a^2)$ with $a = 1/\tau$, and use @eq:ctr-cos-integral with $\omega$ in place of $x$ and $t$ in place of $k$:
$$ \frac{1}{2\pi}\,\frac{2}{\tau}\int_{-\infty}^{\infty}\frac{\cos\omega t}{\omega^2 + a^2}\,\mathrm{d}\omega = \frac{1}{\pi\tau}\,\frac{\pi}{a}\,e^{-|t|a} = e^{-|t|/\tau} . $$

(c) $\tilde{f}$ is half its peak $2\tau$ when $\omega^2\tau^2 = 1$, at $\omega = \pm 1/\tau$.
:::

::: answer exr:ftr-sinc-integral
$\int_{-\infty}^{\infty}\sin x/x\,\mathrm{d}x = \pi$.
:::

::: solution exr:ftr-sinc-integral
(a) The function $e^{iz}/z$ is analytic everywhere except at $0$, and the path goes round $0$ on the upper side, so $0$ lies outside the region it encloses. By Cauchy's theorem the closed integral is zero.

(b) On the large half circle $z = Re^{i\theta}$, $|e^{iz}| = e^{-R\sin\theta}$, $|1/z| = 1/R$ and $|\mathrm{d}z| = R\,\mathrm{d}\theta$. By Jordan's lemma @eq:ctr-jordan with $k = 1$, its part is at most $R \times (1/R) \times \pi/R = \pi/R$, which goes to zero.

(c) On the small half circle, $z = re^{i\theta}$ with $\theta$ from $\pi$ to $0$, and $e^{iz} \to 1$ as $r$ shrinks. The integral is $\int_\pi^0 (1/re^{i\theta})\,ire^{i\theta}\,\mathrm{d}\theta = i(0 - \pi) = -i\pi$.

(d) The two pieces of the real axis give, as $r$ shrinks and $R$ grows, $\int(\cos x + i\sin x)/x\,\mathrm{d}x$ over the axis without the point $0$. The cosine part is odd and its two pieces cancel. The sine part is $i\int\sin x/x\,\mathrm{d}x$. So $i\int\sin x/x\,\mathrm{d}x - i\pi + 0 = 0$, and $\int_{-\infty}^{\infty}\sin x/x\,\mathrm{d}x = \pi$.
:::

::: answer exr:ftr-doppler
(a) \qty{425}{m/s} and \qty{0.722}{GHz}. (b) \qty{1.70}{GHz}, 173 times the natural width of \qty{9.80}{MHz}. (c) The Gaussian of @fig:ftr-gauss-path, not the Lorentzian.
:::

::: solution exr:ftr-doppler
(a) The mass is $22.99 \times \qty{1.6605e-27}{kg} = \qty{3.818e-26}{kg}$, and
$$ \sqrt{\frac{k_\mathrm{B}T}{m}} = \sqrt{\frac{\qty{1.381e-23}{J/K} \times \qty{500}{K}}{\qty{3.818e-26}{kg}}} = \qty{425}{m/s} . $$
With $\nu_0 = \qty{5.0899e14}{Hz}$ from @ex:ftr-sodium, the rms shift is $\nu_0 v/\const{c} = \qty{5.0899e14}{Hz} \times \qty{425.2}{m/s}/\qty{2.998e8}{m/s} = \qty{0.722}{GHz}$.

(b) The full width is $2\sqrt{2\ln 2} = 2.354820$ times the rms value: $2.354820 \times \qty{0.722}{GHz} = \qty{1.70}{GHz}$. The natural width is \qty{9.80}{MHz}, so the Doppler width is $1.700/0.00980 = 173$ times larger. In a lamp the natural line is hidden; it shows only in atoms that are cooled or that move across the line of sight in a beam.

(c) The spread of the speeds is a Gaussian, so the line is a Gaussian, like the transform in panel (b) of @fig:ftr-gauss-path, with tails that fall much faster than those of the Lorentzian of @fig:ftr-exp-lorentz.
:::

::: hint exr:ftr-gauss-ode
In (a), the derivative of $e^{-i\omega t}$ with respect to $\omega$ is $-it\,e^{-i\omega t}$. In (b), the left side has the transform $i\omega\tilde{f}$ by @eq:ftr-derivative, and the right side $-(i/\sigma^2)\,\mathrm{d}\tilde{f}/\mathrm{d}\omega$ by (a).
:::

::: answer exr:ftr-gauss-ode
(b) $\mathrm{d}\tilde{f}/\mathrm{d}\omega = -\sigma^2\omega\tilde{f}$. (c) $\tilde{f} = \sigma\sqrt{2\pi}\,e^{-\sigma^2\omega^2/2}$, the same as @eq:ftr-gaussian.
:::

::: solution exr:ftr-gauss-ode
(a) Differentiate under the integral sign:
$$ \frac{\mathrm{d}\tilde{f}}{\mathrm{d}\omega} = \int f(t)\,(-it)\,e^{-i\omega t}\,\mathrm{d}t = -i\int t f(t)\,e^{-i\omega t}\,\mathrm{d}t , $$
so the transform of $tf$ is $\mathrm{d}\tilde{f}/\mathrm{d}\omega$ divided by $-i$, which is $i\,\mathrm{d}\tilde{f}/\mathrm{d}\omega$.

(b) The transform of $f' = -tf/\sigma^2$ is
$$ i\omega\tilde{f} = -\frac{i}{\sigma^2}\,\frac{\mathrm{d}\tilde{f}}{\mathrm{d}\omega} , \qquad \frac{\mathrm{d}\tilde{f}}{\mathrm{d}\omega} = -\sigma^2\omega\,\tilde{f} . $$

(c) The equation separates: $\mathrm{d}\tilde{f}/\tilde{f} = -\sigma^2\omega\,\mathrm{d}\omega$, so $\ln\tilde{f} = -\sigma^2\omega^2/2 + C$, and $\tilde{f} = \tilde{f}(0)\,e^{-\sigma^2\omega^2/2}$. The value $\tilde{f}(0) = \int e^{-t^2/2\sigma^2}\,\mathrm{d}t = \sigma\sqrt{2\pi}$ is the Gaussian integral, and the result is @eq:ftr-gaussian. The Gaussian keeps its shape because its equation $f' = -tf/\sigma^2$ has the same form after the transform: a derivative becomes a factor of the variable, and a factor of the variable becomes a derivative.
:::

::: answer exr:ftr-rules-practice
(a) $\sqrt{2\pi}\,e^{-\omega^2/2}e^{-3i\omega}$. (b) $\tfrac{1}{2}\sqrt{2\pi}\,e^{-\omega^2/8}$. (c) $\tfrac{1}{2}\sqrt{2\pi}\bigl(e^{-(\omega - 10)^2/2} + e^{-(\omega + 10)^2/2}\bigr)$. (d) $-i\omega\sqrt{2\pi}\,e^{-\omega^2/2}$.
:::

::: solution exr:ftr-rules-practice
(a) By the shift @eq:ftr-shift with $t_0 = 3$: $e^{-3i\omega}\tilde{g}(\omega)$. Its size is that of $\tilde{g}$, and its phase is $-3\omega$.

(b) By the scaling @eq:ftr-scaling with $a = 2$: $\tfrac{1}{2}\tilde{g}(\omega/2) = \tfrac{1}{2}\sqrt{2\pi}\,e^{-\omega^2/8}$, half as tall and twice as wide.

(c) By the modulation rule @eq:ftr-modulation with $\omega_0 = 10$: $\tfrac{1}{2}\tilde{g}(\omega - 10) + \tfrac{1}{2}\tilde{g}(\omega + 10)$, two bells of half the height at $\pm 10$.

(d) $tg = -g'$, since $g' = -tg$. By @eq:ftr-derivative its transform is $-i\omega\tilde{g} = -i\omega\sqrt{2\pi}\,e^{-\omega^2/2}$. The rule of @exr:ftr-gauss-ode gives the same: $i\,\mathrm{d}\tilde{g}/\mathrm{d}\omega = i(-\omega)\tilde{g}$.
:::

::: answer exr:ftr-mains-filter
(a) \qty{50}{Hz}, \qty{100}{Hz}, \qty{150}{Hz} and \qty{200}{Hz}, the multiples of \qty{50}{Hz}. (b) $0.983632$, $0.935489$ and $0.636620$. (c) It averages over $1/\qty{60}{Hz} = \qty{16.7}{ms}$, or over a time such as \qty{100}{ms} that holds a whole number of periods of both.
:::

::: solution exr:ftr-mains-filter
(a) The figure is zero at \qty{50}{Hz}, \qty{100}{Hz}, \qty{150}{Hz} and \qty{200}{Hz}. By @ex:ftr-running-mean the factor is $\operatorname{sinc}(\pi\nu\tau)$, zero when $\nu\tau$ is a nonzero whole number, so at the multiples of $1/\tau = \qty{50}{Hz}$: the mains and all its harmonics. A mean over one period of a sine is zero, and over one period of the mains each harmonic fits a whole number of times.

(b) With $\tau = \qty{0.020}{s}$, $\pi\nu\tau$ is $0.1\pi$, $0.2\pi$ and $0.5\pi$:
$$ \operatorname{sinc}(0.1\pi) = 0.983632 , \qquad \operatorname{sinc}(0.2\pi) = 0.935489 , \qquad \operatorname{sinc}(0.5\pi) = \frac{2}{\pi} = 0.636620 . $$
The figure shows $0.98$, $0.94$ and $0.64$ at these frequencies. A slow signal passes almost untouched, and the factor falls as the frequency nears that of the mains.

(c) A mean over \qty{20}{ms} holds $1.2$ periods of \qty{60}{Hz}, and the factor there is $|\operatorname{sinc}(1.2\pi)| = 0.156$, far from zero. A meter for \qty{60}{Hz} averages over \qty{16.7}{ms}, and a meter made for both averages over \qty{100}{ms}, which holds 5 periods of \qty{50}{Hz} and 6 of \qty{60}{Hz}.
:::

::: answer exr:ftr-main-lobe
(a) The fraction is $(2/\pi)\int_0^\pi(\sin x/x)^2\,\mathrm{d}x$. (b) $0.902711$, short of $0.902823$ by $1.1 \times 10^{-4}$. (c) $a = 6.50$.
:::

::: solution exr:ftr-main-lobe
(a) The energy is $\int|f|^2\,\mathrm{d}t = \tau$ for the rectangle of the height $1$. In the lobe, by @eq:ftr-parseval and @eq:ftr-rect, with $x = \omega\tau/2$ and $\mathrm{d}\omega = 2\,\mathrm{d}x/\tau$,
$$ \frac{1}{2\pi}\int_{-2\pi/\tau}^{2\pi/\tau}\tau^2\operatorname{sinc}^2\frac{\omega\tau}{2}\,\mathrm{d}\omega = \frac{\tau^2}{2\pi}\,\frac{2}{\tau}\int_{-\pi}^{\pi}\operatorname{sinc}^2x\,\mathrm{d}x = \frac{2\tau}{\pi}\int_0^\pi\operatorname{sinc}^2x\,\mathrm{d}x . $$
Divided by $\tau$, the fraction does not depend on $\tau$.

(b) With the step $h = \pi/6$, the values of $\operatorname{sinc}^2x$ at $x = 0$, $h$, $\ldots$, $6h$ are $1$, $0.911891$, $0.683918$, $0.405285$, $0.170979$, $0.036476$ and $0$. Simpson's rule gives
$$ \frac{h}{3}\bigl(1 + 4(0.911891 + 0.405285 + 0.036476) + 2(0.683918 + 0.170979) + 0\bigr) = \frac{\pi}{18} \times 8.124399 = 1.417975 , $$
and the fraction is $(2/\pi) \times 1.417975 = 0.902711$, within $1.1 \times 10^{-4}$ of the fine sum.

(c) By @ex:ftr-parseval the band $|\omega - \omega_0| < a\gamma$ holds the fraction $(2/\pi)\arctan a$ of the energy of the decay. Setting it to $0.902823$ gives $a = \tan(0.902823 \times \pi/2) = 6.50$. The Lorentzian needs a band of $\pm 6.5$ half widths for the share that the rectangle keeps in its first lobe.
:::

::: answer exr:ftr-two-pulses
(a) The pair has the transform $\tilde{f}(1 + e^{-i\omega t_0})$, and $|1 + e^{-i\omega t_0}|^2 = 4\cos^2(\omega t_0/2)$. (b) \qty{1.0}{THz}, so $t_0 = \qty{1.0}{ps}$. (c) The envelope is \qty{2.65}{THz} wide, so each pulse lasts \qty{0.166}{ps} at half maximum.
:::

::: solution exr:ftr-two-pulses
(a) The pair is $f(t) + f(t - t_0)$. By @eq:ftr-shift its transform is $\tilde{f}(\omega)(1 + e^{-i\omega t_0})$, and
$$ |1 + e^{-i\omega t_0}|^2 = (1 + \cos\omega t_0)^2 + \sin^2\omega t_0 = 2 + 2\cos\omega t_0 = 4\cos^2\frac{\omega t_0}{2} . $$
The energy spectrum of the pair is that of one pulse times fringes, which go from $0$ to $4$.

(b) The fringes have neighbouring peaks where $\omega t_0/2$ grows by $\pi$, so where $\nu = \omega/2\pi$ grows by $1/t_0$. The fringes touch the dashed envelope at $-2$, $-1$, $0$, $1$ and \qty{2}{THz}, and fall to zero halfway between, so their spacing is \qty{1.0}{THz} and $t_0 = 1/\qty{1.0}{THz} = \qty{1.0}{ps}$. Where the peaks fall depends on the phase $\omega_0 t_0$ of the carrier; their spacing does not.

(c) The dashed envelope falls to half its peak at about $\pm\qty{1.33}{THz}$, so its full width is $\Delta\nu_{1/2} = \qty{2.65}{THz}$. By @eq:ftr-fwhm-product, $\Delta t_{1/2} = 0.441/\qty{2.65e12}{Hz} = \qty{0.166}{ps}$. The delay is six times the length of a pulse, so the two pulses do not overlap.
:::

::: answer exr:ftr-width-estimate
(a) \qty{5e8}{rad/s}, or \qty{80}{MHz}. (b) \qty{1e6}{rad/s}, or \qty{159}{kHz}. (c) Small: about \qty{3}{\%} of \qty{5}{MHz}.
:::

::: solution exr:ftr-width-estimate
(a) By @eq:ftr-width-rule, $\Delta\omega \ge 1/(2\Delta t) = 1/(\qty{2e-9}{s}) = \qty{5e8}{rad/s}$, which is $\qty{5e8}{s^{-1}}/2\pi = \qty{79.6}{MHz}$ in the frequency. A link that sends a billion such pulses a second needs a band of that order.

(b) $\Delta\omega \ge 1/(\qty{1e-6}{s}) = \qty{1e6}{rad/s}$, or $\qty{1e6}{s^{-1}}/2\pi = \qty{159}{kHz}$.

(c) The band is $\qty{159}{kHz}/\qty{5}{MHz} = 0.032$ of the carrier. A pulse with $\Delta t = \qty{0.5}{\mu s}$ holds several periods of \qty{5}{MHz}. To see small details, a probe makes shorter pulses of a few periods, whose band is a large fraction of the carrier, as for the laser of @ex:ftr-laser-pulse.
:::

::: answer exr:ftr-triangle-width
(a) $\Delta t = a/\sqrt{10}$. (b) $\Delta\omega = \sqrt{3}/a$. (c) $\Delta t\,\Delta\omega = \sqrt{3/10} = 0.548$, larger than $0.5$.
:::

::: solution exr:ftr-triangle-width
(a) By symmetry $\bar{t} = 0$. With $u = |t|$ and both halves,
$$ \int f^2\,\mathrm{d}t = 2\int_0^a\Bigl(1 - \frac{u}{a}\Bigr)^2\mathrm{d}u = \frac{2a}{3} , \qquad \int t^2 f^2\,\mathrm{d}t = 2\int_0^a u^2\Bigl(1 - \frac{u}{a}\Bigr)^2\mathrm{d}u = 2a^3\Bigl(\frac{1}{3} - \frac{2}{4} + \frac{1}{5}\Bigr) = \frac{a^3}{15} . $$
So $\Delta t^2 = (a^3/15)/(2a/3) = a^2/10$, and $\Delta t = a/\sqrt{10} = 0.316228\,a$.

(b) The derivative is $\mp 1/a$ on the two sides and zero outside; $f$ is continuous, so @eq:ftr-width-from-derivative holds. $\int f'^2\,\mathrm{d}t = 2a/a^2 = 2/a$, and $\Delta\omega^2 = (2/a)/(2a/3) = 3/a^2$, so $\Delta\omega = \sqrt{3}/a$.

(c) $\Delta t\,\Delta\omega = \sqrt{3}/\sqrt{10} = \sqrt{0.3} = 0.547723$, for every $a$, since $a$ cancels. It is about $10\,\%$ above the bound $1/2$ that the Gaussian reaches: the corners of the triangle cost bandwidth.
:::

::: hint exr:ftr-wave-packet
In (a), compare $|\psi|^2 = e^{-x^2/2s^2}$ with $|f|^2$ of a Gaussian. In (b), $e^{-x^2/4s^2}$ is the Gaussian of @eq:ftr-gaussian with $\sigma^2 = 2s^2$, and the factor $e^{ik_0x}$ moves its transform to $k_0$, by the modulation rule.
:::

::: answer exr:ftr-wave-packet
(a) $\Delta x = s$. (b) $\tilde{\psi}(k) = 2s\sqrt{\pi}\,e^{-s^2(k - k_0)^2}$, and $\Delta k = 1/(2s)$. (c) $\Delta p = \hbar/(2s) = \qty{5.27e-25}{kg.m/s}$, and the spread of the speed is \qty{5.79e5}{m/s}.
:::

::: solution exr:ftr-wave-packet
(a) $|\psi|^2 = e^{-x^2/2s^2}$ is a Gaussian distribution with the rms spread $s$, so $\Delta x = s$.

(b) The envelope $e^{-x^2/4s^2}$ is $e^{-x^2/2\sigma^2}$ with $\sigma = s\sqrt{2}$, whose transform by @eq:ftr-gaussian, in $k$ in place of $\omega$, is $s\sqrt{2}\sqrt{2\pi}\,e^{-2s^2k^2/2} = 2s\sqrt{\pi}\,e^{-s^2k^2}$. The factor $e^{ik_0x}$ moves it to $k_0$:
$$ \tilde{\psi}(k) = 2s\sqrt{\pi}\,e^{-s^2(k - k_0)^2} . $$
Then $|\tilde{\psi}|^2 \propto e^{-2s^2(k - k_0)^2}$, a Gaussian with the variance $1/(4s^2)$, so $\Delta k = 1/(2s)$ and $\Delta x\,\Delta k = 1/2$: the packet reaches the bound.

(c) $\Delta p = \hbar\,\Delta k = \hbar/(2s) = \qty{1.0546e-34}{J.s}/(\qty{2.0e-10}{m}) = \qty{5.27e-25}{kg.m/s}$. Divided by the mass of the electron, \qty{9.109e-31}{kg}, the spread of the speed is \qty{5.79e5}{m/s}, about $0.2\,\%$ of the speed of light: an electron held in an atom moves fast because it is held.
:::
