---
title: Notes
---

## History

::: note {for=history}
Augustin-Louis Cauchy presented his memoir on definite integrals taken between imaginary limits to the Académie des Sciences in Paris in 1825 [@cauchy1825]. In it he showed that the integral of a function between two points of the complex plane does not depend on the path, as long as the function stays finite and continuous in the region between the paths, and he found the jump that the integral makes when a path passes the other side of a point where the function becomes infinite. In 1826, in the first volume of his *Exercices de mathématiques* [@cauchy1826], he gave the name residue to the number that fixes that jump and built a calculus of residues to compute definite integrals.
:::

::: note {for=history}
Ralph Kronig, writing on the dispersion of X-rays in the *Journal of the Optical Society of America* in 1926 [@kronig1926], showed that the refractive index of a medium follows from its absorption at all frequencies. Hendrik Kramers derived the same relation in his talk on the scattering of light by atoms at the Volta congress in Como in September 1927 [@kramers1927]. Both started from the model of a medium as a set of oscillators; the reading of the relations as a consequence of causality, with no model of the medium, through the analytic response of @sec:ctr-response, came later, and the textbooks of Landau and Lifshitz [@landau1984] and Jackson [@jackson1999] give it in that form.
:::

## Where it goes

Chapter 3 meets the integrals of @sec:ctr-residues again as Fourier transforms of line shapes, and the pair @eq:ctr-chi-from-g and @eq:ctr-g-from-chi as a transform and its inverse. Chapter 5 inverts Laplace transforms with the residue theorem, and Chapter 11 builds the answer to a kick for fields in space, the Green's function. Outside this volume, the residues of a response carry the dispersion of light in E3 Optics and E4 Electrodynamics, and the analytic properties of a scattering amplitude in the energy carry the resonances of Q2 Quantum Mechanics.

## Data

The lab of @sec:ctr-water-lab and @exr:ctr-lab-prism use the data set `water-optical`: the table of the refractive index $n$ and the extinction index $\kappa$ of liquid water from \qty{0.034}{\mu m} to \qty{10}{m} put together by Segelstein [@segelstein1981], as served by the refractiveindex.info database [@polyanskiy2024]. From \qty{0.2}{\mu m} to \qty{200}{\mu m} it continues the table of Hale and Querry [@hale1973]. The table joins the measurements of several groups and is not the output of a model. The readings of @exr:ctr-mean-potential are made up from a stated harmonic function and rounded to \qty{0.01}{V}.

## Other books

Needham [@needham1997, Chapters 8 to 9] draws complex integration with pictures of paths and their winding, and gives Cauchy's theorem a geometric meaning. Boas [@boas2006, Chapter 14] gives contour integrals and the residue theorem with many worked integrals. Riley, Hobson and Bence [@riley2006, Chapters 24 and 25] treat the same ground with more on the closing arc. Arfken, Weber and Harris [@arfken2013, Chapter 11] give the theory at the level of a graduate course. Stone and Goldbart [@stone2009] connect contour integrals to the responses and the dispersion of physics. Jackson [@jackson1999, Section 7.10] derives the Kramers-Kronig relations for the permittivity and the sum rule, and Landau, Lifshitz and Pitaevskii [@landau1984] give the analytic properties of the permittivity of a medium in full.
