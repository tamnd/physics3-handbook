---
title: Gratings and spectroscopy
---

An old street lamp of low-pressure sodium gives an orange-yellow light that turns the colours of a street to grey. Look at it through a spectroscope, and nearly all of its light falls in one yellow line near \qty{589}{nm}. A better instrument splits that line in two, at \qty{588.995}{nm} and \qty{589.592}{nm} in air [@kramida2026]. The two lines are only \qty{0.597}{nm} apart. They carry the letter D, from the dark line D of the solar spectrum that Fraunhofer labelled [@fraunhofer1817].

::: figure fig:grt-opening {fig=e3-12-opening width=1}
The yellow light of a low-pressure sodium lamp, computed. (a) The lamp and the slit of a spectrometer in front of it. (b) The spectrum through an instrument that blurs each line over about \qty{1}{nm}: one yellow peak near \qty{589}{nm}. (c) The same light through a grating that resolves $\lambda/2000$. It shows two peaks, D2 at \qty{588.995}{nm} and D1 at \qty{589.592}{nm} in air. D2 is twice as bright as D1.
:::

A1 and Q1 each built a spectroscope from a piece of a DVD, a box and a phone. Both found that it blurs each line over about \qty{1}{nm}, so the two D lines merge into one (@sec:spc-dvd-lab). Chapter 11 found that $N$ slits give sharp orders, whose width shrinks as $1/N$ (@eq:fop-n-slits). What sets the width of a line in a spectrometer, and can a DVD spectroscope with a phone split the D lines?

This chapter answers with the grating. It first finds where the orders of a grating go, for light at any angle, on a grating that transmits or reflects (@sec:grt-equation). Next it asks how far apart two colours land and how wide each order is. The ratio of the two gives the resolving power $mN$, and the overlap of the orders gives the free spectral range (@sec:grt-resolving). Then it reads the tracks of a CD and a DVD as gratings. A laser pointer and a sheet of card measure their spacing (@sec:grt-cd-dvd). After that the chapter builds a spectrometer from a slit, a grating and a camera. It turns the pixels into wavelengths by **spectrometer calibration** on lines of known wavelength (@sec:grt-spectrometer). Then it reads the lines of lamps and the dark lines of the Sun against the table of NIST (@sec:grt-lines). A lab builds a DVD spectrometer that splits the D lines (@sec:grt-dvd-lab). Five common misconceptions close the chapter (@sec:grt-misconceptions).

## Goals

After this chapter you can:

- add the fields of $N$ slits with phasors, and write the pattern of a grating with its orders and its missing orders;
- use the grating equation for light at any angle, on a grating that transmits or reflects;
- compute the angular dispersion, the width of an order, the resolving power $mN$ and the free spectral range of a grating;
- measure the track spacing of a CD and a DVD with a laser pointer;
- build and calibrate a phone spectrometer on the lines of a fluorescent lamp, and resolve the two D lines of sodium;
- read the dark lines of the Sun against the table of lines of NIST.

## Are you ready?

This chapter uses the phasors of Chapter 7, the slit and the Rayleigh criterion of Chapter 10, and the $N$ slits of Chapter 11. Try the questions, and if an answer is wrong, read the section that the question names.

::: check chk:grt-ready
1. Four phasors, each of length 1, are added head to tail, and each is turned by $90^\circ$ from the one before. Find the length of the sum. (Chapter 7, @fig:ifr-phasors)
2. Light of \qty{589}{nm} passes a slit \qty{2.0}{\micro m} wide. Find the angle of the first zero of its far pattern. (Chapter 10, @eq:dif-slit-zeros)
3. By the Rayleigh criterion, when are two equal peaks of the same shape seen as two? (Chapter 10, @sec:dif-circle)
4. A grating has $N$ slits a distance $d$ apart. How far from an order, in spatial frequency, is the first zero beside it? (Chapter 11, @eq:fop-n-slits)
5. Two lines differ in frequency by exactly one free spectral range of an etalon. What does the etalon show? (Chapter 9, @sec:fpi-etalon)
:::

## Predict

::: figure fig:grt-predict {fig=e3-12-predict width=0.8}
A grating spectrometer looks at a sodium lamp. With the whole grating lit, it shows the two D lines as two peaks with a dip between them. A card can slide across the grating and cover part of its lines.
:::

Before you read on, write down your answer to this question about @fig:grt-predict. You slide the card until it covers half of the lines of the grating. Do the two peaks move apart, stay as they are but dimmer, or merge into one? Think also about what happens if you use a grating with twice as many lines per millimetre, of the same width. @sec:grt-resolving gives the answer.
