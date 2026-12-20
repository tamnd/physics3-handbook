---
title: Fourier analysis of signals
---

::: figure fig:fou-opening {fig=m2-09-opening width=1}
A model of a voice that says the vowels /a/, /i/ and /u/ in one breath while the pitch falls. (a) The signal. (b) Its spectrogram: time across, frequency up, darker where the sound is stronger, with the high frequencies boosted as is usual for speech. Look for the thin stripes that slope down together, and for the dark bands that jump from one vowel to the next. The signal is computed from the model of @sec:fou-voice; it is not a recording.
:::

Say "ah", then "ee", then "oo", on one note. The pitch stays the same, and yet anyone can tell the three vowels apart, even over a bad telephone line. What changes? The signal of a microphone in @fig:fou-opening (a) does not say much: it wiggles fast in all three vowels. The spectrogram in @fig:fou-opening (b) says much more. It shows, at each moment, how strong the sound is at each frequency. In each vowel there is a stack of thin stripes, all equally spaced, which slope down together as the pitch falls. And there are dark bands, at heights that change from vowel to vowel. The stripes carry the pitch, and the bands carry the vowel.

This chapter builds the tools that make such a picture. Chapter 8 wrote the shape of a string as a sum of the shapes of its modes. Here we write any signal in time as a sum of oscillations $e^{i\omega t}$, each with its own amplitude and phase. The list of amplitudes is the spectrum of the signal. A periodic signal has a spectrum of lines, and a single pulse has a smooth spectrum. A signal that a phone or a tide gauge records, sample by sample, has a spectrum that a computer finds with the discrete Fourier transform. The same tool reads a voice, a whistle, a guitar string and a month of tides.

The plan of the chapter: @sec:fou-complex-series writes a periodic signal with complex exponentials and shares its power among the harmonics. @sec:fou-transform lets the period grow without limit and finds the Fourier transform of a pulse and of a decaying note. @sec:fou-uncertainty shows that a signal cannot be short in time and narrow in frequency at once. @sec:fou-dft samples the signal and computes its spectrum, with the traps of aliasing and leakage. @sec:fou-spectra reads the spectra of a voice, a whistle, a guitar and the tide at Boston. @sec:fou-voice-spectrum records your own vowels, a whistle and a plucked string with a phone, and @sec:fou-misconceptions ends with five common mistakes.

## Goals

After this chapter you can:

- write a periodic signal as a complex Fourier series, and share its mean power among the harmonics with Parseval's identity;
- find the Fourier transform of a pulse, of a Gaussian and of a decaying note, and relate the width of the note in frequency to its $Q$;
- use the rough rule that the full widths of a pulse in time and in frequency have a product of about 1, and the exact bound $\sigma_t\sigma_f \ge 1/(4\pi)$ for the root mean square widths;
- compute the discrete Fourier transform of $N$ samples, and use the bin width, the Nyquist frequency and the Hann window;
- read the pitch and the formants of a vowel from a spectrum and a spectrogram;
- find the periods of the tide in a record of sea level, with the record length that each pair of periods needs.

## Are you ready?

This chapter uses the complex amplitude of Chapter 1, and the decay of a damped oscillator and its $Q$ of Chapter 2. It also uses the width of a resonance of Chapter 3 and the Fourier series of Chapter 8. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:fou-ready
1. Write $3\cos(\omega t) - 4\sin(\omega t)$ as $\operatorname{Re}(\tilde{x}e^{i\omega t})$, and find $\lvert\tilde{x}\rvert$. (@sec:sho-complex)
2. Find $\int_0^{2\pi} e^{i3\theta}\,\mathrm{d}\theta$ and $\int_0^{2\pi} \lvert e^{i3\theta}\rvert^2\,\mathrm{d}\theta$. (math3:S23)
3. A damped oscillator has $f_0 = \qty{50}{Hz}$ and $Q = 200$. How long does its amplitude take to fall by the factor $e$? (@eq:dmp-q)
4. The power curve of a resonance has the full width $\Delta\omega$ at half its height. How is $\Delta\omega$ related to $\gamma$? (@eq:rsn-width)
5. The square wave that jumps between $-h$ and $h$ has the sine coefficients $4h/(n\pi)$ for odd $n$. Which share of its mean square is in the first term? (@sec:stw-parseval)
:::

## Predict

::: figure fig:fou-predict {fig=m2-09-predict width=1}
Two bursts of the same tone, the A of $\qty{440}{Hz}$, drawn on one time axis: (a) four cycles, (b) forty cycles.
:::

Before you read on, write down your answers to two questions about @fig:fou-predict. First: played through a speaker, do the two bursts have the same clear pitch? Second: if you computed the spectrum of each burst, which one would have the narrower peak, and how much narrower? Write a reason with each answer. @sec:fou-uncertainty answers both questions.
