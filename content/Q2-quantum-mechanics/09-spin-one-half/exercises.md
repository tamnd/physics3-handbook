---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter. The bars in @fig:spn-ex-bars and the curves in @fig:spn-ex-rows are calculated, and the points in @fig:spn-ex-levels are simulated.

## Two numbers

::: exercise exr:spn-two-lists (Read two lists) {level=1 kind=computation}
Two spins have the lists $(0.6, 0.8)$ and $(0.6, -0.8i)$. (a) What does a magnet along $z$ show for each of them? (b) What does a magnet along $x$ show? (c) And a magnet along $y$? (d) Can you tell the two spins apart with one magnet that you turn as you like, if you have many atoms of each kind?
:::

::: exercise exr:spn-bars (From the bars to the list) {level=2 kind=data}
@fig:spn-ex-bars shows the chances for $+\frac12\hbar$ along the three axes, for three beams. (a) Find the list for beam A. (b) Find the list for beam B. (c) Show that no list belongs to beam C. (d) Atoms straight from an oven give 0.5 along each axis. Is there a list for them? What does this tell you about the beam from an oven?
:::

::: figure fig:spn-ex-bars {fig=q2-09-ex-bars width=1}
The probability of $+\frac12\hbar$ in magnets along $x$, $y$ and $z$, for three beams. For @exr:spn-bars.
:::

::: exercise exr:spn-fourth-axis (Is there room for a fourth axis?) {level=2 kind=derivation}
The three pairs $\pm x$, $\pm y$ and $\pm z$ have a special property. A state of one pair gives open answers with the chance $\frac12$ in both other pairs. (a) Look for a fourth pair that gives $\frac12$ in all three. Write its first state as $(1, e^{i\phi})/\sqrt2$, and show that no angle $\phi$ works. (b) Why is it enough to look at lists of this form? (c) How many such pairs exist if only real numbers are allowed? (d) Say the result of (a) in words about directions in space.
:::

## The Pauli matrices

::: exercise exr:spn-read-table (Read a table) {level=1 kind=computation}
A quantity has the table with the rows $(2, 3 - 4i)$ and $(3 + 4i, 2)$. (a) Find the number $c_0$ and the arrow $\mathbf{c}$. (b) Which values can a measurement give? (c) Find the state for the larger value. (d) An atom has the spin along $+z$. What is the mean of many measurements?
:::

::: exercise exr:spn-two-arrows (The product of two arrows) {level=2 kind=derivation}
Write $\mathbf{a}\cdot\hat{\boldsymbol{\sigma}}$ for $a_x\hat{\sigma}_x + a_y\hat{\sigma}_y + a_z\hat{\sigma}_z$. (a) Show with @eq:spn-products that
$$ (\mathbf{a}\cdot\hat{\boldsymbol{\sigma}})(\mathbf{b}\cdot\hat{\boldsymbol{\sigma}}) = \mathbf{a}\cdot\mathbf{b} + i\,(\mathbf{a}\times\mathbf{b})\cdot\hat{\boldsymbol{\sigma}} . $$
(b) What do you get for $\mathbf{a} = \mathbf{b}$? (c) For which two directions do the operators commute? (d) For which two directions does the order only change the sign?
:::

::: exercise exr:spn-circuit (A circuit with two states) {level=2 kind=data}
In a small superconducting ring the current can flow in two senses. The two states mix by tunnelling, so the ring is a system with two states. A second current $x$ in a wire nearby makes one sense more favourable than the other. The table of the energy is $c_0 + c_x\hat{\sigma}_x + c_z\hat{\sigma}_z$, where $c_z$ grows in proportion to $x$. @fig:spn-ex-levels shows the distance of the two levels, divided by $h$. (a) Write this distance with $c_x$ and $c_z$. (b) Read $2|c_x|/h$ from the plot. (c) How much does $2c_z/h$ grow for each microampere? (d) At which $x$ are the two parts of the arrow equally long? (e) At $x = 0$ the ring is in its lower state. You measure the sense of the current. What do you find?
:::

