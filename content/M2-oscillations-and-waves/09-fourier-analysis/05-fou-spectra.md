---
title: Reading spectra
---

A voice, a whistle, a guitar string and a month of tides seem to have little in common. But each of them gives a record of numbers, and every record has a spectrum. This section reads the four spectra. Each one shows a different side of the same mathematics.

## The voice: a source and a filter {#sec:fou-voice}

A voiced sound starts at the [vocal folds]{.idx} in the larynx. Air from the lungs pushes them apart, they snap shut, and the cycle repeats about 100 to 150 times a second for a man and about twice as often for a woman. The flow of air through the folds is a train of pulses with the period $T$. By @sec:fou-pulse-train its spectrum is a set of lines at the harmonics $nf_1$ of the pitch $f_1 = 1/T$, with sizes that fall slowly. This is the [source]{.idx key="source-filter model"}. The air in the throat and the mouth, about $\qty{17}{cm}$ from the folds to the lips, is a tube with resonances, as the tubes of Chapter 8 have (@sec:stw-tube-ends). It passes some frequencies more than others. This is the filter. The sound that leaves the lips has the lines of the source, each multiplied by the gain of the filter at its frequency [@fant1960].

::: definition def:fou-formant (Formant)
A **formant** is a resonance of the vocal tract, seen as a broad peak in the envelope of the spectrum of a vowel. The formants are numbered from the lowest, $F_1$, $F_2$, $F_3$. They are set by the shape of the tongue, the jaw and the lips, not by the pitch.
:::

@fig:fou-source-filter builds the vowel /a/ in this way, with the pitch $\qty{120}{Hz}$ and the formants that [Peterson]{.idx key="Peterson, Gordon E."} and [Barney]{.idx key="Barney, Harold L."} measured for men: $\qty{730}{Hz}$, $\qty{1090}{Hz}$ and $\qty{2440}{Hz}$ [@peterson1952]. The lines are always $\qty{120}{Hz}$ apart. The formants decide which lines are strong. A formant is not a harmonic: it is a property of the tube, and it stays in place when the pitch changes and the lines slide under it.

::: figure fig:fou-source-filter {fig=m2-09-source-filter width=1}
The model of the vowel /a/ at the pitch $\qty{120}{Hz}$, in decibels. (a) The source: harmonics that fall as $1/n$. (b) The filter: the gain of the vocal tract, with three formants. (c) The sound: each harmonic of (a) times the gain of (b) at its frequency, with the gain dashed. Find the harmonics that sit closest to the three humps.
:::

Change the [vowel]{.idx} and the formants move. For /i/ (as in "heed") the tongue is high and forward, which makes the front cavity small: $F_1 = \qty{270}{Hz}$, $F_2 = \qty{2290}{Hz}$. For /u/ (as in "who'd") the lips are rounded and the tube is long: $F_1 = \qty{300}{Hz}$, $F_2 = \qty{870}{Hz}$. @fig:fou-vowels (a) shows the spectra of the two vowels at the same pitch, and (b) the first two formants of ten English vowels. Each vowel has its own place in the plane of $F_1$ and $F_2$, and that place is what the ear uses to tell the vowels apart. The answer to the question of this chapter: a vowel is a set of harmonics of the pitch, with the strengths set by two or three formants.

