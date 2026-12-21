---
title: Misconceptions
---

Each block below states a common [wrong idea]{.idx key="misconceptions!about Fourier analysis"}, says why it seems right, and gives the physics that replaces it.

::: misconception mis:fou-pitch-tallest (The pitch of a sound is the frequency of its tallest peak)
*The idea.* A spectrum has many peaks, and the ear hears one note. The note must be the strongest peak, since that is where most of the sound is.

*Why it seems right.* For a whistle or a tuning fork the spectrum has one line, and its frequency is the pitch. A tuner that finds the tallest peak works well on these sounds.

*The physics.* The pitch of a sound with harmonics is the spacing $f_1$ of its lines, the frequency at which the wave repeats. The tallest line is the harmonic that sits nearest a formant, as @sec:fou-voice shows, and for the vowel of hod at \qty{122}{Hz} it is the line 6, at \qty{734}{Hz} (@fig:fou-lab-vowels). The pitch stays when the line 1 is missing: a telephone passes nothing below about \qty{300}{Hz}, and a man's voice on the phone still has its low pitch. This is why @ex:fou-pitch and @lab:fou-voice-spectrum read the pitch from the line 10, not from the tallest peak.
:::

::: misconception mis:fou-spectrum-time (A spectrum shows when each sound happened)
*The idea.* The spectrum of a recording of a tune shows the notes, so it also shows the order in which they were played.

*Why it seems right.* The spectrogram of @sec:fou-spectrogram shows both the frequencies and the times, and it is made of spectra.

*The physics.* A spectrum gives the amplitude of each frequency over the whole piece, and the times are in the phases, which an amplitude spectrum leaves out. A tune of three notes and the same tune played backwards have the same amplitude spectrum. The spectrogram of @def:fou-spectrogram gets the times by cutting the record into short pieces and taking one spectrum of each. The price is the width of each line: by @eq:fou-rough-rule a piece of length $t_w$ gives lines about $1/t_w$ wide, so a sharper time gives a blurrier frequency (@exr:fou-melody).
:::

::: misconception mis:fou-more-samples (More samples always give a finer spectrum)
*The idea.* Sampling faster, or [padding the record with zeros]{.idx key="zero padding"} so that the DFT has more points, makes the spectrum sharper.

*Why it seems right.* More samples look like more information, and a DFT with more points draws a smoother curve.

*The physics.* By @eq:fou-bin the bins are $\delta f = 1/(N\Delta t)$ apart, and $N\Delta t$ is the length of the record. Sampling twice as fast doubles $N$ and halves $\Delta t$, so the bins stay where they were. It only raises the Nyquist frequency of @def:fou-nyquist. Padding with zeros puts more points on the same curve, which helps to find the top of a peak, but two lines closer than about $1/t_w$ still give one peak (@sec:fou-resolution). A longer record is the only way to a finer spectrum, as part two of @lab:fou-voice-spectrum shows.
:::

::: misconception mis:fou-pulse-one-frequency (A sharp pulse has one frequency)
*The idea.* A click, or a short tick of a clock, is a single event. It has no tone, so it has no frequencies, or at most one.

*Why it seems right.* A pulse does not repeat, so it seems to have no period and no frequency to speak of.

*The physics.* A short pulse holds a broad band of frequencies. The transform of a pulse of length $t_w$ in @eq:fou-rect spreads over about $1/t_w$, so a click of \qty{1}{ms} covers about \qty{1}{kHz} or more (@ex:fou-click). This is the rule of @sec:fou-bursts read the other way: the shorter the pulse, the wider its spectrum. A radar that needs a sharp pulse needs a wide band (@sec:fou-radar), and a struck bell rings at all its modes at once because the blow is short.
:::

::: misconception mis:fou-phone-above-nyquist (A phone records sounds above half its sample rate)
*The idea.* A phone that samples at \qty{48}{kHz} hears a dog whistle at \qty{30}{kHz} and shows it on its spectrum, at least as a small peak.

*Why it seems right.* The microphone moves in any sound wave, and the samples are taken from its signal, so every sound should leave some trace.

*The physics.* A frequency above the Nyquist frequency $f_\mathrm{s}/2$ of @def:fou-nyquist gives the same samples as a lower one, by @eq:fou-alias (@sec:fou-nyquist). So a tone at \qty{30}{kHz} would show at \qty{18}{kHz}, not at \qty{30}{kHz}. The audio chain of a phone filters out the sound above about \qty{20}{kHz} before it samples, so the dog whistle leaves no trace at all. The accelerometer has no such filter, and it aliases, as @ex:fou-accelerometer shows. A wheel filmed at 24 frames a second can seem to turn backwards for the same reason (@fig:fou-wagon-wheel).
:::
