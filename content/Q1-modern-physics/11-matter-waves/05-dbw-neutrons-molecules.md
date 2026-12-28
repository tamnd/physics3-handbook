---
title: Neutrons, atoms and molecules
---

De Broglie's relation $\lambda = h/p$ says nothing about charge or size. A neutron, an atom or a whole molecule should then diffract as an electron does. Neutrons carry no charge, so they pass through matter far more easily than electrons. Atoms and molecules are built of many particles, and the test is whether the wave belongs to the whole. This section follows the waves from the neutron to molecules of 25 000 atomic mass units.

## Thermal neutrons

A nuclear reactor makes neutrons with energies of millions of electronvolts. In the moderator, the water or graphite around the fuel, they collide with nuclei and slow down. After tens of collisions they move like the molecules of a gas at the temperature of the moderator. Section 1 found the wavelength of a neutron with the energy $k_\mathrm{B}T$ at $\qty{293}{K}$: $\qty{0.180}{nm}$, close to the spacing of atoms in a crystal (@sec:dbw-de-broglie). The speeds spread as in a gas, and so do the wavelengths.

A crystal sorts them. Planes of atoms $d$ apart reflect the wavelength $\lambda$ only at the Bragg angle $\theta_\mathrm{B}$, where $2d\sin\theta_\mathrm{B} = \lambda$ (@eq:xry-bragg). A large crystal in the beam of the reactor, the monochromator, sends one wavelength off at the angle $2\theta_\mathrm{B}$. That beam falls on the sample, and a counter on an arm turns around the sample, @fig:dbw-neutron-diffractometer. The counts against the angle of the arm form a powder pattern like Thomson's rings (@sec:dbw-thomson). This is **neutron diffraction**. Ernest Wollan and Clifford Shull at Oak Ridge measured such patterns from 1946 with the neutrons of the reactor there [@wollan1948].

::: figure fig:dbw-neutron-diffractometer {fig=q1-11-neutron-diffractometer width=1 alt="A schematic, not to scale. At the left, a large box labelled reactor holds a smaller box labelled moderator. A beam leaves it to the right through a narrow channel labelled collimator and meets a tilted plate labelled monochromator crystal. The beam turns there and goes up to the right to a small circle labelled sample. A box labelled detector sits on a dashed arc around the sample, at the angle 2 theta from the straight-on direction of the beam, and a curved double arrow along the arc shows that the detector turns."}
A neutron powder diffractometer, not to scale. The moderator slows the neutrons of the reactor. The monochromator crystal reflects one wavelength to the sample, and the detector counts the neutrons at the angle $2\theta$ from the beam.
:::

::: example ex:dbw-neutron-bragg (A crystal that picks one wavelength)
A monochromator of rock salt reflects with its (200) planes, $d = \qty{0.2820}{nm}$ apart. At what angle does it reflect neutrons of $\qty{0.180}{nm}$, and through what angle does the beam turn?

By Bragg's law, $\sin\theta_\mathrm{B} = \lambda/(2d) = 0.180/0.5640 = 0.3191$, so $\theta_\mathrm{B} = 18.6^\circ$. The reflected beam turns through $2\theta_\mathrm{B} = 37.2^\circ$. At the same angle the second order reflects $\lambda/2 = \qty{0.090}{nm}$. Those neutrons have four times the energy, and the moderator supplies fewer of them, but some reach the sample too. A filter or a second crystal removes them.
:::

Why use neutrons when X-rays give the same patterns? X-rays are scattered by the electrons of an atom, so heavy atoms dominate the pattern. A hydrogen atom has one electron and hardly shows. Neutrons are scattered by the nuclei, and hydrogen scatters them about as strongly as heavy atoms do. So neutrons find the hydrogen atoms in a crystal of ice or a protein. The neutron also has a magnetic moment. The atomic magnets of a crystal scatter it, and the pattern shows how they are lined up [@shull1995]. Shull shared the Nobel Prize in Physics of 1994 for this work.

## Atoms and molecules

