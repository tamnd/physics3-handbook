---
title: Samples and the discrete transform
---

A recorder keeps a sound as numbers, one every $1/44\,100$ of a second. How can a list of values hold the whole curve between them? The transform answers in two lines. Sampling in the time makes copies of the spectrum, and the copies do no harm as long as they do not overlap. M2, Chapter 9 uses samples as a tool: the discrete transform, the Nyquist frequency, aliasing, leakage and the fast Fourier transform. This section shows why that tool works, and how close the discrete transform comes to the transform of @eq:ftr-transform.

## Samples make copies of the spectrum

Take the values $f_n = f(nT_\mathrm{s})$ of a signal at the steps $T_\mathrm{s}$, the sampling rate $\nu_\mathrm{s} = 1/T_\mathrm{s}$ and the angular rate $\omega_\mathrm{s} = 2\pi/T_\mathrm{s}$. The samples have the spectrum $S(\omega) = \sum_n f_n\,e^{-i\omega nT_\mathrm{s}}$, the transform @eq:ftr-transform with the integral replaced by a sum over the sample times. A shift of $\omega$ by $\omega_\mathrm{s}$ changes each term by $e^{-2\pi in} = 1$, so $S$ repeats with the period $\omega_\mathrm{s}$.

Which periodic function is it? Add up the copies of the true spectrum, $P(\omega) = \sum_m \tilde{f}(\omega - m\omega_\mathrm{s})$. This also repeats with the period $\omega_\mathrm{s}$, so it has a Fourier series in $\omega$, in the powers of $e^{-i\omega T_\mathrm{s}}$. Its coefficients are integrals over one period, and the copies join to one integral over all $\omega$:
$$ \frac{1}{\omega_\mathrm{s}}\int_{0}^{\omega_\mathrm{s}} P(\omega)\,e^{i\omega nT_\mathrm{s}}\,\mathrm{d}\omega = \frac{1}{\omega_\mathrm{s}}\int_{-\infty}^{\infty}\tilde{f}(\omega)\,e^{i\omega nT_\mathrm{s}}\,\mathrm{d}\omega = \frac{2\pi}{\omega_\mathrm{s}}\,f(nT_\mathrm{s}) = T_\mathrm{s}f_n . $$
The second step is the inverse @eq:ftr-inverse at $t = nT_\mathrm{s}$. So the series of $P$ is $T_\mathrm{s}S$:
$$ T_\mathrm{s}\sum_{n} f(nT_\mathrm{s})\,e^{-i\omega nT_\mathrm{s}} = \sum_{m} \tilde{f}(\omega - m\omega_\mathrm{s}) . $$ {#eq:ftr-copies}
The samples know the spectrum only through the sum of its copies, $\omega_\mathrm{s}$ apart (@fig:ftr-sample-copies). This mirrors @sec:ftr-series-to-transform, where a pulse repeated in the time gave lines in the frequency; here samples taken in the time repeat the spectrum.

::: figure fig:ftr-sample-copies {fig=f4-03-sample-copies width=1}
The spectrum of samples of the Gaussian pulse $e^{-t^2/2\sigma^2}$, the right side of @eq:ftr-copies divided by $\sigma\sqrt{2\pi}$, against $\omega\sigma$. (a) With $T_\mathrm{s} = \sigma$ the copies (thin) lie $2\pi/\sigma$ apart and hardly touch. Their sum (accent) equals the true spectrum (dashed) between the marks at $\pm\omega_\mathrm{s}/2$. (b) With $T_\mathrm{s} = 2\sigma$ the copies lie $\pi/\sigma$ apart and overlap, and the sum stands above the true spectrum near $\pm\omega_\mathrm{s}/2$.
:::

## The sampling theorem

When can the copies be pulled apart again? They do not overlap when the spectrum is zero for $|\omega| \ge \omega_\mathrm{max}$ and the rate is high enough that $\omega_\mathrm{s} > 2\omega_\mathrm{max}$. Between $-\omega_\mathrm{s}/2$ and $\omega_\mathrm{s}/2$ only the copy with $m = 0$ is present, so $\tilde{f} = T_\mathrm{s}S$ there and zero outside. The inverse @eq:ftr-inverse now gives $f$ at every time:
$$ f(t) = \frac{T_\mathrm{s}}{2\pi}\sum_{n} f_n\int_{-\omega_\mathrm{s}/2}^{\omega_\mathrm{s}/2} e^{i\omega(t - nT_\mathrm{s})}\,\mathrm{d}\omega = \sum_{n} f(nT_\mathrm{s})\,\operatorname{sinc}\frac{\pi(t - nT_\mathrm{s})}{T_\mathrm{s}} . $$ {#eq:ftr-reconstruction}
The integral is the one of the rectangle in @eq:ftr-rect, with the time and the frequency swapped. Each sample carries a sinc that is $1$ at its own time and $0$ at every other sample time. The sincs add up to the curve between the samples (@fig:ftr-reconstruct). In the frequency $\nu$ the condition reads $\nu_\mathrm{s} > 2\nu_\mathrm{max}$: a signal with no frequency at or above half the sampling rate is fixed by its samples. This is the **sampling theorem**, which Shannon stated for engineers in 1949 [@shannon1949].

::: figure fig:ftr-reconstruct {fig=f4-03-reconstruct width=1}
The sum @eq:ftr-reconstruction for a signal with no frequency at or above $\nu_\mathrm{s}/2$, against $t/T_\mathrm{s}$. (a) The samples (dots) and the sinc that each one carries (thin). (b) The sum of the sincs (accent) passes through every sample and follows the signal (dashed) between them.
:::

The sincs fall only as $1/t$, so a sample far away still counts, and a real recorder never has the whole sum. It uses a filter that falls faster instead, and a rate a little above $2\nu_\mathrm{max}$ gives the filter room. A CD samples at \qty{44.1}{kHz} for sound up to about \qty{20}{kHz}, which leaves a gap of \qty{2.05}{kHz} below half the rate.

## Aliasing as overlapping copies

When the spectrum reaches past $\omega_\mathrm{s}/2$, the copies overlap and the samples cannot tell them apart. A part of the spectrum at $\omega$ shows up again at $\omega - m\omega_\mathrm{s}$, inside the band. M2, Chapter 9 calls this aliasing and gives its rules for tones. The copies of @eq:ftr-copies also measure how large the error is for a pulse.

::: example ex:ftr-gauss-sampling (How fast to sample a Gaussian pulse)
A Gaussian pulse $e^{-t^2/2\sigma^2}$ has $\sigma = \qty{1.0}{ms}$. (a) Find the lowest sampling rate for which the copies add less than $10^{-6}$ of the peak of the spectrum anywhere between $-\omega_\mathrm{s}/2$ and $\omega_\mathrm{s}/2$. (b) Compare the sum $T_\mathrm{s}\sum_n f_n$ with the area $\sigma\sqrt{2\pi}$ for $T_\mathrm{s} = 2\sigma$ and for $T_\mathrm{s} = \sigma$.

*Estimate.* The spectrum @eq:ftr-gaussian has the width $1/\sigma$ in $\omega$, about \qty{160}{Hz} in $\nu$. To be down by $10^{-6}$ we need a few widths, so the rate should be a few times \qty{160}{Hz}, near \qty{1}{kHz}.

*Solution.* (a) The worst place is the edge of the band, $\omega = \omega_\mathrm{s}/2$. There the copy centred at $\omega_\mathrm{s}$ is as large as the true spectrum. By @eq:ftr-gaussian that is $e^{-\sigma^2\omega_\mathrm{s}^2/8}$ of the peak, so we need
$$ \frac{\sigma^2\omega_\mathrm{s}^2}{8} > \ln 10^6 = 13.8155 , \qquad \sigma\omega_\mathrm{s} > 10.5130 , \qquad T_\mathrm{s} < 0.59766\,\sigma = \qty{0.598}{ms} . $$
The rate must be above $\nu_\mathrm{s} = \qty{1.673}{kHz}$. (b) At $\omega = 0$, @eq:ftr-copies reads $T_\mathrm{s}\sum_n f_n = \tilde{f}(0) + 2\sum_{m \ge 1}\tilde{f}(m\omega_\mathrm{s})$. The first copy dominates, so the relative error of the sum is close to $2e^{-\sigma^2\omega_\mathrm{s}^2/2}$. For $T_\mathrm{s} = 2\sigma$, $\sigma\omega_\mathrm{s} = \pi$ and the error is $2e^{-\pi^2/2} = 0.0144$. For $T_\mathrm{s} = \sigma$, $\sigma\omega_\mathrm{s} = 2\pi$ and the error is $2e^{-2\pi^2} = 5.35 \times 10^{-9}$.

*Check.* Summing the samples directly, $2\sum_n e^{-2n^2} = 2.5426830$ and $\sum_n e^{-n^2/2} = 2.5066282880$, against $\sqrt{2\pi} = 2.5066282746$. The relative errors are $0.01438$ and $5.35 \times 10^{-9}$, as the copies predict. A step as large as $\sigma$ already gives the area to nine digits, because the copies of a Gaussian spectrum fall so fast.
:::

## The discrete transform samples the transform

A computer has $N$ samples, $f_0$ to $f_{N-1}$, and computes the discrete transform $F_k = \sum_{n=0}^{N-1} f_n\,e^{-2\pi ikn/N}$ of M2, Chapter 9. Compare it with $S(\omega)$ at the frequencies $\omega_k = 2\pi k/(NT_\mathrm{s})$, which have $e^{-i\omega_k nT_\mathrm{s}} = e^{-2\pi ikn/N}$. If the signal is zero outside the record, the two sums are the same, and @eq:ftr-copies gives
$$ T_\mathrm{s}F_k = \sum_{m}\tilde{f}(\omega_k - m\omega_\mathrm{s}) \approx \tilde{f}(\omega_k) , \qquad \omega_k = \frac{2\pi k}{NT_\mathrm{s}} . $$ {#eq:ftr-dft-samples}
The discrete transform, times the step, samples the transform. The length $NT_\mathrm{s}$ of the record sets their spacing $2\pi/(NT_\mathrm{s})$ in $\omega$, and the step sets the range $\omega_\mathrm{s}$ before the copies repeat. The values with $k > N/2$ stand for the negative frequencies $\omega_k - \omega_\mathrm{s}$.

Two conditions hide in the $\approx$: the copies must be small, as in @ex:ftr-gauss-sampling, and the signal must fit in the record. A signal cut off at the ends of the record has the spectrum of the cut, which is the leakage of M2, Chapter 9. One more point matters at a jump, where the inverse transform gives the mean of the two sides. A sample taken there should count half (@exr:ftr-dft-decay).

::: figure fig:ftr-dft-samples {fig=f4-03-dft-samples width=1}
The discrete transform of a Gaussian pulse with $\sigma = \qty{1.0}{ms}$, from $N = 32$ samples \qty{0.5}{ms} apart over a record from \qty{-8}{ms} to \qty{8}{ms}. (a) The pulse (dashed) and its samples (dots). (b) The values $T_\mathrm{s}F_k$ divided by $\sigma\sqrt{2\pi}$ (dots), at the frequencies $k \times \qty{62.5}{Hz}$, on the transform @eq:ftr-gaussian (accent), against $\nu$ from \qty{-1}{kHz} to \qty{1}{kHz}. The values with $k > 16$ are drawn at the negative frequencies they stand for.
:::

The sum for $F_k$ costs $N$ products for each of $N$ values, $N^2$ in all. Cooley and Tukey found in 1965 that the work halves when the samples are split into the even and the odd ones [@cooley1965]. Splitting again and again brings it down to about $N\log_2 N$ products. This fast Fourier transform is what makes a spectrum of a million samples take a moment (@exr:ftr-fft-cost).

::: check chk:ftr-sampling
1. Samples are taken every \qty{0.10}{ms}. How far apart are the copies of the spectrum, in hertz?
2. A signal has no frequency above \qty{3}{kHz}. What is the lowest rate at which its samples fix it?
3. A record of 1000 samples is taken at \qty{10}{kHz}. How far apart are the frequencies of its discrete transform?
4. Why does a sum of samples of a Gaussian give its area so well, even when the step is as large as $\sigma$?
:::
