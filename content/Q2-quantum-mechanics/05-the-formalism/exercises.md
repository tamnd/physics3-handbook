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

*Hint.* For (a) use $2\cos x\cos y = \cos(x + y) + \cos(x - y)$. For (c) use $\cos\varepsilon \approx 1 - \frac12\varepsilon^2$.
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

*Hint.* Compute the three probabilities for a general $\delta$ first. The film at $45°$ gives $\frac12 + ab\cos\delta$.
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

*Hint.* In (a) start from $\int\phi^*\,\psi'\,\mathrm{d}x$ and move the derivative. Then compare with the star of $\int\psi^*\,\phi'\,\mathrm{d}x$.
:::
