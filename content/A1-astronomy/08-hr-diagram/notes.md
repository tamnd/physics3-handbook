---
title: Notes
---

## History

Hearnshaw tells the first century of stellar spectroscopy, from Comte's claim of 1835 that we would never know what the stars are made of [@hearnshaw2010]. His pages on Harvard follow the plates of Pickering, the classes of Fleming and Cannon, and the narrow lines that Maury marked out. They also cover Saha's theory of ionization and Payne's thesis [@hearnshaw2010, pp. 92-95].

Saha's paper of 1921 sets the Harvard classes along a scale of temperature with his equation of ionization [@saha1921].

Russell's paper in Nature appeared in three parts in 1914. It sets out the stars of known parallax on a graph of absolute magnitude against spectral class [@russell1914]. Such graphs now carry his name and that of Hertzsprung.

The atlas of Morgan, Keenan and Kellman of 1943 is a book of photographs of spectra, with short notes on each class [@morgan1943]. It is free to read, and its luminosity classes are still in use.

Bessel found the wobble of Sirius in 1844 and the Clarks saw its companion in 1862. Bond and his colleagues retell both steps before they fit the orbit [@bond2017]. In 1889 Pickering found that the lines of Mizar A split and merge again every 104 days. It was the first spectroscopic binary [@fraknoi2022, Section 18.2].

## Uses today

Gaia made the HR diagram a map with millions of stars. The first diagrams of Gaia DR2, by Gaia Collaboration, Babusiaux and others, show the main sequence, the giants and the white dwarfs in fine detail [@babusiaux2018]. The filters of their paper clean the diagram of @fig:hrd-gaia-100pc.

The archive of Gaia answers queries in ADQL, a form of SQL for tables of the sky, and anyone can send one [@vallenari2023]. Its field `random_index` lets a query draw a fair sample of any size. The lab of @sec:hrd-gaia-lab uses it to fit the stars within $\qty{100}{pc}$ into a small file. The program `hrdiagram` and the version of @fig:hrd-lab-diagram on the site reproduce every count of the lab.

Pecaut and Mamajek list the colours, temperatures and bolometric corrections of the mean dwarf of each spectral type [@pecaut2013]. Many figures of this chapter use their table. The zero point of $M_\mathrm{bol}$, fixed by the IAU in 2015, makes every bolometric magnitude a measure of power in watts [@mamajek2015].

Bond and his colleagues measured the orbit of Sirius A and B with the Hubble Space Telescope and from the ground. With the spectrum of the white dwarf, they give its radius with an internal error of 0.6 percent [@bond2017, Section 8].

Torres, Andersen and Giménez checked every binary of their list by the same rules. They kept only the stars whose masses and radii were known to 3 percent [@torres2010]. Their table is the test of the models of stellar structure. A model of a star must give the radius and the temperature of each star at its measured mass.

Babusiaux and others also plot the HR diagrams of dozens of open clusters from Gaia DR2, with their members, distances and ages [@babusiaux2018]. @fig:hrd-clusters takes three of them.

## Other books

- The free OpenStax text treats the spectral classes in Section 17.3 and the HR diagram in Section 18.4, at the level of this chapter [@fraknoi2022, Sections 17.3 and 18.4].
- Carroll and Ostlie derive the Boltzmann and Saha equations and apply them to the hydrogen lines, at the level of a second course [@carroll2007, Chapter 8].
- The OpenStax text weighs stars in binaries and gives the mass-luminosity relation in Section 18.2. It treats clusters and their ages in Sections 22.1 to 22.3 [@fraknoi2022, Sections 18.2 and 22.1 to 22.3].

## Talk about it

- Cannon's order O B A F G K M looks random to a new reader. Would you rename the classes today? What would be lost?
- The Harvard women classified hundreds of thousands of spectra by eye. How much of the science of a catalogue lies in the work of sorting?
- Payne doubted her own result that the stars are mostly hydrogen. When should a scientist trust a result that clashes with what everyone believes?
- Almost every mass of a star comes from a binary. Name another quantity that we can measure only in pairs or groups.
- The brightest stars of the sky are rare kinds of star. Name another field where the easiest examples to see give a wrong picture of the whole.
- The HR diagram plots two numbers that we measure. Why should the stars crowd into a band at all, and not fill the graph?
- A cut on the parallax error keeps clean stars and loses true ones. When would you rather have a clean sample, and when a complete one?

## Where it goes

The mass of a star sets its place on the main sequence, its luminosity and its lifetime. The turn-off of a cluster gives its age. Chapter 9 follows the stars that leave the main sequence, and explains the giants and the white dwarfs that this chapter only places.
