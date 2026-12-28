---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter. The films are ideal unless the exercise says otherwise. All counts are simulated.

## Films in a row

::: exercise exr:brk-stack (Two films in the middle) {level=1 kind=computation}
@fig:brk-ex-films shows a row of four films, seen along the beam. (a) Which part of the light behind the first film passes each of the next films? (b) Which part passes the whole row? (c) Compare with three films at $0°$, $45°$ and $90°$. (d) The light in front of the first film comes from a lamp. Which part of it reaches the end? (e) Take out the second film. What passes now?
:::

::: figure fig:brk-ex-films {fig=q2-05-ex-films width=0.9}
A row of four films, for @exr:brk-stack. The angles are those of the axes.
:::

::: exercise exr:brk-counts (Find the direction) {level=2 kind=data}
A source sends 1000 photons with the same unknown direction to a film, for each of 12 angles of the film. @fig:brk-ex-counts shows the clicks. The detector also clicks now and then when no photon comes. (a) Where are the counts largest and where smallest? Find the direction of the photons. (b) How many clicks come from the detector itself? (c) Which count do you expect at $60°$? (d) How large is its spread, and does the point fit? (e) A film cannot tell the direction $\alpha$ from another one. Which one, and why does it not matter?
:::

::: figure fig:brk-ex-counts {fig=q2-05-ex-counts width=0.85}
The clicks behind a film for 1000 photons at each angle, for @exr:brk-counts.
:::

::: exercise exr:brk-real-films (Films that take away more) {level=2 kind=computation}
A real film lets only 80 % of the light through that swings along its axis. Across the axis it lets nothing through. Behind the first film, $N$ more films lead the light to $90°$ in $N$ equal steps. (a) Write down the part of the light that comes through. (b) Compute it for $N = 1$ to 6. Which $N$ is best? (c) How much better would ideal films be for this $N$? (d) What happens when $N$ grows without end, with real films and with ideal ones?
:::

::: exercise exr:brk-best-row (The best angles) {level=3 kind=derivation}
You have $N$ films behind the first one, and the last one must stand at $90°$. You may choose the angles of the others. (a) Show that two neighbouring steps $x$ and $y$ with a fixed sum pass the most light when they are equal. (b) What does this say about the best row? (c) Show that for a large $N$ the lost part is about $\pi^2/(4N)$. (d) How many films do you need to lose only 1 %?
:::

## Kets and components

::: exercise exr:brk-components (Another photon, two lists) {level=1 kind=computation}
A photon has the components $(0.8, -0.6)$. (a) Check that the length is 1. (b) Which direction has it, and which film passes it for sure? (c) Find its components in the basis turned by $45°$. (d) Which probability does a film at $45°$ give? Check it with Malus's law.
:::

::: exercise exr:brk-same-state (The same or not?) {level=2 kind=computation}
Five friends describe a photon with these lists, all in the same basis:
$$ \tfrac{1}{\sqrt2}(1, i) , \quad \tfrac{1}{\sqrt2}(i, -1) , \quad \tfrac{1}{\sqrt2}(1, -i) , \quad \tfrac{1}{\sqrt2}(-i, 1) , \quad \tfrac12(1 + i, -1 + i) . $$
(a) Which of them mean the same state? (b) Draw the two hands of the first and of the last list. (c) How can you see from the hands that two lists belong to one state? (d) Find a film or another test that tells the different ones apart.
:::

::: exercise exr:brk-list (A list of energies) {level=2 kind=data}
@fig:brk-ex-list shows the amplitudes of an electron in a box for the levels of the box. (a) Is the length of this state 1? (b) The energy is measured. Which results are possible, and how often does each one come? (c) Find the mean energy in units of $E_1$. (d) In the middle of the box $\psi_1 = \sqrt{2/a}$ and $\psi_3 = -\sqrt{2/a}$. How large is the density there? (e) A friend forgets the sign of the second amplitude. How large is the density in the middle now? Does the mean energy change?
:::

