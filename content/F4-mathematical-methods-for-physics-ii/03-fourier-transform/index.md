---
title: The Fourier transform
---

Tape a hair across the beam of a red laser pointer and look at the wall two or three metres away. The spot of the beam is still there. But on both sides of it, across the line of the hair, runs a row of bright and dark spots (@fig:ftr-opening). The dark spots are evenly spaced, about two centimetres apart for a hair of \qty{80}{\mu m}, and a thinner hair spreads them farther. The row is a picture of a sum of waves. Each strip of the beam beside the hair sends its own wave to the wall. At each point of the wall these waves add up, with phases set by where they started. The sum that does this is a Fourier transform, the tool of this chapter. The light on the wall far away is the transform of the light that the hair leaves in the beam. This reading of the pattern is called **diffraction as a transform**.

::: figure fig:ftr-opening {fig=f4-03-opening width=1}
(a) A red laser pointer, a hair across its beam, and the wall at the distance $L = \qty{2.5}{m}$, with a row of spots across the line of the hair. (b) The light on the wall computed for a strip of width $d = \qty{80}{\mu m}$ in light of the wavelength $\lambda = \qty{650}{nm}$, as a fraction of the light at the centre, against the place $y$ on the wall. The dark spots (dots) fall at the steps of $\lambda L/d = \qty{20.3}{mm}$ on both sides of the centre. A hair of the same width gives the same row away from the centre, where the beam itself adds its bright spot.
:::

The same transform turns a sound into its spectrum and a pulse of light into its colours. It turns the decay of an atom into the width of its line. F3, Chapter 14 split a periodic signal into its harmonics, the lines of a series at whole multiples of one frequency. A pulse is not periodic: it happens once. Its spectrum is not a set of lines but a smooth function of the frequency, and the series becomes an integral. That integral, the Fourier transform (math3:N8), keeps the properties of the series and adds one more. The shorter a pulse, the wider its spectrum, and the product of the two widths cannot fall below one half.

The chapter first builds the transform from the series of a pulse that repeats less and less often (@sec:ftr-series-to-transform). It then computes the transforms of the rectangle, the Gaussian and the decaying exponential. The width of a spectral line then tells the life of the state that emits it (@sec:ftr-pulses). The rules of the transform follow: what a shift, a stretch, a derivative and a product do, and Parseval's identity for the energy (@sec:ftr-rules). With them, the width rule $\Delta t\,\Delta\omega \ge 1/2$ takes one page and fixes the bandwidth of a pulse of ten femtoseconds (@sec:ftr-widths). The second half of the chapter computes the pattern of a slit, of a hair and of two slits as transforms. It then samples a signal, computes its discrete transform, and measures the width of a hair on a wall.

Math 3.0 gives the proofs. The transform, its inverse, Plancherel's theorem and convolution are in math3:N8, and the Gaussian integral in math3:N2. Here each property comes with a pulse that shows it, and each method ends with a number that you can check.

## Goals

After this chapter you can:

- go from the Fourier series of a periodic signal to the Fourier transform of a pulse, and use the transform and its inverse with the convention of this book;
- compute the transforms of the rectangle, the Gaussian and the decaying exponential, and read a spectral line as the transform of a decay;
- use the rules of shift, scaling, derivative, convolution and Parseval;
- state and use the width rule $\Delta t\,\Delta\omega \ge 1/2$, with equality for the Gaussian;
- compute a far-field diffraction pattern as the transform of an aperture;
- sample a signal, compute its discrete transform without aliasing, and measure the width of a hair from its pattern.

## Are you ready?

This chapter uses the complex exponential of F3, Chapter 1, the integrals of F3, Chapter 3, the Fourier series of F3, Chapter 14, and the residues of Chapter 2. Try the questions. If an answer is wrong, read the part that the question names.

::: check chk:ftr-ready
1. Write $\cos\omega_0 t$ as a sum of two complex exponentials. (F3, Chapter 1, Complex numbers)
2. Compute $\int_{-a}^{a} e^{-i\omega t}\,\mathrm{d}t$ for $\omega \ne 0$, and write the answer with a sine. (F3, Chapter 3, Integrals)
3. A square wave of period \qty{4.0}{ms} has harmonics at which frequencies? What is the spacing of its lines? (F3, Chapter 14, Fourier series)
4. Compute $\int_0^\infty e^{-\gamma t}e^{-i\omega t}\,\mathrm{d}t$ for $\gamma > 0$. (F3, Chapter 3, Integrals)
5. Use @eq:ctr-cos-integral to compute $\int_{-\infty}^{\infty}\cos(2x)/(1 + x^2)\,\mathrm{d}x$. (Chapter 2, Real integrals by residues)
:::

## Predict

::: figure fig:ftr-predict {fig=f4-03-predict width=0.8}
Two bursts of a tone of \qty{1.0}{kHz}, of the same height: (a) one that lasts \qty{2.0}{ms}, two periods; (b) one that lasts \qty{20}{ms}, twenty periods.
:::

Before you read on, write down your answer to this question about @fig:ftr-predict. Each burst is a sine of \qty{1.0}{kHz} that is switched on and off. Does each one hold only the frequency \qty{1.0}{kHz}? If not, which burst holds the wider band of frequencies round \qty{1.0}{kHz}, and about how wide is each band? @exr:ftr-predict-check answers both questions.
