---
title: The fast Fourier transform
---

::: figure fig:fft-opening {fig=f5-10-opening width=1}
A model of the open A string of a guitar, 110 Hz, plucked at a fifth of its length. Partial $n$ starts with the amplitude $\sin(n\pi/5)/n^2$, relative to the first, and dies away in $1.2/n$ s. (a) The first 40 ms of the sound, sampled at 48 kHz. (b) Its spectrum from the first 32768 samples, 0.68 s, with the Hann window of @sec:fft-sampling, in decibels below the first partial. The peaks stand at whole multiples of 110 Hz. The fifth and the tenth are missing, since the string was plucked at a node of theirs.
:::

Pluck the open A string of a guitar and it sounds a note of 110 Hz. The sound is not a sine. The string vibrates in its first mode, 110 times a second, and also in its second mode at 220 Hz, its third at 330 Hz and so on. Each mode is a *partial* of the note, and the ear hears their mix as the colour of the guitar. Panel (a) of @fig:fft-opening shows the sound of a model string. It nearly repeats every 9.1 ms, the period of 110 Hz, but within each period it rises fast and falls slowly, and no single sine does that.

Which partials are in the sound, and how strong is each? Panel (b) answers. It splits the sound into sines and plots the size of each against its frequency. The peaks stand at 110, 220, 330 Hz and on up. The fifth partial, at 550 Hz, is missing, and so is the tenth. The model string was plucked a fifth of the way along. The fifth mode has a node there, so the pluck did not start it. Thomas Young pointed this out in 1800 [@young1800], and a guitarist who plucks near the bridge or near the middle uses it to change the sound.

The splitting is a Fourier transform. Chapter 14 of F3 wrote a periodic function as a sum of sines, with an integral for each coefficient. A recording is not a function, though. It is a list of numbers, 48000 of them each second from the microphone of a phone. The integral becomes a sum over the samples, the *discrete Fourier transform*. For $N$ samples it gives $N$ numbers, and computed term by term it costs $N^2$ products. A tuner app might take 4096 samples at a time. That is 17 million products, and the app needs a new answer many times a second.

The tuner uses a better way. In 1965 James Cooley and John Tukey published an algorithm that gives the same $N$ numbers in about $N\log_2 N$ steps [@cooley1965]. Gauss had found the idea in 1805, while fitting the orbits of asteroids, but did not publish it [@heideman1984]. For 4096 samples the program of this chapter takes 0.26 s by the sum and 0.2 ms by the fast algorithm. So the chapter asks: which notes are in a sound, and how does a phone find them in a millisecond?

@sec:fft-dft samples sines, writes the transform and its inverse, and finds the frequency of each of the $N$ numbers. @sec:fft-fast splits the samples into even and odd ones, and builds the fast algorithm from that one idea. @sec:fft-sampling asks what the samples can show: how fast a sine can be before it pretends to be a slow one, and why a tone between two frequencies of the transform smears over many.

## Goals

After this chapter you can:

- write the discrete Fourier transform of $N$ samples and its inverse, and compute both by the direct sum;
- give the frequency of each number of the transform from the rate of sampling and the number of samples;
- derive the radix-2 fast Fourier transform from the split into even and odd samples, and say why it costs $N\log_2 N$;
- write the fast transform in place, with butterflies and the order of reversed bits;
- check a fast transform against the direct sum and against Parseval's identity;
- find the alias of a sine above half the rate of sampling;
- say why a tone between two bins leaks into many, and what the Hann window does about it;
- tell the spacing of the bins from the resolution, and say what padding with zeros adds and what it does not.

## Are you ready?

This chapter uses complex numbers and $e^{i\theta} = \cos\theta + i\sin\theta$ (F3 Chapter 1), the Fourier series of F3 Chapter 14, and the sum of a geometric series. Try the questions.

::: check chk:fft-ready
1. Write $\cos\theta$ and $\sin\theta$ in terms of $e^{i\theta}$ and $e^{-i\theta}$.
2. Find $e^{-2\pi i k/4}$ for $k = 0$, 1, 2 and 3. Plot the four numbers in the complex plane.
3. Sum $1 + z + z^2 + \dots + z^{N-1}$ for $z \ne 1$.
4. How many times does $\log_2 N$ fit into $N$ for $N = 1024$?
:::

## Predict

Before you read on, write down your answers. (1) A phone records for 1 s at 48 kHz. How close can two frequencies be before its transform can no longer tell them apart: about 1 Hz, about 0.01 Hz, or about 24 kHz? (2) A sine of 30 kHz is recorded at 48 kHz. At what frequency does it show up in the transform? (3) A recording of 4096 samples at 48 kHz, 0.085 s, is padded with zeros to 16 times its length. Can the transform now split two tones 6 Hz apart? @sec:fft-dft and @sec:fft-sampling give the answers, and @exr:fft-predict-check asks you to check yours.
