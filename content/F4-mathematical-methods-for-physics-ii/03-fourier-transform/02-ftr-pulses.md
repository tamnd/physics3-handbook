---
title: Pulses and lines
---

Three shapes cover most of physics: the rectangle, the Gaussian and the decaying exponential. A switch makes a rectangle, and a laser makes a Gaussian bell. An excited atom sends out light that dies away as an exponential. The transform of a pulse, read as the amount and the phase of each frequency that the pulse holds, is its **pulse spectrum**. Each of the three spectra shows the same trade: the shorter the pulse, the wider its spectrum.

## The rectangle and the sinc

A rectangle of the height $1$ and the length $\tau$, centred on $t = 0$, has the transform found in @ex:ftr-pulse-train,
$$ \tilde{f}(\omega) = \frac{2\sin(\omega\tau/2)}{\omega} = \tau\,\operatorname{sinc}\frac{\omega\tau}{2} , \qquad \operatorname{sinc}x = \frac{\sin x}{x} . $$ {#eq:ftr-rect}
Some books write $\operatorname{sinc}x$ for $\sin(\pi x)/(\pi x)$; this book keeps the form without the $\pi$. At $\omega = 0$ the transform is $\tau$, the area of the pulse, since $e^{-i\omega t} = 1$ there. It falls to zero first at $\omega\tau/2 = \pi$, so at the frequency $1/\tau$, and is zero again at each whole multiple of $1/\tau$. Between the zeros it swings with lobes that fall off as $1/\omega$. The fall is slow because the rectangle jumps at its edges, and a jump needs high frequencies to build it. A smoother pulse has a spectrum that falls faster.

The central lobe, from $-2\pi/\tau$ to $2\pi/\tau$, has a width that is inversely proportional to $\tau$. Halve the length of the pulse and its spectrum doubles in width.

::: example ex:ftr-rectangle (The transform of a rectangle of 1 ms)
A voltage of \qty{1.0}{V} is switched on for \qty{1.0}{ms}. Find its transform at $\omega = 0$, the frequencies where the transform is zero, and the place and the size of the first side lobe.

*Estimate.* The area of the pulse is $\qty{1.0}{V} \times \qty{1.0}{ms} = \qty{1.0e-3}{V s}$, which is $\tilde{f}(0)$. The spectrum should reach out to a frequency of the order of $1/\tau = \qty{1}{kHz}$.

*Solution.* By @eq:ftr-rect with $\tau = \qty{1.0}{ms}$, $\tilde{f}(0) = \qty{1.0e-3}{V s}$. The zeros are at $\omega\tau/2 = n\pi$, so at the frequencies $\omega/2\pi = n/\tau$: \qty{1}{kHz}, \qty{2}{kHz}, \qty{3}{kHz} and so on, for $n \ne 0$. The extremes of $\sin x/x$ are where its derivative $(x\cos x - \sin x)/x^2$ is zero, at $\tan x = x$. The first root after $0$ is $x = 4.493409$, where $\sin x/x = -0.217234$. So the first side lobe is at $\omega/2\pi = x/(\pi\tau) = \qty{1.430}{kHz}$, between the first two zeros but not halfway, and its value is $-0.217234$ times the peak, $\qty{-2.17e-4}{V s}$. In $|\tilde{f}|^2$, which measures the energy in a band, the lobe holds $0.047190$ of the peak, $13.3$ decibels below it.

*Check.* By the inverse @eq:ftr-inverse at $t = 0$, $(1/2\pi)\int\tau\operatorname{sinc}(\omega\tau/2)\,\mathrm{d}\omega$ should give the height $1$. With $x = \omega\tau/2$ it is $(1/2\pi)\,\tau\,(2/\tau)\int\sin x/x\,\mathrm{d}x = (1/\pi) \times \pi = 1$, with $\int_{-\infty}^{\infty}\sin x/x\,\mathrm{d}x = \pi$ (@exr:ftr-sinc-integral).
:::

::: figure fig:ftr-rect-sinc {fig=f4-03-rect-sinc width=1}
The pulse of @ex:ftr-rectangle. (a) A voltage of \qty{1.0}{V} for \qty{1.0}{ms}, from $t = \qty{-0.5}{ms}$ to \qty{0.5}{ms}. (b) Its transform $\tilde{f}$, in \unit{ms} times \unit{V}, against the frequency $\omega/2\pi$ from \qty{-4}{kHz} to \qty{4}{kHz}: the peak $1.0$ at $0$, the zeros at the whole multiples of \qty{1}{kHz} (hollow dots), and the first side lobes at $\pm\qty{1.430}{kHz}$ with the value $-0.217$ (dots).
:::

## The Gaussian

What if the pulse has no edges? The Gaussian pulse $f(t) = e^{-t^2/2\sigma^2}$ is the smooth shape of a laser pulse, of the packet of a wave and of the spread of a measurement. Its transform is again a Gaussian, with no lobes. Computing it uses a step of Chapter 2: an integral along the real axis is moved to a parallel line.

::: example ex:ftr-gaussian (The transform of a Gaussian, step by step)
Compute the transform of $f(t) = e^{-t^2/2\sigma^2}$, and give its value at $\omega = 0$ and at $\omega = 1/\sigma$ for $\sigma = \qty{1.0}{ms}$.

*Estimate.* The pulse is about $2\sigma$ wide, so its spectrum should be about $1/\sigma$ wide in $\omega$. At $\omega = 0$ the transform is the area under the pulse, a little more than $2\sigma$.

*Solution.* Write the two exponents as one and complete the square in $t$:
$$ -\frac{t^2}{2\sigma^2} - i\omega t = -\frac{(t + i\sigma^2\omega)^2}{2\sigma^2} - \frac{\sigma^2\omega^2}{2} . $$
The last term does not depend on $t$ and comes out of the integral:
$$ \tilde{f}(\omega) = e^{-\sigma^2\omega^2/2}\int_{-\infty}^{\infty}e^{-(t + i\sigma^2\omega)^2/2\sigma^2}\,\mathrm{d}t . $$
With $z = t + i\sigma^2\omega$ the integral runs along the line $\operatorname{Im}z = \sigma^2\omega$, parallel to the real axis. The function $e^{-z^2/2\sigma^2}$ is analytic in the whole plane, so its integral round the rectangle of @fig:ftr-gauss-path is zero by Cauchy's theorem of @sec:ctr-paths. On the two short sides, at $\operatorname{Re}z = \pm R$, its size is $e^{-(R^2 - \sigma^4\omega^2)/2\sigma^2}$, which goes to zero as $R$ grows, while the sides keep their length. So the integral along the shifted line equals the one along the real axis, the Gaussian integral (math3:N2):
$$ \int_{-\infty}^{\infty}e^{-x^2/2\sigma^2}\,\mathrm{d}x = \sigma\sqrt{2\pi} . $$
Therefore
$$ \tilde{f}(\omega) = \sigma\sqrt{2\pi}\,e^{-\sigma^2\omega^2/2} . $$ {#eq:ftr-gaussian}
For $\sigma = \qty{1.0}{ms}$, $\tilde{f}(0) = \qty{2.506628}{ms}$. At $\omega = 1/\sigma = \qty{1000}{rad/s}$ the transform has fallen by the factor $e^{-1/2} = 0.606531$, to \qty{1.520347}{ms}.

*Check.* The inverse @eq:ftr-inverse at $t = 0$ is $(1/2\pi)\int\sigma\sqrt{2\pi}\,e^{-\sigma^2\omega^2/2}\,\mathrm{d}\omega = (1/2\pi)\,\sigma\sqrt{2\pi} \times \sqrt{2\pi}/\sigma = 1 = f(0)$.
:::

::: figure fig:ftr-gauss-path {fig=f4-03-gauss-path width=1}
The transform of a Gaussian. (a) The plane of $z = t + i\sigma^2\omega$ for $\sigma^2\omega = 1$: the real axis from $-R$ to $R$ and the shifted line $\operatorname{Im}z = 1$ back (accent), joined by two short sides at $\operatorname{Re}z = \pm R$ (dashed), for $R = 3$. The function $e^{-z^2/2}$ has no pole, and the integral round the rectangle is zero. (b) The pulse $e^{-t^2/2\sigma^2}$ against $t/\sigma$ (ink) and its transform $\tilde{f}/(\sigma\sqrt{2\pi}) = e^{-\sigma^2\omega^2/2}$ against $\sigma\omega$ (accent, dashed): the same bell, so the two curves lie on top of each other. Both fall to $e^{-1/2} = 0.607$ of the peak at $1$ (dots).
:::

So a long pulse has a narrow spectrum: the transform has the width $1/\sigma$ where the pulse has the width $\sigma$. A pulse of \qty{1}{ms} has a spectrum about \qty{1000}{rad/s} wide, a pulse of \qty{1}{\mu s} one about \qty{1e6}{rad/s} wide. The product of the two widths does not depend on $\sigma$; @sec:ftr-widths finds that it is the smallest that any pulse can have.

## The decaying exponential and the Lorentzian line

An atom excited at $t = 0$ sends out a wave at the frequency $\omega_0$ of its transition. The wave dies away as the atom returns to its ground state. Write the wave as
$$ f(t) = e^{-\gamma t}\,e^{i\omega_0 t} \quad \text{for } t \ge 0 , \qquad f(t) = 0 \quad \text{for } t < 0 , $$
with the decay rate $\gamma$ of the amplitude. Its transform is an integral of one exponential:
$$ \tilde{f}(\omega) = \int_0^\infty e^{-(\gamma + i(\omega - \omega_0))t}\,\mathrm{d}t = \frac{1}{\gamma + i(\omega - \omega_0)} . $$ {#eq:ftr-decay}
The energy that the wave carries at each frequency goes as
$$ |\tilde{f}(\omega)|^2 = \frac{1}{\gamma^2 + (\omega - \omega_0)^2} , $$ {#eq:ftr-lorentzian}
a Lorentzian line centred at $\omega_0$, the shape met in @sec:ctr-residues. It falls to half its peak at $\omega - \omega_0 = \pm\gamma$, so its full width at half maximum is $2\gamma$. A real wave $e^{-\gamma t}\cos\omega_0 t$ has two such lines, at $\pm\omega_0$. For an atom $\omega_0$ is many million times $\gamma$, so the two lines do not overlap.

::: figure fig:ftr-exp-lorentz {fig=f4-03-exp-lorentz width=1}
A decay and its line. (a) The real part $e^{-\gamma t}\cos\omega_0 t$ of a decaying wave (ink) inside its envelope $\pm e^{-\gamma t}$ (dashed), for $\omega_0 = 20\gamma$, against $\gamma t$ from $-1$ to $5$; the wave is zero before $t = 0$. (b) Its energy spectrum $|\tilde{f}|^2$, in units of its peak $1/\gamma^2$, against $(\omega - \omega_0)/\gamma$ (accent): a Lorentzian whose half maximum is at $\pm 1$ (dots), so its full width is $2\gamma$.
:::

The transform @eq:ftr-decay is the response of Chapter 2 in a new place. As a function of a complex $\omega$ it has one pole, at $\omega = \omega_0 + i\gamma$, in the upper half plane. It is analytic in the lower half plane, because $f$ is zero before $t = 0$ (@sec:ctr-response). The inverse transform @eq:ftr-inverse can be done by residues. For $t > 0$ the factor $e^{i\omega t}$ is small in the upper half plane, so the path closes there round the pole. The residue gives back $e^{-\gamma t}e^{i\omega_0 t}$. For $t < 0$ the path closes below, round no pole, and gives zero.

## The width of a line and the life of a state

Why are some spectral lines sharp and others broad? The answer lies in the decay. The energy of the wave goes as $|f|^2 = e^{-2\gamma t}$, so it dies away at the rate $A = 2\gamma$, and the excited state lives a mean time $1/A$. The full width of the line in the angular frequency is $2\gamma = A$:
$$ \Delta\omega_{1/2} = A = \frac{1}{\text{life of the state}} . $$ {#eq:ftr-natural-width}
A state that lives long gives a narrow line, and a state that decays fast gives a wide one. This width, set by the decay and by nothing else, is the natural width of the line. Gas lamps show wider lines, because the moving atoms shift the frequency by the Doppler effect and collisions cut the waves short (@exr:ftr-doppler).

::: example ex:ftr-sodium (The width of the sodium D line)
The yellow D2 line of sodium has the wavelength \qty{588.995}{nm}. The NIST database gives the rate $A = \qty{6.16e7}{s^{-1}}$ for the decay of its upper state [@kramida2026]. Find the life of the state and the natural width of the line in frequency and in wavelength. Find also the ratio of the frequency of the line to its width.

*Estimate.* The life is $1/A$, close to $\qty{1.6e-8}{s}$. The width in the ordinary frequency is $A/2\pi$, about \qty{1e7}{Hz}, against a frequency of the light near $\const{c}/\lambda \approx \qty{5e14}{Hz}$.

*Solution.* The state lives $1/A = \qty{16.23}{ns}$. By @eq:ftr-natural-width the line has the full width $\Delta\omega_{1/2} = \qty{6.16e7}{rad/s}$, so in the frequency $\nu = \omega/2\pi$
$$ \Delta\nu_{1/2} = \frac{A}{2\pi} = \qty{9.80}{MHz} . $$
The frequency of the line is $\nu_0 = \const{c}/\lambda = \qty{5.0899e14}{Hz}$, and a small change of the frequency changes the wavelength by $\Delta\lambda = \lambda^2\Delta\nu/\const{c}$, so
$$ \Delta\lambda_{1/2} = \frac{(\qty{588.995e-9}{m})^2 \times \qty{9.804e6}{Hz}}{\qty{2.998e8}{m/s}} = \qty{1.13e-14}{m} = \qty{1.13e-5}{nm} . $$
The ratio $\nu_0/\Delta\nu_{1/2}$ is $5.19 \times 10^7$: the light oscillates some fifty million times in the life of the state.

*Check.* The product of the full width in angular frequency and the life is $\qty{6.16e7}{s^{-1}} \times \qty{16.23}{ns} = 1.00$, as @eq:ftr-natural-width demands.
:::

::: check chk:ftr-pulses
1. A rectangle of the height \qty{2.0}{V} lasts \qty{0.50}{ms}. Find $\tilde{f}(0)$ and the first frequency where $\tilde{f}$ is zero.
2. Two Gaussian pulses have $\sigma = \qty{1}{ns}$ and $\sigma = \qty{4}{ns}$. Compare the widths of their transforms.
3. Find the transform of $e^{-\gamma t}$ for $t \ge 0$ (and zero before) at $\omega = \gamma$, and its size.
4. A state lives \qty{3.2}{ns}. What is the full width at half maximum of its line, in rad/s and in MHz?
:::