::: figure fig:brk-ex-list {fig=q2-05-ex-list width=0.75}
The amplitudes of a state for the levels of a box, for @exr:brk-list.
:::

## Inner products

::: exercise exr:brk-bra (Brackets by hand) {level=1 kind=computation}
A photon has the components $(1 + 2i, 2)$ times a real positive number $N$. (a) Find $N$. (b) Write down its bra. (c) Find its brackets with $\lvert\mathrm{C}_+\rangle$ and with $\lvert\mathrm{C}_-\rangle$. (d) Find the two probabilities. Why must their sum be 1?
:::

::: exercise exr:brk-elliptic (Neither a line nor a circle) {level=2 kind=derivation}
A photon is in the state with the components $(0.8, 0.6i)$. (a) Show that it passes a film at the angle $\theta$ with the probability $\frac12 + 0.14\cos 2\theta$. (b) Between which values does it vary? Is there a film that stops it for sure? (c) Another source sends 64 % of its photons in the state $\lvert\mathrm{H}\rangle$ and 36 % in $\lvert\mathrm{V}\rangle$. What does the film say about them? (d) Find a test that tells the two sources apart, and compute what it gives for each one.
:::

::: exercise exr:brk-three-cells (A place with three values) {level=2 kind=computation}
A particle sits in one of three cells. Look at the three states with the components
$$ \tfrac{1}{\sqrt3}(1, 1, 1) , \qquad \tfrac{1}{\sqrt2}(1, 0, -1) , \qquad \tfrac{1}{\sqrt6}(1, -2, 1) . $$
(a) Show that they are a basis: each one has the length 1, and any two are orthogonal. (b) The particle is in the first cell for sure. Find its components in the new basis. (c) Add up the squares. (d) Now the particle is in the third state of the new basis. Where can you find it, and with which probability? (e) Which of the three states resemble the first three states of a box, and why?
:::

::: exercise exr:brk-unknown (An unknown state) {level=3 kind=data}
Many photons come in the same unknown state $(a, b\,e^{i\delta})$ with $a$ and $b$ real and not negative. A film at $0°$ passes 36 % of them, and a film at $45°$ passes 50 %. An apparatus that lets $\lvert\mathrm{C}_+\rangle$ through passes 98 %. (a) Find $a$ and $b$. (b) What does the second test say about $\delta$? (c) Find $\delta$. (d) Would a third film at another angle do the work of the last test? (e) How many tests do you need for one state of a photon, and why can you not do them all on the same photon?
:::

## Observables

::: exercise exr:brk-mean (A turned crystal) {level=1 kind=computation}
A calcite crystal has its mark at $45°$. Photons with the direction $20°$ arrive. (a) Write down the matrix of the crystal. (b) Find the mean value with @eq:brk-mean. (c) Find the two probabilities from the angle, and compute the mean from them. (d) For which direction of the photons is the mean value zero?
:::

::: exercise exr:brk-matrix (Values from a table) {level=2 kind=computation}
An observable has the matrix with the rows $(2, 1 - i)$ and $(1 + i, 3)$. (a) Show that it is Hermitian. (b) Find its eigenvalues. (c) Find the two eigenvectors with the length 1, and show that they are orthogonal. (d) The state is $\lvert\mathrm{H}\rangle$. Find the probabilities of the two values. (e) Compute the mean from them, and find it in the matrix.
:::

::: exercise exr:brk-ellipse (Read a matrix from an ellipse) {level=2 kind=data}
@fig:brk-ex-ellipse shows what a Hermitian matrix with real entries makes of all arrows of length 1. The two heavy arrows have kept their lines and their sense. (a) Read the eigenvalues and the directions of the eigenvectors. (b) Find the matrix. Use the same way as in @der:brk-crystal, or build it from @eq:brk-elements. (c) Add the two entries on the diagonal. Do you know this number? (d) Which mean value does the observable have for a photon in the state $\lvert\mathrm{V}\rangle$?
:::

