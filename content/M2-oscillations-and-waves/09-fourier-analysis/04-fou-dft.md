---
title: The discrete Fourier transform
---

A phone does not record a signal $x(t)$ for all times. It records numbers: the value of the signal at equal steps in time, for a finite time. M1 Chapter 1 met such records from the sensors of a phone (@sec:sampling). This section finds the spectrum of a record of samples, and the two traps that come with it.

## Samples and the DFT {#sec:fou-samples}

A record has $N$ samples $x_n = x(n\Delta t)$ for $n = 0, 1, \dots, N - 1$, taken at the [sample rate]{.idx} $f_\mathrm{s} = 1/\Delta t$. Its length is $N\Delta t$. @fig:fou-sampling shows a record of 16 samples. The integral @eq:fou-transform over the record becomes a sum, and the frequencies that fit a whole number of times into the record are $j/(N\Delta t)$.

::: figure fig:fou-sampling {fig=m2-09-sampling width=1}
A signal (grey) and the 16 samples of a record (dots), taken at the steps $\Delta t$ over the length $N\Delta t$. Everything between the dots is lost.
:::

::: definition def:fou-dft (Discrete Fourier transform)
The **discrete Fourier transform** (DFT) of $N$ samples $x_n$ is the set of $N$ complex numbers
$$ X_j = \sum_{n=0}^{N-1} x_n\,e^{-i2\pi jn/N} , \qquad j = 0, 1, \dots, N - 1 . $$ {#eq:fou-dft}
The samples come back by the inverse transform
$$ x_n = \frac{1}{N}\sum_{j=0}^{N-1} X_j\,e^{i2\pi jn/N} . $$ {#eq:fou-idft}
The number $X_j$ belongs to the frequency $j\,\delta f$, where
$$ \delta f = \frac{f_\mathrm{s}}{N} = \frac{1}{N\Delta t} $$ {#eq:fou-bin}
is the [bin width]{.idx}, one over the length of the record.
:::

The inverse needs the factor $1/N$ for the same reason as @eq:fou-coefficients needs $1/T$. The sum over $n$ of $e^{i2\pi(j - j')n/N}$ is $N$ when $j = j'$ and $0$ otherwise, since the $N$ terms are points spread evenly round the unit circle (math3:C6). The DFT is the series @eq:fou-series of the record, if the record is taken to repeat with the period $N\Delta t$. A tone $A\cos(2\pi j_0 n/N)$ with a whole number $j_0$ of cycles in the record gives $\lvert X_{j_0}\rvert = NA/2$ and zero in every other bin below $N/2$. So $2\lvert X_j\rvert/N$ is the amplitude of a tone in the bin $j$. Parseval's identity becomes $\sum_j\lvert X_j\rvert^2 = N\sum_n \lvert x_n\rvert^2$.

::: example ex:fou-audio-bins (One second of audio)
A phone records sound at $f_\mathrm{s} = \qty{48}{kHz}$. A recording of $\qty{1.0}{s}$ has $N = 48\,000$ samples. Find the bin width, and the highest frequency the DFT can show.

By @eq:fou-bin, $\delta f = 1/(N\Delta t) = 1/\qty{1.0}{s} = \qty{1.0}{Hz}$. The bins are $\qty{1}{Hz}$ apart whatever the sample rate: only the length of the record counts. The highest frequency is $f_\mathrm{s}/2 = \qty{24}{kHz}$, for the reason given below, a little above the upper limit of human hearing near $\qty{20}{kHz}$. A recording of $\qty{0.1}{s}$ at the same rate has bins $\qty{10}{Hz}$ apart. Its peaks are ten times wider, as @sec:fou-bursts predicts for a burst ten times shorter.
:::

## The Nyquist frequency and aliasing {#sec:fou-nyquist}

The bins above $N/2$ are not new frequencies. For real samples, @eq:fou-dft gives $X_{N - j} = \overline{X_j}$, the same mirror as @eq:fou-conjugate: the bin $N - j$ stands for the frequency $-j\,\delta f$. @fig:fou-dft-comb shows the comb of bins of 16 samples of two tones. The bins up to $N/2$ carry the information; the rest is their mirror.

::: figure fig:fou-dft-comb {fig=m2-09-dft-comb width=1}
The DFT of 16 samples of two tones, with 3 and 5 cycles in the record. The bars above the bin $N/2 = 8$ (grey) mirror those below it and stand for negative frequencies. Find each tone and its mirror.
:::

There is a more basic reason why no frequency above $f_\mathrm{s}/2$ can be seen. A cosine at the frequency $f_\mathrm{s} - f$ has, at the sample times $n\Delta t$, the phase $2\pi(f_\mathrm{s} - f)n\Delta t = 2\pi n - 2\pi fn\Delta t$, and the whole turns $2\pi n$ do not matter. So
$$ \cos\left(2\pi(f_\mathrm{s} - f)n\Delta t\right) = \cos\left(2\pi fn\Delta t\right) \quad \text{for every } n . $$ {#eq:fou-alias}
The samples of the two cosines are the same numbers, and no computation on the samples can tell them apart. The same holds for $f + f_\mathrm{s}$, $f + 2f_\mathrm{s}$ and so on.

::: definition def:fou-nyquist (Nyquist frequency)
The **Nyquist frequency** of a record is half its sample rate, $f_\mathrm{s}/2$. A signal at a frequency above it gives the same samples as a signal below it, and is seen at the alias frequency $\lvert f - kf_\mathrm{s}\rvert$, where $k$ is the whole number that makes this smallest.
:::

Chapter 5 met the same effect in space (@def:chn-aliasing). On a chain of masses a distance $a$ apart, a wave with a wavenumber above $\pi/a$ moves the masses exactly as a longer wave does, because only the positions of the masses count. Here only the sample times count. @fig:fou-aliasing shows a tone at $\qty{300}{Hz}$ and one at $\qty{100}{Hz}$ through the same samples, and the frequency that a DFT reports for each tone from $0$ to $\qty{800}{Hz}$.

::: figure fig:fou-aliasing {fig=m2-09-aliasing width=1 interactive=fou-aliasing}
Aliasing at $f_\mathrm{s} = \qty{400}{Hz}$. (a) Tones at $\qty{300}{Hz}$ (grey) and $\qty{100}{Hz}$ (accent) and the samples, which lie on both. (b) The frequency of the largest peak of the DFT against the frequency of the tone; the dots are computed by the program of @sim:fou-fourier. Follow the line as it folds back at $f_\mathrm{s}/2$.
:::

::: example ex:fou-accelerometer (The accelerometer of a phone)
The [accelerometer]{.idx key="accelerometer!of a phone"} of a phone samples at $f_\mathrm{s} = \qty{400}{Hz}$. The phone lies on a washing machine whose motor shakes it at $\qty{300}{Hz}$. What does the spectrum of the record show?

The Nyquist frequency is $\qty{400}{Hz}/2 = \qty{200}{Hz}$, below $\qty{300}{Hz}$. By @eq:fou-alias the shake is seen at $\qty{400}{Hz} - \qty{300}{Hz} = \qty{100}{Hz}$. The spectrum shows a clean peak at $\qty{100}{Hz}$, and nothing in the record says that it is false. To measure the shake, sample above $\qty{600}{Hz}$, or remove everything above $f_\mathrm{s}/2$ with a [filter before sampling]{.idx key="anti-aliasing filter"}. Good recorders of sound do the second: they filter out the sound above about $\qty{20}{kHz}$ before they sample at $\qty{48}{kHz}$.
:::

[The wheels of a cart]{.idx key="wagon-wheel effect"} in a film turn slowly backward while the cart drives forward. A film takes 24 frames a second, a sample rate. A wheel with four spokes looks the same after a quarter turn. If it turns $80^\circ$ between two frames, each spoke lands $10^\circ$ behind where the spoke before it was, and the eye matches the nearest spokes, as in @fig:fou-wagon-wheel. The true motion of $80^\circ$ a frame is above the Nyquist limit of $45^\circ$ a frame, and its alias is $-10^\circ$ a frame.

::: figure fig:fou-wagon-wheel {fig=m2-09-wagon-wheel width=1}
A wheel with four spokes that turns $80^\circ$ forward between two frames of a film. One spoke is drawn in colour; the grey dashed spokes are where the spokes were in the first frame. Compare the turn of the coloured spoke with the turn of the spoke nearest to the top.
:::

## Leakage and the Hann window {#sec:fou-leakage}

The DFT treats the record as if it repeated. A tone with a whole number of cycles in the record repeats smoothly, and it falls in one bin. A tone with $100.5$ cycles in the record does not: the copy of the record that follows starts at a different phase, and the repeated signal has a jump at each joint. A jump has a spectrum that falls slowly, as $1/f$ (@rem:stw-convergence). The power of the tone leaks out of its bin into many others.

::: definition def:fou-leakage (Spectral leakage)
**Spectral leakage** is the spread of the power of a tone into bins far from its frequency, when the record does not hold a whole number of its cycles. Its cause is the jump between the end of the record and its start, which the DFT sees as joined.
:::

The cure is to make the record start and end at zero. Multiply the samples by a [window]{.idx key="window function"} $w_n$ that rises smoothly from zero and falls back to zero. The most common one is the [Hann window]{.idx},
$$ w_n = \sin^2\frac{\pi n}{N} . $$ {#eq:fou-hann}
The amplitude of a tone is then $2\lvert\sum_n w_nx_ne^{-i2\pi jn/N}\rvert/\sum_n w_n$, which gives $A$ for a tone on a bin with or without the window. @fig:fou-leakage shows a tone on a bin and a tone half way between two bins, at 1024 samples per second for $\qty{1}{s}$. Half way between two bins and with no window, the tallest bin is $0.638$ of the true amplitude, and 20 bins away the leakage is still $1.8 \times 10^{-2}$. With the Hann window the tallest bin is $0.849$, and 20 bins away the leakage is $4.3 \times 10^{-5}$, four hundred times smaller.

::: figure fig:fou-leakage {fig=m2-09-leakage width=1 interactive=fou-window}
The DFT of $\qty{1}{s}$ of a tone at 1024 samples per second, in decibels below the amplitude of the tone, from the program of @sim:fou-fourier. (a) A tone at $\qty{100}{Hz}$, on a bin. (b) A tone at $\qty{100.5}{Hz}$, half way between two bins, with no window (hollow dots) and with the Hann window (accent). Compare how fast each spectrum falls away from the tone.
:::

The window has a price. It makes the record shorter in effect, since it weights the middle more than the ends, and by @sec:fou-bursts a shorter record gives a wider peak. With the Hann window the peak of a tone reaches out to $2\,\delta f$ on each side before its first zero, against $\delta f$ with no window.

## Resolution: when are two lines two peaks? {#sec:fou-resolution}

Two tones whose frequencies differ by $\Delta$ give two peaks only if the peaks do not overlap too much. @fig:fou-resolution shows two tones $1.1$, $2.1$ and $3.1$ bins apart, with the Hann window. When the tones are of equal size, they make one broad peak at $1.1$ bins and two peaks at $2.1$ bins. When the second tone is $16.5$ dB weaker, at $2.1$ bins it makes only a small peak on the side of the large one. With another phase between the two tones it can make only a shoulder. At $3.1$ bins it stands clear. So whether two lines show depends on their spacing and also on their sizes.

::: figure fig:fou-resolution {fig=m2-09-resolution width=1}
The Hann spectra of two tones, $1.1$, $2.1$ and $3.1$ bins apart, in decibels below the largest value. Solid: two tones of equal size. Dashed: the second tone $16.5$ dB weaker. The ticks mark the two frequencies. Find the spacing at which each pair first shows two peaks.
:::

The rule in plain words: with the Hann window, two lines need about [two bins between them]{.idx key="resolution of a spectrum"}. Since a bin is $1/(N\Delta t)$, the record must be about twice $1/\Delta$ long, and longer still when one line is much weaker than its neighbour.

::: example ex:fou-tide-resolution (A month of tides)
The [tide gauge]{.idx} at Boston gives one height each hour, and the record of January 2025 has 744 hours, $\qty{31}{d}$ (@fig:tide-gauge-record). Its main lines are M2 at $\qty{1.9323}{d^{-1}}$ (cycles per day), S2 at $\qty{2.0000}{d^{-1}}$, N2 at $\qty{1.8960}{d^{-1}}$, K1 at $\qty{1.0027}{d^{-1}}$ and O1 at $\qty{0.9295}{d^{-1}}$. Which pairs can the Hann spectrum of this record separate?

By @eq:fou-bin the bin width is $1/\qty{31}{d} = \qty{0.0323}{d^{-1}}$. M2 and S2 are $\qty{2.0000}{d^{-1}} - \qty{1.9323}{d^{-1}} = \qty{0.0677}{d^{-1}}$ apart, which is $0.0677/0.0323 = 2.1$ bins. Two bins need $2/\qty{0.0677}{d^{-1}} = \qty{29.5}{d}$ of record, which this record barely reaches. K1 and O1 are $\qty{0.0732}{d^{-1}}$ apart, $2.27$ bins, and need $\qty{27.3}{d}$: they are barely resolved, close to the case of S2. N2 is $\qty{0.0363}{d^{-1}}$ from M2, $1.1$ bins, so in this record N2 and M2 make one peak. @sec:fou-tides shows what the spectrum does with each pair.
:::

## The fast Fourier transform {#sec:fou-fft}

@eq:fou-dft has $N$ terms for each of the $N$ bins, so the direct sum takes $N^2$ products. For $N = 2^{16} = 65\,536$ samples, about $\qty{1.4}{s}$ of audio, that is $4.3 \times 10^9$ products. In 1965 Cooley and Tukey published a way to split the sum into two sums over the even and the odd samples, each a DFT of half the length, and to repeat the split [@cooley1965]. The [fast Fourier transform]{.idx} (FFT) needs about $N\log_2 N$ products, $1.05 \times 10^6$ for $N = 2^{16}$, which is $4096$ times fewer (math3:C6). Every spectrum app on a phone runs an FFT many times a second.

::: simulation sim:fou-fourier (The DFT of tones, bursts, a note and the tide) {sim=fourier}
The program `sims/M2/fourier` computes the DFT by the direct sum and by an FFT, and the amplitude at any frequency with no window or with the Hann window. The FFT agrees with the direct sum to $7.6 \times 10^{-13}$ for 1024 samples, the inverse @eq:fou-idft gives back the samples to $3.3 \times 10^{-15}$, and Parseval's identity holds to $2.1 \times 10^{-15}$. A tone on a bin gives one peak of height $1.000000000000$, and the largest other bin is $1.3 \times 10^{-14}$. A tone half way between two bins gives the peaks $0.6383$ with no window and $0.8488$ with the Hann window. At 400 samples per second, every tone from $\qty{10}{Hz}$ to $\qty{790}{Hz}$ has its peak at its alias, and the samples of tones at $\qty{130}{Hz}$ and $\qty{270}{Hz}$ agree to $3.7 \times 10^{-13}$. For the bursts of 3, 10 and 30 cycles of $\qty{100}{Hz}$, the length times the distance to the first zero is $1.0000$. The note $e^{-\gamma t/2}\cos(2\pi \times \qty{100}{Hz} \times t)$ with $\gamma = \qty{4}{s^{-1}}$ has the full width $\qty{0.636622}{Hz}$ at half power, against $\gamma/2\pi = \qty{0.636620}{Hz}$, and so $Q = 157.08$. The flag `-gamma` of the program sets the rate $\gamma/2$ of the amplitude, $\qty{2}{s^{-1}}$ here. The program also computes the spectrum of the tide record of @sec:fou-tides. Change the bursts with the flag `-cycles` and the decay with `-gamma`.
:::

::: check chk:fou-dft
1. A record has $N = 1000$ samples at $f_\mathrm{s} = \qty{200}{Hz}$. Find its length, its bin width and its Nyquist frequency.
2. At $f_\mathrm{s} = \qty{1000}{Hz}$, at which frequency is a tone of $\qty{1300}{Hz}$ seen? And a tone of $\qty{700}{Hz}$?
3. Two tones are $\qty{0.5}{Hz}$ apart and of equal size. About how long must a record be to show two peaks with the Hann window?
:::
