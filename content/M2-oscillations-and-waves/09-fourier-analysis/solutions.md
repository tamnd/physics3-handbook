---
title: Solutions
---

## Check yourself

::: answer chk:fou-ready
1. $\operatorname{Re}\left((a + ib)(\cos\omega t + i\sin\omega t)\right) = a\cos\omega t - b\sin\omega t$, so $\tilde{x} = 3 + 4i$ and $\lvert\tilde{x}\rvert = \sqrt{9 + 16} = 5$.
2. The first integral is $\left[e^{i3\theta}/(3i)\right]_0^{2\pi} = 0$, since $e^{i6\pi} = 1$. The second has the integrand $1$, so it is $2\pi$.
3. The amplitude falls as $e^{-\gamma t/2}$, so it takes $2/\gamma = 2Q/\omega_0 = 2(200)/(2\pi \times \qty{50}{Hz}) = \qty{1.27}{s}$.
4. $\Delta\omega = \gamma$: the full width of the power curve at half its height is the damping rate.
5. The first term has the mean square $\tfrac12(4h/\pi)^2 = 8h^2/\pi^2$, and the wave has the mean square $h^2$. The share is $8/\pi^2 = 0.811$.
:::

::: answer chk:fou-complex-series
1. $c_0 = 2$. The cosine is $\tfrac32 e^{i\omega_1 t} + \tfrac32 e^{-i\omega_1 t}$, so $c_1 = c_{-1} = 1.5$. The sine is $4(e^{i2\omega_1 t} - e^{-i2\omega_1 t})/(2i)$, so $c_2 = -2i$ and $c_{-2} = 2i$.
2. $\sum\lvert c_n\rvert^2 = 4 + 2(1.5)^2 + 2(2)^2 = 4 + 4.5 + 8 = 16.5$.
3. By @eq:fou-conjugate, $c_{-3} = \overline{c_3} = \qty{1.0}{mV} + i\,\qty{1.0}{mV}$. The amplitude is $2\lvert c_3\rvert = 2\sqrt{2}\,\qty{1.0}{mV} = \qty{2.83}{mV}$, at the frequency $3/T = \qty{600}{Hz}$.
:::

::: answer chk:fou-transform
1. By @eq:fou-rect the transform is zero where $ft_w$ is a whole number other than zero: at $\pm\qty{500}{Hz}$, $\pm\qty{1000}{Hz}$, $\pm\qty{1500}{Hz}$ and so on.
2. By @eq:fou-gaussian the transform falls to $e^{-\pi} = 0.043$ of its peak at $f = 1/t_0$. So $t_0 = 1/\qty{250}{Hz} = \qty{4}{ms}$.
3. The amplitude takes $2\tau$ to fall by the factor $e$, so $\tau = \qty{4.0}{s}$. By @eq:fou-note-width the width is $1/(2\pi \times \qty{4.0}{s}) = \qty{0.0398}{Hz}$, and $Q = f_0/\text{width} = \qty{440}{Hz}/\qty{0.0398}{Hz} = 1.1 \times 10^4$. The same comes from $Q = \omega_0\tau = 2\pi(\qty{440}{Hz})(\qty{4.0}{s})$.
:::

::: answer chk:fou-uncertainty
1. By the rough rule @eq:fou-rough-rule, about $1/\qty{20}{ms} = \qty{50}{Hz}$ (a full width). From zero to zero it is $\qty{100}{Hz}$.
2. By @eq:fou-uncertainty, $\sigma_t \ge 1/(4\pi \times \qty{50}{Hz}) = \qty{1.59}{ms}$. Only a Gaussian pulse reaches this value.
3. The transform of the rectangle falls as $1/f$, so $f^2\lvert X\rvert^2$ does not fall at all: on average it stays near $1/(2\pi^2)$. The integral for $\sigma_f^2$ then grows without limit. The far wings are small, but they reach out to every frequency; they come from the two jumps.
:::

::: answer chk:fou-dft
1. The length is $N/f_\mathrm{s} = \qty{5.0}{s}$, the bin width is $1/\qty{5.0}{s} = \qty{0.2}{Hz}$, and the Nyquist frequency is $f_\mathrm{s}/2 = \qty{100}{Hz}$.
2. $\qty{1300}{Hz} - \qty{1000}{Hz} = \qty{300}{Hz}$, and $\qty{1000}{Hz} - \qty{700}{Hz} = \qty{300}{Hz}$ by @eq:fou-alias. Both tones are seen at $\qty{300}{Hz}$.
3. About two bins between them, so the bin must be $\qty{0.25}{Hz}$ and the record $1/\qty{0.25}{Hz} = \qty{4}{s}$ long.
:::

