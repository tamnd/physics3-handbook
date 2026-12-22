---
title: Notes
---

## History

::: note {for=history}
In 1807 Joseph Fourier sent the Paris Academy a memoir on the flow of heat in solids. He claimed that each function on an interval, even one with corners and jumps, is a sum of sines and cosines. Lagrange and Laplace doubted the claim, and Fourier printed the work in his book of 1822 [@fourier1822]. In 1848 Henry Wilbraham, a young student at Cambridge, computed the partial sums of the square wave and found the overshoot at the jump [@wilbraham1848]. Few people read his paper. In 1898 Albert Michelson built a harmonic analyser, a machine of 80 springs and levers that added harmonics. In *Nature* he asked how a sum of smooth curves can make a jump. J. Willard Gibbs answered in 1899, and in a correction of the same year he described the overshoot of the partial sums [@gibbs1899]. The effect took his name. In the 1860s Hermann von Helmholtz split the sound of instruments into harmonics with tuned resonators, and he found that the ear hears their amplitudes but hardly their phases [@helmholtz1885]. In 1958 Charles David Keeling began the record of carbon dioxide at Mauna Loa, and the yearly cycle of @sec:fsr-seasons was one of its first results [@keeling1976].
:::

## Proofs and Lean

The plan of the volume names three Lean targets for the chapter. The first is the orthogonality $\int_0^{2\pi}\sin mx\,\sin nx\,\mathrm{d}x = \pi\,\delta_{mn}$ for $m, n \ge 1$, the step of @eq:fsr-orthogonality. The second is the coefficients of the square wave, $4/(n\pi)$ for odd $n$ and 0 for even $n$, as in @ex:fsr-square-coefficients. The third is Parseval's identity @eq:fsr-parseval, which Mathlib has for Fourier series on the circle as `tsum_sq_fourierCoeff`, with the sum $\pi^2/8$ of @ex:fsr-square-power from it. No label of this chapter is tied to a Lean declaration yet. Math 3.0 gives the proofs of the convergence of a Fourier series and of the limit of the Gibbs overshoot in math3:N8. Series of functions and uniform convergence are in math3:N1, Chapter 14.

## Where it goes

M2, Chapter 8 uses the sine series for the modes of a string, and M2, Chapter 9 goes from the series to the Fourier transform of a signal that does not repeat. The sampled coefficients of @eq:fsr-sampled-coefficients are the discrete Fourier transform, which a phone computes with the fast Fourier transform in the lab of this chapter. Separation of variables writes the temperature in a rod or the motion of a drum as a series of modes, each a harmonic in space. In quantum mechanics the states of a particle in a box are the same sines, and orthogonality becomes the orthogonality of states.

## Other books

Boas [@boas2006, Chapter 7] and Riley, Hobson and Bence [@riley2006, Chapter 12] give Fourier series for the physical sciences, with many worked problems. Chaigne and Kergomard [@chaigne2016] treat the spectra of instruments in detail, and Fletcher and Rossing [@fletcher1998] describe the harmonics of strings, pipes and bells. The monthly record of carbon dioxide of @sec:fsr-seasons is from the Global Monitoring Laboratory of NOAA [@noaagml2026].
