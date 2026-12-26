---
title: Multiple-beam interference
---

Hold a laser-line filter up to a lamp. It is a disc of glass with clear layers about \qty{2}{\micro m} thick on one face, and it looks like a mirror. Yet it passes the green light of a laser at \qty{532}{nm}, in a band less than a nanometre wide. It reflects almost all the other colours (@fig:fpi-opening). Each arm of the gravitational-wave detector LIGO is \qty{4}{km} long, with a mirror at each end. Light goes back and forth between the two mirrors many times. The detector measures changes in the length of the arm far smaller than a proton [@abbott2016].

::: figure fig:fpi-opening {fig=e3-09-opening width=1}
Two uses of many beams. (a) The transmission of an interference filter for \qty{532}{nm} against the wavelength, computed for 23 layers of titanium dioxide and silica on glass. It passes a band \qty{0.74}{nm} wide and reflects the colours on both sides. (b) One arm of LIGO, not to scale: two mirrors \qty{4}{km} apart, between which the light goes back and forth many times before it leaves.
:::

Chapter 7 made fringes with two beams, and their irradiance rose and fell as $\cos^2(\delta/2)$, smooth and wide. How can more beams make a peak so much narrower than this? This chapter adds many beams in step and out of step. It shows that the sum is near zero for almost every colour, and large only where all the beams agree. The same idea explains a mirror made only of clear glass, which reflects more than any metal.

The chapter first adds the beams between two parallel mirrors as a geometric series. It finds the **Airy transmission function** with its **coefficient of finesse** (@sec:fpi-many-beams). Then it treats the **Fabry-Pérot interferometer**, with its **free spectral range**, its **finesse** and its power to separate two close lines (@sec:fpi-etalon). Next it builds a **dielectric mirror** and an **interference filter** from layers a quarter of a wave thick. With them it explains the colours of some beetles (@sec:fpi-filters-mirrors). After that it turns to the **optical cavity** of a laser and its **longitudinal modes**, and to the light stored in the arms of LIGO. It ends with a lab that finds the thickness and the index of a glass plate from its rings.

## Goals

After this chapter you can:

- add the many beams between two parallel mirrors as a geometric series, and derive the Airy transmission;
- define and compute the free spectral range, the finesse and the resolving power of a Fabry-Pérot interferometer;
- explain the rings of an etalon, the dielectric mirror and the interference filter;
- describe a laser cavity and its modes, and a cavity as a store of light with a lifetime;
- measure the thickness and the index of a glass plate from its rings.

## Are you ready?

This chapter uses the thin films of Chapter 7, the reflection coefficient of Chapter 6 and the sum of a geometric series. Try the questions, and if an answer is wrong, read the section that the question names.

::: check chk:fpi-ready
1. Find the sum $1 + x + x^2 + x^3 + \ldots$ for $x = 0.9$, and for the complex number $x = 0.9e^{i\pi}$. (math3:N1)
2. Find $\lvert 1 - 0.5e^{i\delta}\rvert^2$ for $\delta = 0$ and for $\delta = \pi$. (Chapter 7, @sec:ifr-two-beams)
3. Light of \qty{600}{nm} meets a film of index 1.50 and thickness \qty{0.40}{\micro m} along the normal. Find the extra optical path of the beam that crosses the film twice, and the phase that it gives. (Chapter 7, @eq:ifr-film-path)
4. Find the reflectance of a face of glass with $n = 1.52$ in air at normal incidence. (Chapter 6, @eq:frs-normal-rt)
5. Find the thickness of a quarter-wave layer of index 2.35 for \qty{550}{nm}. (Chapter 7, @eq:ifr-quarter-wave)
:::

## Predict

::: figure fig:fpi-predict {fig=e3-09-predict width=0.8}
A laser beam meets two flat mirrors that face each other, a few millimetres apart. Each mirror reflects 99 percent of the light and absorbs none. A meter behind the second mirror reads the light that gets through.
:::

Before you read on, write down your answer to this question about @fig:fpi-predict. The first mirror passes 1 percent of the light, and the second passes 1 percent of that. Does the meter read 0.01 percent of the beam, 1 percent, or something else? Think also about a change of the gap by a fraction of a wavelength. @sec:fpi-many-beams gives the answer.