::: answer chk:fou-spectra
1. The pitch differs: the harmonics of the man are closer together. The formants, the hills of the envelope, are about the same, since they belong to the vowel; for the woman they are a little higher, because her vocal tract is shorter.
2. The peaks are $2$, $3$ and $4$ times $\qty{225}{Hz}$, so the pitch is $\qty{225}{Hz}$, though there is no peak there.
3. Two bins of the Hann window in $\qty{50}{Hz}$ means bins of $\qty{25}{Hz}$, so windows of $1/\qty{25}{Hz} = \qty{40}{ms}$.
:::

## Problems

::: answer exr:fou-pwm
(a) $\qty{1.25}{V}$. (b) $\qty{2.25}{V}$ at $\qty{1}{kHz}$ and $\qty{1.59}{V}$ at $\qty{2}{kHz}$. (c) The harmonics 4, 8, 12 and so on: $\qty{4}{kHz}$, $\qty{8}{kHz}$, $\qty{12}{kHz}$.
:::

::: solution exr:fou-pwm
(a) The mean is $c_0 = (\qty{5.0}{V})(1/4) = \qty{1.25}{V}$. (b) By @sec:fou-pulse-train, $Tc_n$ is the transform of one pulse at $f = n/T$. A pulse of height $h$ and width $t_w$ has the transform $ht_w\operatorname{sinc}(ft_w)$ by @eq:fou-rect, so $c_n = (h/4)\operatorname{sinc}(n/4)$. The amplitude of the harmonic $n$ is $2\lvert c_n\rvert = 2(\qty{1.25}{V})\lvert\operatorname{sinc}(n/4)\rvert$. For $n = 1$, $\operatorname{sinc}(1/4) = \sin(\pi/4)/(\pi/4) = 0.900$ and the amplitude is $\qty{2.25}{V}$. For $n = 2$, $\operatorname{sinc}(1/2) = 2/\pi = 0.637$ and the amplitude is $\qty{1.59}{V}$. (c) $\operatorname{sinc}(n/4) = 0$ when $n/4$ is a whole number, so the harmonics 4, 8, 12 and so on are missing.
:::

::: answer exr:fou-rectifier
(b) The mean is $2A/\pi = 0.637A$, and the first two harmonics have $4A/(3\pi) = 0.424A$ and $4A/(15\pi) = 0.0849A$. (c) $8/\pi^2 = 0.811$ in the mean and $16/(9\pi^2) = 0.180$ in the first harmonic. (d) At $\qty{100}{Hz}$, $\qty{200}{Hz}$, $\qty{300}{Hz}$ and so on.
:::

::: solution exr:fou-rectifier
(a) In one period $x = A\sin(\pi t/T)$. Put $u = \pi t/T$ in @eq:fou-coefficients:
$$ c_n = \frac{A}{\pi}\int_0^{\pi}\sin u\,e^{-i2nu}\,\mathrm{d}u = \frac{A}{2\pi i}\int_0^{\pi}\left(e^{i(1 - 2n)u} - e^{-i(1 + 2n)u}\right)\mathrm{d}u . $$
Both $1 - 2n$ and $1 + 2n$ are odd, so $e^{\pm i(1 \mp 2n)\pi} = -1$, and the two integrals are $-2/(i(1 - 2n))$ and $2/(i(1 + 2n))$. Then
$$ c_n = \frac{A}{2\pi i}\cdot\frac{-2}{i}\left(\frac{1}{1 - 2n} + \frac{1}{1 + 2n}\right) = \frac{A}{\pi}\cdot\frac{2}{1 - 4n^2} = \frac{2A}{\pi(1 - 4n^2)} . $$
(b) $c_0 = 2A/\pi = 0.637A$. The amplitude of the harmonic $n$ is $2\lvert c_n\rvert = 4A/(\pi(4n^2 - 1))$: $4A/(3\pi) = 0.424A$ for $n = 1$ and $4A/(15\pi) = 0.0849A$ for $n = 2$. (c) The mean holds $c_0^2/(A^2/2) = (4A^2/\pi^2)/(A^2/2) = 8/\pi^2 = 0.811$. The first harmonic holds $2\lvert c_1\rvert^2/(A^2/2) = 16/(9\pi^2) = 0.180$. Together they hold 99.1 percent. (d) The rectified wave repeats every half period of the mains, $T = \qty{10}{ms}$, so its harmonics are at $n/T = \qty{100}{Hz}$, $\qty{200}{Hz}$ and so on. The hum is at $\qty{100}{Hz}$ and its multiples, not at $\qty{50}{Hz}$.
:::

