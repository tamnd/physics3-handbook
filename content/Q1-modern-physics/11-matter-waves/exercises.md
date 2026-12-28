---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter.

## De Broglie's idea

::: exercise exr:dbw-dust (A grain of dust) {level=1 kind=computation}
A grain of dust of mass $\qty{1.0}{\micro g}$ drifts at $\qty{1.0}{mm/s}$. (a) Find its de Broglie wavelength. (b) Compare it with the size of a proton, about $\qty{1.7e-15}{m}$.
:::

::: exercise exr:dbw-fast-limit (Fast electrons) {level=2 kind=derivation}
(a) A particle of mass $m$ has the kinetic energy $K$. Use $E = K + mc^2$ and $E^2 = p^2c^2 + m^2c^4$ to show that $\lambda = hc/\sqrt{K(K + 2mc^2)}$. (b) Show that this gives @eq:dbw-electron-wavelength when $K \ll mc^2$, and $\lambda = hc/K$, the wavelength of a photon of energy $K$, when $K \gg mc^2$. (c) Find $\lambda$ for electrons of $\qty{1.0}{GeV}$. How far off is the formula without relativity?
:::

::: exercise exr:dbw-c60-grating (A molecule through a grating) {level=2 kind=estimation}
Molecules of C60 fly at $\qty{220}{m/s}$ towards a grating with slits $\qty{100}{nm}$ apart. (a) Find the angle of the first-order beam. (b) How far from the middle beam does it land on a detector $\qty{1.25}{m}$ behind the grating? (c) The beam is slowed to $\qty{110}{m/s}$. What changes?
:::

## Davisson and Germer

::: exercise exr:dbw-grazing (A beam along the surface) {level=1 kind=computation}
For rows $d$ apart, the first-order grating beam of @eq:dbw-sqrtv-sin lies along the surface, $\theta = 90^\circ$, at one voltage. (a) Find this voltage for $d = \qty{0.215}{nm}$ and for $d = \qty{0.124}{nm}$. (b) Compare with the voltages at $\theta = 85^\circ$ in @tbl:dbw-grating-beams. (c) What happens to the beam below this voltage?
:::

::: exercise exr:dbw-65v (The 65 V beam) {level=2 kind=computation}
In the {100} azimuth Davisson and Germer found a strong beam at $\qty{65}{V}$ and $\theta = 44^\circ$. The rows in this azimuth are also $\qty{0.215}{nm}$ apart. (a) Find the wavelength from @eq:dbw-electron-wavelength and the path difference $d\sin\theta$. (b) By how many percent does $d\sin\theta$ fall short of $\lambda$? Compare with the $\qty{54}{V}$ beam. (c) What in @sec:dbw-davisson-germer explains the shortfall?
:::

::: exercise exr:dbw-outlier (A point that does not fit) {level=3 kind=data}
Use the {111} row of @tbl:dbw-grating-beams. (a) Compute $\sqrt{V}\sin\theta$ for the five points. (b) Find the mean and its spacing $d$ from @eq:dbw-sqrtv-sin, first with all five points and then without the point at $65^\circ$. (c) By how many standard deviations of the other four does the $65^\circ$ point lie off? (d) Would you leave it out? Give a reason that does not use the expected answer.
:::

## Electrons through foils

::: exercise exr:dbw-graphite-tube (The tube of a student lab) {level=1 kind=computation}
In a student tube the electrons are accelerated through $\qty{4.0}{kV}$ and pass a film of graphite. The screen is $L = \qty{0.135}{m}$ from the film; treat it as flat. (a) Find the wavelength with the correction of relativity. (b) Find the diameters of the two rings, from the spacings $\qty{0.213}{nm}$ and $\qty{0.123}{nm}$. (c) The voltage is raised to $\qty{8.0}{kV}$. By about what factor do the rings shrink?
:::

