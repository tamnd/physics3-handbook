---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter. The curves in @fig:hyd-ex-curves and @fig:hyd-ex-momenta are calculated, and the counts in @fig:hyd-ex-counts are simulated. The energies of sodium in @exr:hyd-next-levels and the lines in @fig:hyd-ex-mistakes are measured.

## One particle

::: exercise exr:hyd-gravity (An atom held by gravity) {level=2 kind=estimation}
A neutron has no charge, but it has a mass, so it attracts an electron by gravity. Could the two make an atom? (a) Which quantity takes the place of $e^2/4\pi\varepsilon_0$ in @eq:hyd-radial? (b) Find the length $a$ for this atom. (c) Light needs $1.3 \times 10^{10}$ years to come to us from the oldest galaxies, and it travels $\qty{9.5e15}{m}$ in a year. Compare. (d) Find the energy that frees the electron, in electronvolts. What do you conclude for the hydrogen atom, in which gravity acts too?
:::

::: exercise exr:hyd-shares (Who has the kinetic energy?) {level=1 kind=computation}
A hydrogen atom is at rest as a whole. (a) How large is the momentum of the proton, compared with that of the electron? (b) Which share of the kinetic energy does the proton have? (c) In the ground state the kinetic energy is $\qty{13.6}{eV}$. How much of it belongs to the proton? (d) Do the same for an atom of an electron and a positron, which have the same mass.
:::

::: exercise exr:hyd-whole-atom (The atom as a wave) {level=1 kind=computation}
(a) A hydrogen atom flies at $\qty{2.2}{km/s}$. Find the wavelength of the wave that belongs to its centre of mass. (b) Which size in a crystal can this wavelength be compared with? What do you expect if a beam of such atoms falls on a clean crystal? (c) Does the wavelength change if the atom is in the state 2p and has the same speed? Use the result of Section 1, and forget the mass of the excitation energy.
:::

## The two ends

::: exercise exr:hyd-kink (The same kink for all) {level=2 kind=derivation}
(a) Take $l = 0$ and any energy $\varepsilon$. Put $u = \rho + c\rho^2$ into @eq:hyd-unitless, and compare the terms without $\rho$. Find $c$. (b) Show that $\psi$ falls by the same share on the first small step away from the proton, whatever the energy is. (c) Check this with the functions 2s and 3s of @tbl:hyd-radial. (d) A nucleus has the charge $2e$. What is the kink there? What can you learn about a nucleus from the kink?
:::

::: exercise exr:hyd-other-pulls (Three other worlds) {level=2 kind=data}
Suppose the attraction were not $-2/\rho$ but $-2/\rho^s$ with another power $s$. For a cloud of the size $b$ the kinetic energy is about $1/b^2$, and the energy of the attraction is about $-2/b^s$. (a) @fig:hyd-ex-powers shows the sum for $s = \frac12$, 1 and 3. Which curve is which? (b) In which of these worlds are there atoms? (c) For which powers $s$ does the electron fall into the nucleus? (d) For $s < 2$ find the best size $b$ as a formula, and check it with $s = 1$.
:::

::: figure fig:hyd-ex-powers {fig=q2-08-ex-powers width=0.8}
The energy $1/b^2 - 2/b^s$ of a cloud against its size $b$, for three powers $s$. For @exr:hyd-other-pulls.
:::

::: exercise exr:hyd-bell (A bell in place of a peak) {level=3 kind=derivation}
You do not know the ground state, and you guess a bell, $\psi \propto e^{-\alpha\rho^2}$. (a) Show that the mean kinetic energy is $3\alpha$, in units of $E_\mathrm{R}$. (b) Show that the mean of $-2/\rho$ is $-4\sqrt{2\alpha/\pi}$. (c) Find the best $\alpha$ and the lowest energy, in electronvolts. (d) By how much do you miss the true value? At which places is the bell wrong? (e) Could a better guess give an energy below $-\qty{13.6}{eV}$?
:::

## The series

::: exercise exr:hyd-third-level (All of $n = 3$) {level=1 kind=computation}
Take $\kappa = \frac13$. (a) Find the series for $l = 0$, 1 and 2 with @eq:hyd-recursion. (b) Where are the nodes of 3s and of 3p? (c) What happens for $l = 3$? (d) Compare your results with @tbl:hyd-radial.
:::

