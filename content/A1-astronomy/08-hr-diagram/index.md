---
title: The Hertzsprung-Russell diagram
---

::: figure fig:hrd-gaia-100pc {fig=a1-08-opening width=1}
The stars within $\qty{100}{pc}$ of the Sun, from Gaia DR3 [@vallenari2023] in the data set `gaia-dr3-100pc`. The absolute magnitude $M_G$ runs down the page against the colour $G_\mathrm{BP} - G_\mathrm{RP}$, for the 227 629 stars with a parallax above 10 times its error that pass the filters of Gaia Collaboration, Babusiaux and others [@babusiaux2018]. The darker a cell, the more stars it holds, from 1 to 100 or more. The labels mark the main sequence, the giants and the white dwarfs. The Sun is not in the data; it is drawn at the values of a G2 V star [@pecaut2013]. There is no correction for dust.
:::

@fig:hrd-gaia-100pc holds nearly a quarter of a million stars, all within $\qty{100}{pc}$ of the Sun. Each star gives one point: its colour along the page and its luminosity up the page. The points do not fill the graph. Most of them crowd into one band, a thin cloud floats above it at the right, and a second thin band lies far below it at the left. The Sun sits in the middle of the large band. Few stars lie anywhere else.

Why should stars, so different in brightness, obey such a pattern? A star is a ball of hot gas, and few numbers describe it: its luminosity, its temperature, its radius and its mass. The diagram shows that these numbers are not free. This chapter learns to read the diagram. It finds the size of a star from its place, and later its mass and its age.

We begin with the temperature. @sec:hrd-colour-temperature measures it from the colour of a star, and turns a magnitude into a luminosity over all wavelengths. @sec:hrd-spectral-classes sorts the stars by the lines of their spectra into the classes O to M, and explains the order with the physics of the atom. @sec:hrd-the-diagram then plots luminosity against temperature, names the groups of the diagram and finds the radii of the stars. The later sections weigh stars in binaries, and read the ages of clusters from the diagram.

## Goals

After this chapter you can:

- get the temperature of a star from its colour index, and its luminosity from its absolute magnitude and its bolometric correction;
- place stars in the spectral classes O, B, A, F, G, K and M, and explain from the excitation and the ionization of atoms why the lines change from class to class;
- read the luminosity class of a star, and tell a giant from a dwarf of the same spectral class;
- draw the HR diagram of the stars within 100 pc from Gaia DR3, and name the main sequence, the giants and the white dwarfs;
- find the radius of a star from its luminosity and temperature, and draw the lines of constant radius on the diagram;
- weigh the stars of binaries, visual, spectroscopic and eclipsing, with the third law of Kepler;
- find the mass-luminosity relation from eclipsing binaries, and get the lifetime of a star of any mass from it;
- read the age of a star cluster from the turn-off of its main sequence.

## Are you ready?

This chapter uses the magnitudes and the absolute magnitudes, the distance modulus, and the laws of Wien and of Stefan and Boltzmann. It also uses the levels of the hydrogen atom and the luminosity of a sphere. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:hrd-ready
1. Star P has magnitude 2.0 and star Q magnitude 7.0 in the same band. Which is brighter, and how many times brighter? (@eq:tel-flux-ratio)
2. A star has $m_V = 5.0$ and lies at $\qty{100}{pc}$. Find its absolute magnitude $M_V$, with no dust. (@eq:dst-distance-modulus)
3. At what wavelength does a black body of $\qty{6000}{K}$ send out the most light per unit wavelength? (@eq:spc-wien)
4. Find the energy needed to lift the electron of hydrogen from $n = 1$ to $n = 2$, and to remove it from $n = 1$. (@eq:spc-levels)
5. A star has the same radius as the Sun and twice its effective temperature. How many times the luminosity of the Sun does it have? (@eq:str-luminosity-radius)
:::

## Predict

Before you read on, write down your answers. Pick a star at random within $\qty{100}{pc}$ of the Sun. Is it more likely hotter than the Sun or cooler, brighter or fainter? Sirius is the brightest star of our night sky: is it a common kind of star? A star has the temperature of the Sun and sends out 100 times its power. How many times larger is it than the Sun? @sec:hrd-the-diagram answers all three.
