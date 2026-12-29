---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter. The bars in @fig:spn-ex-bars and the curves in @fig:spn-ex-rows and @fig:spn-ex-sources are calculated. The points in @fig:spn-ex-levels, @fig:spn-ex-precession and @fig:spn-ex-neutron are simulated.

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

## In a magnetic field

::: exercise exr:spn-scanner (In the scanner) {level=1 kind=context}
A hospital scanner has a field of $\qty{3.0}{T}$. (a) Which frequency lifts the spin of a proton from the lower to the upper level? (b) How far apart are the two levels, in electronvolts? How long is the radio wave? (c) In warm matter the upper level is a little emptier. The ratio of the two numbers is $e^{-\Delta E/k_\mathrm{B}T}$, and at body temperature $k_\mathrm{B}T = \qty{0.0267}{eV}$. Of a million protons, how many more stand in the lower level? (d) Why does the scanner work all the same?
:::

::: exercise exr:spn-bl (A flight through the laboratory) {level=1 kind=estimation}
Neutrons with $\qty{2200}{m/s}$ fly $\qty{10}{m}$ through a laboratory. Nobody has thought of the field of the Earth. It has $\qty{50}{\micro T}$ and stands across the spin. (a) How many turns does the spin make on the way? (b) One neutron is 1 percent slower than another one. By which angle do their spins differ at the end? (c) You want the spin to turn by less than $5°$ on the whole way. How weak must the field become?
:::

::: exercise exr:spn-read-precession (Which particle is it?) {level=2 kind=data}
Particles with one and the same spin state enter a field of $\qty{10}{mT}$ along $z$. After the time $t$ a magnet along $x$ asks them. @fig:spn-ex-precession shows the share with $+\frac12\hbar$. (a) Read the time of one turn. Is it an electron, a proton, a neutron or a muon? For the positive muon $\gamma/2\pi = \qty{+135.5}{MHz/T}$. (b) How large is the angle between the spin and the field? There are two answers. (c) Find the angle $\phi_0$ at the start. Mind the sign of $\gamma$. (d) Which measurement decides between the two answers of (b)?
:::

::: figure fig:spn-ex-precession {fig=q2-09-ex-precession width=0.8}
The share of particles with $+\frac12\hbar$ along $x$ after the time $t$ in a field along $z$. For @exr:spn-read-precession.
:::

::: exercise exr:spn-tilted-field (A field between two axes) {level=2 kind=computation}
An electron has its spin along $+z$. A field is switched on that points halfway between $z$ and $x$, at $45°$ to both. (a) Where does the spin point after half a turn around the field? Think of the arrow first. (b) Find the same result with the operator of @eq:spn-turn. (c) Now let the angle between the field and $z$ be $\beta$. Show that the probability of $-\frac12\hbar$ along $z$ is $\sin^2\beta\,\sin^2\frac{\omega_\mathrm{L}t}{2}$. (d) For which $\beta$ can the field turn the spin upside down completely?
:::

## Two turns

::: exercise exr:spn-plate (A plate on your hand) {level=1 kind=context}
Take a plastic plate with nothing on it, and lay it flat on your open hand. Turn the plate in one sense and keep it level the whole time. For the first turn lead it under your arm. (a) How does your arm look after one full turn? (b) Go on in the same sense, and lead the plate over your head. How does your arm look after the second turn? (c) What plays the part of the book in @lab:spn-belt, what is the belt, and what is the buckle? (d) What does the state of a spin one half do in these two turns?
:::

::: exercise exr:spn-which-neutron (The speed from the counts) {level=2 kind=data}
In a perfect crystal the first detector gets the share $P_1$ of @eq:spn-paths. @fig:spn-ex-neutron shows this share for neutrons of one speed, against the product of field and length. (a) At which value has the curve come back for the first time? By which angle has the spin turned there? (b) Find the speed and the wavelength of the neutrons. (c) A friend says that a spin must be back after $360°$. Which wavelength does your friend find? (d) Which second experiment can decide between you two?
:::

::: figure fig:spn-ex-neutron {fig=q2-09-ex-neutron width=0.8}
The share of the first detector against the product $B\ell$ of field and length. For @exr:spn-which-neutron.
:::

