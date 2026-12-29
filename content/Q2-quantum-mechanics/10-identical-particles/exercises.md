---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter. The densities in @fig:idp-ex-planes and the energies in @fig:idp-ex-added are calculated. The points in @fig:idp-ex-dips are simulated. The energies in @fig:idp-ex-exchange and @fig:idp-ex-mystery are measured.

## No labels

::: exercise exr:idp-identical-or-not (Identical or not?) {level=1 kind=context}
Decide for each pair whether the two are identical particles, and give a reason. (a) A proton in the water of the sea and a proton in the Sun. (b) An electron and a positron. (c) An atom of carbon 12 and an atom of carbon 13. (d) Two atoms of helium 4, one in its ground state and one in a higher level. (e) Twins who wear the same clothes.
:::

::: exercise exr:idp-planes (Read the planes) {level=2 kind=data}
@fig:idp-ex-planes shows the density of two particles in a box on the plane of their places. Each particle is in one of the three lowest states of the box, and for identical particles the spins are the same or zero. (a) One of the four pictures cannot belong to identical particles. Which one, and how do you see it? (b) Which picture belongs to fermions? (c) The pictures A and B are made of the states 1 and 3 and of the states 2 and 3. Which is which? Use the reflection in the middle of the box. (d) Which states belong to D? Could the two particles of D be electrons after all?
:::

::: figure fig:idp-ex-planes {fig=q2-10-ex-planes width=1}
Four pairs of particles in a box. Darker means more probable, and the dashed line is $x_1 = x_2$. For @exr:idp-planes.
:::

## Two families

::: exercise exr:idp-parts (Count the parts) {level=1 kind=computation}
Boson or fermion? (a) The atoms $^6\mathrm{Li}$, $^7\mathrm{Li}$ and $^{23}\mathrm{Na}$, with $Z = 3$, 3 and 11. (b) The nucleus of deuterium, and the nucleus of helium 4. (c) A molecule of two $^6\mathrm{Li}$ atoms. (d) The ion $^4\mathrm{He}^+$. (e) You take one electron away from a neutral atom. What happens to its family?
:::

::: exercise exr:idp-third (Both in the left third) {level=2 kind=computation}
One particle is in the state 1 of a box and one in the state 3. (a) How probable is it to find both in the left half? Show that the answer is $\frac14$ for bosons, for fermions with the same spin, and for particles that differ. (b) Does this mean that the sign makes no difference here? Calculate the probability to find both in the left third, for the three cases. You need
$$ \frac{2}{L}\int_0^{L/3}\sin\frac{\pi x}{L}\,\sin\frac{3\pi x}{L}\,\mathrm{d}x = 0.2067 . $$
(c) What is the density at $x_1 = \frac13L$, $x_2 = \frac13L$ for the three cases?
:::

::: exercise exr:idp-many-states (Many states) {level=2 kind=derivation}
Two particles share $M$ states. (a) Find the number of states of the pair for particles that differ, for bosons, and for fermions. (b) All states of the pair are equally probable. How probable is it that both particles are in one and the same state? (c) Show that for a large $M$ bosons do this twice as often as particles that differ. (d) Three particles share three states. Count the states again for the three cases.
:::

## No two in one state

::: exercise exr:idp-cube (Ten electrons in a cube) {level=1 kind=computation}
A cube has levels at 3, 6, 9, 11, 12, 14 and 17 units $\varepsilon_0 = h^2/8m_\mathrm{e}a^2$ (@eq:agm-cube). To these levels belong 1, 3, 3, 3, 1, 6 and 3 states. The electrons do not act on each other. (a) Ten electrons are in the cube. Find the lowest energy. (b) Compare it with ten bosons. (c) With how many electrons is a level completely filled? Give the first six numbers. (d) For which of these numbers does the next electron need the largest step up?
:::

::: exercise exr:idp-added (What the next one costs) {level=2 kind=data}
You put particles one by one into a box of one dimension, always at the lowest energy. @fig:idp-ex-added shows the energy of the particle that you add, for three kinds A, B and C with the same mass. (a) Which kind consists of bosons? (b) How many directions does the spin of A have, and how many that of B? Which spins are these? (c) Find the total energy of eight particles for each kind. (d) Now put four particles of kind A into the box. Add four fermions of another kind with the same mass and the same spin. What is the lowest energy? Where in nature does this happen?
:::