In 1929 Immanuel Estermann and Otto Stern in Hamburg aimed beams of helium atoms and hydrogen molecules at a fresh face of a lithium fluoride crystal [@estermann1930]. The face is a square pattern of ions with the side $a = \qty{0.403}{nm}$. Ions of one kind lie $a/\sqrt2 = \qty{0.285}{nm}$ apart along the diagonals. Like the face of nickel for electrons, the face acts as a crossed grating (@sec:dbw-davisson-germer). Besides the mirror beam, Estermann and Stern found diffracted beams. Their angles matched $\lambda = h/(Mv)$ with $M$ the mass of the whole atom or molecule.

::: example ex:dbw-helium (Helium atoms from a gas at room temperature)
Helium atoms, $M = \qty{4.0026}{u}$, leave a source at $\qty{295}{K}$ with the most probable speed of the gas, $v = \sqrt{2k_\mathrm{B}T/M}$. Find their wavelength and the angle of the first order from rows $\qty{0.285}{nm}$ apart, for a beam at normal incidence.

The mass is $M = 4.0026 \times \qty{1.6605e-27}{kg} = \qty{6.646e-27}{kg}$, so $v = \qty{1107}{m/s}$. Then
$$
\lambda = \frac{h}{Mv} = \frac{\qty{6.626e-34}{J.s}}{\qty{6.646e-27}{kg} \times \qty{1107}{m/s}} = \qty{0.0901}{nm}.
$$
By @eq:dbw-grating, $\sin\theta = \lambda/d = 0.0901/0.285 = 0.316$, so $\theta = 18.4^\circ$. Hydrogen molecules at the same temperature have half the mass and $\sqrt2$ times the speed. Their wavelength is $\sqrt2$ times longer, $\qty{0.127}{nm}$.
:::

A helium atom holds two protons, two neutrons and two electrons. Each of them on its own would have a longer wavelength. The angles of the beams show that the atom diffracts as one particle with the mass of the whole.

## Molecules of carbon

The molecule C60 is a closed cage of 60 carbon atoms, shaped like a football and about $\qty{1}{nm}$ across. In 1999 Markus Arndt, Anton Zeilinger and co-workers in Vienna sent a beam of these molecules through a grating [@arndt1999].

::: experiment xp:dbw-arndt (Arndt and co-workers, 1999)
An oven at 900 to $\qty{1000}{K}$ makes a vapour of C60 [@arndt1999]. Two slits $\qty{10}{\micro m}$ wide and $\qty{1.04}{m}$ apart cut out a narrow beam. A grating of silicon nitride, with slits of nominal width $\qty{50}{nm}$ and the period $d = \qty{100}{nm}$, stands $\qty{0.1}{m}$ after the second slit. At $L = \qty{1.25}{m}$ behind the grating, a laser beam focused to $\qty{8}{\micro m}$ heats the molecules until they lose an electron, and the ions are counted. The laser is moved across the beam in steps of $\qty{2}{\micro m}$. The speeds of the molecules spread by 60 percent around the most probable speed of $\qty{220}{m/s}$.
:::

The counts show a central peak and one side peak on each side, @fig:dbw-c60-pattern (a). Without the grating the beam has one narrow peak, @fig:dbw-c60-pattern (b). The beam is so thin that the molecules pass the grating far apart. As with Tonomura's electrons, each molecule interferes only with itself (@sec:dbw-one-at-a-time).

::: figure fig:dbw-c60-pattern {fig=q1-11-c60-pattern width=1 alt="Two panels. Panel a: counts in 50 s, from 0 to 1400, against the position in micrometres from minus 150 to 150. About 140 dots form a tall central peak of 1240 counts at 0, two side peaks of about 630 counts near minus 30 and plus 30, and wings that fall slowly to about 250 at the edges. A jagged curve, the model, follows the central peak and the side peaks. It dips below the dots between 10 and 16 micrometres on both sides. It lies a little below them from 40 to 100 micrometres and a little above them beyond 100. Dashed vertical lines at minus 31 and plus 31 are labelled n equals minus 1 and n equals 1. Panel b: counts in 1 s, from 0 to 200, against the position from minus 100 to 100. The dots form one narrow peak of about 200 counts at 0, about 15 micrometres wide at half height, with a few counts elsewhere."}
C60 molecules behind a grating of period $\qty{100}{nm}$, read from the figure of Arndt and co-workers [@arndt1999]. (a) The counts in $\qty{50}{s}$, with the model of identical slits $\qty{38}{nm}$ wide and the measured spread of speeds; only the height and a constant background are fitted. The model is jagged because it is built from the measured profile of the beam in (b), point by point. The dashed lines mark the first orders at the most probable speed, $\pm\qty{31.2}{\micro m}$. (b) The beam with the grating taken out, counts in $\qty{1}{s}$.
:::

