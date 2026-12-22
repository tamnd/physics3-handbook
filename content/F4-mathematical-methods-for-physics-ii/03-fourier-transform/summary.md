---
title: Summary
---

- A train of pulses of period $T$ has lines at $\omega_n = 2\pi n/T$, and $Tc_n = \tilde{p}(\omega_n)$ samples one function of the pulse. As $T$ grows the samples crowd together, and in the limit the series becomes the transform $\tilde{f}(\omega) = \int f\,e^{-i\omega t}\,\mathrm{d}t$ with the inverse $f = (1/2\pi)\int\tilde{f}\,e^{i\omega t}\,\mathrm{d}\omega$. For a real $f$, $\tilde{f}(-\omega)$ is the complex conjugate of $\tilde{f}(\omega)$. Other books put the $2\pi$ elsewhere or use $\nu$ or the opposite sign; the physics is the same.
- The rectangle of length $\tau$ has the transform $\tau\operatorname{sinc}(\omega\tau/2)$, with zeros at the multiples of $1/\tau$ in the frequency and side lobes that fall as $1/\omega$; the first is $0.217$ of the peak, $13.3$ decibels down. A pulse of \qty{1.0}{V} for \qty{1.0}{ms} has $\tilde{f}(0) = \qty{1.0e-3}{V s}$.
- The Gaussian $e^{-t^2/2\sigma^2}$ has the Gaussian transform $\sigma\sqrt{2\pi}\,e^{-\sigma^2\omega^2/2}$; completing the square and moving the path back to the real axis by Cauchy's theorem gives it. A decay $e^{-\gamma t}e^{i\omega_0 t}$ from $t = 0$ has $1/(\gamma + i(\omega - \omega_0))$, and its energy spectrum is the Lorentzian of half width $\gamma$.
- A state that decays at the rate $A$ has a line of full width $A$ in the angular frequency. The sodium D2 line, with $A = \qty{6.16e7}{s^{-1}}$, has the natural width \qty{9.80}{MHz}, $5.19 \times 10^{7}$ times narrower than its frequency.
- The rules: a delay $t_0$ multiplies the transform by $e^{-i\omega t_0}$, a carrier $\cos\omega_0 t$ moves the spectrum to $\pm\omega_0$, a pulse played $a$ times faster has the spectrum $a$ times wider, a derivative multiplies by $i\omega$, and a convolution $f * g$ becomes the product $\tilde{f}\tilde{g}$. A running mean over \qty{20}{ms} removes the mains at \qty{50}{Hz} and its harmonics.
- Parseval's identity: $\int|f|^2\,\mathrm{d}t = (1/2\pi)\int|\tilde{f}|^2\,\mathrm{d}\omega$, and $|\tilde{f}|^2/2\pi$ is the energy spectrum. A Lorentzian line holds half its energy within one half width of its centre and $0.795$ within three.
- The rms widths obey $\Delta t\,\Delta\omega \ge 1/2$, from the derivative rule, Parseval's identity and the Cauchy-Schwarz inequality, and only the Gaussian reaches the bound. The cos² pulse has the time-bandwidth product $0.513$, the triangle $0.548$ and the two-sided exponential $0.707$.
- For a Gaussian pulse the widths at half maximum of the intensity give $\Delta t_{1/2}\,\Delta\nu_{1/2} = 2\ln 2/\pi = 0.441$. A pulse of \qty{10}{fs} at \qty{800}{nm} needs a band of \qty{44.1}{THz}, \qty{94}{nm} wide, and holds less than four periods of its carrier.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\tilde{f}$ | the Fourier transform of $f$ | @sec:ftr-series-to-transform |
| $T$ | the period of a train of pulses | @sec:ftr-series-to-transform |
| $c_n$ | the coefficient of the line at $\omega_n$ | @sec:ftr-series-to-transform |
| $\omega_n$ | the angular frequency $2\pi n/T$ of a line | @sec:ftr-series-to-transform |
| $\tau$ | the length of a rectangular pulse | @sec:ftr-pulses |
| $\operatorname{sinc}$ | the function $\sin x/x$ | @sec:ftr-pulses |
| $\sigma$ | the width of a Gaussian pulse $e^{-t^2/2\sigma^2}$ | @sec:ftr-pulses |
| $\gamma$ | the rate of decay of the amplitude | @sec:ftr-pulses |
| $A$ | the rate of decay of the population of a state | @sec:ftr-pulses |
| $t_0$ | a delay | @sec:ftr-rules |
| $f * g$ | the convolution of $f$ and $g$ | @sec:ftr-rules |
| $\Delta t$ | the rms duration of a pulse | @sec:ftr-widths |
| $\Delta\omega$ | the rms bandwidth of a pulse | @sec:ftr-widths |
| $\Delta\nu_{1/2}$ | the full width at half maximum of a spectrum | @sec:ftr-widths |
