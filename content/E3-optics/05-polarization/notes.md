---
title: Notes
---

## History

::: note {for=history}
Rasmus Bartholin, a professor in Copenhagen, described the double image of calcite from Iceland in 1669. He found that one image stays in place as the crystal turns and that the other goes round it. Huygens explained the two images in his Treatise on Light of 1690, with spherical and spheroidal wavelets [@huygens1690]. He also put two crystals in a row and saw the images change in number and brightness as he turned one crystal, as in @exr:pol-two-crystals. He wrote that he could not find the cause.
:::

::: note {for=history}
In 1808 Étienne-Louis Malus looked through a crystal of calcite at the windows of the Luxembourg Palace in Paris, which reflected the setting Sun. As he turned the crystal, one of the two images of the window grew weak and then strong again. So light reflected from glass had a side, like the light of one image of calcite. Malus called this property polarization and published his law in 1809. Fresnel and Young then showed that light is a transverse wave, and so the field of the wave has a direction across the ray.
:::

::: note {for=history}
Edwin Land made his first sheet polarizer as a student, from tiny crystals lined up in a plastic film. The H-sheet of 1938, a stretched film of polyvinyl alcohol dyed with iodine, is still the common kind [@land1951]. Its names give its transmission: an HN38 sheet passes \qty{38}{\%} of unpolarized light.
:::

::: note {for=history}
R. Clark Jones wrote his calculus in a series of eight papers from 1941 to 1956. The first one gives the vectors and matrices of @sec:pol-jones [@jones1941]. George Stokes had described partly polarized light with four numbers in 1852. The Stokes parameters and their $4 \times 4$ Mueller matrices also handle unpolarized light, but they lose the phase that the Jones vector keeps.
:::

::: note {for=history}
Martin Schadt and Wolfgang Helfrich described the twisted nematic cell in 1971 [@schadt1971]. It needed only a few volts and almost no current, so a small battery could drive it. Watches and pocket calculators with such displays came in the 1970s, and the screens of laptops followed.
:::

::: note {for=history}
François Arago found in 1809 that the light of the blue sky is polarized. Lord Rayleigh explained it in 1871 by the scattering of sunlight from particles much smaller than the wavelength, the model of @sec:pol-nature. Around 1815 David Brewster saw colours in strained glass between polarizers. Engineers later used such patterns in plastic models of bridges and machine parts to find where the stress is largest.
:::

## Where it goes

Chapter 6 derives the Fresnel equations and shows why the glare from a lake is horizontal: at Brewster's angle the reflection of one polarization vanishes. Chapter 13 explains why the sky of @sec:pol-nature is blue (@sec:lim-scattering), and E4 derives its polarization from the field of a dipole. E4 derives $n_\mathrm{o}$ and $n_\mathrm{e}$ from the dielectric tensor of a crystal. Q6 treats the polarization of a single photon as a state with two levels, written with the same vectors as @tbl:pol-jones-vectors.

## Data

The indices of calcite and quartz come from the Sellmeier formulas of Ghosh [@ghosh1999], $n^2 - 1 = C_1 + C_2\lambda^2/(\lambda^2 - C_3) + C_4\lambda^2/(\lambda^2 - C_5)$, with the coefficients as given by refractiveindex.info. The transmission of an HN38 sheet is that of its name. The value $T_2 = 0.001$ is assumed for green light, not measured. The degree of polarization of the clear sky comes from the all-sky images of Pust and Shaw [@pust2008]. The readings of the lab (@tbl:pol-lab-readings) are simulated from @eq:pol-lab-model with the values given in @sec:pol-malus-lab, and nobody measured them. The colours of @fig:pol-colours are computed for a source with equal power at each wavelength. The value $\lvert\Delta n\rvert d = \qty{140}{nm}$ for one layer of tape in @exr:pol-tape-stair is assumed.

## Other books

Hecht [@hecht2017, Chapter 8] treats polarization, polarizers, birefringence and retarders, and writes waves as $e^{i(kz - \omega t)}$. So his Jones vectors are the complex conjugates of those of this chapter, with the same names for the handedness. He also treats the polarization of the sky and the colours of stressed plastic. Pedrotti, Pedrotti and Pedrotti [@pedrotti2017, Chapters 14 and 15] give the Jones calculus and the production of polarized light.