::: figure fig:idp-ex-added {fig=q2-10-ex-added width=0.9}
The energy of the last particle, in units of $E_1$, against the number $N$ of particles in the box. For @exr:idp-added.
:::

::: exercise exr:idp-all-in-one (All electrons in 1s) {level=2 kind=derivation}
Suppose that the $N$ electrons of an atom may all sit in one 1s state with the function $e^{-\zeta r/a_0}$. The number $\zeta$ is free. One electron then has the energy $(\zeta^2 - 2Z\zeta)\,E_\mathrm{R}$, and the repulsion of each pair adds $\frac54\zeta E_\mathrm{R}$. (a) Write down the energy of the atom. Find the best $\zeta$, and show that then $E = -N\zeta^2E_\mathrm{R}$. (b) Calculate the energy of the neutral atom and of the ion for neon and for sodium. Which ionization energies follow? (c) Compare with @fig:idp-opening. (d) Do the same for helium. Why is the result good here?
:::

::: exercise exr:idp-other-states (Which states are filled?) {level=3 kind=derivation}
Two fermions with the same spin are in the states $a$ and $b$, and $\psi_-$ is their function. (a) Now take the states $u = (a + b)/\sqrt2$ and $v = (a - b)/\sqrt2$ instead. Show that they are orthogonal, and build the antisymmetric function of $u$ and $v$. (b) Compare it with $\psi_-$. What does this mean for the sentence "one electron is in $a$ and the other one is in $b$"? (c) A third fermion is to join them in the state $c = (a + b)/\sqrt2$. This is a new state, different from $a$ and from $b$. Show that the determinant is zero all the same. (d) Say the Pauli principle in a form that covers (c).
:::

::: exercise exr:idp-piston (The box resists) {level=2 kind=estimation}
Five electrons are in a box of the length $L = \qty{1.00}{nm}$, as in @ex:idp-five. (a) The energy of the filled box goes like $1/L^2$. Show that the force on the wall is $F = 2E/L$, and calculate it. (b) Do the same for five bosons. (c) How long must the box of the electrons be, so that they have the energy of the bosons in $\qty{1.00}{nm}$? (d) A friend says: "The extra force shows that the electrons push each other." What do you answer?
:::

## Together or apart

::: exercise exr:idp-dips (Two unknown gases) {level=2 kind=data}
Two clouds of cold atoms fall on a detector that sees each atom sharply. For both the time of the fall is $\qty{0.40}{s}$ and the rms size is $\qty{5.0}{\micro m}$. @fig:idp-ex-dips shows the number of pairs against their distance, divided by the number from chance. (a) Which cloud consists of bosons? (b) Read the width $\ell$ of both curves. (c) Find both masses. The laboratory has $^6\mathrm{Li}$, $^7\mathrm{Li}$, $^{39}\mathrm{K}$, $^{40}\mathrm{K}$, $^{85}\mathrm{Rb}$ and $^{87}\mathrm{Rb}$. Which atoms are possible? (d) Another detector blurs all places by $\qty{0.3}{mm}$. What would its picture look like?
:::

::: figure fig:idp-ex-dips {fig=q2-10-ex-dips width=0.9}
The number of pairs with the distance $d$, divided by the number that chance gives, for two clouds. For @exr:idp-dips.
:::

::: exercise exr:idp-sirius (The size of a star) {level=3 kind=estimation}
In 1956 Robert Hanbury Brown and Richard Twiss measured the size of the star Sirius with two mirrors from old searchlights [@hanburybrown1956]. Behind each mirror stood a detector for light. They moved the mirrors apart and watched how often the two detectors gave a signal together. (a) Take two points at the two edges of the star. Seen from the Earth, the angle between them is $\theta$. Two photons, one from each point, arrive at two mirrors with the distance $d$. Show that the phases of the two ways differ by $\delta = 2\pi\theta d/\lambda$. (b) At which $d$ do the photons stop coming together? Sirius has $\theta = \qty{2.9e-8}{rad}$, and the light was blue with $\lambda = \qty{450}{nm}$. (c) A single mirror would need about this diameter to show the star as a disc. Why is the method with two detectors easier? (d) What would they have found if photons were fermions?
:::

## Two kinds of helium

