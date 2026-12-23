---
title: Time and frequency
---

Let a steady note sound for a shorter and shorter time. In the end you hear a click, with no note in it. @sec:fou-transform found this pattern three times. A rectangular pulse of width $t_w$ has its first zeros at $\pm 1/t_w$. A Gaussian with $t_0$ in time has $1/t_0$ in frequency. A note that dies away in the time $\tau$ has a line of width $1/(2\pi\tau)$. A signal that is short in time is wide in frequency. This section turns the pattern into a rule and a theorem.

## Tone bursts {#sec:fou-bursts}

Switch a tone of frequency $f_0$ on for the time $t_w$ and then off. The [burst]{.idx key="tone burst"} is the tone times a rectangle of width $t_w$. Multiplying a signal by $e^{i2\pi f_0t}$ moves its transform by $f_0$, because the exponentials in @eq:fou-transform combine to $e^{-i2\pi(f - f_0)t}$. So near $f_0$ the spectrum of the burst is @eq:fou-rect moved to $f_0$:
$$ \lvert X(f)\rvert \propto \left\lvert\operatorname{sinc}\left((f - f_0)t_w\right)\right\rvert , $$
with its first zeros at $f_0 \pm 1/t_w$. @fig:fou-bursts shows bursts of 3, 10 and 30 cycles of a tone at $\qty{100}{Hz}$. The longer the burst, the narrower its peak. The program of @sim:fou-fourier finds the first zeros at $\qty{33.3333}{Hz}$, $\qty{10.0000}{Hz}$ and $\qty{3.3333}{Hz}$ from the tone, and the length times this distance is $1.0000$ for each burst.

::: figure fig:fou-bursts {fig=m2-09-bursts width=1 interactive=fou-uncertainty}
Bursts of 3, 10 and 30 cycles of a tone at $\qty{100}{Hz}$ (left) and their spectra, divided by the value at $\qty{100}{Hz}$ (right), from the program of @sim:fou-fourier. The dots on the axis are the first zeros. Compare the length of each burst with the width of its peak.
:::

