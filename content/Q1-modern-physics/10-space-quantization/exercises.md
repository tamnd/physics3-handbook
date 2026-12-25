---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter.

## Atoms as small magnets

::: exercise exr:stg-coil (A coil and an atom) {level=1 kind=computation}
A flat coil of 100 turns has the radius $\qty{1.0}{cm}$ and carries $\qty{0.10}{A}$. (a) Find its magnetic moment. (b) How many Bohr magnetons is that?
:::

::: exercise exr:stg-orbit-n (The moments of Bohr's orbits) {level=2 kind=derivation}
In the orbit $n$ of hydrogen the radius is $n^2a_0$ and the speed is $v_1/n$ (@eq:bhr-radius, @eq:bhr-speed). (a) How do the current and the area of the orbit change with $n$? (b) Show that the moment is $n\mu_\mathrm{B}$. (c) Check (b) with @eq:stg-orbital-moment.
:::

::: exercise exr:stg-earth-larmor (Precession in the field of the Earth) {level=1 kind=computation}
An orbital moment sits in the field of the Earth, $\qty{50}{\micro T}$. (a) Find the Larmor frequency $\omega_\mathrm{L}/(2\pi)$. (b) How long does one turn take? (c) In what part of the spectrum of radio waves does the frequency lie?
:::

## The force in a non-uniform field

::: exercise exr:stg-force-edge (Close to the edge) {level=1 kind=computation}
At $\qty{0.150}{mm}$ from the knife edge the gradient of 1922 was $\qty{2.35}{T/mm}$. Find the force on a silver atom with $\mu_z = \mu_\mathrm{B}$ and its acceleration.
:::

::: exercise exr:stg-bar-magnet (A bar magnet is not enough) {level=2 kind=estimation}
Near the pole of a strong bar magnet the gradient is about $\qty{25}{T/m}$. (a) How many times weaker is that than the gradient $\qty{1.81}{T/mm}$ of @ex:stg-splitting-1922? (b) With the rest of the apparatus of 1922, how far apart would the two beams land? (c) Compare that with the width of the trace without a field.
:::

::: exercise exr:stg-classical-middle (The middle of the classical band) {level=3 kind=derivation}
Show that the classical band of @fig:stg-opening a is densest at its centre. The moments point in random directions, and the kinetic energies in the beam follow $K e^{-K/(k_\mathrm{B}T)}$. Ignore the width of the slit.
:::

## The Stern-Gerlach experiment

::: exercise exr:stg-fast-atom (A fast atom) {level=1 kind=computation}
A silver atom with $\mu_z = \pm\mu_\mathrm{B}$ crosses the magnet at $\qty{900}{m/s}$, at the distance where the gradient is $\qty{1.36}{T/mm}$. The magnet is $\qty{3.5}{cm}$ long. (a) How long does it spend in the magnet? (b) How far apart do the two beams of such atoms land?
:::

::: exercise exr:stg-moment-data (The moment at four distances) {level=2 kind=data}
The data set `gerlach-stern1922` gives the gradient at 0.150, 0.201, 0.300 and $\qty{0.400}{mm}$ from the edge. (a) For each distance, find the moment from $b = \qty{0.20}{mm}$ as in @ex:stg-moment-1922, with the peak at $K = 3k_\mathrm{B}T$. (b) What gradient gives exactly one Bohr magneton? (c) Between which two distances does it lie, and where by a straight line between them?
:::

::: exercise exr:stg-peak (The peak of a band) {level=3 kind=derivation}
The number of atoms in the beam with a kinetic energy between $K$ and $K + \mathrm{d}K$ is proportional to $K e^{-K/(k_\mathrm{B}T)}\,\mathrm{d}K$. (a) Show that the mean kinetic energy is $2k_\mathrm{B}T$. (b) Each atom lands at $z = c/K$ with a constant $c$. Find the number of atoms per unit length of $z$. (c) Show that it is largest at the $z$ of the atoms with $K = 3k_\mathrm{B}T$.
:::

::: exercise exr:stg-hydrogen (A beam of hydrogen) {level=2 kind=computation}
A beam of hydrogen atoms leaves an oven at $\qty{300}{K}$. Take $K = 2k_\mathrm{B}T$, $\mu = \mu_\mathrm{B}$, a gradient of $\qty{1000}{T/m}$ and a magnet $\qty{3.0}{cm}$ long. (a) Find the speed of an atom with this kinetic energy. (b) Find the splitting at the end of the magnet. (c) Why does the mass of the atom not appear in the splitting?
:::

## Spin

::: exercise exr:stg-spots-count (How many beams?) {level=1 kind=computation}
(a) Atoms with $l = 3$ and no spin moment pass a gradient. How many beams leave, and what values of $\mu_z$ do they carry? (b) How many beams would atoms with $l = 1$ give, and how many do the atoms of silver give? (c) Why can no orbital moment give an even number of beams?
:::

## Filters in a row

::: exercise exr:stg-two-filters (A filter at an angle) {level=1 kind=computation}
Atoms leave a filter $+z$ and meet a second filter whose axis makes the angle $\theta$ with $z$. (a) What fraction passes at $\theta = 30^\circ$, and what fraction at $150^\circ$? (b) At what angle does a quarter of the atoms pass?
:::

::: exercise exr:stg-filter-chain (Small steps) {level=2 kind=computation}
Atoms leave a filter $+z$. (a) They pass a filter at $60^\circ$ and then one at $120^\circ$, both angles measured from $z$. What fraction of them leaves the last filter? (b) Compare with a single filter at $120^\circ$. (c) A fourth filter at $180^\circ$ follows. What fraction leaves it, and what fraction would pass a single filter at $180^\circ$?
:::

::: exercise exr:stg-many-filters (Turning a spin with filters) {level=3 kind=derivation}
Atoms from a filter $+z$ pass $N$ more filters. Each is turned by $180^\circ/N$ from the one before, so the last one is the filter $-z$. (a) Show that the fraction that leaves the last filter is $\cos^{2N}(\pi/2N)$. (b) Find it for $N = 2$, 10 and 100. (c) Show that for large $N$ the fraction lost is about $\pi^2/(4N)$.
:::

## The Zeeman effect

::: exercise exr:stg-cadmium (The red line of cadmium) {level=1 kind=computation}
The red line of cadmium, $\qty{643.847}{nm}$, shows the normal Zeeman effect. In a field of $\qty{1.00}{T}$ find (a) the energy between neighbouring sublevels, (b) the spacing of the lines in frequency and (c) in wavelength.
:::

::: exercise exr:stg-zeeman-em (The charge to mass ratio from a line) {level=2 kind=data}
In a field of $\qty{0.500}{T}$ the red line of cadmium, $\qty{643.847}{nm}$, splits into three lines $\qty{9.68}{pm}$ apart. (a) Find $e/m$ of the charge that gives out the light. (b) Compare with $e/m_\mathrm{e}$ and with the ratio for the hydrogen ion, $\qty{9.6e7}{C/kg}$. (c) Zeeman's own lines were only widened, not split. Why did that still give the right order of magnitude?
:::

::: exercise exr:stg-sunspot-field (The weakest field a spectrograph sees) {level=3 kind=estimation}
A solar spectrograph has the resolving power $\lambda/\delta\lambda = 2.0 \times 10^5$. It looks at the iron line at $\qty{630.25}{nm}$ with $g_\mathrm{eff} = 2.5$, seen along the field. (a) Estimate the weakest field that splits the line visibly. (b) The field of the Sun outside the spots is about $\qty{1e-4}{T}$. Can the splitting show it?
:::

## The lab

::: exercise exr:stg-lab-distance (Further away) {level=1 kind=computation}
The upper magnet of the lab moves from $\qty{30}{mm}$ to $\qty{45}{mm}$. (a) By what factors do the field, the gradient and the force change? (b) Check your answers with the simulated record of @tbl:stg-magnet-record.
:::

::: exercise exr:stg-lab-moment (Two moments from one row) {level=2 kind=data}
Take the row $z = \qty{40}{mm}$ of @tbl:stg-magnet-record, with like poles facing. (a) Find the moment of the first magnet from its field. (b) Find the gradient and the force, and from them the moment of the second magnet. (c) How many Bohr magnetons is the moment of (b)?
:::