::: figure fig:spn-ex-levels {fig=q2-09-ex-levels width=0.8}
The distance of two levels of a superconducting ring, as a frequency, against the current in a wire nearby. For @exr:spn-circuit.
:::

## Directions

::: exercise exr:spn-there-and-back (There and back) {level=1 kind=computation}
(a) Find the list for a spin with $\theta = 90°$ and $\phi = 60°$. (b) Find the direction for the list $(0.6, -0.8)$. (c) Find the direction for the list $(i, 1)/\sqrt2$. (d) Find the list for the direction opposite to the one in (a), and test that the two states are orthogonal.
:::

::: exercise exr:spn-globe (The Earth as a ball of states) {level=1 kind=context}
Let the ball of @fig:spn-ball be the Earth, with $\lvert{+z}\rangle$ at the North Pole. The angle $\phi$ is the longitude, counted to the east. Hanoi lies at $21°$ north and $106°$ east, and Paris at $49°$ north and $2°$ east. (a) Find $\theta$ for both cities, and write down both states. (b) Where are the states with $P_+ = \frac12$ in a magnet along $z$? (c) Find the angle between the two directions from the scalar product. (d) An atom has its spin along "Hanoi". How probable is $+\frac12\hbar$ in a magnet along "Paris"?
:::

## Filters

::: exercise exr:spn-three-rows (Three rows) {level=1 kind=computation}
All shares count from the atoms behind the first filter. Find the share that passes the last filter for the rows (a) $0°$, $30°$, $60°$, $90°$, (b) $0°$, $90°$, $180°$, and (c) $0°$, $180°$, $360°$. (d) Which share of the atoms from the oven passes the row (a)?
:::

::: exercise exr:spn-which-row (Which row is it?) {level=2 kind=data}
Atoms leave a first filter along $z$. The second filter is tilted by $\beta$, and the last one has a fixed direction. @fig:spn-ex-rows shows the share behind the last filter against $\beta$, for three directions of the last filter: $0°$, $90°$ and $180°$. (a) Which curve belongs to which direction? (b) Write down a formula for each curve. (c) Read the best angle $\beta$ from the curve for $90°$, and give a reason for it. (d) For the last filter at $120°$, what is the best $\beta$, and how much passes?
:::

::: figure fig:spn-ex-rows {fig=q2-09-ex-rows width=0.8}
The share of atoms behind the last of three filters, against the angle $\beta$ of the filter in the middle. For @exr:spn-which-row.
:::

::: exercise exr:spn-real-filters (Filters with a loss) {level=2 kind=estimation}
In @eq:spn-many the loss goes to zero when the number $N$ of steps grows. (a) Show that for a large $N$ the lost part is about $\pi^2/4N$. (b) How many steps do you need to lose only 1 percent? (c) Real filters also lose some of the good atoms, say 1 percent in each step. Estimate the best number of steps. (d) Which share arrives then?
:::

::: exercise exr:spn-longer-way (One way is longer) {level=3 kind=derivation}
Atoms with $\lvert{+z}\rangle$ enter a magnet along $x$, and a second magnet joins the two beams, as in @fig:spn-joined (b). But the way of the beam $-x$ is a little longer. Its part comes back with the phase factor $e^{i\delta}$. (a) Write down the state behind the second magnet as a list. (b) Find the probability that the last magnet shows $-z$. For which $\delta$ do all atoms go there? How much longer must the way be, compared with the wavelength? (c) Find the direction of the spin behind the second magnet for $0 \le \delta \le 180°$. Where does the tip of the arrow run when $\delta$ grows? (d) The wavelengths of the atoms differ, and the way is many wavelengths longer. Then $\delta$ is different for each atom, and all values are equally frequent. What does the last magnet show? Compare with experiment (c) in @fig:spn-joined.
:::
