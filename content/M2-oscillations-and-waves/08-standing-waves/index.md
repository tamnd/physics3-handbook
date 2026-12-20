---
title: Standing waves and Fourier series
---

::: figure fig:stw-opening {fig=m2-08-opening width=1}
(a) A guitar string plucked at one fifth of its length, at the moment of release and at four later times. It is drawn as a fast camera would show it, with the height made larger than in life. (b) The amplitude of each mode of the string after the pluck. Look for the bars that are missing. The shapes and the bars are computed for an ideal string; they are not a measurement.
:::

Pluck the lowest string of a guitar and listen. You hear one note, and you can sing its pitch. Now hold a phone with an app for the spectrum of sound near the string. The screen does not show one peak. It shows a row of peaks at $\qty{82}{Hz}$, $\qty{165}{Hz}$, $\qty{247}{Hz}$ and higher, each one a whole number times the first. Pluck the string near the bridge and the high peaks grow. Pluck it in the middle and every second peak almost goes away. The pitch is the same in each case, but the sound is not. A photo with a fast shutter, as in @fig:stw-opening (a), shows why: the string does not swing as one smooth arch. Two sharp corners run along it and bounce at the ends.

This chapter explains the row of peaks. A string held at both ends can swing in a set of special shapes, the modes, and each mode has its own frequency. For an ideal string the frequencies are $f_1$, $2f_1$, $3f_1$ and so on. A pluck starts many modes at once, and the strength of each one depends on where you pluck. The tool that finds these strengths is the Fourier series. It writes any shape of the string as a sum of the shapes of the modes. Fourier invented it in 1807 for the flow of heat, and the rest of physics took it over: Chapter 9 uses it for every signal, and quantum mechanics for every state.

The plan of the chapter: @sec:stw-standing adds two waves that move in opposite directions and finds a wave that does not move along the string. @sec:stw-string-modes fixes the two ends and finds the modes of a string. @sec:stw-air-columns finds the modes of the air in a tube, which make the notes of a flute and a clarinet. @sec:stw-fourier-series builds any shape from modes, and @sec:stw-timbre uses this to predict the motion and the tone of a plucked string. In @lab:stw-string-tube a small speaker shakes a cord, and the loops give the speed of waves on it; a tube that stands in a bucket of water then gives the speed of sound. @sec:stw-misconceptions ends with five common mistakes.

## Goals

After this chapter you can:

- build a standing wave from two travelling waves, and find its nodes and antinodes;
- find the modes and the frequencies of a string with fixed ends, $f_n = nv/(2L)$, and of an air column with open and closed ends;
- compute the coefficients of the Fourier series of a shape on $[0, L]$ by orthogonality, and say what the partial sums do near a corner and near a jump;
- predict which harmonics a pluck at a given point leaves out, and how the energy of the string shares out among the modes;
- measure the frequencies of the standing waves on a driven string, and the speed of sound from the lengths at which a tube is loud.

## Are you ready?

This chapter uses the harmonic waves and the wave speed $v = \sqrt{F_\mathrm{T}/\mu}$ of Chapter 6, the reflection at a fixed end of Chapter 7 and the modes of a chain of Chapter 5. It also uses integrals of products of sines. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:stw-ready
1. A harmonic wave on a string is $y = A\cos(\omega t - kx)$ with $\omega = \qty{60}{rad/s}$ and $k = \qty{2.5}{rad/m}$. Find its speed and its wavelength, and say which way it moves. (Chapter 6)
2. A string of mass per length $\mu = \qty{5.0}{g/m}$ is under the tension $F_\mathrm{T} = \qty{20}{N}$. Find the speed of waves on it. (Chapter 6)
3. A pulse moves along a string toward an end that is tied to a wall. What does the reflected pulse look like? (Chapter 7)
4. Write $\sin a\,\sin b$ and $\sin a + \sin b$ with the formulas for the sum and the difference of angles. (math3:N1)
5. Find $\int_0^{\pi} \sin^2 x\,\mathrm{d}x$ and $\int_0^{\pi} x\sin x\,\mathrm{d}x$. (math3:N1)
:::

## Predict

::: figure fig:stw-predict {fig=m2-08-predict width=0.9}
The same string plucked in two places: (a) at the middle, (b) close to the bridge, at one tenth of the length.
:::

Before you read on, write down your answers to two questions about @fig:stw-predict. First: do the two plucks give the same pitch? Second: which of the two sounds brighter, with more of the high harmonics, and why? Write a reason with each answer. @sec:stw-timbre answers both questions.