::: exercise exr:spn-no-repair (A sign that no choice removes) {level=3 kind=derivation}
Half turns around $x$, $y$ and $z$ belong to the operators $\hat{U}_x = \lambda_x\hat{\sigma}_x$, $\hat{U}_y = \lambda_y\hat{\sigma}_y$ and $\hat{U}_z = \lambda_z\hat{\sigma}_z$. In @eq:spn-turn the three factors are $-i$. A common phase changes no probability, so you may try other factors of size 1. (a) Turn an arrow $(x, y, z)$ by half a turn around $x$ and then by half a turn around $y$. Show that together this is half a turn around $z$. (b) Two half turns around the same axis bring every arrow back. You want the state to come back too, with the factor 1. Which values may $\lambda_x$, $\lambda_y$ and $\lambda_z$ have? (c) You also want $\hat{U}_y\hat{U}_x = \hat{U}_z$, as for the arrow. Show that this cannot be had together with (b). (d) What do you give up if you keep the factors $-i$?
:::

## Two spins

::: exercise exr:spn-total (Two spins that never met) {level=2 kind=derivation}
One spin points along $+z$. A second spin, prepared somewhere else, points along a direction at the angle $\vartheta$ from $z$ towards $x$. (a) Write down the four amplitudes of the pair. (b) Show that a measurement of the total spin gives 0 with the probability $\frac14(1 - \cos\vartheta)$. (c) For which $\vartheta$ is it largest? Why does it never reach 1? (d) Two atoms come straight from an oven, and all directions are equally frequent. How often is their total spin 0?
:::

::: exercise exr:spn-three-sources (Three sources) {level=2 kind=data}
Three sources send pairs of spins to two filters. The first source sends singlets, and the second one sends pairs in the state $\lvert 1, 0\rangle$. The third source throws a coin for each pair and sends $\lvert{+}{-}\rangle$ or $\lvert{-}{+}\rangle$. (a) Both filters point along $z$. What does each source show? (b) Now the left filter points along $x$. The right one is tilted by $\beta$ from $z$ towards $x$. @fig:spn-ex-sources shows the probability that both spins pass. Which curve belongs to which source? (c) Calculate the three values at $\beta = 90°$. (d) A friend says: "In a singlet one spin is up and the other is down, and we do not know which." Which source is described here?
:::

::: figure fig:spn-ex-sources {fig=q2-09-ex-sources width=0.8}
The probability that both spins of a pair pass, for three sources. The left filter points along $x$, and the right one is tilted by $\beta$ from $z$ towards $x$. For @exr:spn-three-sources.
:::

## Space and spin

::: exercise exr:spn-short-arrow (An arrow that is too short) {level=2 kind=computation}
An atom has the two wave functions $\psi_+ = 0.6\,f$ and $\psi_- = 0.8\,g$. Both $f$ and $g$ are normalized, and the integral of $f^*g$ is a real number $s$ between 0 and 1. (a) How probable is the spin up along $z$? (b) Find the means of $S_x$, $S_y$ and $S_z$. (c) How long is the arrow of the three means for $s = 1$, for $s = 0.5$ and for $s = 0$? (d) Section 3 said that each spin points somewhere. For which $s$ is that still true? What has happened in the other cases?
:::

::: exercise exr:spn-overlap (How the answer across is lost) {level=3 kind=derivation}
Atoms with $\lvert{+x}\rangle$ enter a magnet along $z$. Let the density of the beam across its height be a bell curve with the spread $\sigma$, and let $g(z)$ be its positive root. (a) At first take only the parting: $\psi_\pm = g(z \mp \frac{d}{2})/\sqrt2$. Show that $\langle S_x\rangle = \frac12\hbar\,e^{-d^2/8\sigma^2}$. (b) Now take only the turning: $\psi_\pm = g(z)\,e^{\mp i\kappa z/2}/\sqrt2$, with $\kappa = |\gamma|Gt$. Show that $\langle S_x\rangle = \frac12\hbar\,e^{-\kappa^2\sigma^2/2}$. (c) For silver let $G = \qty{1000}{T/m}$ and $\sigma = \qty{10}{\micro m}$. The two packets part by $d = at^2$ with $a = \qty{5.2e4}{m/s^2}$. After which time is $\kappa\sigma = 1$? How large is $d/\sigma$ then? Which of the two effects takes the answer away? (d) A second magnet takes the turning back exactly, but the packets keep a distance $d$. How large may it be, if a magnet along $x$ shall show $+\frac12\hbar$ in 99 of 100 cases?
:::