::: exercise exr:hyd-which-energy (Read the energy from the curve) {level=2 kind=data}
@fig:hyd-ex-curves shows four solutions of @eq:hyd-unitless for $l = 0$. None of them is a state. (a) How many nodes does each curve have? (b) Between which two levels does each energy lie? (c) Which of the four energies is closest to a level, and how can you see it? (d) A friend says "curve (b) is nearly a state, because it has a node, like 2s". What do you answer?
:::

::: figure fig:hyd-ex-curves {fig=q2-08-ex-curves width=1}
Four solutions for $l = 0$ with four different energies. For @exr:hyd-which-energy.
:::

::: exercise exr:hyd-photons (Which light does it take?) {level=1 kind=computation}
A gas of hydrogen atoms in the ground state is lit with photons of one energy. What happens for photons of (a) $\qty{10.0}{eV}$, (b) $\qty{12.09}{eV}$, and (c) $\qty{16.0}{eV}$? (d) After case (b) the atoms send out light again. Which three wavelengths can appear? (e) Which wavelength is short enough to free the electron from the level $n = 2$? Is it visible?
:::

## Counting

::: exercise exr:hyd-names (Names and numbers) {level=1 kind=computation}
After s, p, d and f the letters go on with g and h. (a) Which of these states exist in a hydrogen atom: 1p, 2s, 3f, 4d, 5g? (b) List all kinds of states of the level $n = 4$ and count the states of each kind. (c) How many nodes on the way out does each kind have? (d) How many states do the levels $n = 1$ to 4 have together, with the spin counted?
:::

::: exercise exr:hyd-next-levels (The next levels of sodium) {level=2 kind=data}
In @ex:hyd-sodium you found quantum defects of 1.357 for 4s and 0.867 for 4p. (a) Take 1.35 and 0.86 for the next levels, and predict the energies of 5s and 5p. Compare with @fig:bhr-sodium-levels. (b) Yellow light comes from the step from 3p to 3s. Find the wavelength for the step from 4p to 3s. (c) A sodium atom is in 4s. To which level can it go with one photon if $l$ must change by one? Find the wavelength. (d) Which of the values 5.139, 3.035 and $\qty{1.522}{eV}$ would you find in hydrogen too, to 1 percent? Why?
:::

::: exercise exr:hyd-room (How many levels fit into a gas?) {level=2 kind=estimation}
An atom with a large $n$ is large itself. In a gas the next atom is in the way at some point. (a) Take $\frac32n^2a$ as the size of an atom, and let it reach half of the way to the next one. Show that the largest $n$ goes as $N^{-1/6}$, where $N$ is the number of atoms per volume. (b) Find this $n$ for $N = \qty{1e23}{m^{-3}}$, as in the outer layer of the sun. (c) Find it for $N = \qty{1e18}{m^{-3}}$, as in a good laboratory lamp. (d) In principle the bound states never run out. What do you expect for the last lines of the Balmer series if the gas gets denser?
:::