::: answer exr:fou-triangle-wave
(a) $8A/(\pi^2n^2)$ for odd $n$. (b) $96/\pi^4 = 0.986$, against $0.811$. (c) Its harmonics fall as $1/n^2$, not $1/n$.
:::

::: solution exr:fou-triangle-wave
(a) The wave rises by $2A$ in $T/2$, so its slope is a square wave of height $B = 4A/T$. By @ex:fou-square-wave the slope has $\lvert c_n\rvert = 2B/(\pi n)$ for odd $n$ and zero for even $n$. The slope of the term $c_ne^{in\omega_1 t}$ of the triangle is $in\omega_1c_ne^{in\omega_1 t}$, so the triangle has
$$ \lvert c_n\rvert = \frac{2B}{\pi n}\cdot\frac{1}{n\omega_1} = \frac{2(4A/T)}{\pi n}\cdot\frac{T}{2\pi n} = \frac{4A}{\pi^2n^2} $$
for odd $n$, and its harmonics have the amplitudes $2\lvert c_n\rvert = 8A/(\pi^2n^2)$. For even $n \ne 0$ the slope has $c_n = 0$, so the triangle has none either, and its mean is zero. (b) The fundamental has the mean square $\tfrac12(8A/\pi^2)^2 = 32A^2/\pi^4$. Divided by $A^2/3$ this is $96/\pi^4 = 0.986$. The fundamental holds 98.6 percent of the power, against 81.1 percent for the square wave. (c) The third harmonic of the triangle is $1/9$ of the fundamental, while that of the square wave is $1/3$. The triangle has much less power in the high harmonics, so it sounds softer and rounder, closer to a pure tone. It has corners and no jumps, and @rem:stw-convergence says that corners give coefficients that fall as $1/n^2$.
:::

::: answer exr:fou-triangle-pulse
(b) At $f = k/t_w$ for every whole number $k \ne 0$. $\lvert X\rvert$ falls as $1/f^2$, against $1/f$ for the rectangle. (c) Yes: $\sigma_f = \sqrt{3}/(2\pi t_w) = 0.276/t_w$.
:::

::: solution exr:fou-triangle-pulse
(a) The pulse is even, so the imaginary part of @eq:fou-transform cancels and
$$ X(f) = 2\int_0^{t_w}\left(1 - \frac{t}{t_w}\right)\cos 2\pi ft\,\mathrm{d}t . $$
By parts, $\int_0^{t_w}t\cos 2\pi ft\,\mathrm{d}t = t_w\sin(2\pi ft_w)/(2\pi f) + (\cos 2\pi ft_w - 1)/(2\pi f)^2$. The terms with the sine cancel, and
$$ X(f) = \frac{2(1 - \cos 2\pi ft_w)}{t_w(2\pi f)^2} = \frac{4\sin^2\pi ft_w}{4\pi^2f^2t_w} = t_w\left(\frac{\sin\pi ft_w}{\pi ft_w}\right)^2 = t_w\operatorname{sinc}^2(ft_w) . $$
(b) $X$ is zero where $\sin\pi ft_w = 0$ and $f \ne 0$: at $f = k/t_w$. Between the zeros $\lvert X\rvert$ is at most $1/(\pi^2f^2t_w)$, so it falls as $1/f^2$. The rectangle of @eq:fou-rect falls as $1/f$. The triangle has corners but no jumps. (c) Now $f^2\lvert X\rvert^2$ falls as $1/f^2$, so the integral for $\sigma_f^2$ is finite. It can be found without the transform. The transform of $x'$ is $i2\pi fX$ (by parts), so by @eq:fou-plancherel $\int f^2\lvert X\rvert^2\,\mathrm{d}f = \int x'^2\,\mathrm{d}t/(4\pi^2)$. The slope is $\pm 1/t_w$ over the length $2t_w$, so this is $1/(2\pi^2t_w)$. The energy is $E = 2\int_0^{t_w}(1 - t/t_w)^2\,\mathrm{d}t = 2t_w/3$. So $\sigma_f^2 = 3/(4\pi^2t_w^2)$ and $\sigma_f = 0.276/t_w$. With $\sigma_t = t_w/\sqrt{10} = 0.316t_w$, the product is $0.0872$, above the bound $1/(4\pi) = 0.0796$.
:::

