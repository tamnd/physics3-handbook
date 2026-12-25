---
title: Notes
---

## History

::: note {for=history}
The functions first came up in a hanging chain and a drum, long before they had a name. Daniel Bernoulli found the series of @eq:stl-chain-series for the swinging chain in 1738 [@bernoulli1738], and Euler met the same series in the vibrations of a round membrane. Fourier needed $J_0$ for the cooling of a solid cylinder, and he argued that its roots are all real [@fourier1822].
:::

::: note {for=history}
Bessel came to them from astronomy. Writing the place of a planet as a series in time, through Kepler's equation, gives coefficients that are integrals of the form of $J_n$. In 1824, in a study of the planetary perturbations that come from the motion of the Sun, he studied these integrals in their own right [@bessel1824]. Watson's treatise of 1922 collected what was known a century later, and it is still the standard reference [@watson1944].
:::

::: note {for=history}
The rings round a star were seen long before they were understood. In 1835 Airy worked out the image of a star in a telescope with a round object glass [@airy1835]. He had no Bessel functions to call on, so he summed the series of the integral by hand and tabulated the brightness. That gave the bright disc and its faint rings, with the first dark ring where @eq:bsl-rayleigh puts it.
:::

::: note {for=history}
Rayleigh came to the same question from the spectroscope, where the question is when two close lines are seen as two. In 1879 he took two images to be barely apart when the brightest part of one falls on the first dark part of the other [@rayleigh1879]. He chose the rule because it is simple, and noted that what counts as seen apart is itself a little uncertain.
:::

## Where it goes

The spherical Bessel functions return in Q2, where they give the waves of a particle in a round box and the scattering of a wave by a small sphere. The Airy pattern sets the resolution of every round lens and mirror, from the eye to the telescopes of A1, and the same mathematics gives the beam of a round loudspeaker and of an ultrasound probe. Bessel functions also describe the modes of an optical fibre, the field of a coaxial cable, and the current crowding to the surface of a wire carrying alternating current, the skin effect.

## Data

The drum head of @ex:bsl-head-tension is a polyester film \qty{0.19}{mm} thick, a common thickness for drum heads, with the density of polyester, \qty{1390}{kg/m^3}. Its tension of \qty{2.0e3}{N/m} is what the press of that example gives; real heads cover a wide range, set by the tuning. The diffusivity of the purée of @ex:bsl-can, \qty{1.5e-7}{m^2/s}, is close to that of water, as for most foods with much water in them. A can \qty{7.4}{cm} across and \qty{11.3}{cm} tall is near a common size for vegetables. The timpani ratios, 1, 1.50 and 1.98 for the modes $(1, 1)$, $(2, 1)$ and $(3, 1)$, come from measurements on real drums [@fletcher1998]. The zeros of @tbl:bsl-zeros agree with the tables of [@olver2026]. The ring of the basketball in @ex:bsl-basketball is the spectrum of Russell [@russell2010]: a ball held in the hand and struck with a metal rod, recorded \qty{1}{cm} from its surface, with ten strikes averaged and a resolution of \qty{1}{Hz}. He lists the first 24 resonances, with the groups of split modes. The ratios of the kettle drum in @sec:bsl-drum-lab, for a drum of \qty{66}{cm}, are those quoted by Scott and Morrison [@scott2022]. The lab has no data set of its own: each reader's drum gives its own peaks.

## Other books

Boas [@boas2006, Chapters 12 and 13] builds the Bessel functions from their series and solves the drum and the cylinder, with many worked problems. Riley, Hobson and Bence [@riley2006, Chapters 16, 18 and 21] treat Bessel's equation by the method of series and separate the wave equation in cylinders. Arfken, Weber and Harris [@arfken2013, Chapter 14] give the Bessel functions in full, with their recurrences, their zeros and their far forms. Hecht [@hecht2017, Chapter 10] derives the Airy pattern of a round opening and the resolving power of a lens. Rayleigh [@rayleigh1877] works out the round membrane, and Fletcher and Rossing [@fletcher1998, Chapter 18] carry it to real drums. math3:N23 gives the proofs.