::: exercise exr:hyd-turning-ellipse (The ellipse that turns) {level=3 kind=derivation}
A classical particle moves in the well $l(l + 1)/\rho^2 - 2/\rho$. Now add the extra attraction $-\beta/\rho^2$. (a) Write $L^2$ for the square of the angular momentum in units of $\hbar^2$. Show that the distance changes in time as it would for a particle without the extra term, but with ${L'}^2 = L^2 - \beta$. (b) The angle grows at the rate that belongs to the true $L$. Show that the angle from one closest point to the next is $360° \times L/L'$. (c) Find it for $L^2 = 2$ and $\beta = 0.3$. Does the ellipse turn forwards or backwards? (d) What is the quantum defect for $l = 1$ and the same $\beta$? (e) Say in one sentence what the turning and the defect have in common.
:::

## The distance

::: exercise exr:hyd-two-p (The distance in 2p) {level=1 kind=computation}
The state 2p has $u = \frac{1}{2\sqrt6}\,\rho^2\,e^{-\rho/2}$. (a) Check that the whole probability is 1. (b) Find the most likely distance. (c) Find the mean distance, and compare it with @eq:hyd-mean-r. (d) Why is the mean larger than the most likely distance? (e) Between which two distances could a ball with this energy and $l = 1$ move?
:::

::: exercise exr:hyd-whose-counts (Whose distances are these?) {level=2 kind=data}
In three experiments with hydrogen atoms the distance of the electron was found 2000 times each, @fig:hyd-ex-counts. In each experiment all atoms were in the same state, one of the six states of @tbl:hyd-radial. (a) Find the number $n$ from the sizes. (b) Find $l$ from the number of gaps. (c) In which experiment did the electron have no angular momentum? (d) Which column would you look at to tell 2s from 2p, if you had only the counts below $2a$?
:::

::: figure fig:hyd-ex-counts {fig=q2-08-ex-counts width=1}
Simulated counts of the distance of the electron, 2000 for each of three states. Each bar is one half of $a$ wide in (a) and one $a$ wide in (b) and (c). For @exr:hyd-whose-counts.
:::

::: exercise exr:hyd-visits (Who visits the nucleus?) {level=2 kind=computation}
For small $\rho$ the functions $u$ of @tbl:hyd-radial are close to their first term. (a) Find the chance that the electron is inside a small ball of the radius $\rho_0$. Show that it is $\frac43\rho_0^3$ for 1s, $\frac16\rho_0^3$ for 2s and $\frac{1}{120}\rho_0^5$ for 2p. (b) Find the three numbers for a ball with the radius of the proton, $\qty{0.84}{fm}$. (c) The proton is no point. Inside it the attraction is weaker than $-2/\rho$. Which of the levels 2s and 2p is shifted more by this, and in which direction? (d) Would you use hydrogen or an atom with a muon to measure the radius of the proton? Give a reason with numbers.
:::

## Pictures

::: exercise exr:hyd-read-cuts (Which orbital is it?) {level=1 kind=data}
@fig:hyd-ex-cuts shows cuts through four orbitals with $m_l = 0$. (a) Find $n$ and $l$ for each. (b) Put them in the order of their energies. (c) In which of them can the electron be found at the proton? (d) Somebody turns the picture (b) by $90°$. Which state is this now?
:::

::: figure fig:hyd-ex-cuts {fig=q2-08-ex-cuts width=1}
Cuts through four orbitals, for @exr:hyd-read-cuts. Red and grey are the two signs of $\psi$. Each panel has its own scale.
:::

::: exercise exr:hyd-home-dots (Be the atom yourself) {level=2 kind=home}
You need a calculator that gives random numbers between 0 and 1, and a sheet of graph paper. Draw a cross for the proton and let $\qty{2}{cm}$ be the length $a$. The sheet should be at least $\qty{20}{cm}$ wide, since about one distance in a hundred is larger than $\qty{8.4}{cm}$. For each dot take five random numbers $w_1$ to $w_5$. (a) Compute $\rho = -\frac12\ln(w_1w_2w_3)$. This is a distance as nature chooses it in the ground state. Then compute $c = 2w_4 - 1$, $z = \rho c$ and $x = \rho\sqrt{1 - c^2}\,\cos(360° \times w_5)$. Draw the dot at the place $(x, z)$. (b) Make 50 dots, perhaps together with friends. How many of your distances $\rho$ are below 1? Compare with @eq:hyd-share. (c) Find the mean of your distances and compare. (d) Why does each new dot need new random numbers? What does this stand for in the experiment?
:::

## Mean values

::: exercise exr:hyd-mean-check (Test the balance on 2p) {level=1 kind=computation}
Take $u = \frac{1}{2\sqrt6}\,\rho^2\,e^{-\rho/2}$ for the state 2p. (a) Calculate the mean of $1/\rho$, and compare it with $1/n^2$. (b) Calculate the mean of $1/\rho^2$, and compare it with @eq:hyd-one-over-square. (c) How much kinetic energy is in the motion around the proton, and how much in the motion in and out, in electronvolts? (d) The mean distance is $5a$. What would you get for the potential energy if you put this distance into $-2/\rho$? How wrong is it?
:::

::: exercise exr:hyd-other-balance (The balance for other forces) {level=2 kind=derivation}
Let the potential energy be $U = C\,r^s$ with a constant $C$. (a) Stretch a state as in @der:hyd-balance, and show that $2\langle T\rangle = s\,\langle U\rangle$. (b) What does this say for the oscillator, and does it agree with Chapter 4? (c) Two quarks in a heavy particle attract each other at large distances with a force that does not depend on the distance. Which part of the energy $\langle T\rangle + \langle U\rangle$ is kinetic? (d) What happens for $s = -2$? Compare with @exr:hyd-other-pulls.
:::

## Relatives

::: exercise exr:hyd-exciton (An atom in a crystal) {level=2 kind=estimation}
In a crystal of copper oxide the attraction between two charges is about 7.5 times weaker than in empty space. An electron and the empty place that it has left form a pair. Its levels follow $-\qty{0.092}{eV}/n^2$ [@kazimierczuk2014]. (a) Find the reduced mass of the pair in units of $m_\mathrm{e}$. (b) Find its length $a$ in nanometres. (c) How large is $n^2a$ for $n = 25$? (d) Find the binding energy for $n = 25$. Why was the experiment done at a temperature close to $\qty{1}{K}$?
:::

::: exercise exr:hyd-tritium (A nucleus that changes) {level=3 kind=derivation}
Tritium is hydrogen with a heavy nucleus of the charge $e$. This nucleus decays. A fast electron flies away at once, and a helium nucleus with the charge $2e$ stays behind. For the electron in the atom this happens so fast that its wave function has no time to change. (a) Write down the wave function before the decay and the ground state of He⁺. Take $\mu = m_\mathrm{e}$ in both. (b) Find the chance that the electron is in the ground state of He⁺ after the decay. (c) What has happened in the other cases? (d) Show that the mean energy of the electron after the decay is $-\qty{40.8}{eV}$. Why is this above the ground state of He⁺?
:::

## Momentum

::: exercise exr:hyd-momentum-size (The size of an atom from its momenta) {level=2 kind=data}
An experiment as in Section 9 gives the density $|\Phi|^2$ of the momenta for three atoms with one electron, all in the ground state, @fig:hyd-ex-momenta. The momentum is in units of $\hbar/a_0$. (a) By how much has $|\Phi|^2$ of hydrogen fallen at the momentum $\hbar/a_0$? (b) At which momentum have the other two curves fallen by the same factor? (c) Find $a$ for each of them. (d) One of them is positronium, and the other one is an ion. Which ion is it?
:::

::: figure fig:hyd-ex-momenta {fig=q2-08-ex-momenta width=0.8}
Density of the momentum for three atoms with one electron, each divided by its value at zero. For @exr:hyd-momentum-size.
:::

::: exercise exr:hyd-fast-electrons (How often is it fast?) {level=1 kind=computation}
In the ground state the chance to find $q$ above a large value $Q$ is about $\frac{32}{5\pi Q^5}$. (a) Derive this from @eq:hyd-momentum-shell for $q \gg 1$. (b) How often is the electron faster than $\qty{2.2e7}{m/s}$, that is, faster than ten times Bohr's speed? (c) The kinetic energy is then above $\qty{1360}{eV}$, and the electron is bound with 13.6. Where does the energy come from? (d) Close to which place must the electron be when such a momentum is found? Use @thm:cmt-robertson.
:::

## The levels

::: exercise exr:hyd-lab-mistakes (Find the mistake) {level=2 kind=data}
Three students do @lab:hyd-levels with the lines 2 to $n$ of hydrogen. Each of them makes one mistake. @fig:hyd-ex-mistakes shows their gaps in millionths of the level $n = 2$. One of them took the wavelengths in air. Another one took $R_\infty = \qty{109737.316}{cm^{-1}}$, the value for a nucleus of infinite mass. The third one gave one line a wrong number $n$. (a) Which plot belongs to which mistake? (b) Calculate the gap of the line 2 to 5 for the first two mistakes. Its wavelength in air is $\qty{434.0472}{nm}$. (c) Why do the gaps in these two plots depend on $n$? (d) In the third case the line has $\lambda = \qty{389.0166}{nm}$ in vacuum, and the student took $n = 9$. Which number is right?
:::

::: figure fig:hyd-ex-mistakes {fig=q2-08-ex-mistakes width=1}
The gaps of three students, in millionths of the depth of the level $n = 2$. For @exr:hyd-lab-mistakes.
:::