::: answer exr:fou-wine-glass
(a) $Q = 1600$. (b) $\qty{0.579}{s}$. (c) Several seconds, long against $1/\qty{0.55}{Hz} = \qty{1.8}{s}$.
:::

::: solution exr:fou-wine-glass
(a) By @eq:fou-note-width, $Q = f_0/\text{width} = \qty{880}{Hz}/\qty{0.55}{Hz} = 1600$. (b) The same equation gives $\tau = 1/(2\pi \times \qty{0.55}{Hz}) = \qty{0.289}{s}$, the decay time of the energy. The amplitude falls by the factor $e$ in $2\tau = \qty{0.579}{s}$. (c) A record of length $T$ has bins $1/T$ wide, and with the Hann window even a pure tone makes a peak about two bins wide on each side. To show a line $\qty{0.55}{Hz}$ wide with its true shape, the bins must be several times narrower than $\qty{0.55}{Hz}$. So the record must be long against $1/\qty{0.55}{Hz} = \qty{1.8}{s}$: about 5 to $\qty{10}{s}$, which holds the whole ring.
:::

::: answer exr:fou-birdsong
(a) About $\qty{67}{Hz}$. (b) No, not reliably: the peaks overlap. (c) About $\qty{40}{ms}$.
:::

::: solution exr:fou-birdsong
(a) By @eq:fou-rough-rule the width is about $1/\qty{15}{ms} = \qty{67}{Hz}$; from zero to zero it is $\qty{133}{Hz}$. (b) The notes are $\qty{50}{Hz}$ apart, less than the width of each peak. If both birds sing at once, the spectrum shows one broad peak. A single note gives a peak whose centre is $\qty{50}{Hz}$ off, but that is less than its width, and noise moves the centre easily. (c) With the Hann window two peaks need about two bins between them, so bins of $\qty{25}{Hz}$ and notes of $1/\qty{25}{Hz} = \qty{40}{ms}$. This is a rough length, as the rule is.
:::

::: answer exr:fou-laser-pulse
(a) $\sigma_f \ge \qty{7.96e12}{Hz}$. (b) $0.0212$ of the frequency $\qty{3.75e14}{Hz}$, and $\sigma_\lambda \approx \qty{17}{nm}$. (c) A single colour has a single frequency, and a wave of a single frequency never ends.
:::

::: solution exr:fou-laser-pulse
(a) By @eq:fou-uncertainty, $\sigma_f \ge 1/(4\pi \times \qty{10e-15}{s}) = \qty{7.96e12}{Hz}$. (b) The light has $f = \const{c}/\lambda = \const{c}/(\qty{800e-9}{m}) = \qty{3.75e14}{Hz}$, so $\sigma_f/f = 0.0212$. Since $\lambda = \const{c}/f$, a small change of $f$ changes $\lambda$ by the same fraction, and $\sigma_\lambda = 0.0212 \times \qty{800}{nm} = \qty{17}{nm}$. (c) The pulse is about $(\qty{10e-15}{s})(\qty{3.75e14}{Hz}) = 3.75$ cycles long in root mean square terms. A wave of one frequency goes on for ever, and by @eq:fou-uncertainty a pulse a few cycles long must hold a band of frequencies at least 2 percent wide. Such a pulse is made by a laser that sends out many colours at once, with their phases locked together.
:::

::: answer exr:fou-gabor-bound
$\sigma_t\sigma_f \ge 1/(4\pi)$, with equality only when $x' = -kt\,x$ for a constant $k > 0$, that is for the Gaussian $x = Ce^{-kt^2/2}$.
:::