::: figure fig:brk-ex-ellipse {fig=q2-05-ex-ellipse width=0.75}
The circle of all arrows of length 1 (dashed) and what a matrix makes of it (solid), for @exr:brk-ellipse.
:::

::: exercise exr:brk-not-hermitian (A table that lies) {level=2 kind=derivation}
Someone offers you an instrument with the matrix with the rows $(0, 2)$ and $(\frac12, 0)$. (a) Show that its eigenvalues are $+1$ and $-1$, two real numbers. (b) Find the eigenvectors with the length 1. (c) A photon is in the first of the two states. Use @eq:brk-prob to find the probability of $+1$ and of $-1$. What is wrong? (d) Compute @eq:brk-mean for the state $\bigl(\lvert\mathrm{H}\rangle + i\,\lvert\mathrm{V}\rangle\bigr)/\sqrt2$. Could a meter show it?
:::

::: exercise exr:brk-momentum (Is the momentum allowed?) {level=3 kind=derivation}
For wave functions the bracket with an operator is $\int\phi^*\,\hat{A}\,\psi\,\mathrm{d}x$. (a) Show with an integration by parts that $\hat{p} = -i\hbar\,\mathrm{d}/\mathrm{d}x$ obeys @eq:brk-hermitian-bracket, if $\phi$ and $\psi$ are zero far out. (b) Show that the derivative $\mathrm{d}/\mathrm{d}x$ without the factor does not obey it. (c) Let both operators act on $e^{ikx}$, and find the two eigenvalues. How do they fit to (a) and (b)? (d) What does the $i$ in $\hat{p}$ do?
:::

## Measurements

::: exercise exr:brk-tree-count (Two questions, one direction) {level=2 kind=data}
A source sends 1000 photons with the same unknown direction to a crystal at $0°$. Behind each of its exits stands another crystal, and both of these have the same unknown angle, between $0°$ and $90°$. @fig:brk-ex-tree shows the counts. (a) Which directions can the photons of the source have? (b) Find the angle of the later crystals. (c) Which counts do you expect in the lower branch? Do the shown ones fit? (d) Now the first crystal is taken away. Of 1000 new photons the crystal behind it sends 981 up. Which direction do the photons have? (e) With the first crystal in its place, 567 photons end in an upper exit. Explain without a formula why this is not 981.
:::

::: figure fig:brk-ex-tree {fig=q2-05-ex-tree width=0.85}
The counts behind two crystals in a row, for @exr:brk-tree-count.
:::

::: exercise exr:brk-shared-value (Two states with one value) {level=2 kind=computation}
A particle sits in one of three cells. An observable has the matrix with the rows $(0, 1, 0)$, $(1, 0, 0)$ and $(0, 0, 1)$. (a) What does it make of $\lvert1\rangle$, $\lvert2\rangle$ and $\lvert3\rangle$? (b) Find an eigenvector for the value $-1$ and two orthogonal ones for the value $+1$. (c) Write down the projection for the value $+1$ as a table. (d) The state is $(0.6, 0, 0.8)$. How probable is $+1$, and what is the state after it? (e) Compute the mean value in two ways.
:::

::: exercise exr:brk-zeno (A watched molecule) {level=3 kind=derivation}
Ammonia starts above the plane. Without a look it is below for sure after $t_\mathrm{over}$. Now somebody asks $N$ times "above or below?", at equal distances in time, the last time at $t_\mathrm{over}$. (a) $N = 2$: how probable is the answer "above" both times? (b) Find the probability of the answer "above" at all $N$ times. (c) Compute it for $N = 10$. (d) What happens for a large $N$? (e) Which row of films has the same formula, and why is this no accident?
:::

## A change of basis

::: exercise exr:brk-projections (A table in two pieces) {level=1 kind=computation}
An observable has the matrix with the rows $(1, 2)$ and $(2, -2)$. (a) Find its eigenvalues. (b) Find the two eigenvectors with the length 1. (c) Write it as a sum of two projections with their values. (d) Use the sum to find its square and its inverse. (e) Check the inverse: the product with the matrix must be 1.
:::

