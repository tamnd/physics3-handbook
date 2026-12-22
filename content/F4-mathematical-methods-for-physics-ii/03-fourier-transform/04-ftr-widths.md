---
title: Width and bandwidth
---

How short can a pulse be when its spectrum has a given width? Every pulse of @sec:ftr-pulses showed the same trade: the shorter the pulse, the wider its spectrum. To put a number on the trade, we need a measure of width that works for every shape. With it, the product of the two widths is never smaller than one half. Then we find the band that a laser needs to make a pulse of ten femtoseconds.

## Root-mean-square widths

Where is a pulse, and how long does it last? A pulse spreads its energy $|f|^2$ over the time. Treat $|f|^2/\int|f|^2\,\mathrm{d}t$ as a distribution, as F2 treats a spread of measurements. Its mean $\bar{t}$ is the centre of the pulse, and its root-mean-square spread is the width of the pulse. The energy spectrum gives the width $\Delta\omega$ of the spectrum in the same way, with $\bar{\omega}$ its centre:
$$ \Delta t^2 = \frac{\int(t - \bar{t})^2|f(t)|^2\,\mathrm{d}t}{\int|f(t)|^2\,\mathrm{d}t} , \qquad \Delta\omega^2 = \frac{\int(\omega - \bar{\omega})^2|\tilde{f}(\omega)|^2\,\mathrm{d}\omega}{\int|\tilde{f}(\omega)|^2\,\mathrm{d}\omega} . $$ {#eq:ftr-rms-widths}
For a real pulse $|\tilde{f}|$ is even, by @eq:ftr-real, so $\bar{\omega} = 0$.

For the Gaussian $e^{-t^2/2\sigma^2}$, the energy $|f|^2 = e^{-t^2/\sigma^2}$ is a Gaussian distribution with the spread $\sigma/\sqrt{2}$, and $|\tilde{f}|^2 \propto e^{-\sigma^2\omega^2}$ by @eq:ftr-gaussian, with the spread $1/(\sigma\sqrt{2})$:
$$ \Delta t = \frac{\sigma}{\sqrt{2}} , \qquad \Delta\omega = \frac{1}{\sigma\sqrt{2}} , \qquad \Delta t\,\Delta\omega = \frac{1}{2} . $$ {#eq:ftr-gaussian-widths}
The product does not depend on $\sigma$ (@fig:ftr-gauss-widths).

::: figure fig:ftr-gauss-widths {fig=f4-03-gauss-widths width=1 interactive=width}
Three Gaussian pulses and their spectra. (a) The pulses $e^{-t^2/2\sigma^2}$ with $\sigma = 0.5$ (accent), $1$ (ink) and $2$ (dashed), in units of a time $t_1$, against $t/t_1$. (b) Their transforms divided by $\sqrt{2\pi}\,t_1$, against $\omega t_1$: the shortest pulse has the lowest and widest spectrum. The bars below each curve mark $\pm\Delta t$ and $\pm\Delta\omega$: $\Delta t = 0.354$, $0.707$ and $1.414$, and $\Delta\omega = 1.414$, $0.707$ and $0.354$, so the product is $0.5$ for each. In the moving figure, the slider sets $\sigma$ of the accent pulse: as it narrows, its spectrum widens, and $\Delta t\,\Delta\omega$ stays $0.5$.
:::

## The width rule

Can some shape beat the Gaussian? To answer, we first find the width of the spectrum from the pulse itself. The derivative rule @eq:ftr-derivative and Parseval's identity @eq:ftr-parseval give it, for a pulse centred on $t = 0$ whose spectrum is centred on $\omega = 0$. The transform of $f'$ is $i\omega\tilde{f}$, so
$$ \int\omega^2|\tilde{f}|^2\,\mathrm{d}\omega = 2\pi\int|f'(t)|^2\,\mathrm{d}t , \qquad \Delta\omega^2 = \frac{\int|f'|^2\,\mathrm{d}t}{\int|f|^2\,\mathrm{d}t} . $$ {#eq:ftr-width-from-derivative}
So a pulse that changes fast has a wide spectrum. Now take a real $f$, and write $E = \int f^2\,\mathrm{d}t$. Integrate by parts, with $f^2$ going to zero faster than $1/t$ at both ends:
$$ \int t\,f f'\,\mathrm{d}t = \frac{1}{2}\int t\,\frac{\mathrm{d}(f^2)}{\mathrm{d}t}\,\mathrm{d}t = -\frac{1}{2}\int f^2\,\mathrm{d}t = -\frac{E}{2} . $$
The Cauchy-Schwarz inequality for integrals (math3:N7) says that $\bigl(\int gh\,\mathrm{d}t\bigr)^2 \le \int g^2\,\mathrm{d}t\int h^2\,\mathrm{d}t$. With $g = tf$ and $h = f'$,
$$ \frac{E^2}{4} \le \int t^2 f^2\,\mathrm{d}t \int f'^2\,\mathrm{d}t = E\,\Delta t^2 \times E\,\Delta\omega^2 , $$
so that
$$ \Delta t\,\Delta\omega \ge \frac{1}{2} . $$ {#eq:ftr-width-rule}
This is the width rule. The proof for a complex $f$, with any centres, runs the same way (math3:N8). The Cauchy-Schwarz inequality is an equality only when $h$ is a multiple of $g$, so only when $f' = -ctf$ for a constant $c > 0$. The solution is the Gaussian $e^{-ct^2/2}$. The Gaussian is the one shape with the smallest product. Every other pulse pays more bandwidth for the same length.

The **time-bandwidth product** $\Delta t\,\Delta\omega$ is a number that belongs to the shape of a pulse and not to its length. Stretching the pulse in time changes the two widths by inverse factors, by @eq:ftr-scaling. @fig:ftr-width-products compares four shapes with the same $\Delta t$. The triangle has the product $\sqrt{3/10} = 0.548$ (@exr:ftr-triangle-width), the cosine-squared pulse $0.513$, and the two-sided exponential $e^{-|t|/\tau}$ has $1/\sqrt{2} = 0.707$, because its sharp peak needs high frequencies. The rectangle has no finite product. Its spectrum falls only as $1/\omega$, so $\omega^2|\tilde{f}|^2$ does not fall at all and the integral for $\Delta\omega$ grows without bound. The width of a spectrum with long tails is better measured by the half maximum or by the first zero. Each such measure has its own constant in place of $1/2$.

::: figure fig:ftr-width-products {fig=f4-03-width-products width=1}
Four pulse shapes with the same width $\Delta t = 1$ in some unit of the time. (a) The Gaussian (ink), the cosine-squared pulse $\cos^2(\pi t/2a)$ on $|t| < a$ (accent), the triangle (dashed) and the two-sided exponential (dotted), each with the height $1$. (b) Their energy spectra $|\tilde{f}|^2$, each divided by its value at $0$, against $\omega$ in the inverse unit: the exponential has the sharpest peak and the longest tails, and the Gaussian has the smallest spread. (c) The products $\Delta t\,\Delta\omega$ as bars, each with its name above it and its value, $0.500$, $0.513$, $0.548$ or $0.707$, at its end, and the bound $1/2$ (dashed).
:::

## The bandwidth of a short pulse

The width rule is a rule of engineering. A pulse of the length $\Delta t$ needs a band of at least $1/(2\Delta t)$ in the angular frequency. It does not matter what makes it: a laser, an amplifier or a radio transmitter. Lasers and their data sheets give the full widths at half maximum of the intensity in time and of the spectrum in the ordinary frequency. For a Gaussian pulse the half maximum of $|f|^2 = e^{-t^2/\sigma^2}$ is at $t = \pm\sigma\sqrt{\ln 2}$, and that of $|\tilde{f}|^2 \propto e^{-\sigma^2\omega^2}$ at $\omega = \pm\sqrt{\ln 2}/\sigma$. The product of the two full widths, in the time and in $\nu = \omega/2\pi$, is
$$ \Delta t_{1/2}\,\Delta\nu_{1/2} = 2\sigma\sqrt{\ln 2} \times \frac{2\sqrt{\ln 2}}{2\pi\sigma} = \frac{2\ln 2}{\pi} = 0.441 . $$ {#eq:ftr-fwhm-product}
A pulse whose product reaches this value is called limited by its transform: no shorter pulse fits in its spectrum.

::: example ex:ftr-laser-pulse (The bandwidth of a laser pulse of 10 fs)
A titanium-sapphire laser makes Gaussian pulses whose intensity has the full width \qty{10}{fs} at half maximum, at the central wavelength \qty{800}{nm}. Find the smallest full width of the spectrum in frequency and in wavelength, and compare it with the central frequency.

*Estimate.* The bandwidth is about $1/\qty{10}{fs} = \qty{1e14}{Hz}$, reduced by the factor $0.44$: some \qty{40}{THz}. The light oscillates at $\const{c}/\lambda$, near \qty{375}{THz}, so the band is about a tenth of the carrier.

*Solution.* By @eq:ftr-fwhm-product,
$$ \Delta\nu_{1/2} = \frac{0.441271}{\qty{10e-15}{s}} = \qty{44.13}{THz} . $$
The central frequency is $\nu_0 = \const{c}/\lambda = \qty{374.74}{THz}$, so the band is $11.8\,\%$ of it. In wavelength,
$$ \Delta\lambda_{1/2} \approx \frac{\lambda^2\,\Delta\nu_{1/2}}{\const{c}} = \frac{(\qty{800e-9}{m})^2 \times \qty{44.13e12}{Hz}}{\qty{2.998e8}{m/s}} = \qty{94.2}{nm} . $$
The pulse spans the colours from the red to the near infrared. In the rms widths of @eq:ftr-rms-widths, $\sigma = \qty{10}{fs}/(2\sqrt{\ln 2}) = \qty{6.006}{fs}$, $\Delta t = \sigma/\sqrt{2} = \qty{4.247}{fs}$, and $\Delta\omega = 1/(2\Delta t) = \qty{1.177e14}{rad/s}$.

*Check.* The pulse holds $\nu_0 \times \qty{10}{fs} = 3.7$ periods of the light within its half maximum. A pulse of a few periods must hold a wide spread of colours. A band of $11.8\,\%$ is about $1/3.7$ of the carrier, reduced by the factor $0.441$.
:::

::: figure fig:ftr-laser-pulse {fig=f4-03-laser-pulse width=1}
The pulse of @ex:ftr-laser-pulse. (a) The electric field of a Gaussian pulse with the full width \qty{10}{fs} of its intensity at the wavelength \qty{800}{nm}, divided by its peak (accent), and its envelope (dashed), against the time from \qty{-20}{fs} to \qty{20}{fs}. (b) Its spectrum $|\tilde{f}|^2$ divided by its peak against the wavelength from \qty{650}{nm} to \qty{1000}{nm}; the half maximum lies at \qty{756}{nm} and \qty{850}{nm} (dots).
:::

## Looking ahead to quantum mechanics

The same rule has a famous form in quantum mechanics. In space it holds for a function $f(x)$ and its transform $\tilde{f}(k)$: $\Delta x\,\Delta k \ge 1/2$. Quantum mechanics writes the state of a particle on a line as a wave $\psi(x)$, whose transform $\tilde{\psi}(k)$ gives the spread of its wave numbers. It ties the momentum to the wave number by $p = \hbar k$. The rule becomes Heisenberg's relation $\Delta x\,\Delta p \ge \hbar/2$, which Q2 derives and uses. The physics of the relation is the trade of this section: a short wave train must be built from many wave numbers. The sign convention of Q2 in time differs from that of this book, as @sec:ftr-series-to-transform explains. The widths come from $|\tilde{f}|^2$, so they are the same in both.

::: check chk:ftr-widths
1. A Gaussian pulse has $\Delta t = \qty{2.0}{ps}$. What is the smallest $\Delta\omega$ that it can have, and does it reach it?
2. A pulse has $\Delta t = \qty{1.0}{ms}$ and $\Delta\omega = \qty{300}{rad/s}$. Is that possible?
3. Why does a rectangle have no finite rms bandwidth?
4. A Gaussian laser pulse has a spectrum \qty{10}{THz} wide at half maximum. What is the shortest full width at half maximum of its intensity?
:::