::: hint exr:fou-gabor-bound
Since $xx' = \tfrac12(x^2)'$, integration by parts gives $\int tx\,x'\,\mathrm{d}t = -\tfrac12\int x^2\,\mathrm{d}t = -E/2$. The transform of $x'$ is $i2\pi fX$, so by @eq:fou-plancherel $\int x'^2\,\mathrm{d}t = 4\pi^2\int f^2\lvert X\rvert^2\,\mathrm{d}f = 4\pi^2E\sigma_f^2$. Also $\int t^2x^2\,\mathrm{d}t = E\sigma_t^2$. Put these into the inequality and take the square root. Cauchy and Schwarz give an equality only when $v$ is a constant times $u$.
:::

::: answer exr:fou-heart-rate
(a) $N = 600$, $\delta f = \qty{0.05}{Hz}$ and $f_\mathrm{s}/2 = \qty{15}{Hz}$. (b) 72 beats per minute. (c) To about half a bin, $\pm 1.5$ beats per minute; a longer record makes it more precise.
:::

::: solution exr:fou-heart-rate
(a) $N = 30 \times 20 = 600$ samples. By @eq:fou-bin the bin width is $1/\qty{20}{s} = \qty{0.05}{Hz}$, and the Nyquist frequency is $\qty{15}{Hz}$. (b) The bin 24 is at $24 \times \qty{0.05}{Hz} = \qty{1.20}{Hz}$, which is $1.20 \times 60 = 72$ beats per minute. (c) The true rate can lie anywhere within about half a bin of the peak, $\pm\qty{0.025}{Hz}$, which is $\pm 1.5$ beats per minute. A record of $\qty{60}{s}$ has bins of $\qty{0.0167}{Hz}$ and gives $\pm 0.5$ beats per minute, if the heart keeps a steady rate that long. The heights of the two bins next to the peak can also be used to place the peak between the bins.
:::

::: answer exr:fou-lamp-flicker
(a) At $\qty{10}{Hz}$. (b) A steady lamp. (c) 20, 25, 33.3 and 50 frames per second.
:::

::: solution exr:fou-lamp-flicker
(a) By @sec:fou-nyquist the samples cannot tell $f$ from $f$ minus a whole multiple of $f_\mathrm{s}$. At $f_\mathrm{s} = 30$ per second the flicker at $\qty{100}{Hz}$ is seen at $\lvert\qty{100}{Hz} - 3 \times \qty{30}{Hz}\rvert = \qty{10}{Hz}$, a slow pulsing of the lamp in the film. (b) At 25 frames per second, $\qty{100}{Hz} - 4 \times \qty{25}{Hz} = 0$. Each frame catches the flicker at the same phase, so the lamp looks steady. Its brightness in the film depends on that phase. (c) The film is steady when the flicker is a whole multiple of the frame rate, $f_\mathrm{s} = \qty{100}{Hz}/k$. Between 20 and 60 per second this gives $k = 2, 3, 4, 5$: 50, 33.3, 25 and 20 frames per second.
:::

::: answer exr:fou-hann-bins
(b) $\lvert X_{j_0}\rvert = NA/4$ and $\lvert X_{j_0\pm1}\rvert = NA/8$. (c) $2(NA/4)/(N/2) = A$.
:::

::: solution exr:fou-hann-bins
(a) $\sin^2\theta = \tfrac12(1 - \cos 2\theta)$ and $\cos 2\theta = \tfrac12(e^{i2\theta} + e^{-i2\theta})$, which gives the form asked for with $\theta = \pi n/N$. The sum of $e^{\pm i2\pi n/N}$ over $n = 0, \dots, N - 1$ is a sum of $N$ points spaced evenly round the unit circle, which is zero. So $\sum_n w_n = N/2$. (b) Write the tone as $\tfrac{A}{2}\left(e^{i2\pi j_0n/N} + e^{-i2\pi j_0n/N}\right)$. Times the window, the first half is
$$ \frac{A}{4}e^{i2\pi j_0n/N} - \frac{A}{8}e^{i2\pi(j_0 + 1)n/N} - \frac{A}{8}e^{i2\pi(j_0 - 1)n/N} . $$
In @eq:fou-dft, $\sum_n e^{i2\pi kn/N}e^{-i2\pi jn/N}$ is $N$ for $j = k$ and zero for the other bins, by the same sum round the circle. So this half gives $X_{j_0} = NA/4$, $X_{j_0\pm1} = -NA/8$, and zero in the other bins. The second half of the tone gives bins near $N - j_0$, far from $j_0$ unless the tone is near zero or the Nyquist frequency. (c) The amplitude is $2\lvert X_{j_0}\rvert/\sum_n w_n = 2(NA/4)/(N/2) = A$.
:::