::: exercise exr:dbw-thomson-relativity (How much relativity matters) {level=2 kind=computation}
In @eq:dbw-thomson-k the voltage carries the factor $\sqrt{1 + eP/(2m_\mathrm{e}c^2)}$. (a) Find this factor at the lowest and the highest voltage of @tbl:dbw-thomson. (b) Without the factor, the mean $k$ of aluminium is 425.6 instead of 434.2. Find the change in percent. (c) Compare the change with the scatter of a single plate and with the uncertainty of the mean. Was Thomson right to keep the factor?
:::

::: exercise exr:dbw-aluminium-50kv (Aluminium at 50 kV) {level=2 kind=computation}
Electrons of $\qty{50}{kV}$ pass an aluminium film, $a = \qty{0.4046}{nm}$, and the plate is $\qty{32.5}{cm}$ behind it. (a) Find the wavelength with the correction of relativity. (b) Find the diameters of the (111) and (200) rings. (c) Thomson's mean $k = 434.2$ gives the inner ring through @eq:dbw-thomson-k. Which ring is closer, and by how many percent does it differ? (d) By what factor would his voltages have to be too high to explain the difference?
:::

## One electron at a time

::: exercise exr:dbw-biprism-fringes (Fringes from a biprism) {level=1 kind=computation}
Electrons of $\qty{50}{kV}$ pass a biprism whose two virtual sources are $\qty{1.0}{\micro m}$ apart. The fringes form $\qty{0.20}{m}$ behind the sources. (a) Find the wavelength with the correction of relativity. (b) Find the distance between bright fringes. (c) What magnification makes the fringes $\qty{1}{mm}$ apart?
:::

::: exercise exr:dbw-gaussian (A normalized wave) {level=2 kind=derivation}
On a line the probability is $dP = |\psi|^2\,dx$. Take $\psi(x) = A\,e^{-x^2/(4\sigma^2)}$ with $\sigma > 0$. (a) Use $\int_{-\infty}^{\infty} e^{-x^2/(2\sigma^2)}\,dx = \sigma\sqrt{2\pi}$ to find the $A > 0$ that normalizes $\psi$. (b) What is the probability of finding the particle with $|x| < \sigma$? (c) The wave is multiplied by $e^{i\phi}$ with a constant $\phi$. What changes in (a) and (b)?
:::

::: exercise exr:dbw-which-path (Watching the slits) {level=3 kind=estimation}
Take the electrons of @ex:dbw-bach, $\qty{600}{eV}$ through slits $\qty{272}{nm}$ apart. Light scattered off each electron near the slits is to show which slit it passed. (a) What is the longest wavelength of light that can tell the slits apart? (b) Find the momentum of one photon of that light and the momentum of the electron. (c) Estimate the angle through which one scattered photon can turn the electron. Compare it with the angle between fringes, and say what happens to the pattern.
:::

## Neutrons, atoms and molecules

::: exercise exr:dbw-neutron-nickel (Neutrons on nickel) {level=1 kind=computation}
A monochromator sends neutrons of $\qty{0.150}{nm}$ onto a powder of nickel. The (111) planes of nickel are $\qty{0.2034}{nm}$ apart. (a) At what angle $2\theta$ from the beam does the detector find the (111) reflection? (b) Find the speed of the neutrons and their kinetic energy in meV.
:::

::: exercise exr:dbw-helium-cold (A cold source) {level=2 kind=computation}
Estermann and Stern also cooled the source of their beam. Take a source at $\qty{100}{K}$, the most probable speed $\sqrt{2k_\mathrm{B}T/M}$ and rows $\qty{0.285}{nm}$ apart at normal incidence, as in @ex:dbw-helium. (a) Find the wavelength of helium atoms and the angle of the first order. (b) Do the same for hydrogen molecules, $M = \qty{2.016}{u}$. (c) By what factor does the cooling from 295 to $\qty{100}{K}$ change the wavelength?
:::