::: example ex:dbw-c60-peaks (Where the first orders land)
A C60 molecule with the natural mix of carbon isotopes has the mass $M = \qty{720.66}{u}$. Find its wavelength at $\qty{220}{m/s}$ and the distance of the first order from the centre at $L = \qty{1.25}{m}$.

The mass is $M = \qty{1.1967e-24}{kg}$, and
$$
\lambda = \frac{h}{Mv} = \frac{\qty{6.626e-34}{J.s}}{\qty{1.1967e-24}{kg} \times \qty{220}{m/s}} = \qty{2.517}{pm}.
$$
The first order leaves at the angle $\lambda/d = \qty{2.517e-12}{m}/\qty{100e-9}{m} = \qty{25.17}{\micro rad}$. At $\qty{1.25}{m}$ it lands $x = L\lambda/d = \qty{31.5}{\micro m}$ from the centre. The measured side peaks lie at $-28$ and $+\qty{30}{\micro m}$, close to this value. The wavelength is about 400 times smaller than the molecule.
:::

The side peaks are broad because the speeds spread. Each speed puts its first order at its own place, $x \propto 1/v$, and the measured peak is the sum over all speeds. The model in @fig:dbw-c60-pattern does this sum. It puts the side peaks where they are, but it misses the slow fall of the wings. Arndt and co-workers found the same. They fitted the wings by letting the widths of the slits vary across the grating, around a mean of $\qty{38}{nm}$ [@arndt1999]. That is less than the $\qty{55}{nm}$ that the maker stated. The molecules are pulled towards the walls of the slits as they pass, so the slits act narrower than they are.

The molecules leave the oven hot, and a hot molecule gives off light. Could a photon tell which slit the molecule passed? Its wavelength is several micrometres, far longer than the $\qty{100}{nm}$ between the slits. As in @sec:dbw-one-at-a-time, light that cannot resolve the slits cannot tell them apart, and the fringes survive.

## Heavier molecules

The group in Vienna has gone on to heavier molecules. In 2019 Yaakov Fein and co-workers sent molecules of more than 25 000 atomic mass units, with up to 2000 atoms, through an interferometer $\qty{2}{m}$ long [@fein2019]. Their wavelengths were as short as $\qty{53}{fm}$, smaller than the molecule by a factor of about $10^5$. @fig:dbw-mass-year shows how the mass has grown since the electron of 1927. So far no experiment has found a mass above which the fringes vanish.

::: figure fig:dbw-mass-year {fig=q1-11-mass-year width=1 alt="A graph of the mass of a particle in atomic mass units, on a logarithmic axis from 10 to the minus 4 to 10 to the 5, against the year from 1920 to 2030. Six dots are labelled: electron in 1927, near 5 times 10 to the minus 4; helium atom and hydrogen molecule in 1930, at 4 and 2; neutron in 1948, at 1; C60 in 1999, at 720; and a molecule of 25 000 u in 2019. The dots climb by almost eight powers of ten."}
The masses of the particles diffracted in the experiments of this chapter, against the year of the paper. From the electron to the molecules of 2019 the mass grows by almost eight powers of ten.
:::

::: check chk:dbw-neutrons-molecules
1. Why does a beam of neutrons show the hydrogen atoms in a crystal, when X-rays hardly do?
2. Helium atoms and hydrogen molecules leave sources at the same temperature. Which has the longer wavelength, and by what factor?
3. Why are the side peaks of C60 broad, when the beam without the grating is only about $\qty{15}{\micro m}$ wide?
:::
