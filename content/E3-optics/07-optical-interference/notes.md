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

::: note {for=history}
Albert Michelson built his first interferometer in 1881, at Berlin and Potsdam, with arms of about \qty{1.2}{m}. It found no swing, but the expected one was only 0.04 fringe [@michelson1887]. With Edward Morley in Cleveland he built the larger apparatus on stone. In July 1887 they took the readings of this chapter at noon and in the evening [@michelson1887]. Michelson later used his interferometer at the International Bureau of Weights and Measures at Sèvres. There he measured the standard metre in wavelengths of the red line of cadmium [@michelson1903]. In 1907 he received the Nobel Prize in Physics for his optical instruments of precision and the measurements that he made with them.
:::

## Where it goes

Chapter 8 makes the coherence length precise and links it to the spread of the spectrum. There a Michelson that scans its mirror measures a spectrum by the method of Fourier transform spectroscopy. Chapter 9 adds up many beams, in the Fabry-Pérot interferometer and in stacks of quarter-wave layers that make mirrors and filters. The arms of LIGO hold such many-beam cavities. Chapter 10 adds the width of each slit, and Chapter 12 uses many slits in a grating. R1 builds special relativity on the null result of Michelson and Morley. Thin-film interference also sets the colours of some feathers and of the wings of some butterflies.

## Data

Young's table of wavelengths is on page 39 of his lecture, in inches in air [@young1802]. The figures convert it with 1 inch = \qty{25.4}{mm}. Newton's numbers for the rings come from the sixth and the tenth observations of Book II, Part I of the *Opticks* [@newton1704]. We read them in the free text of the fourth edition. The luminous efficiency $V(\lambda)$ is the data set `cie-vlambda` [@cie2019]. The index of N-BK7 comes from the Sellmeier formula of Schott [@schott2014nbk7]. That of MgF₂ comes from the formula of Dodge for the ordinary ray [@dodge1984]. Both come through refractiveindex.info [@polyanskiy2024]. The index of water is 1.333. The index of oil, 1.47, is a typical value for a mineral oil, not a measurement. The colours of the films are computed from the reflectance at each wavelength, for a white source with equal power at every wavelength. The computation uses the fit of Wyman, Sloan and Shirley to the colour matching functions of the CIE [@wyman2013]. The phase jumps of @fig:ifr-phase-jumps are simulated. The readings of Michelson and Morley are the data set `michelson-morley-1887`, from the table on page 340 of their paper [@michelson1887]. We read it in the free text on Wikisource and checked it against a scan of the journal. The fits of @tbl:ifr-mm-fits are ours: each set gets a constant, a straight line and a swing twice in each turn, by least squares. The data set reproduces the means that Michelson and Morley printed. The expansion coefficients of aluminium and copper come from the CRC Handbook [@haynes2016]. The counts of the lab are simulated.

## Other books

Hecht [@hecht2017, Chapter 9] treats interference with the same two-beam formula and many examples of films, wedges and Michelson interferometers. Pedrotti, Pedrotti and Pedrotti [@pedrotti2017, Chapters 8 and 22] treat two beams, and then films of many layers with the matrix method. M2, Chapter 12, treats the same interference for sound and water waves. Michelson tells the story of his interferometer and of the metre in his own lectures, which are free to read [@michelson1903].
