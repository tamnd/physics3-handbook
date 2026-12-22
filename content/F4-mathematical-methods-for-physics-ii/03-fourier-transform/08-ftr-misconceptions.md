---
title: Misconceptions
---

Six wrong ideas about the transform, about diffraction and about samples are common, so each one below comes with the evidence against it.

::: misconception mis:ftr-real-signal (A real signal has a real transform)
A real signal has a transform whose values at $\omega$ and $-\omega$ are complex conjugates (@eq:ftr-real). The transform is real only when the signal is also even in $t$. The decay $e^{-\gamma t}$ from $t = 0$ has $1/(\gamma + i\omega)$, which is complex at every $\omega \ne 0$ (@sec:ftr-pulses). A delay of an even pulse multiplies its real transform by $e^{-i\omega t_0}$ (@eq:ftr-shift): the size stays and the phase turns.
:::

::: misconception mis:ftr-burst-one-frequency (A burst of a tone at one frequency holds only that frequency)
A tone of \qty{1.0}{kHz} that lasts \qty{2.0}{ms} has a spectrum with its first zeros at \qty{0.5}{kHz} and \qty{1.5}{kHz} (@exr:ftr-predict-check). Only a tone that never ends has one frequency. The modulation rule @eq:ftr-modulation of @sec:ftr-rules moves the spectrum of the rectangle of the burst to $\pm\qty{1.0}{kHz}$. The shorter the burst, the wider that spectrum.
:::

::: misconception mis:ftr-width-rule-quantum (The width rule is a law of quantum physics)
The rule $\Delta t\,\Delta\omega \ge 1/2$ is a property of the transform, true of every pulse of sound, light or voltage (@sec:ftr-widths). Its proof uses only the derivative rule, Parseval's identity and the Cauchy-Schwarz inequality. A laser pulse of \qty{10}{fs} needs a band of \qty{44.1}{THz} for this reason. Quantum mechanics borrows the rule when it describes a particle by a wave, and the constant $\hbar$ then turns the wave number into a momentum.
:::

::: misconception mis:ftr-narrow-slit-narrow-pattern (A narrower slit gives a narrower pattern)
The pattern of a slit of width $d$ has its dark places $\lambda L/d$ apart on the wall (@eq:ftr-slit in @sec:ftr-diffraction). Halving the slit doubles the spacing, which is the scaling rule @eq:ftr-scaling in space: a narrow aperture has a wide transform. A pinhole spreads the light into a wide disc, and a wide beam stays narrow (@eq:ftr-beam-spread).
:::

::: misconception mis:ftr-hair-opposite (A hair gives the opposite pattern to a slit, dark where the slit is bright)
The amplitude behind a hair is the beam minus the amplitude of a slit, by @eq:ftr-babinet. The beam adds only its narrow spot in the middle. Away from it the hair and the slit have the same $|\tilde{a}|^2$, because a minus sign does not change a square (@fig:ftr-babinet). So the hair has the same dark places as the slit, and the lab of @sec:ftr-hair-lab uses them.
:::

::: misconception mis:ftr-samples-lose-between (Samples always lose what happens between them)
A signal with no frequency at or above half the sampling rate is fixed at every time by its samples, through @eq:ftr-reconstruction. What the samples lose is the part of the spectrum above half the rate, which folds back onto the band (@sec:ftr-sampling). For a Gaussian pulse sampled at steps of $\sigma$, the sum of the samples gives the area to $5 \times 10^{-9}$ (@ex:ftr-gauss-sampling).
:::
