---
title: Fourier series
---

::: figure fig:fsr-opening {fig=f3-14-opening width=1 interactive=fsr-build-wave}
A square wave built from sines. (a) The square wave of the amplitude $A$ (black) and its partial sums $S_N$ up to the harmonics $N = 1$, 3 and 9. (b) Its line spectrum: the coefficient $b_n$ of each harmonic. Only the odd harmonics are present, and their sizes fall as $4/(n\pi)$.
:::

A square wave has sharp corners, and a sine has none. Yet you can build the one from the other, as @fig:fsr-opening shows. One sine of the right period is a rough copy. Add a sine of three times the frequency and a third of the size, and the copy gets flatter. Go on like this up to nine times the frequency, and the copy is close to the wave, except next to each jump. Your phone can play a square wave, and another phone can show its spectrum, the lines of @fig:fsr-opening b. How can a wave with corners be a sum of smooth sines, and what does the phone hear?

The voltage of the mains, the note of an instrument and the turn of the seasons all repeat. Each of them is a sum of sines and cosines. The frequencies in the sum are the whole multiples of one frequency, and the terms are called harmonics. The sum is the Fourier series of the signal. The size of each term tells how much of that harmonic the signal has. A physicist wants these sizes for two reasons. They say how an instrument sounds, or how a yearly cycle is shaped, in a few numbers. And a circuit or a speaker treats each harmonic in its own way, so you can follow a complicated signal one sine at a time. In this chapter you find the sizes by integrals, and you see from the shape of the signal which of them are zero. You also meet a surprise: at a jump the sum overshoots, and more terms do not remove the overshoot.

M2, Chapter 8 uses the sine series for the modes of a string, and M2, Chapter 9 goes on to the Fourier transform of signals that do not repeat. Math 3.0 gives the proofs: Fourier series, their convergence and the Gibbs phenomenon are in math3:N8, series of functions in math3:N1, Chapter 14, and orthogonality in math3:A1, Chapter 10. Here we use the series on signals that you can measure. At the end you fit the yearly cycle of carbon dioxide at Mauna Loa with two harmonics. In the lab you measure the harmonics of a square wave from a phone.

## Goals

After this chapter you can:

- compute the Fourier coefficients of a periodic signal, and use the symmetry of the signal to find which are zero;
- build the square, the triangle and the sawtooth waves from sines, and say how fast each series converges;
- describe the Gibbs overshoot at a jump, and say what it means for a measured signal;
- use Parseval's identity to share the power of a signal among its harmonics, and give the levels in decibels;
- fit the yearly cycle of carbon dioxide with a short Fourier series, and read its residuals;
- record a square wave from a phone and compare the measured harmonic amplitudes with $1/n$.

## Are you ready?

This chapter uses the integrals of Chapter 3, complex numbers and Euler's formula from Chapter 1, and sums of series from Chapter 2. Try the questions. If an answer is wrong, read the part that the question names.

::: check chk:fsr-ready
1. Find $\int_0^{2\pi} \cos^2 x\,\mathrm{d}x$. Use $\cos^2 x = (1 + \cos 2x)/2$. (Chapter 3, integrals)
2. Show that $\sin a \sin b = \tfrac{1}{2}\left[\cos(a - b) - \cos(a + b)\right]$ from the formulas for $\cos(a \pm b)$. (Chapter 1, @eq:vec-addition-formulas)
3. Write $\cos\theta$ as a combination of $e^{i\theta}$ and $e^{-i\theta}$. (Chapter 1, @eq:vec-euler)
4. A sine has the frequency \qty{50}{Hz}. Find its period and its angular frequency.
5. Find $1 + 1/4 + 1/16 + 1/64 + \dots$. (Chapter 2, the geometric series)
:::

## Predict

::: figure fig:fsr-predict {fig=f3-14-predict width=1}
Two signals made of the same eight harmonics, with the same sizes $4A/(n\pi)$ for $n = 1, 3, \dots, 15$. (a) The harmonics are sines, as in the square wave. (b) Each harmonic is moved by a quarter of its own period, so it is a cosine.
:::

Before you read on, write down your answers to these questions about @fig:fsr-predict. The two signals have the same harmonics with the same sizes. Which one has the higher peak? Does one of them carry more power, the mean of $s^2$ over a period? If you play the two signals through a speaker at \qty{200}{Hz}, do they sound different? @sec:fsr-power gives the answers.