::: answer exr:fou-tide-length
(a) About $\qty{55}{d}$, $\qty{1322}{h}$. (b) Yes, about three bins: $\qty{83}{d}$. (c) About $\qty{364}{d}$, a year.
:::

::: solution exr:fou-tide-length
(a) N2 is $\qty{1.9323}{d^{-1}} - \qty{1.8960}{d^{-1}} = \qty{0.0363}{d^{-1}}$ from M2. Two bins in this gap need bins of $\qty{0.0182}{d^{-1}}$, and a record of $2/\qty{0.0363}{d^{-1}} = \qty{55.1}{d}$, or $\qty{1322}{h}$. (b) The two-bin rule is for lines of similar size. A line about $20\log_{10}6 = 16$ dB weaker than its neighbour showed only a small peak at $2.1$ bins and stood clear at $3.1$ bins in @fig:fou-resolution. So the record should give about three bins: $3/\qty{0.0363}{d^{-1}} = \qty{83}{d}$, close to three months. (c) K2 and S2 are $\qty{0.0055}{d^{-1}}$ apart, so two bins need $2/\qty{0.0055}{d^{-1}} = \qty{364}{d}$, about a year. K2 is also much weaker than S2, so a year is the least. This is why tide tables are made from a year of record or more.
:::

::: answer exr:fou-fft-time
(a) $\qty{1100}{s}$, about 18 minutes. (b) $\qty{0.021}{s}$. (c) About $52\,000$ times.
:::

::: solution exr:fou-fft-time
(a) $N^2 = 2^{40} = 1.10 \times 10^{12}$ products, at $10^9$ a second: $\qty{1100}{s}$, or $\qty{18.3}{min}$. (b) $N\log_2 N = 2^{20} \times 20 = 2.10 \times 10^7$ products: $\qty{0.021}{s}$. (c) The ratio is $N/\log_2 N = 2^{20}/20 = 52\,429$.
:::

::: answer exr:fou-helium-voice
(a) It stays the same. (b) They rise by the factor 1.8: $\qty{1314}{Hz}$, $\qty{1962}{Hz}$ and $\qty{4392}{Hz}$. (c) The envelope of the harmonics moves up, while their spacing stays the same.
:::

::: solution exr:fou-helium-voice
(a) The pitch is the rate at which the vocal folds open and close (@sec:fou-voice). It does not depend on the gas, so the harmonics stay where they are. (b) The formants are resonances of the vocal tract. Their frequencies go as the speed of sound over a length, like those of the tube of Chapter 8. With 1.8 times the speed they are 1.8 times higher: $1.8 \times \qty{730}{Hz} = \qty{1314}{Hz}$, $1.8 \times \qty{1090}{Hz} = \qty{1962}{Hz}$ and $1.8 \times \qty{2440}{Hz} = \qty{4392}{Hz}$. (c) The ear hears the spacing of the harmonics as the pitch, and the shape of the envelope as the vowel and the size of the speaker. In helium the strongest harmonics are higher in the series than in air. The envelope belongs to a person with a vocal tract 1.8 times shorter, so the voice sounds small and strange at the same pitch.
:::

::: answer exr:fou-chirp-window
(a) $(\qty{1e7}{Hz/s})\,t_w$. (b) $t_w = \qty{0.32}{ms}$, and the trace is about $\qty{3.2}{kHz}$ wide. (c) A short window blurs the frequency, and a long one lets the frequency move during the window.
:::

::: solution exr:fou-chirp-window
(a) The call falls by $\qty{20}{kHz}$ in $\qty{2}{ms}$, at the rate $r = \qty{1e7}{Hz/s}$. In one window it moves by $rt_w$. (b) $rt_w = 1/t_w$ gives $t_w = 1/\sqrt{r} = \qty{3.2e-4}{s}$, and then both widths are $\sqrt{r} = \qty{3.2}{kHz}$. The trace is about this wide, or a little more, as the two widths add. (c) The thickness is about $rt_w + 1/t_w$. A shorter window makes $1/t_w$ larger, and a longer one makes $rt_w$ larger. The sum is smallest where the two terms are equal, which is the $t_w$ of (b). This is the trade of @sec:fou-spectrogram.
:::
