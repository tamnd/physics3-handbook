---
title: Coherence
---

Light two candles side by side in a dark room and hold a white card in front of them. The card is evenly lit, with no bright and dark bands, however still the flames are. Now send the light of one white LED into the Michelson interferometer of Chapter 7. Fringes appear, but only when the two arms are equal to within a few micrometres (@fig:coh-opening). With a laser pointer in place of the LED, the fringes stay even when one arm grows by a tenth of a millimetre.

::: figure fig:coh-opening {fig=e3-08-opening width=1}
Fringes that last and fringes that fade. (a) The irradiance at the centre of a Michelson interferometer lit by a laser pointer, against the move of one mirror. The fringes keep their full contrast over the whole range of \qty{40}{\micro m}. (b) The same with a white LED: a few bright and dark fringes near equal paths, and a steady grey on both sides.
:::

Why do the candles make no fringes at all, and why does the LED make them only near equal paths? Chapter 7 gave a first answer: lamplight changes its phase at random (@sec:ifr-two-beams). So two beams make steady fringes only when the light that meets left the source at nearly the same time. This chapter turns that answer into numbers. It finds how long a source keeps its phase, and it shows that this time is set by the spread of colours in the light. So a measurement of fringes can tell you the spectrum of the source.

The chapter first describes the light of a real source as a chain of wave trains with random phases (@sec:coh-wave-trains). Then it finds the coherence time and length from the width of the spectrum, for a lamp, an LED, a laser and sunlight (@sec:coh-temporal). Next it reads a whole spectrum from the fringes of a Michelson, as an infrared spectrometer does (@sec:coh-fourier-spectroscopy). After that it turns from time to space, to the spatial coherence of light. The size of a source sets its coherence width, how far apart two pinholes may be and still give fringes. Michelson used this to measure a star (@sec:coh-spatial). It explains the grainy speckle of a laser spot (@sec:coh-speckle). It ends with a lab that measures the coherence length of an LED and of a laser pointer (@sec:coh-led-lab).

## Goals

After this chapter you can:

- describe the light of a real source as wave trains with random phases, and define the coherence time and the coherence length;
- relate the coherence time to the width of the spectrum, for a lamp, an LED, a laser and sunlight;
- find the visibility of the fringes against the path difference, and read the spectrum from it;
- describe spatial coherence: the size of a source, the coherence width, Young's fringes with sunlight and the stellar interferometer;
- measure the coherence length of an LED and of a laser pointer with a Michelson interferometer.

## Are you ready?

This chapter uses the two-beam sum and the visibility of Chapter 7, the Michelson interferometer, and the Fourier transform of F4. Try the questions, and if an answer is wrong, read the section that the question names.

::: check chk:coh-ready
1. Two beams with $I_2 = I_1/9$ meet with a phase difference $\delta$. Find the largest and the smallest irradiance, and the visibility of the fringes. (Chapter 7, @sec:ifr-two-beams)
2. One mirror of a Michelson interferometer moves by \qty{1.00}{\micro m}. How many fringes of light of \qty{500}{nm} pass the centre? (Chapter 7, @sec:ifr-michelson)
3. Light of \qty{600}{nm} has a spread of wavelengths of \qty{30}{nm}. Find its coherence length from $\ell_\mathrm{c} \approx \lambda^2/\Delta\lambda$. (Chapter 7, @eq:ifr-coherence-length)
4. Find the mean of $\cos\phi$ when $\phi$ is equally likely to take any value from 0 to $2\pi$. (F2)
5. The function $f(t)$ is a cosine of frequency $\nu_0$ that lasts for a time $T$. Roughly how wide in frequency is its Fourier transform? (F4)
:::

## Predict

::: figure fig:coh-predict {fig=e3-08-predict width=0.8}
A white LED in a Michelson interferometer. (a) Near equal paths a few coloured fringes cross the card. (b) A colour filter that passes only green light, \qty{10}{nm} wide, is held in front of the LED.
:::

Before you read on, write down your answer to this question about @fig:coh-predict. Without the filter, the fringes fade when one mirror moves by about \qty{1}{\micro m}. The filter makes the light dimmer. With the filter in place, do the fringes fade after a shorter move, the same move or a longer one? Guess how far the mirror can move before they fade. @sec:coh-temporal gives the answer.
