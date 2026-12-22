---
title: Summary
---

- A signal is periodic with the period $T$ if $s(t + T) = s(t)$. Its harmonics are the sines and cosines of the frequencies $nf$, with $f = 1/T$ and $n = 1, 2, 3, \dots$ The harmonic 1 is the fundamental.
- A Fourier series writes a periodic signal as a constant plus a sum of harmonics, $a_0/2 + \sum (a_n\cos n\omega t + b_n\sin n\omega t)$. The harmonic amplitude $A_n = \sqrt{a_n^2 + b_n^2}$ tells how much of each harmonic the signal has, and the line spectrum plots $A_n$ against $n$. A note of \qty{220}{Hz} has its harmonics \qty{220}{Hz} apart, and their amplitudes set the timbre.
- Over one period, the mean of the product of two different harmonics is zero. So $a_n$ and $b_n$ are twice the mean of $s(t)\cos n\omega t$ and of $s(t)\sin n\omega t$. An even signal has only cosines, an odd signal only sines, and a signal with half-wave symmetry only odd harmonics.
- The square wave of amplitude $A$ has $b_n = 4A/(n\pi)$ for odd $n$: $b_1 = 1.27\,A$, $b_3 = 0.42\,A$, $b_5 = 0.25\,A$. The triangle has $a_n = 8A/(n\pi)^2$ for odd $n$, and the sawtooth $b_n = (-1)^{n+1}\,2A/(n\pi)$. The complex form uses $c_n e^{in\omega t}$, with $\lvert c_n \rvert = A_n/2$.
- A jump in a signal gives coefficients that fall as $1/n$, and a corner gives $1/n^2$. The rms error of $S_N$ falls as $N^{-1/2}$ for the square wave and as $N^{-3/2}$ for the triangle. At a jump the series gives the mean of the two sides.
- Near a jump, a partial sum overshoots by 0.0895 of the jump, the Gibbs overshoot. More harmonics move the overshoot towards the jump but do not make it lower. A square wave from 0 to \qty{1}{V} through an amplifier that passes \qty{20}{kHz} peaks at \qty{1.09}{V}. A smooth filter cuts the overshoot of $S_{19}$ from 0.090 to 0.012 of the jump, and the edge rises more slowly.
- By Parseval's identity, the mean of $s^2$ is $(a_0/2)^2$ plus the sum of the harmonic powers $A_n^2/2$, and the phases do not come in. The fundamental of a square wave carries $8/\pi^2 = 81.1$ percent of the power, and the sum gives $1 + 1/9 + 1/25 + \dots = \pi^2/8$. Two signals with the same amplitudes and different phases have the same power, but different peaks, and they sound almost the same.
- A level in decibels is $L_n = 20\log_{10}(A_n/A_1)$. The harmonic 3 of a square wave is at $-9.5$ dB, and that of a triangle at $-19.1$ dB.
- The monthly carbon dioxide at Mauna Loa from 2015 to 2024 rises by \qty{2.46}{µmol/mol} per year. After the line is removed, the harmonic 1 of the yearly cycle has the amplitude \qty{2.93}{µmol/mol} and 85 percent of the power, and the harmonic 2 has \qty{0.96}{µmol/mol}. The cycle peaks in May and is lowest at the end of September. The residuals, \qty{0.53}{µmol/mol} rms, are more than twice the uncertainty and show how the rise changes from year to year.
- In the lab a phone plays a square wave of \qty{200}{Hz}, and a second phone shows its spectrum. The raw lines give $P_3/P_1 = 3.2$, because the speaker passes \qty{200}{Hz} 21 dB below \qty{1000}{Hz}. Sines of the same setting measure the chain, and with it divided out the simulated readings give 0.327(7), 0.202(3) and 0.141(3), in agreement with $1/n$. A spectrum is the source times the response of the chain.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $T$ | the period of a signal | @sec:fsr-periodic |
| $f$, $\omega$ | the frequency $1/T$ and the angular frequency $2\pi/T$ of the fundamental | @sec:fsr-periodic |
| $a_n$, $b_n$ | the Fourier coefficients of $\cos n\omega t$ and $\sin n\omega t$ | @sec:fsr-periodic |
| $A_n$ | the harmonic amplitude, $\sqrt{a_n^2 + b_n^2}$ | @sec:fsr-periodic |
| $\varphi_n$ | the phase of the harmonic $n$ | @sec:fsr-periodic |
| $S_N(t)$ | the partial sum of a Fourier series up to the harmonic $N$ | @sec:fsr-periodic |
| $c_n$ | the complex Fourier coefficient of $e^{in\omega t}$ | @sec:fsr-coefficients |
| $\sigma_n$ | the factor of the harmonic $n$ in a smooth filter | @sec:fsr-gibbs |
| $\overline{s^2}$ | the mean of $s^2$ over a period | @sec:fsr-power |
| $L_n$ | the level of the harmonic $n$ in decibels | @sec:fsr-power |
| $r(t)$ | the record minus its trend | @sec:fsr-seasons |
