---
title: Notes
---

## History

::: note {for=history}
Joseph Fourier studied the flow of heat in solids. In his book of 1822 he wrote a function as a series of sines and cosines [@fourier1822]. He gave each coefficient as an integral of the function. The integral of this chapter is the same tool, with a place across a mask in the role of a place in a solid.
:::

::: note {for=history}
Ernst Abbe designed microscopes with Carl Zeiss in Jena. In 1873 he argued that the objective of a microscope forms its image from the light that the object diffracts [@abbe1873]. The finest detail that it shows is set by the wavelength and the aperture of the objective. The rest of this chapter turns his idea into the language of spatial frequencies.
:::

## Where it goes

The rest of this chapter puts a second lens behind the first, to make the 4f system. A card in the Fourier plane between the lenses filters the spatial frequencies of an image. The same idea explains Abbe's theory of the microscope and the transfer function of a camera, and a lab compares measured patterns with their transforms. Chapter 12 uses the sharp orders of @eq:fop-n-slits to split light into its colours. F4 treats the Fourier transform and the delta function as mathematics.

## Data

Every pattern of this chapter is computed from @eq:fop-transform or its forms, not photographed. The program of the figures evaluates the transforms numerically, and checks them against @eq:fop-slit, @eq:fop-circle and @eq:fop-n-slits. The values 0.405, 0.045 and 0.016 for the grating of bars are $(2/(m\pi))^2$ for $m = 1$, 3 and 5. The mesh with lines \qty{0.10}{mm} apart and open squares \qty{0.07}{mm} wide is a typical value for a fine wire mesh. The track spacings of the CD, the DVD and the Blu-ray disc in @exr:fop-frequencies are the standard values of the three formats.

## Other books

Hecht [@hecht2017] gives Fourier optics a chapter of its own, with photographs of real masks and their transforms. Saleh and Teich [@saleh2019] start their Fourier optics from plane waves and spatial frequencies, as this chapter does. Goodman [@goodman2017] is the standard graduate text. It treats a mask in front of a lens and behind it, and the transfer functions of imaging.