::: figure fig:fou-vowels {fig=m2-09-vowels width=1}
(a) The spectra of the model vowels /i/ and /u/ at the pitch $\qty{120}{Hz}$, in decibels, with the gain of the tract dashed. (b) The first two formants of ten English vowels, the means for men of Peterson and Barney, each named by the word in which it was spoken [@peterson1952]. Locate /a/ (hod), /i/ (heed) and /u/ (who'd) in (b).
:::

::: example ex:fou-pitch (The pitch from the spacing of the harmonics)
The spectrum of a sung vowel shows strong peaks at $\qty{362}{Hz}$, $\qty{482}{Hz}$, $\qty{602}{Hz}$, $\qty{722}{Hz}$ and $\qty{842}{Hz}$, and only a weak peak near $\qty{120}{Hz}$. What is the pitch?

The pitch is not the frequency of the tallest peak. The peaks are harmonics of one pitch, so they are $f_1$ apart, and the best estimate uses the widest spacing: $(\qty{842}{Hz} - \qty{362}{Hz})/4 = \qty{120.0}{Hz}$. Check: $\qty{362}{Hz}/3 = \qty{120.7}{Hz}$ and $\qty{842}{Hz}/7 = \qty{120.3}{Hz}$, so the peaks are the harmonics 3 to 7, and the pitch is $f_1 = \qty{120}{Hz}$. Each reading of a peak is uncertain by about the bin width, and dividing a spacing of four harmonics by 4 divides this uncertainty by 4 too. The ear finds the same [pitch]{.idx key="pitch!missing fundamental"} from the spacing. A telephone line removes everything below about $\qty{300}{Hz}$, and so the fundamental of most men's voices, yet the pitch is heard at $\qty{120}{Hz}$.
:::

## A whistle and a guitar {#sec:fou-whistle-guitar}

A whistle is close to a pure tone. The air in the mouth is a single resonator with no harmonics that fit it, so its spectrum is one line, as in @fig:fou-whistle-guitar (a). A guitar string is the opposite. The force of the string on the bridge follows the slope of the string at its end. For the ideal string of Chapter 8, plucked at a fifth of its length, that slope switches between two values: it is a train of rectangular pulses, high for a fifth of each period. By @eq:fou-rect its harmonics have the sizes $\lvert\sin(n\pi/5)\rvert/n$, and the harmonics 5, 10 and 15 are missing, as @sec:stw-pluck-point found from the modes. @fig:fou-whistle-guitar (b) shows the wave and its lines.

::: figure fig:fou-whistle-guitar {fig=m2-09-whistle-guitar width=1}
Two sounds and their spectra in decibels. (a) A whistle at $\qty{1}{kHz}$: one line. (b) The force on the bridge of an ideal guitar string at $\qty{110}{Hz}$, plucked at one fifth of its length: lines at every multiple of $\qty{110}{Hz}$, with the missing ones marked by open circles. Compare the shape of each wave with the number of its lines.
:::

## The spectrogram {#sec:fou-spectrogram}

A spectrum of a whole recording says which frequencies are in it, but not when. A melody and the same notes played all at once would give the same lines. The answer is to cut the recording into short pieces and take the spectrum of each.

::: definition def:fou-spectrogram (Spectrogram)
A **spectrogram** is a picture of the spectra of short windows of a signal, one after another: time across, frequency up, and the strength of each frequency in each window as a shade.
:::

The length of the window is a choice, and @sec:fou-uncertainty says that it is a trade. A short window fixes the time of a sound well and its frequency badly; a long window does the opposite. @fig:fou-spectrogram-whistle shows one second of a whistle that rises with a little vibrato, plus two clicks, with windows of $\qty{4}{ms}$ and of $\qty{64}{ms}$. The window of $\qty{4}{ms}$ has bins $\qty{250}{Hz}$ apart; it shows each click as a thin line, and the whistle as a wide band. The window of $\qty{64}{ms}$ has bins $\qty{15.6}{Hz}$ apart; it shows the whistle as a thin line that wobbles, and it smears each click over the length of the window. The spectrogram of @fig:fou-opening used windows of $\qty{32}{ms}$, long enough to separate harmonics $\qty{100}{Hz}$ apart and short enough to follow the change from one vowel to the next.

::: figure fig:fou-spectrogram-whistle {fig=m2-09-spectrogram-whistle width=1}
Spectrograms of one second of a model whistle that rises from 1 to $\qty{2}{kHz}$ with a vibrato, and two clicks, with Hann windows of (a) $\qty{4}{ms}$ and (b) $\qty{64}{ms}$. Darker is stronger. Compare how sharp the clicks and the whistle are in each panel.
:::

## The tides at Boston {#sec:fou-tides}

A tide gauge is a slow microphone. @fig:fou-tide-spectrum (a) shows the hourly sea level at Boston over January 2025, the record of M1 Chapter 13 (@fig:tide-gauge-record) [@noaa2026], and (b) its amplitude spectrum from the program of @sim:fou-fourier. The Hann spectrum has three clear peaks. The tallest is at $\qty{1.932}{d^{-1}}$, a period of $\qty{12.42}{h}$, with the amplitude $\qty{1.335}{m}$: the [lunar tide]{.idx key="tide!lunar, M2"} M2. Near one cycle a day there are two small peaks, at $\qty{0.934}{d^{-1}}$ with $\qty{0.132}{m}$ and at $\qty{1.000}{d^{-1}}$ with $\qty{0.181}{m}$. These are O1 and K1, the [daily tides]{.idx key="tide!daily, O1 and K1"} that M1 Chapter 13 traced to the tilt of the orbit of the Moon. The spectrum finds the periods of the tide with no model of the tide at all.

::: figure fig:fou-tide-spectrum {fig=m2-09-tide-spectrum width=1}
(a) The hourly sea level at Boston in January 2025, above mean sea level [@noaa2026]. (b) Its amplitude spectrum, from the program of @sim:fou-fourier, with no window (grey) and with the Hann window (accent). Find the three named peaks, and the small wiggles of the grey curve around M2.
:::

@ex:fou-tide-resolution predicted that this record can barely separate the pairs. K1 and O1 are $2.27$ bins apart, close to the limit, and yet they show as two peaks. They have similar sizes, and no large line sits next to them. S2 is $2.1$ bins from M2, about the same spacing, but it sits next to a line many times larger. @fig:fou-tide-zoom looks closely. At the frequency of S2 the Hann spectrum is $\qty{0.164}{m}$, $18.2$ dB below the peak of M2, and it has no peak of its own: it is a shoulder on the side of M2. Is the shoulder only the edge of M2? Compare with the Hann spectrum that M2 by itself would give over the same 744 hours, the dashed curve. At the frequency of S2 it is $37$ dB below the peak. The record is $19$ dB above it, so the shoulder is a real line. The amplitude of the record at the exact frequency of S2, with no window, is $\qty{0.248}{m}$, $14.6$ dB below M2, and the fit of M1 Chapter 13 found $\qty{0.19}{m}$ for S2. At Boston S2 is much smaller than M2, about one seventh of it.

::: figure fig:fou-tide-zoom {fig=m2-09-tide-zoom width=1}
The Hann spectrum of the Boston record near two cycles a day, in decibels below the peak of M2 (accent), and the Hann spectrum that M2 by itself would give (dashed). The ticks mark N2, M2 and S2. Compare the two curves at S2 and at N2.
:::

N2 is only $1.1$ bins from M2. At its frequency the record is $6.8$ dB below the peak of M2, close to the $7.8$ dB of M2 by itself. There is no peak and no clear shoulder: this record cannot show N2. The spectrum with no window seems to do better, since it has peaks near N2 and S2. But it also has peaks at $1.82$, $1.85$, $1.98$, $2.04$, $2.08$ and $\qty{2.11}{d^{-1}}$, where there is no tide. They are the [side lobes]{.idx} of M2, about one bin apart, and the peaks near N2 and S2 are mixed with them; their heights are not the amplitudes of N2 and S2. The Hann window removes the side lobes and shows only what the record can resolve. To see N2 as its own peak, a longer record is needed. The other way, used in M1 Chapter 13, is to fit lines at the known frequencies by [least squares]{.idx key="least squares fit"}.

::: check chk:fou-spectra
1. A man and a woman say the same vowel. What differs in their spectra, and what stays about the same?
2. A spectrum shows peaks at $\qty{450}{Hz}$, $\qty{675}{Hz}$ and $\qty{900}{Hz}$ and nothing below. What is the pitch?
3. A spectrogram should separate two harmonics $\qty{50}{Hz}$ apart. About how long must each window be with the Hann window?
:::
