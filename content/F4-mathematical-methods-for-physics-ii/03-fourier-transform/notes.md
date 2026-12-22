---
title: Notes
---

## History

::: note {for=history}
Joseph Fourier, in his *Théorie analytique de la chaleur* of 1822 [@fourier1822], expanded the temperature of a body of finite size into a series of sines and cosines, with the coefficients given as integrals. For a body that extends without bound, a rod or a solid that fills space, no period is available, and in the ninth chapter of the same book he replaced the sum over the harmonics by an integral over a continuous frequency: the transform and its inverse of @sec:ftr-series-to-transform, reached by the same passage to the limit.
:::

::: note {for=history}
Dennis Gabor, writing on the theory of communication in 1946 [@gabor1946], defined the duration and the bandwidth of a signal as rms widths, as in @eq:ftr-rms-widths, and showed that their product has a lower bound, reached only by a Gaussian pulse. He drew a signal as a set of cells in a plane of time and frequency, each cell carrying one piece of information, and pointed to the uncertainty relation of quantum mechanics as the same mathematics.
:::

::: note {for=history}
Jacques Babinet noted in 1837 that a screen and its complement give the same diffraction pattern away from the direct beam. A slit and a strip of the same width are such a pair. Fraunhofer had measured the patterns of slits and gratings fifteen years before. Reading such a pattern as the transform of the aperture, as in @sec:ftr-diffraction, became the base of Fourier optics in the twentieth century [@hecht2017].
:::

::: note {for=history}
Claude Shannon gave the sampling theorem and the sum of sincs @eq:ftr-reconstruction in 1949, in a paper on communication in the presence of noise [@shannon1949]. He wrote that the theorem was common knowledge in the art of communication. Whittaker had found the same series in 1915, and Nyquist and Kotelnikov the same rate. James Cooley and John Tukey published the fast Fourier transform in 1965 [@cooley1965]. Gauss had used the same splitting in 1805 to compute the orbits of asteroids, in work published only after his death.
:::

## Where it goes

Chapter 4 extends the transform to distributions, so that a constant and a pure cosine have transforms too, and Chapter 5 trades it for the Laplace transform for signals that start at a given time. Outside this volume the width rule becomes the uncertainty relation of Q2 Quantum Mechanics, the line shapes of @sec:ftr-pulses return in Q1 and in the spectroscopy of atoms, and the convolution rule describes every instrument that blurs a signal, from a lens in E3 Optics to a filter in a circuit.

## Data

The chapter uses no data set. The readings of the lab in @sec:ftr-hair-lab are simulated, as that section says. The natural rate $A$ of the sodium D2 line in @ex:ftr-sodium is taken from the NIST Atomic Spectra Database [@kramida2026]. The spectra of @fig:ftr-exr-filter and @fig:ftr-exr-two-pulses are computed from the formulas of the chapter for the stated values, not measured. So are the patterns of @sec:ftr-diffraction.

## Other books

Bracewell [@bracewell2000] gives the transform with many pictures of pairs, the rules in the form used here and a long table of transforms; it is the standard reference for engineers and physicists. Boas [@boas2006, Chapter 7] gives the transform as the limit of the Fourier series, with exercises at the level of this chapter. Riley, Hobson and Bence [@riley2006, Chapter 13] treat the transform, the convolution rule and Parseval's identity, with the uncertainty relation as an example. Arfken, Weber and Harris [@arfken2013, Chapter 20] give the transform at the level of a graduate course. Hecht [@hecht2017, Chapters 10 and 11] treats diffraction and Fourier optics with the transform of this chapter.
