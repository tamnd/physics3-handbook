---
title: Notes
---

## History

::: note {for=history}
Faraday found in 1837 that an insulator between the plates of a capacitor changes how much charge they hold. He built two equal spherical capacitors, filled the gap of one with shellac, glass or sulphur, and shared a charge between them. He called the ratio the specific inductive capacity of the insulator [@faraday1838]. He pictured the particles of the insulator as polarized, with their charges pulled apart along the lines of force, the picture of this chapter.
:::

::: note {for=history}
Ottaviano Mossotti took up Faraday's picture in 1850. He modelled an insulator as small conducting balls in an empty space and found the factor $(\varepsilon_\mathrm{r} - 1)/(\varepsilon_\mathrm{r} + 2)$ for it. Rudolf Clausius reached the same form in 1879 for molecules. Ludvig Lorenz in 1869 and Hendrik Lorentz in 1878, each on his own, found the same form for the square of the refractive index. Lorentz later gave the derivation with the imagined sphere in his lectures on the electron theory [@lorentz1909].
:::

::: note {for=history}
Debye noticed in 1912 that some substances do not follow Clausius and Mossotti as they are heated, and explained it with molecules that carry a dipole of their own [@debye1912b]. His formula failed for polar liquids, and for water it predicted a ferroelectric. Onsager found the cause in 1936, the reaction field that turns with the molecule [@onsager1936]. Kirkwood added the order of the neighbours three years later [@kirkwood1939].
:::

::: note {for=history}
Ampère pictured the magnetism of iron in the 1820s as small currents that circle in its molecules, the picture of the bound current. Poisson worked with magnetic charges instead, a density in the volume and on the surface of a magnet, the picture of $\nabla\cdot\mathbf{H} = -\nabla\cdot\mathbf{M}$. Maxwell used both in his treatise of 1873, with $\mathbf{B} = \mathbf{H} + 4\pi\mathbf{M}$ in the units of his time. Osborn computed the demagnetizing factors of all ellipsoids in 1945, as tables and graphs for the makers of magnets [@osborn1945].
:::

## Where it goes

Chapter 4 finds $\mathbf{B}$ from the vector potential, which gives the field of the bound currents of any magnet as a sum over its volume and its surface. Chapter 6 lets the field change with time, and the polarizability becomes a response that depends on frequency, so that the static 78 of water falls to the optical 1.78. The permeability of a metal falls in the same way, and a shield of iron becomes a shield of copper at high frequency. Chapter 11 uses the polarizability of a small sphere for the scattering of light, and gives the blue of the sky. The origin of the magnetization of iron, the exchange between the spins of its electrons, needs quantum mechanics and belongs to C1, the volume on solid state physics.

## Data

The constants come from `constants.yaml` (CODATA 2022). The permittivities of helium, argon and nitrogen are the values recommended by Maryott and Buckley at \qty{20}{°C} and one atmosphere. The molar polarizations of carbon tetrachloride and water vapour, and the moment of water, come from the same table [@maryott1953]. The polarizabilities from theory are those of Schwerdtfeger and Nagle [@schwerdtfeger2019], converted with one atomic unit equal to \qty{0.1481847e-30}{m^3}. The density of liquid carbon tetrachloride and of water, and the refractive index of carbon tetrachloride, come from the CRC Handbook [@haynes2016]. The permittivity of liquid carbon tetrachloride comes from the table of Maryott and Smith [@maryott1951]. The permittivity of water is that of Malmberg and Maryott in the data set `malmberg-water` [@malmberg1956]. The permittivities of the opening, 3 for cooking oil and 78 for water, are rounded. The polarization of barium titanate comes from Kittel [@kittel2005]. The demagnetizing factors of spheroids are those of Osborn [@osborn1945]. The remanence and the recoil permeability of the magnet of neodymium, iron and boron are typical values from Coey [@coey2010]. The permittivity of corn oil comes from Shah and others [@shah2011], and the fit of the lab follows Taylor [@taylor1997]. The readings of the lab are simulated, with the noise of a cheap meter.

## Other books

Griffiths [@griffiths2017, Chapters 4 and 6] covers polarization, $\mathbf{D}$, linear dielectrics, the sphere in a field, the force on a dielectric, $\mathbf{M}$, the bound currents and $\mathbf{H}$ at the level of this chapter. Purcell and Morin [@purcell2013, Chapter 10] build the polarization up from the molecules, and give the field inside a polarized sphere and the Clausius-Mossotti relation. Jackson [@jackson1999, Chapter 4] has the boundary value problems with dielectrics, the molecular polarizability with the local field, and the energy. Kittel [@kittel2005, Chapter 16] gives the local field in crystals and ferroelectrics. Landau and Lifshitz [@landau1984, Chapter II] treat the thermodynamics of dielectrics and the forces on them in full. Coey [@coey2010, Chapters 2 and 11] gives the demagnetizing field, the loop of a permanent magnet and its working point, with data for real materials.
