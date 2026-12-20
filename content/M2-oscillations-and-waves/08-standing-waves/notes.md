---
title: Notes
---

## History

::: note {for=history}
Marin Mersenne stated in his *Harmonie universelle* of 1636 how the pitch of a string depends on its length, its tension and its thickness: the laws of @sec:stw-harmonics. Around 1700 Joseph Sauveur saw that a long string sounds several pitches at once, and he named the nodes, the loops and the harmonics. Small paper riders show the nodes: they jump off a vibrating string except at a node.

The motion of a string started a long argument. In 1747 Jean d'Alembert wrote the wave equation for a string and found its solution as two shapes running in opposite directions. Leonhard Euler allowed any starting shape, even one with a corner like a pluck. In 1753 Daniel Bernoulli wrote the motion as a sum of modes, as in @eq:stw-motion-sum, and claimed that every motion is such a sum. Euler and d'Alembert did not believe that a sum of smooth sines could make a corner, and the question stayed open for fifty years.

Joseph Fourier sent his work on the flow of heat to the Paris Academy in 1807. He expanded shapes with corners and even jumps into sines, and gave the coefficients as the integrals of @eq:stw-coefficients. The judges, among them Lagrange, doubted the claim, and the work was printed only in 1822 [@fourier1822]. Peter Gustav Lejeune Dirichlet proved in 1829 that the series converges for a wide class of shapes.

Henry Wilbraham computed the overshoot at a jump in 1848 [@wilbraham1848], and nobody noticed. In 1898 Albert Michelson and Samuel Stratton built a machine that added 80 terms of a Fourier series with springs and levers. Michelson then asked in a letter to *Nature* how a sum of smooth curves can approach a jump. In the letters that followed, Josiah Willard Gibbs described in 1899 the limit of the partial sums near a jump, with the overshoot that does not shrink [@gibbs1899].
:::

## Uses today

- An electric guitar has pickups under the strings, and a pickup senses each mode in proportion to the motion of the string above it. A pickup near the bridge, close to a node of every mode, sees the high modes almost as well as the low ones, and sounds bright; a pickup near the middle sounds round. This is the rule of @sec:stw-pluck-point, applied to listening instead of plucking.
- Electronic organs and synthesizers make tones by adding harmonics with chosen amplitudes, the Fourier series run backwards. The drawbars of a Hammond organ set by hand the amplitudes of nine tones, all harmonics of the lowest one.
- Makers of organ pipes, flutes and clarinets use the modes of @sec:stw-air-columns, with the end correction and the change of the bore along the tube, to place the holes and to tune the instrument.
- Computers store pictures and sounds as sums of sines and cosines with a few large coefficients, as the files of JPEG pictures and MP3 sounds do. The ringing near the sharp edges of a strongly compressed picture is the Gibbs overshoot of @sec:stw-gibbs.

## Where it goes

Chapter 9 writes the Fourier series with complex exponentials, takes the limit of a long period to the Fourier transform, and computes the series of measured signals with the discrete Fourier transform. The spectrum of a guitar note is one of its examples. Chapter 11 finds the modes of a membrane and of a plate, whose frequencies are not whole multiples of the lowest, and Chapter 12 adds waves from several sources. Volume M6 (Acoustics) treats sound in tubes and rooms in full, with the end correction and the radiation from an open end that this chapter only states. Volume Q1 (Modern Physics) meets standing waves again: an electron in a box has the wavelengths $\lambda_n = 2L/n$ of a string, and so it has only certain energies. Math 3.0 gives the proof of the convergence of the Fourier series and Parseval's identity (math3:N8).

## Other books

- French derives the modes of a string and the Fourier series of a pluck, with many photographs of standing waves [@french1971waves].
- Georgi builds the modes of a string as the limit of a chain of beads, as in @sec:stw-chain-limit, and treats the Fourier series as a change of basis. The book is free online from the author [@georgi1993].
- Rayleigh treats the plucked and the struck string, and the energy of each mode, in the first volume of *The Theory of Sound*. It is still worth reading [@rayleigh1877].
- Fletcher and Rossing [@fletcher1998], and Chaigne and Kergomard [@chaigne2016], treat strings, tubes and real instruments, for the reader who wants more than the ideal string.

## Talk about it

1. A friend says that a standing wave is not a wave, because nothing in it moves along the string. What moves in a standing wave, and what does not? Is there a test that tells a standing wave from two travelling waves?
2. Bernoulli said that every motion of a string is a sum of modes. Euler said that a sum of smooth sines cannot make a corner. Who was right, and in what sense was each one right?
3. Pluck a guitar string at the middle and then near the bridge, with your eyes closed. Can you hear the missing even harmonics of the pluck at the middle? What would you need to measure them?