::: exercise exr:brk-circular-basis (Everything in circles) {level=2 kind=derivation}
Use the two circular states as the basis. (a) Write down the table $\hat{U}$ that leads from $\lvert\mathrm{H}\rangle$ and $\lvert\mathrm{V}\rangle$ to this basis, and show that it is unitary. (b) Show that a photon with the direction $\alpha$ has the components $(e^{-i\alpha}, e^{i\alpha})/\sqrt2$. (c) You turn the photon by the angle $\beta$. What happens to these components? (d) Show that the crystal at the angle $\theta$ has the table with the rows $(0, e^{-2i\theta})$ and $(e^{2i\theta}, 0)$. (e) Why has a circular photon the mean value 0 for every $\theta$?
:::

::: exercise exr:brk-field-line (A molecule in a field) {level=2 kind=data}
A molecule tunnels like ammonia, and light can lift it from the lower level of its pair to the upper one. @fig:brk-ex-line shows the frequency of this line in an electric field along the axis of the molecule. (a) Find the tunnel splitting $\Delta$ in $\unit{\micro eV}$. (b) How long does the way over take without a field? (c) Find the dipole $d$ from the point at the largest field. (d) At which field is the frequency $\sqrt2$ times as large as at the start? (e) How probable is it to find the molecule on its favourable side, in the lower state at the largest field?
:::

::: figure fig:brk-ex-line {fig=q2-05-ex-line width=0.8}
The frequency of the line between two levels of a molecule in an electric field, for @exr:brk-field-line. The points are computed.
:::

## Position and momentum

::: exercise exr:brk-delta (Work with the delta) {level=1 kind=computation}
(a) Find $\int (x^2 + 1)\,\delta(x - 2)\,\mathrm{d}x$. (b) In which unit do you measure $\delta(x)$, when $x$ is a length? (c) Use the narrow box to find $\int f(x)\,\delta(2x)\,\mathrm{d}x$. (d) Draw the integral of $\delta$ from far left up to the point $x$, as a function of $x$.
:::

::: exercise exr:brk-two-places (A particle at two places) {level=2 kind=data}
An electron is near one of two places, with equal amplitudes. The wave function has a constant value on two short pieces of the length $w$, and it is zero elsewhere. The middles of the pieces are the distance $d$ apart. @fig:brk-ex-momentum shows the density of its momentum. (a) Find $d$ from the distance of the narrow stripes. (b) Find $w$ from the place where the broad hump ends. (c) One stripe seems to be missing there. What does this say about $d$ and $w$? (d) The amplitude at the right place gets the factor $-1$. What happens to the density in $x$ and to the one in $p$? (e) A detector finds the electron at the left place. Draw the new density of the momentum.
:::

::: figure fig:brk-ex-momentum {fig=q2-05-ex-momentum width=1}
The density of the momentum of an electron that is at two places, for @exr:brk-two-places.
:::

::: exercise exr:brk-shift (The operator of a step) {level=3 kind=derivation}
For a length $b$ look at the operator $\hat{T} = e^{-i\hat{p}b/\hbar}$. (a) What does it make of $\lvert p\rangle$? (b) Show that it makes $\psi(x - b)$ out of $\psi(x)$. (c) Is it Hermitian? Is it unitary? (d) Take a tiny $b$ and find the operator $\hat{p}$ in @eq:wfn-p-operator from (b). (e) Which operator adds the momentum $q$ to every state?
:::

## A state in time

::: exercise exr:brk-hands (Two hands) {level=1 kind=computation}
An atom is in a sum of two states with the amplitudes 0.6 and 0.8. The second one has the higher energy, by $\qty{2.07}{eV}$. (a) After which time $T$ is the state the same again? (b) Write down the two components at $T/4$ and at $T/2$. The first one may stay as it is. (c) How probable is the higher energy at these times? (d) How probable is it to find the atom in the state of the start, at $T/4$ and at $T/2$?
:::
