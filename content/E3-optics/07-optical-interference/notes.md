---
title: Notes
---

## History

::: note {for=history}
Newton studied the colours of thin plates for many years. In Book II of the *Opticks* he pressed a lens on a flat glass and measured the rings with compasses [@newton1704]. He found that the squares of the diameters of the bright rings grow as the odd numbers $1, 3, 5, \ldots$. Those of the dark rings grow as the even numbers. He found the gap at the first dark ring to be $1/89000$ inch in the middle of the colours. With water in the gap the rings shrank in the ratio of about seven to eight. Newton explained the rings by fits of easy reflection and easy transmission in the rays, not by waves.
:::

::: note {for=history}
Thomas Young read his Bakerian Lecture on the theory of light and colours to the Royal Society on 12 November 1801 [@young1802]. He stated that two parts of one light interfere, and from Newton's thicknesses he computed the length of an undulation for each colour. In 1804 he made fringes in the shadow of a thin card [@young1804]. In 1834 Humphrey Lloyd showed with a single mirror that the fringe at the mirror is dark [@lloyd1837].
:::

## Where it goes

The second half of this chapter splits a beam with a half-silvered mirror and builds the Michelson interferometer. This counts half wavelengths of a moving mirror. Chapter 8 makes the coherence length precise and links it to the spread of the spectrum. Chapter 9 adds up many beams, in the Fabry-Pérot interferometer and in stacks of quarter-wave layers that make mirrors and filters. Chapter 10 adds the width of each slit, and Chapter 12 uses many slits in a grating. Thin-film interference also sets the colours of some feathers and of the wings of some butterflies.

## Data

Young's table of wavelengths is on page 39 of his lecture, in inches in air [@young1802]. The figures convert it with 1 inch = \qty{25.4}{mm}. Newton's numbers for the rings come from the sixth and the tenth observations of Book II, Part I of the *Opticks* [@newton1704]. We read them in the free text of the fourth edition. The luminous efficiency $V(\lambda)$ is the data set `cie-vlambda` [@cie2019]. The index of N-BK7 comes from the Sellmeier formula of Schott [@schott2014nbk7]. That of MgF₂ comes from the formula of Dodge for the ordinary ray [@dodge1984]. Both come through refractiveindex.info [@polyanskiy2024]. The index of water is 1.333. The index of oil, 1.47, is a typical value for a mineral oil, not a measurement. The colours of the films are computed from the reflectance at each wavelength, for a white source with equal power at every wavelength. The computation uses the fit of Wyman, Sloan and Shirley to the colour matching functions of the CIE [@wyman2013]. The phase jumps of @fig:ifr-phase-jumps are simulated.

## Other books

Hecht [@hecht2017, Chapter 9] treats interference with the same two-beam formula and many examples of films and wedges. Pedrotti, Pedrotti and Pedrotti [@pedrotti2017, Chapters 8 and 22] treat two beams, and then films of many layers with the matrix method. M2, Chapter 12, treats the same interference for sound and water waves.
