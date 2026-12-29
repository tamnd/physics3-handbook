---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter. The densities in @fig:idp-ex-planes and the energies in @fig:idp-ex-added are calculated. The points in @fig:idp-ex-dips are simulated.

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
