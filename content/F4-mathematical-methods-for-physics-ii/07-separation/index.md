---
title: Separation of variables
---

Stand an aluminium rod \qty{30}{cm} long in a pan of water kept at \qty{70}{°C}, and wrap it in foam. Tape four thermometers to it, at \qty{7.5}{cm}, \qty{15}{cm}, \qty{22.5}{cm} and at the top (@fig:sep-opening). The rod starts at the room temperature of \qty{20}{°C}. The lowest thermometer moves within seconds, and the top one stays still for almost a minute. After ten minutes the four readings climb together, and the gaps between them and \qty{70}{°C} shrink by the same factor in each minute. Why does the rod forget how it started, and how long does it take to come within a degree of the water?

::: figure fig:sep-opening {fig=f4-07-opening width=1}
An aluminium rod heated from one end. (a) The rod stands in water kept at \qty{70}{°C}, wrapped in foam, with four sensors at \qty{7.5}{cm}, \qty{15}{cm}, \qty{22.5}{cm} and \qty{30}{cm} above the water. (b) The four readings over half an hour, computed with the modes of @sec:sep-ends for $D = \qty{9.79e-5}{m^2/s}$. The top sensor rises by \qty{0.5}{K} only after \qty{58.5}{s}, and it comes within \qty{1}{K} of the water after \qty{25.8}{min}.
:::

The answer is a new way to solve the heat equation of Chapter 6. Guess that the temperature is a shape along the rod times a function of time. The guess works only for special shapes, the modes, and each mode keeps its shape and dies at its own rate. Any start is a sum of modes, so the solution is the same sum with each term fading. The short modes fade first. Soon only the longest one is left, and that is why the four gaps shrink together.

The same steps solve a plucked string, where the modes ring instead of fading, and a steady plate with a hot edge. In each case the work splits into two easy parts. An equation in one variable gives the modes, and an integral gives the weight of each mode in the start.

The chapter first finds the modes of a rod with both ends in ice water and the rate of each (@sec:sep-modes). The sine series fits any start, because the modes are orthogonal (@sec:sep-series). Ends held at other temperatures add a steady line to the modes, and insulated ends turn the sines into cosines (@sec:sep-ends). The rod of the opening has one end of each kind, and its slowest mode answers the question above. On a string the modes become notes, and the place of the pluck sets the share of energy in each (@sec:sep-string). A plate with one hot edge has sines along the edge and sinh into the plate, and its warmth reaches half a width in (@sec:sep-plate). The lab measures a rod with four sensors and separates its diffusivity from the loss through the foam (@sec:sep-rod-lab).

Math 3.0 gives the proofs. Separation of variables and the series solutions of the heat and wave equations are in math3:N9, and the convergence of Fourier series is in math3:N8. Here each series is summed for a real rod or string, and each answer ends with a time or a temperature that you can check.

## Goals

After this chapter you can:

- separate the heat equation on a rod into modes, and find the decay rate of each mode;
- fit a starting profile with a Fourier sine series, using the orthogonality of the modes;
- handle ends at fixed temperatures with a steady line plus a transient, and insulated ends with cosine modes;
- solve the plucked string by separation, and share its energy among the modes;
- solve the Laplace equation in a rectangle with one hot edge;
- measure the diffusivity and the loss of a rod with four sensors and two fits.

## Are you ready?

This chapter builds on three earlier tools. Fourier series come from F3, Chapter 14, and the modes of a string from M2, Chapter 8. The heat and wave equations and their boundary conditions come from Chapter 6. Try the questions. If an answer is wrong, read the part that the question names.

::: check chk:sep-ready
1. Find $\int_0^{2\pi} \sin^2 x\,\mathrm{d}x$ and $\int_0^{2\pi} \sin x\,\sin 2x\,\mathrm{d}x$. (F3, Chapter 14, The coefficients)
2. A square wave between $+1$ and $-1$ has the sine series $(4/\pi)(\sin x + \tfrac{1}{3}\sin 3x + \dots)$. What fraction of its power is in the first harmonic? (F3, Chapter 14, Power in the harmonics)
3. A string \qty{0.65}{m} long carries waves at \qty{420}{m/s}. Find the frequencies of its first three modes. (M2, Chapter 8, The modes of a string)
4. For $T(x, t) = e^{-4t}\sin 2x$, find $\partial T/\partial t$ and $\partial^2 T/\partial x^2$. Which diffusivity $D$ makes it a solution of the heat equation? (Chapter 6, Diffusion and heat)
5. One end of a rod is wrapped in foam. Which boundary condition holds there? (Chapter 6, Conditions for one answer)
:::

## Predict

::: figure fig:sep-predict {fig=f4-07-predict width=1}
(a) The temperature along a rod \qty{30}{cm} long with both ends in ice water: a broad hump with a fine ripple on it. (b) Four shapes \qty{10}{s} later, drawn in a shuffled order as 1 to 4. In 1 the hump and the ripple have both shrunk by the same factor. In 2 the ripple has gone and the hump is a little lower. In 3 the hump has gone and the ripple is left. In 4 the profile is the same, moved to the right.
:::

Before you read on, write down your answer to this question about @fig:sep-predict. Which later shape will the rod show, and why? @exr:sep-predict-check answers it with numbers.