::: exercise exr:idp-spin-magnets (Are the spins strong enough?) {level=1 kind=estimation}
Two electrons at the distance $r$ act on each other as two small magnets. For parallel spins in a line the energy is of the size $\mu_0\mu_\mathrm{B}^2/2\pi r^3$, with $\mu_\mathrm{B} = \qty{9.27e-24}{J/T}$ and $\mu_0/4\pi = \qty{1.0e-7}{T.m/A}$. (a) Calculate it for $r = \qty{0.1}{nm}$, in electronvolts. (b) Compare with the distance of the two levels 1s2s in helium. (c) At which distance would the magnetic energy be as large as this? Is this a distance that you would expect in helium?
:::

::: exercise exr:idp-exchange-data (How the exchange fades) {level=2 kind=data}
@fig:idp-ex-exchange shows the distance $2K$ between singlet and triplet for the helium states 1s$n$s, 1s$n$p and 1s$n$d [@kramida2026]. Both scales are logarithmic. (a) Read $2K$ for 1s2s and for 1s4s. By which factor does it fall, and which power of $n$ is this? (b) Predict $2K$ for 1s5s. (c) Why is $2K$ so much smaller for the d states? Look at the integral for $K$. (d) The points for d do not follow the same power. For them $2K$ falls more slowly from $n = 3$ to $n = 4$. For the d states of hydrogen the density close to the nucleus goes like $(n^2 - 1)(n^2 - 4)/n^7$. Does this explain the two points?
:::

::: figure fig:idp-ex-exchange {fig=q2-10-ex-exchange width=0.85}
The distance between singlet and triplet in helium against the number $n$ of the outer electron. For @exr:idp-exchange-data.
:::

::: exercise exr:idp-fixed-functions (Helium with stiff functions) {level=2 kind=computation}
Calculate the levels 1s2s of helium with the functions 1s and 2s of the ion He⁺ ($Z = 2$), without any change. For these functions $J = \qty{11.42}{eV}$ and $K = \qty{1.19}{eV}$. (a) What is the energy of the two electrons without their repulsion? (b) Add $J \pm K$. (c) The measured ground state of helium lies at $\qty{-79.01}{eV}$. How high above it are your two levels? Compare with 19.82 and $\qty{20.62}{eV}$. (d) Your $K$ is three times too large. Which of the two functions is wrong, and in which direction?
:::

::: exercise exr:idp-hydrogen-gas (Two kinds of hydrogen gas) {level=3 kind=derivation}
The molecule H₂ has two protons, and these are fermions with the spin $\frac12$. The molecule turns with the angular momentum $l$. A swap of the two protons is the same as a turn of the line between them by half a circle. This gives the space part the factor $(-1)^l$. (a) Which spin states of the protons go with an even $l$, and which ones with an odd $l$? (b) In warm gas all states are equally probable, and even and odd $l$ have the same share. What is the ratio of the two kinds of molecules? (c) You cool the gas to $\qty{20}{K}$, where it becomes liquid. The step from $l = 0$ to $l = 1$ costs $\qty{0.015}{eV}$. Which kind should be left in the end? (d) Without help the change takes many days. Why? What does this mean for a tank of liquid hydrogen? (e) What changes for D₂? The nucleus of deuterium has the spin 1.
:::

## Many electrons

::: exercise exr:idp-configurations (Write them down) {level=1 kind=computation}
(a) Write down the configurations of oxygen ($Z = 8$), chlorine (17), arsenic (33) and barium (56) by the rule of filling. (b) How many electrons without a partner does each of these atoms have? (c) A student writes $[\mathrm{Ar}]\,3\mathrm{d}^6$ for the ground state of an atom. Which atom should it be by the number of electrons? What is wrong? For which ion is it right?
:::

::: exercise exr:idp-read-charge (Three atoms from their fields) {level=2 kind=data}
@fig:idp-ex-charge shows the charge $Z(r)$ that an electron feels in three neutral atoms A, B and C, calculated. (a) Which elements are they? (b) At which distance has each atom covered half of its nucleus? (c) An electron is at $r = \frac12a_0$ in the atom C. Find its potential energy in electronvolts. Use $e^2/4\pi\varepsilon_0a_0 = \qty{27.2}{eV}$. (d) All three curves end at 1. Why not at 0, if the atoms are neutral?
:::

::: figure fig:idp-ex-charge {fig=q2-10-ex-charge width=0.9}
The charge that an electron feels at the distance $r$ in three atoms, in units of $e$. For @exr:idp-read-charge.
:::

