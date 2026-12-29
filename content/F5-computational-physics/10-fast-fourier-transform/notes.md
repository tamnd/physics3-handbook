---
title: Notes
---

## History

::: note {for=history}
Gauss worked out the fast algorithm about 1805, to fit the orbits of the new asteroids Pallas and Juno to a few observations. He wrote the orbit as a short trigonometric series and split the sum of its coefficients into shorter sums, as @sec:fft-fast does. The note stayed unpublished in his lifetime and appeared only in 1866, in Latin, in the third volume of his collected works. Heideman, Johnson and Burrus traced the idea from Gauss through several rediscoveries in the twentieth century [@heideman1984].
:::

::: note {for=history}
James Cooley and John Tukey published the algorithm in 1965, in five pages of Mathematics of Computation [@cooley1965]. They did not know of Gauss. What changed the world was the timing: computers were by then fast enough for the transform to matter, and the cost of $N\log_2 N$ instead of $N^2$ turned jobs of hours into jobs of seconds. Within a few years the FFT was at work in seismology, radar, crystallography and sound, and today it runs in every phone.
:::

::: note {for=history}
The Hann window carries the name of the Austrian meteorologist Julius von Hann, who smoothed weather records with weights of this shape. Fredric Harris collected the windows in use in 1978 and compared their leakage and the width of their peaks in one long paper [@harris1978]. His tables are still the place to look when a spectrum needs a window other than Hann's.
:::

::: note {for=teachers}
Aliasing can be shown without a computer. Film a spinning fan or a car wheel with a phone, and the frame rate of the camera samples the motion: at some speeds the blades stand still or turn backwards. The moving figure of @fig:fft-alias gives the same picture with sliders. @exr:fft-alias-bat shows the less harmless side: an alias in a recording cannot be removed afterwards.
:::

::: note {for=teachers}
Students who meet the transform as a black box often believe that the bins are the frequencies present in the sound. `Example_tone` and `Example_leakage` together show that this is true only for tones on a bin. It helps to let students move the tone of `Example_leakage` from 440 Hz to 375 Hz and back, and watch the leakage appear and vanish.
:::

## Where it goes

The second part of the chapter filters a signal with the FFT, takes derivatives in Fourier space, and records a note with a phone. Chapter 11 solves the heat equation, where each sine of the grid decays at its own rate. M2 Chapter 9 treats Fourier analysis, with the physics names of the discrete transform, the Nyquist frequency and leakage.

## Other books

Newman [@newman2013] gives the discrete transform and the FFT in his Chapter 7, with the spectrum of a sound among the examples. Press and coworkers [@press2007] give the FFT with programs in their Chapter 12, and its uses, windows and leakage included, in Chapter 13.