The width of a peak can be measured in more than one way. From the first zero on one side to the first zero on the other, the peak of a burst is $2/t_w$ wide. At half of its power, where $\operatorname{sinc}^2 = 1/2$, it is $0.886/t_w$ wide. Whichever full width $f_w$ we pick, its product with the full length $t_w$ is a number close to 1:
$$ t_w f_w \approx 1 . $$ {#eq:fou-rough-rule}
This is a rough rule, not a law. The number on the right depends on the shape of the pulse and on how the widths are measured: for the burst it is $0.886$ at half power and $2$ from zero to zero.

## The exact bound {#sec:fou-bound}

A sharp statement needs a sharp definition of width. Use the energy $\lvert x(t)\rvert^2$ as a weight in time and $\lvert X(f)\rvert^2$ as a weight in frequency. By @eq:fou-plancherel both weights have the same total, the energy $E = \int\lvert x\rvert^2\,\mathrm{d}t$.

::: definition def:fou-uncertainty (Time-frequency uncertainty relation)
The root mean square widths of a signal in time and in frequency are
$$ \sigma_t^2 = \frac{1}{E}\int_{-\infty}^{\infty} (t - \bar{t})^2\,\lvert x(t)\rvert^2\,\mathrm{d}t , \qquad \sigma_f^2 = \frac{1}{E}\int_{-\infty}^{\infty} (f - \bar{f})^2\,\lvert X(f)\rvert^2\,\mathrm{d}f , $$
where $\bar{t}$ and $\bar{f}$ are the mean time and the mean frequency with the same weights. The **time-frequency uncertainty relation** says that for every signal
$$ \sigma_t\,\sigma_f \ge \frac{1}{4\pi} , $$ {#eq:fou-uncertainty}
with equality only for a Gaussian, $e^{-\pi t^2/t_0^2}$ moved in time and in frequency.
:::

[Gabor]{.idx key="Gabor, Dennis"} derived @eq:fou-uncertainty for signals in 1946 [@gabor1946], from the inequality of [Cauchy and Schwarz]{.idx key="Cauchy-Schwarz inequality"} and @eq:fou-plancherel. For a burst of a tone, apply it to the peak at $f_0$ by itself: the shift by $f_0$ does not change $\sigma_f$. Check the equality for the Gaussian. The weight $\lvert x\rvert^2 = e^{-2\pi t^2/t_0^2}$ is a normal curve with $\sigma_t = t_0/(2\sqrt{\pi})$, and by @eq:fou-gaussian the weight $\lvert X\rvert^2 = t_0^2e^{-2\pi t_0^2f^2}$ has $\sigma_f = 1/(2\sqrt{\pi}\,t_0)$. The product is $1/(4\pi) = 0.0796$.

Other pulses do worse. @fig:fou-widths draws three pulses with the same $\sigma_t$. A two-sided exponential $e^{-\lvert t\rvert/a}$ has $\sigma_t\sigma_f = 1/(2\sqrt{2}\,\pi) = 0.113$, and a smooth [Hann pulse]{.idx} $\cos^2(\pi t/L)$ on $\lvert t\rvert < L/2$ has $0.0817$, close to the bound. The rectangle has a finite $\sigma_t$ but an infinite $\sigma_f$. Its $\lvert X\rvert^2$ falls only as $1/f^2$, so the integral of $f^2\lvert X\rvert^2$ does not converge. The jumps at the edges need ever higher frequencies. For a rectangle, @eq:fou-rough-rule with full widths is the useful statement.

::: figure fig:fou-widths {fig=m2-09-widths width=1}
(a) Three pulses with the same root mean square width $\sigma_t = \qty{1}{ms}$. (b) The plane of $\sigma_t$ and $\sigma_f$, on logarithmic axes. No signal lies in the shaded region; the line is the bound @eq:fou-uncertainty. The dots are a Gaussian, a two-sided exponential and a Hann pulse, at three different widths. See which pulse sits on the line.
:::

::: example ex:fou-click (The spectrum of a click)
A click from a speaker is a rectangular pulse of pressure $\qty{1.0}{ms}$ long. Up to which frequency does its spectrum reach? How does it change for a click of $\qty{0.25}{ms}$?

By @eq:fou-rect the spectrum is $t_w\lvert\operatorname{sinc}(ft_w)\rvert$, with its main lobe from $0$ to the first zero at $1/t_w = \qty{1}{kHz}$. The integral of $\operatorname{sinc}^2$ over the main lobe holds $90$ percent of the energy, so most of the sound of the click is below $\qty{1}{kHz}$, with weaker side lobes above. The click of $\qty{0.25}{ms}$ has its first zero at $\qty{4}{kHz}$. At low frequency its spectrum is a quarter as strong, since its area is a quarter as large, but it reaches four times as high. It sounds thinner and brighter. Neither click has a pitch: its energy is spread over a band about $1/t_w$ wide, with no line in it. @fig:fou-click draws both spectra.
:::

::: figure fig:fou-click {fig=m2-09-click width=1}
(a) Two rectangular clicks of the same height, $\qty{1}{ms}$ and $\qty{0.25}{ms}$ long. (b) Their spectra, divided by the value of the longer click at $f = 0$. The dots mark the first zeros. Compare the heights at low frequency and the reach to high frequency.
:::

The bound gives a floor for any shape. A click with $\sigma_t = \qty{0.3}{ms}$ has $\sigma_f \ge 1/(4\pi \times \qty{0.3}{ms}) = \qty{265}{Hz}$, and only a Gaussian click reaches the floor.

## A short note has no sharp pitch {#sec:fou-short-note}

Now you can answer the two questions of @fig:fou-predict. The burst of four cycles of $\qty{440}{Hz}$ lasts $4/\qty{440}{Hz} = \qty{9.1}{ms}$. By @eq:fou-rough-rule its peak is about $1/\qty{9.1}{ms} = \qty{110}{Hz}$ wide. The next note up, $\mathrm{A}\sharp$, is at $\qty{466}{Hz}$, only $\qty{26}{Hz}$ away, so the peak covers several notes, and the burst sounds like a click with a vague pitch. The burst of forty cycles lasts $\qty{91}{ms}$, and its peak is about $\qty{11}{Hz}$ wide, less than half a semitone. Its pitch is clear. The longer burst has a peak ten times narrower. No instrument can play a note that is both short and sharp in pitch; a fast passage of music trades one for the other.

## Radar and the width of a pulse {#sec:fou-radar}

A [radar]{.idx key="radar!range resolution"} sends a short pulse of radio waves and times the echo. Two targets at distances that differ by $\Delta d$ send back echoes $2\Delta d/c$ apart in time. The echoes are seen as two only if they do not overlap, so a pulse of length $t_w$ separates targets at least $ct_w/2$ apart. A pulse of $\qty{1}{\mu s}$ gives $\const{c} \times \qty{1}{\mu s}/2 = \qty{150}{m}$. To separate targets $\qty{15}{m}$ apart, the pulse must be $\qty{0.1}{\mu s}$ long, and by @eq:fou-rough-rule it then fills a band of about $\qty{10}{MHz}$. Fine resolution in distance costs width in frequency, which a radio licence must grant.

## The bridge to quantum physics {#sec:fou-quantum-bridge}

In quantum physics a particle is a wave, and the frequency of the wave is its energy divided by the [Planck constant]{.idx}, $E = hf$. A state that lasts for a time with the width $\sigma_t$ then has an energy with the width $\sigma_E = h\sigma_f$, and @eq:fou-uncertainty gives
$$ \sigma_E\,\sigma_t \ge \frac{h}{4\pi} = \frac{\hbar}{2} . $$
An excited atom that lives for a short time emits a line of light with a width in energy, for the same reason that a note that dies away has a width in frequency (@eq:fou-note-width). The same theorem in space, with the wavenumber in place of the frequency, is the [Heisenberg relation]{.idx key="Heisenberg uncertainty relation"} for position and momentum. Volume Q1 takes it up. The physics of quantum mechanics is new, but the mathematics is what you have used in this section.

::: check chk:fou-uncertainty
1. A tone burst lasts $\qty{20}{ms}$. About how wide is its peak in a spectrum?
2. A pulse has $\sigma_f = \qty{50}{Hz}$. What is the smallest $\sigma_t$ it can have, and which shape has that $\sigma_t$?
3. Why does the rectangle not have a finite $\sigma_f$, though its peak in frequency has a finite width?
:::
