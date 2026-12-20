---
title: Summary
---

- The complex Fourier series. A signal of period $T$ is a sum of turning arrows, $x(t) = \sum c_n e^{in\omega_1 t}$ with $\omega_1 = 2\pi/T$ (@eq:fou-series), and each coefficient comes from one integral over a period, $c_n = (1/T)\int_0^T x\,e^{-in\omega_1 t}\,\mathrm{d}t$ (@eq:fou-coefficients), because the exponentials are orthogonal (@eq:fou-orthogonality). For a real signal $c_{-n} = \overline{c_n}$ (@eq:fou-conjugate), and the harmonic $n$ has the complex amplitude $2c_n$. The spectrum is the set of the sizes $\lvert c_n\rvert$ at the frequencies $nf_1$. A square wave has only odd harmonics, with $\lvert c_n\rvert = 2A/(\pi n)$.
- Parseval's identity. The mean square of a signal is the sum of $\lvert c_n\rvert^2$ (@eq:fou-parseval), so the power splits into the harmonics with no cross terms. The fundamental of a square wave holds $8/\pi^2 = 0.811$ of the power, and that of a sawtooth $6/\pi^2 = 0.608$.
- The Fourier transform. A pulse that does not repeat has a smooth spectrum, $X(f) = \int x(t)\,e^{-i2\pi ft}\,\mathrm{d}t$ (@eq:fou-transform), the limit of $Tc_n$ as the period grows. The inverse is @eq:fou-inverse, and $\lvert X\rvert^2$ is the energy per unit of frequency (@eq:fou-plancherel). A rectangle of width $t_w$ has $X = t_w\operatorname{sinc}(ft_w)$ (@eq:fou-rect), and a Gaussian has a Gaussian transform (@eq:fou-gaussian).
- A decaying note. A note whose energy falls as $e^{-t/\tau}$ has a Lorentzian power spectrum (@eq:fou-note-spectrum), the resonance curve of Chapter 3. Its full width at half power is $1/(2\pi\tau) = f_0/Q$ (@eq:fou-note-width). In terms of the time $2\tau$ in which the amplitude falls by the factor $e$, the width is $1/(\pi \cdot 2\tau)$ and $Q = \pi f_0 \cdot 2\tau$. A G string with $Q = 1000$ has a line $\qty{0.196}{Hz}$ wide.
- Time and frequency. A signal that is short in time is wide in frequency. For full widths, $t_wf_w \approx 1$ is a rough rule whose number depends on the shape and on the way the widths are measured (@eq:fou-rough-rule). For root mean square widths the exact bound is $\sigma_t\sigma_f \ge 1/(4\pi)$, with equality only for a Gaussian (@eq:fou-uncertainty). A short note has no sharp pitch, a radar pulse that separates near targets fills a wide band, and the same theorem with $E = hf$ is the energy and time relation of quantum physics.
- The discrete Fourier transform. A record of $N$ samples at the rate $f_\mathrm{s} = 1/\Delta t$ has the DFT $X_j$ (@eq:fou-dft), with the inverse @eq:fou-idft. Its bins are $\delta f = 1/(N\Delta t)$ apart (@eq:fou-bin), one over the length of the record. A tone of amplitude $A$ on a bin gives $\lvert X_j\rvert = NA/2$. The FFT computes the DFT with about $N\log_2 N$ products instead of $N^2$.
- Aliasing and leakage. No frequency above the Nyquist frequency $f_\mathrm{s}/2$ can be seen: $f_\mathrm{s} - f$ gives the same samples as $f$ (@eq:fou-alias). A tone that does not fit the record a whole number of times leaks into many bins. The Hann window (@eq:fou-hann) cuts the leakage far from the tone and widens the peak to $2\,\delta f$ on each side. With it, two lines of similar size need about two bins between them, so the record must be about twice $1/\Delta$ long, and longer when one line is much weaker.
- Reading spectra. A vowel is a set of harmonics of the pitch, with strengths set by the formants of the vocal tract; the pitch is the spacing of the lines. A spectrogram shows the spectra of short windows one after another, and the length of the window trades sharpness in time for sharpness in frequency. The month of tides at Boston shows M2, K1 and O1 as peaks, S2 as a shoulder on M2, and N2 not at all.
- The lab. In @lab:fou-voice-spectrum the pitch of a vowel is the frequency of the line 10 over 10, and each formant is read from the strongest line of its hump, to about half the pitch. The simulated readings of five vowels lie within \qty{45}{Hz} of the means of Peterson and Barney. A Hann piece of a steady whistle gives a line $f_w = 2/t_w$ wide (@eq:fou-lab-width), and a string plucked at $L/4$ loses the harmonics 4 and 8, as $\lvert\sin(n\pi d/L)\rvert/n$ predicts (@eq:fou-lab-pluck).

## Symbols

| Symbol | Meaning | Unit | Section |
| --- | --- | --- | --- |
| $T$ | the period of a periodic signal | s | @sec:fou-series |
| $f_1$, $\omega_1$ | the frequency and the angular frequency of the fundamental, $1/T$ and $2\pi/T$ | Hz, rad/s | @sec:fou-series |
| $c_n$ | the complex Fourier coefficient of the harmonic $n$ | as $x$ | @sec:fou-series |
| $X(f)$ | the Fourier transform of a signal $x(t)$ | as $x$ times s | @sec:fou-pulse-train |
| $t_w$ | the full length of a pulse, a burst or a window | s | @sec:fou-pulse-train |
| $t_0$ | the time that sets the width of a Gaussian pulse | s | @sec:fou-gaussian |
| $f_w$ | the full width of a peak of a spectrum | Hz | @sec:fou-bursts |
| $E$ | the energy of a signal, $\int\lvert x\rvert^2\,\mathrm{d}t$ | as $x^2$ times s | @sec:fou-bound |
| $\sigma_t$, $\sigma_f$ | the root mean square widths of a signal in time and in frequency | s, Hz | @sec:fou-bound |
| $x_n$ | the sample $n$ of a record | as $x$ | @sec:fou-samples |
| $N$ | the number of samples of a record | | @sec:fou-samples |
| $\Delta t$ | the time between two samples | s | @sec:fou-samples |
| $f_\mathrm{s}$ | the sample rate, $1/\Delta t$ | Hz | @sec:fou-samples |
| $X_j$ | the discrete Fourier transform at the bin $j$ | as $x$ | @sec:fou-samples |
| $\delta f$ | the bin width, $1/(N\Delta t)$ | Hz | @sec:fou-samples |
| $w_n$ | the weight of the sample $n$ in a window | | @sec:fou-leakage |
| $\Delta$ | the distance between the frequencies of two lines | Hz | @sec:fou-resolution |
| $F_1$, $F_2$, $F_3$ | the first three formants of a vowel | Hz | @sec:fou-voice |
| $L$ | the length of a string from the nut to the bridge | m | @sec:fou-lab-reading |
| $d$ | the distance from the bridge to the point where a string is plucked | m | @sec:fou-lab-reading |
