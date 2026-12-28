---
title: Notes
---

## History

::: note {for=history}
Francesco Maria Grimaldi let sunlight into a dark room through a small hole and looked at the shadows of thin rods. He found coloured bands at their edges, and even inside the shadows. He named the effect diffraction, a breaking of the light, in a book printed in 1665, two years after his death [@grimaldi1665]. Newton knew of the bands, and he took them as a bending of particles of light near the edge.
:::

::: note {for=history}
In 1804 Thomas Young explained the fringes at the edge of a shadow [@young1804]. He saw them as the interference of the direct light with light from the edge. Augustin Fresnel went further. In 1818 he wrote a memoir for the prize of the Academy of Sciences in Paris. It adds the wavelets of every point of the opening with their phases [@fresnel1826]. It computed the fringes at an edge so well that the judges gave him the prize in 1819. Gustav Kirchhoff derived Fresnel's sum from the wave equation in 1882 [@kirchhoff1883].
:::

::: note {for=history}
George Airy, then a professor at Cambridge, computed the image of a star in a telescope with a round lens in 1835 [@airy1835]. He summed the series of the integral by hand, to find the dark rings. In 1879 Lord Rayleigh turned the pattern into a rule for two lines in a spectroscope, and for two stars [@rayleigh1879]. Ernst Abbe, at the Zeiss works in Jena, found the limit of the microscope in 1873, from the light that the objective takes in.
:::

::: note {for=history}
Jacques Babinet, a physicist in Paris, studied the coloured rings round the Moon. In 1837 he stated that a screen and its complement give the same pattern away from the direct light [@babinet1837]. The rings round the Moon come from small drops of water in thin cloud, and each drop acts like a disc.
:::

::: note {for=history}
Siméon Denis Poisson judged the contest of 1818. From Fresnel's sums he drew a bright spot in the middle of the shadow of a round screen. He took it as proof that the theory was wrong. François Arago made the test, found the spot, and wrote the report that gave Fresnel the prize [@arago1819]. Giacomo Maraldi had seen such a spot a century before, but no one had understood it.
:::

::: note {for=history}
Alfred Cornu drew the two Fresnel integrals as one curve in 1874, and read the fringes of an edge from its chords [@cornu1874]. The curve is now called the Cornu spiral. In 1875 Jacques-Louis Soret photographed rings at the radii of the Fresnel zones, with every second ring black, and focused light with them [@soret1875]. The notebook of Lord Rayleigh shows such a plate a few years earlier, but he did not publish it.
:::

## Where it goes

Chapter 11 takes the Fourier transform of an opening as its starting point, and builds the optics of images and filters on it. The far pattern of a slit is the transform of a box. Chapter 12 adds the slits of a grating. Each slit gives the pattern of @eq:dif-slit, and the many slits put sharp lines inside it. Q2 sends electrons through slits and finds the same pattern, with the wavelength of de Broglie. The same laws set the size of the smallest spot that a lens for X-rays or a radio dish can make.

## Data

The zeros of $J_1$ are 3.832, 7.016 and 10.17. They and the tops of the rings come from the series of $J_1$, summed by the program of the figures (math3:N23). The same program integrates the patterns numerically. It finds 84 percent of the light inside the first dark ring, and 90 percent between the first zeros of a slit. Every pattern of this chapter is computed from @eq:dif-huygens-fresnel or its far forms, not photographed. The hair of \qty{70}{\micro m} is a typical value. The telescope \qty{3.5}{m} across and the corner cubes \qty{3.8}{cm} across in @exr:dif-moon-laser are typical of laser ranging to the Moon. The Fresnel integrals of @fig:dif-edge come from their series, summed by the same program. It finds the brightest fringe of an edge at $w_0 = -1.217$, with $1.370I_A$. The spot of @fig:dif-poisson is the open beam minus the field of the hole, which the program sums ring by ring. The readings of @tbl:dif-lab-gaps are simulated. They come from the exact angles for a hair \qty{74}{\micro m} thick and a slit \qty{100}{\micro m} wide, with random errors of \qty{1}{mm} drawn by the program. The widths of human hair come from a survey of 823 young adults [@loussouarn2016].

## Other books

Hecht [@hecht2017, Chapter 10] treats the Huygens-Fresnel principle, Fraunhofer and Fresnel diffraction, and Kirchhoff's theory, with many photographs of real patterns. Pedrotti, Pedrotti and Pedrotti [@pedrotti2017, Chapters 16 and 18] give the slit, the round hole and the Rayleigh criterion, and then the near field. Saleh and Teich [@saleh2019, Chapter 4] start from the Fourier transform, and treat the far pattern as a part of Fourier optics.
