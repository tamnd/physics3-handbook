---
title: Summary
---

- A plucked string sounds its partials at whole multiples of its lowest frequency. Plucked at a fifth of its length, the open A string of 110 Hz lacks its fifth and tenth partials, which have a node there. The transform of a recording shows which partials are present and how strong each is.
- A phone samples sound at $f_\mathrm{s} = 48$ kHz. The discrete Fourier transform @eq:fft-dft of $N$ samples is the integral of the Fourier coefficient replaced by a sum over the samples. It gives $N$ complex numbers $X_k$.
- The powers of $e^{2\pi i/N}$ sum to zero unless the exponent is a multiple of $N$, @eq:fft-orthogonal. That gives the inverse @eq:fft-idft, which differs only in the sign of the exponent and the factor $1/N$, and Parseval's identity @eq:fft-parseval.
- Bin $k$ belongs to the frequency $kf_\mathrm{s}/N$, and the bins lie $\Delta f = 1/T$ apart, @eq:fft-freqs. The upper half of the list holds the negative frequencies. For real samples it mirrors the lower half, @eq:fft-real, so the bins from 0 to $f_\mathrm{s}/2$ carry everything.
- A sine of amplitude $a$ on a bin gives $|X_k| = aN/2$. In @ex:fft-eight a constant, a cosine of 1 Hz and a sine of 2 Hz sampled 8 times give $X = (8, 8, -4i, 0, 0, 0, 4i, 8)$. A cosine gives a real bin and a sine an imaginary one.
- One second at 48 kHz gives bins 1 Hz apart up to 24 kHz. The 32768 samples that a radix-2 transform can take give 1.465 Hz, and 4096 samples give 11.7 Hz.
- The direct sum costs $N^2$ products. Splitting the samples into even and odd ones writes a transform of $N$ as two transforms of $N/2$ joined by the butterflies @eq:fft-butterfly. For $N$ a power of 2 the splitting goes down to single samples and costs $\frac12N\log_2N$ products, @eq:fft-cost.
- At the bottom of the splitting the samples stand in the order of reversed bits. `Transform` puts them in that order and then does the butterflies level by level in the same array. The inverse changes only the sign of the angle and divides by $N$.
- For 1024 random samples the FFT agrees with the direct sum to a relative $2 \times 10^{-15}$, and Parseval's identity holds to all printed digits. At $N = 4096$ the direct sum takes 0.26 s and the FFT 0.20 ms on the writer's computer.
- A sine of frequency $f$ gives the same samples as one of $f - mf_\mathrm{s}$. The transform shows it at the alias @eq:fft-alias, folded below the Nyquist frequency $f_\mathrm{s}/2$: a tone of 30 kHz recorded at 48 kHz shows up at 18 kHz. A recorder must filter out everything above $f_\mathrm{s}/2$ before it samples.
- A tone between two bins leaks into all of them, @eq:fft-leak, with a leakage that falls only as $1/|k - \kappa|$: a tone of 440 Hz in 4096 samples still shows $-48$ dB at 996 Hz. The cause is the jump between the end of the recording and its start.
- The Hann window @eq:fft-hann falls smoothly to zero at both ends of the period. It cuts the leakage at 996 Hz to $3 \times 10^{-6}$, so that it falls as $1/|k - \kappa|^3$, and makes each peak about twice as wide. It halves the amplitudes, which a program multiplies back.
- Padding with zeros makes the bins closer but adds no information. Tones 6 Hz apart in 4096 samples stay one peak when padded to 65536, and split only in a recording of 0.68 s. To tell two tones $\delta f$ apart with the Hann window, record for about $2/\delta f$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $f_\mathrm{s}$ | the rate of sampling | @sec:fft-dft |
| $N$ | the number of samples | @sec:fft-dft |
| $x_j$ | sample $j$, taken at the time $t_j = j/f_\mathrm{s}$ | @sec:fft-dft |
| $T$ | the length of the recording, $N/f_\mathrm{s}$ | @sec:fft-dft |
| $c_k$ | the coefficient $k$ of a Fourier series | @sec:fft-dft |
| $X_k$ | bin $k$ of the discrete Fourier transform | @sec:fft-dft |
| $\omega$ | $e^{2\pi i/N}$ | @sec:fft-dft |
| $f_k$ | the frequency of bin $k$ | @sec:fft-dft |
| $\Delta f$ | the spacing of the bins, $f_\mathrm{s}/N$ | @sec:fft-dft |
| $a$ | the amplitude of a sine | @sec:fft-dft |
| $W$ | $e^{-2\pi i/N}$, the base of the twiddle factors $W^k$ | @sec:fft-fast |
| $E_k$ | the transform of the even samples | @sec:fft-fast |
| $O_k$ | the transform of the odd samples | @sec:fft-fast |
| $P(N)$ | the number of complex products of an FFT of $N$ samples | @sec:fft-fast |
| $f_\mathrm{alias}$ | the frequency at which the transform shows a sine | @sec:fft-sampling |
| $m$ | a whole number of turns in @eq:fft-alias; in @sec:fft-fast, the index of a pair of samples | @sec:fft-sampling |
| $f_\mathrm{max}$ | the highest frequency in a sound | @sec:fft-sampling |
| $\kappa$ | the place of a tone between the bins, in units of $\Delta f$ | @sec:fft-sampling |
| $w_j$ | the weight of sample $j$ in a window | @sec:fft-sampling |
