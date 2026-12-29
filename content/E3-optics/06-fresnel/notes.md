---
title: Notes
---

## History

::: note {for=history}
Augustin Fresnel read his memoir on the reflection of polarized light to the Academy of Sciences in Paris on 7 January 1823. It was printed years later [@fresnel1832]. He had no electromagnetic theory. He treated light as a wave in an elastic ether. He asked that the energy be conserved and that the motion along the surface be the same on the two sides. From this he found the sine law and the tangent law of @eq:frs-sine-forms, and the tangent law gave Brewster's rule for the polarizing angle.
:::

::: note {for=history}
In 1815 David Brewster measured the polarizing angle of many transparent bodies and found that its tangent equals the refractive index [@brewster1815]. In 1849 George Stokes derived $r' = -r$ and $tt' + r^2 = 1$ from the reversal of time, the argument of @exr:frs-stokes. Maxwell's theory later gave the boundary conditions of @sec:frs-boundary, and with them the same equations without an ether.
:::

## Where it goes

Brewster's angle polarizes glare and lets a laser keep one polarization (@sec:frs-brewster). The phase of total internal reflection makes the Fresnel rhomb, and its evanescent wave lights a thin layer in microscopes (@sec:frs-tir). Chapter 7 adds the fields reflected by the two faces of a thin film, with the change of sign of $r$ at a denser material. This explains coated lenses and soap bubbles. Chapter 13 lets the index change with the wavelength (@sec:lim-dispersion) and become complex in a metal, so that a mirror reflects most of the light (@sec:lim-metals). E4 derives the boundary conditions in general, with surface charges and currents.

## Data

The index of N-BK7 glass, $n = 1.5168$ at \qty{587.6}{nm} and 1.51509 at \qty{632.8}{nm}, comes from the catalogue of Schott [@schott2014nbk7]. The index of water, 1.3334, is that of Daimon and Masumura near \qty{589}{nm} [@daimon2007]. Both are taken from the data set `refractive-index`, which uses the formulas listed on refractiveindex.info [@polyanskiy2024]. The index of N-BK7 in blue light, 1.52238 at \qty{486.1}{nm}, and in red light, 1.51432 at \qty{656.3}{nm}, comes from the same catalogue. The index of fused silica, 1.4570 at \qty{632.8}{nm}, comes from Malitson [@malitson1965]. The illuminances of the room and the street in @sec:frs-energy and @exr:frs-window are typical values, not measurements. The readings of @sec:frs-brewster-lab are simulated.

## Other books

Hecht [@hecht2017, Chapter 4] derives the Fresnel equations with the same boundary conditions. His reference arrows for the reflected p wave point the other way, so his $r_\mathrm{p}$ has the opposite sign of ours. At normal incidence his $r_\mathrm{s}$ and $r_\mathrm{p}$ differ in sign. Our arrows follow Griffiths [@griffiths2017, Chapter 9], for which $r_\mathrm{s} = r_\mathrm{p}$ at normal incidence. The reflectances do not depend on this choice. Pedrotti, Pedrotti and Pedrotti [@pedrotti2017, Chapter 23] give the equations with many graphs.
