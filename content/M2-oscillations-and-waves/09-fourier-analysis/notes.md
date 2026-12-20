---
title: Notes
---

## History

::: note {for=history}
Joseph Fourier wrote functions with corners and jumps as sums of sines in his work on heat, printed in 1822 [@fourier1822]. The integral that takes a pulse to a smooth spectrum, @eq:fou-transform, grew out of the same work, when the interval of the series grows without limit.

Hermann von Helmholtz analysed vowels in the 1860s with a set of tuned resonators, glass globes that each answered to one frequency. He found that a vowel is a set of harmonics whose strengths depend on the shape of the mouth, and that the ear hardly hears the phases of the harmonics [@helmholtz1885]. Gunnar Fant made the source and the filter of @sec:fou-voice into a full theory in 1960 [@fant1960].

In 1872 William Thomson, later Lord Kelvin, built a machine that added the lines of the tide with pulleys and a wire, and drew the tide of a port for a whole year ahead. Machines of this kind predicted the tides of the world for almost a century. They ran the series of @eq:fou-real-series backwards: from the amplitudes and the phases of the lines to the height of the sea.

Harry Nyquist showed in 1928 that a channel can carry at most two independent numbers per second for each hertz of its band. Claude Shannon stated the sampling theorem for engineers in 1949: a signal with no frequency above $f_\mathrm{s}/2$ is fixed by its samples. Dennis Gabor wrote in 1946 that a signal has cells in the plane of time and frequency of a smallest size, and derived @eq:fou-uncertainty for signals [@gabor1946].

The fast Fourier transform has a long past. Carl Friedrich Gauss used the same split of a sum into halves around 1805, to fit the orbits of the asteroids Pallas and Juno, but his notes were printed only after his death, in Latin. James Cooley and John Tukey found the method again in 1965 [@cooley1965], at a time when computers made it matter, and it spread within a few years.
:::

## Uses today

- Every tuner app on a phone runs an FFT of a short window of sound, finds the peaks and reads the pitch from their spacing, as @ex:fou-pitch does.
- Wi-Fi sends data on many tones at once. A channel of $\qty{20}{MHz}$ is cut into 64 tones $\qty{312.5}{kHz}$ apart, and 52 of them carry signals. Each symbol lasts $\qty{3.2}{\mu s}$, one over the spacing of the tones. The receiver runs a DFT of 64 points for each symbol, and each tone falls on one bin with no leakage, as in @sec:fou-leakage.
- The files of MP3 and AAC sounds cut the sound into short windows and keep only the frequencies that the ear will notice. The length of the windows switches between long ones for steady notes and short ones for sharp attacks: the trade of @sec:fou-spectrogram.
- Tide tables are still computed as sums of lines with amplitudes and phases fitted to years of records at each port. A record of one year separates S2 from K2, which are only $\qty{0.0055}{d^{-1}}$ apart.
- An app that names a song from a few seconds of it takes the spectrogram of the sound and keeps the strongest peaks. It compares the pattern of the peaks in time and frequency with a large list.

## Where it goes

Chapter 10 builds wave packets from many waves (@sec:dsp-packet-sum) and finds that a packet short in space has a wide band of wave numbers, the rule of @sec:fou-bursts in space. Chapter 12 finds the pattern of waves behind a gap (@eq:itf-gap-intensity), a sinc squared like that of @eq:fou-rect: the pattern is the Fourier transform of the gap. Volume Q1 (Modern Physics) turns @eq:fou-uncertainty into the uncertainty relations of Heisenberg, and Volume M6 (Acoustics) treats the voice and the instruments in full. Math 3.0 gives the proof of the convergence of the Fourier series and Parseval's identity (math3:N8), and the DFT and the FFT (math3:C6).

## Other books

- Bracewell treats the Fourier transform with pictures of many pairs of signals and spectra, and its uses in physics and engineering [@bracewell2000].
- French treats the Fourier series and the transform of a pulse at the level of this chapter [@french1971waves].
- Georgi treats signals and the transform as part of a course on waves, and the book is free online from the author [@georgi1993].
- Fant gives the source and the filter of the voice, with the measured shapes of the vocal tract [@fant1960].

## Talk about it

1. A friend says that a tone burst of four cycles has the frequency $\qty{440}{Hz}$, because the wave inside it does. In what sense is this true, and in what sense is it false?
2. A spectrum keeps the sizes of the harmonics and throws away their phases. Which signals would look the same in a spectrum and sound different? Which would look different and sound the same?
3. The tide record of one month cannot show N2, but a fit of known frequencies by least squares finds it. What does the fit know that the spectrum does not, and when could that knowledge mislead you?