::: exercise exr:idp-inner-charge (The cover of two electrons) {level=2 kind=derivation}
The two inner electrons of lithium sit in a 1s state with the function $e^{-\zeta r/a_0}$ and $\zeta = 2.69$. (a) Use @eq:hyd-share to show that the charge inside a sphere of the radius $r$ is
$$ Q(r)/e = 3 - 2\left[1 - e^{-x}\left(1 + x + \tfrac12x^2\right)\right] , \qquad x = \frac{2\zeta r}{a_0} . $$
(b) Calculate it for $r = 0.2$, 0.5 and $1.0\,a_0$. (c) What force does the third electron feel at $r = 0.5\,a_0$, compared with the force of a bare charge $+e$? (d) In hydrogen the electron in 2p is closer than $a_0$ in 0.4 of 100 measurements. Explain with (b) why its effective charge in lithium is almost exactly 1.
:::

## The periodic table

::: exercise exr:idp-noble-gases (Count the noble gases) {level=1 kind=computation}
(a) Add up the rows of @tbl:idp-rows and find the atomic numbers of all noble gases down to radon. (b) Element 118 was made in a laboratory, and it ends row 7. Show that this is what the rule of filling says. (c) How long would row 8 be? With which element would it end? (d) Give two reasons why chemists do not trust this prediction.
:::

::: exercise exr:idp-mystery (Ten neighbours) {level=2 kind=data}
@fig:idp-ex-mystery shows the ionization energies of ten elements that follow each other. Their atomic numbers are not given. (a) Which one is a noble gas, and which one is an alkali metal? (b) One element begins a p level. Which one? How do you know that a d level has been filled right before it? (c) Use @tbl:idp-ionization to name all elements from the first p electron to the alkali metal. (d) What do you say about the elements 1 and 2?
:::

::: figure fig:idp-ex-mystery {fig=q2-10-ex-mystery width=0.9}
The ionization energies of ten elements in a row. For @exr:idp-mystery.
:::

::: exercise exr:idp-other-world (Chemistry in another world) {level=2 kind=derivation}
Keep the order of filling, but change the electron. In the world A it has the spin 0 and still obeys the Pauli principle. In the world B it has the spin $\frac32$. (a) How many electrons fit into s, p and d in each world? (b) Find the atomic numbers of the first four noble gases in both worlds. (c) Carbon has $Z = 6$. How would it behave in the world A, and how in the world B? (d) Why can the world A not exist, by what you know of spin and sign?
:::

## A sea of electrons

::: exercise exr:idp-sea-pressure (The pressure of the sea) {level=2 kind=derivation}
(a) In @der:idp-sea the number of electrons with an energy below $E$ goes like $E^{3/2}$. Show that the mean energy of all electrons is $\frac35E_\mathrm{F}$. (b) The whole energy $U = \frac35NE_\mathrm{F}$ depends on the volume $V$. Show that $p = -\mathrm{d}U/\mathrm{d}V = \frac25n_\mathrm{e}E_\mathrm{F}$. (c) A metal resists compression with $B = -V\,\mathrm{d}p/\mathrm{d}V$. Show that the sea gives $B = \frac53p$, and calculate it for copper. (d) The measured value of copper is $\qty{1.37e11}{Pa}$. What do you conclude?
:::

::: exercise exr:idp-dwarf (A star held up by a sign) {level=3 kind=derivation}
A white dwarf of the mass $M$ and the radius $R$ consists of nuclei with two units of atomic mass for each electron. So it has $N = M/2m_\mathrm{u}$ electrons, with $m_\mathrm{u} = \qty{1.66e-27}{kg}$. Take the same density everywhere. The energy of gravity is then $-\frac35GM^2/R$. (a) Write down the energy of the electrons with @eq:idp-sea, as $A/R^2$. (b) Find the radius with the lowest energy. Show that
$$ R = \left(\frac{9\pi}{4}\right)^{2/3}\frac{\hbar^2}{G\,m_\mathrm{e}\,(2m_\mathrm{u})^{5/3}}\,\frac{1}{M^{1/3}} . $$
(c) Calculate it for one mass of the Sun, $M = \qty{1.99e30}{kg}$. (d) In a neutron star the neutrons themselves are the sea. Each neutron has the mass $\qty{1.67e-27}{kg}$. Change the formula, and calculate the radius for one mass of the Sun. (e) Which mass in the formula of (b) belongs to the motion, and which one to the weight? Why does a star of neutrons become so much smaller?
:::