::: exercise exr:dbw-c60-data (The speed from the side peaks) {level=3 kind=data}
Use the pattern of the data set `arndt1999` (extract/pattern.csv) and the values in extract/setup.csv. (a) On each side, find the highest point between 14 and $\qty{48}{\micro m}$ from the centre, and the mean distance of the two from the centre. (b) Find the wavelength and the speed that put the first order at that distance. (c) The speeds follow $f(v) \propto v^3 e^{-((v - v_0)/v_\mathrm{m})^2}$, with $v_0$ and $v_\mathrm{m}$ from setup.csv. The first order of the speed $v$ lands at $x = K/v$, with $K = Lh/(Md)$. Show that the molecules spread over $x$ with a density proportional to $f(v)v^2$, and find the speed at its peak. (d) Compare the speeds of (b) and (c) with the most probable speed of the beam, $\qty{220}{m/s}$.
:::

## Standing waves on an orbit

::: exercise exr:dbw-orbit-five (The orbit n = 5) {level=1 kind=computation}
In the Bohr model the orbit $n = 5$ has the radius $25a_0$ and the speed $v_1/5$, with $v_1 = \qty{2.188e6}{m/s}$. (a) Find the de Broglie wavelength of the electron from its speed. (b) Check that five wavelengths fit around the orbit.
:::

::: exercise exr:dbw-muonic (Muonic hydrogen) {level=2 kind=computation}
A negative muon, 206.77 times as heavy as an electron, can take the place of the electron in hydrogen. The Bohr radius goes as $1/m$, where $m$ is now the reduced mass $\mu = m_\mu m_\mathrm{p}/(m_\mu + m_\mathrm{p})$, with $m_\mathrm{p} = 1836.15\,m_\mathrm{e}$. (a) Find $\mu$ and the radius of the orbit $n = 1$. (b) Find the wavelength of the wave that fits that orbit. (c) Compare the orbit with the radius of the proton, $\qty{0.84}{fm}$.
:::

## Electron microscopes

::: exercise exr:dbw-tem-voltages (The wavelengths of microscopes) {level=1 kind=computation}
(a) Find the wavelength of electrons of $\qty{100}{kV}$ and of $\qty{200}{kV}$ from @eq:dbw-relativistic. (b) By how many percent is the wavelength without the correction of relativity too long at each voltage?
:::

::: exercise exr:dbw-tem-compare (Light, ultraviolet and electrons) {level=2 kind=computation}
A microscope at $\qty{200}{kV}$ has an objective that accepts electrons within $\alpha = \qty{8.0}{mrad}$, in vacuum. (a) Find the limit of @eq:opi-microscope-limit. (b) How many times smaller is it than $\qty{0.24}{\micro m}$, the limit of the oil objective in green light? (c) A microscope with ultraviolet light of $\qty{250}{nm}$ and $\mathrm{NA} = 1.3$ goes below the limit of visible light more cheaply. Find its limit and compare it with the other two.
:::

## Lab: a hair and a mesh in laser light

::: exercise exr:dbw-green-hair (A green pointer) {level=1 kind=computation}
The hair of the lab, $\qty{74}{\micro m}$ wide, is put in the beam of a green pointer of $\qty{532}{nm}$, with the wall at $\qty{2.00}{m}$. (a) How far apart are the dark places? (b) What distance $D$ between the two dark places of order 5 do you expect?
:::

::: exercise exr:dbw-hair-limits (What the lab can measure) {level=2 kind=estimation}
Use red light of $\qty{650}{nm}$, a wall at $\qty{2.00}{m}$ and a beam $\qty{1.5}{mm}$ wide. (a) Dark places closer than about $\qty{5}{mm}$ are hard to mark. What is the widest hair or thread that the lab can measure, and is the beam still much wider than it? (b) A thread of spider silk is about $\qty{3}{\micro m}$ wide. Find the distance of the first dark place from the middle with @eq:dbw-hair-minima, and with $y = L\tan\theta$ and $\sin\theta = \lambda/w$. By how many percent does the small-angle rule miss? (c) How many dark places does the silk give on each side?
:::
