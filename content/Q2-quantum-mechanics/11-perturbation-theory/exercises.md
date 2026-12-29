---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter. All figures of the exercises are calculated.

## First order

::: exercise exr:ptb-tilt (A sloping floor) {level=1 kind=computation}
The floor of a box of the length $L = \qty{2.0}{nm}$ rises evenly, from zero at the left wall to $\qty{0.10}{eV}$ at the right wall. (a) Find the shift of first order for the level $n = 1$ and for $n = 7$. (b) The number that connects the states 1 and 2 is $-0.180 \times \qty{0.10}{eV}$. With which amplitude does the state 2 come into the lowest state? Is the slope a small term? (c) Estimate the shift of second order of the lowest level.
:::

::: exercise exr:ptb-find-bump (Where is the bump?) {level=2 kind=data}
A narrow bump stands somewhere in a box of the length $L = \qty{1.00}{nm}$. @fig:ptb-ex-bump shows by how much it lifts the first seven levels. (a) What does the level 5 tell you about the place of the bump? List all places that are possible. (b) Use the levels 1 and 2 to choose among them. (c) The bump is $\qty{0.05}{nm}$ wide. How high is it? (d) Two places are still left. Can the shifts of higher levels decide between them?
:::

::: figure fig:ptb-ex-bump {fig=q2-11-ex-bump width=0.85}
The shifts of the first seven levels by a narrow bump. For @exr:ptb-find-bump.
:::

::: exercise exr:ptb-nucleus (The size of the proton) {level=3 kind=derivation}
The proton is not a point. Suppose that its charge sits on a thin shell with the radius $r_\mathrm{p} = \qty{0.84}{fm}$. Inside the shell the potential is constant. (a) Write down the small term, that is, the difference to the potential of a point charge. (b) Inside the proton the function of the electron is nearly constant. Show that an s state moves up by
$$ E^{(1)} = \frac{e^2}{6\varepsilon_0}\,|\psi(0)|^2\,r_\mathrm{p}^2 = \frac{4E_\mathrm{R}}{3n^3}\left(\frac{r_\mathrm{p}}{a_0}\right)^2 . $$
(c) Calculate this for 1s, in electronvolts and in megahertz. Compare it with the rest of the ground state in the lab. (d) Now replace the electron by a muon. All lengths shrink by the factor 186, and all energies grow by the same factor. Find the shift of 2s. (e) Before 2010 most people took $\qty{0.88}{fm}$ for the radius. By how much does the shift in (d) change? Why did the muon decide the question?

::: hint
In (b) take $|\psi(0)|^2$ out of the integral, and add up shells of the volume $4\pi r^2\,\mathrm{d}r$ from the middle to $r_\mathrm{p}$. For the second form use $|\psi(0)|^2 = 1/\pi n^3a_0^3$. In (d) look at how the shift depends on $E_\mathrm{R}$ and on $a_0$.
:::
:::

## Second order

::: exercise exr:ptb-cross (Two levels that avoid each other) {level=2 kind=data}
@fig:ptb-ex-cross shows two levels of a molecule against a magnetic field, given as frequencies. Without a connection the two levels would be straight lines that cross. (a) Read the number $W$ that connects the two states. (b) How far apart would the two straight lines be at $\qty{0.10}{T}$? Calculate the push by the second order there, and compare it with the exact one. (c) Where in the figure would you not use the second order? (d) What are the two states at $\qty{0.30}{T}$?
:::

::: figure fig:ptb-ex-cross {fig=q2-11-ex-cross width=0.85}
Two levels against a magnetic field. The dashed lines show them without the connection. For @exr:ptb-cross.
:::

::: exercise exr:ptb-spring-field (A spring that is pulled) {level=2 kind=derivation}
A constant force $F$ pulls at the particle on the spring of Chapter 4. The small term is $-Fx$. (a) Show that the first order is zero for every level. (b) Use @eq:qho-neighbours to find the second order. Show that it is $-F^2/2m\omega^2$ for every level. (c) Solve the problem exactly: complete the square in $\frac12m\omega^2x^2 - Fx$. (d) What do you learn about all higher orders?
:::

::: exercise exr:ptb-exact-cloud (The whole sum in one step) {level=3 kind=derivation}
The polarizability of hydrogen needs a sum over all states, also those of a free electron. There is a way around it. (a) In @eq:ptb-order-one the change of the state is an unknown function $\chi(\mathbf{r})$. For the ground state in a field the equation is $(\hat{H}_0 - E_1)\,\chi = -e\mathcal{E}z\,\psi_{1\mathrm{s}}$. Show that
$$ \chi = -\frac{e\mathcal{E}}{2E_\mathrm{R}}\,z\left(1 + \frac{r}{2a_0}\right)\psi_{1\mathrm{s}} $$
solves it. (b) Find the shift of second order as the mean $\langle1\mathrm{s}\rvert e\mathcal{E}z\lvert\chi\rangle$. You need $\langle z^2\rangle = a_0^2$ and $\langle r^3\rangle = 7.5\,a_0^3$. (c) Show that $\alpha_\mathrm{pol} = 4.5 \times 4\pi\varepsilon_0a_0^3$, and calculate its value. (d) What share of it comes from the state 2p?

::: hint
For (a) write $\chi = f\,\psi_{1\mathrm{s}}$. Then $\nabla^2(f\psi)$ has three terms, and the one with $\nabla^2\psi$ cancels against the potential and $E_1$. Use $\nabla^2z = 0$ and $\nabla^2(zr) = 4z/r$.
:::
:::

::: exercise exr:ptb-attraction (Two atoms that attract each other) {level=3 kind=estimation}
Two hydrogen atoms in the ground state are at a distance $R$ that is much larger than $a_0$. The electric forces between their four charges give the small term
$$ \hat{H}' = \frac{e^2}{4\pi\varepsilon_0R^3}\,(x_1x_2 + y_1y_2 - 2z_1z_2) , $$
where the $z$ axis joins the atoms and each electron is counted from its own proton. (a) Show that the first order is zero. (b) Which states of the two atoms does $\hat{H}'$ connect with the ground state? How large is the smallest denominator? (c) Find an upper bound for the size of the second order, as in @ex:ptb-polarizability. (d) The exact result is $-13.0\,E_\mathrm{R}(a_0/R)^6$. Compare, and calculate it for $R = \qty{0.53}{nm}$. (e) Why is the force between two neutral atoms always an attraction at large distances?

::: hint
The square of $\hat{H}'$ has the mean value of a sum of products. All mixed terms such as $\langle x_1y_1\rangle$ vanish.
:::
:::

## How good is it?

::: exercise exr:ptb-when-stop (When do you stop?) {level=1 kind=data}
@fig:ptb-ex-terms shows the size of the terms of @eq:ptb-bender for two values of $b$. (a) After which order do you stop in each case? (b) How large is the error about? (c) The first $b$ is 0.05 and the second one is 0.03. The best order grows roughly like $1/b$. Estimate it for $b = 0.01$.
:::

::: figure fig:ptb-ex-terms {fig=q2-11-ex-terms width=0.85}
The size of the term of each order, in units of $\hbar\omega$. For @exr:ptb-when-stop.
:::

::: exercise exr:ptb-circuit (An atom made of wire) {level=2 kind=computation}
In some quantum computers a small electric circuit without resistance plays the part of an atom. Its energy looks like @eq:ptb-quartic, with a small negative $b$. (a) Show with @eq:ptb-quartic-first that the step from the level $n$ to the next one is $\hbar\omega\,[1 + 3b(n + 1)]$ in first order. (b) A circuit absorbs $\qty{5.00}{GHz}$ in the step from 0 to 1 and $\qty{4.70}{GHz}$ in the step from 1 to 2. Find $\omega/2\pi$ and $b$. (c) Estimate the second order for $n = 0$ in megahertz. (d) Engineers want to use only the levels 0 and 1. Why would a circuit with $b = 0$ be useless for them?
:::

## Shared levels

::: exercise exr:ptb-ring (Three atoms, one electron level) {level=2 kind=computation}
Three equal atoms stand at the corners of a triangle. An electron can sit in the same state on each atom, and all three states have the energy $E_0$. The small term connects each pair of atoms with the number $-W$. (a) Write down the table. Show that $(1, 1, 1)/\sqrt3$ is an eigenvector, and find its shift. (b) Find the shifts of the two states that are orthogonal to it. (c) Now the atoms stand in a line, and only neighbours are connected. Find the three shifts. (d) Two electrons with opposite spins go into the lowest state. Which form of the molecule has the lower energy, by this estimate? The ion H₃⁺ is such a case, and it is common in the clouds between the stars.
:::

::: exercise exr:ptb-where-grain (Find the grain) {level=2 kind=data}
A square drum has a skin of $\qty{56}{g}$, and its patterns (2, 1) and (1, 2) sound at $\qty{211.0}{Hz}$. A grain of $\qty{0.50}{g}$ sticks somewhere on it. @fig:ptb-ex-map shows the lines on which $u_{21}^2 + u_{12}^2$ has a fixed value. (a) You hear the tones 211.0 and $\qty{208.2}{Hz}$. Which value belongs to the place of the grain? Mark where it can be. (b) What is the lowest tone that the grain can produce, and where does it have to sit? (c) At which places does the grain change neither of the two tones? (d) The tone of the pattern (1, 1) goes down as well. How does this help to find the grain?
:::

::: figure fig:ptb-ex-map {fig=q2-11-ex-map width=0.62}
Lines of equal $u_{21}^2 + u_{12}^2$ on the drum. The dots mark the places with the highest value, 4.74. For @exr:ptb-where-grain.
:::

::: exercise exr:ptb-fan (An unknown level in a field) {level=2 kind=data}
@fig:ptb-ex-fan shows how one level of hydrogen splits in an electric field. (a) Which $n$ is it? Give two reasons, one from the number of lines and one from a slope. (b) How many states does each line stand for, without the spin? Test the sum. (c) The next higher level lies $\qty{0.31}{eV}$ above this one. Why may you treat the level $n$ separately?
:::

::: figure fig:ptb-ex-fan {fig=q2-11-ex-fan width=0.85}
The shifts of one level of hydrogen against the electric field. For @exr:ptb-fan.
:::

::: exercise exr:ptb-large-atoms (Atoms as sensors) {level=2 kind=estimation}
Take hydrogen with $n = 50$. (a) By how much does the highest of its states move in a field of $\qty{1}{V/m}$? Give it in megahertz. (b) Compare with $n = 2$ in the same field. (c) How far is it from $n = 50$ to $n = 51$? At which field does the highest state of $n = 50$ meet the lowest state of $n = 51$? (d) Outdoors, in fair weather, the air holds an electric field of about $\qty{100}{V/m}$. How far would it move the level? What do you conclude for an experiment with such atoms?
:::

## Fine structure

::: exercise exr:ptb-deuterium (Two reasons for two lines) {level=1 kind=computation}
In a lamp with a mixture of hydrogen and deuterium the red line appears twice. (a) For deuterium $R_\mathrm{D} = \qty{109707.427}{cm^{-1}}$. Where does the line A of @tbl:ptb-lines lie in deuterium? (b) Compare the distance with the splitting of $\qty{0.014}{nm}$ in one gas. (c) How would you find out whether two lines in a spectrum come from two isotopes or from the fine structure?
:::

::: exercise exr:ptb-which-line (Two unknown lines) {level=2 kind=data}
@fig:ptb-ex-lines shows two lines of hydrogen, measured with atoms so slow that they hardly blur the lines. Both end on the ground state. (a) Why are there two parts, and why is one stronger than the other? (b) Read both distances. (c) Find the upper level of each line. (d) Which part comes from $j = \frac12$?
:::

::: figure fig:ptb-ex-lines {fig=q2-11-ex-lines width=0.95}
Two lines of hydrogen that end on 1s. The frequency is counted from the stronger part. For @exr:ptb-which-line.
:::

::: exercise exr:ptb-no-spin (An atom without spin) {level=2 kind=computation}
Before he found his equation, Schrödinger tried one that contained relativity but no spin. He did not publish it, because it gave a wrong splitting for hydrogen. (a) Take only the speed. Find the shifts of 2s and 2p. (b) How large is the splitting in gigahertz? Compare it with the measured value. (c) A pion is a particle without spin. A negative pion can take the place of the electron in an atom. Which formula do you use for its levels? What do you put in for $E_\mathrm{R}$?
:::

::: exercise exr:ptb-middle (The middle stays) {level=2 kind=derivation}
The spin-orbit coupling splits a level with $l \ge 1$ into two. (a) Multiply each shift in @eq:ptb-spin by the number of its states, and add. What do you get? (b) Explain the result with the diagonal of a table: use the states with sharp $m_l$ and $m_s$. (c) In a lamp the splitting of a certain line is too small to be seen. Does the coupling still move the middle of the line? Does the speed term?
:::

## In a magnetic field

::: exercise exr:ptb-inner (How strong is the inner field?) {level=1 kind=computation}
In 2p the electron feels a field of $\qty{0.52}{T}$ with $L = \hbar$. (a) Use @eq:ptb-one-over-cube to find the field in 3p, with the same $L$. (b) Find the field in 3d for $L = 2\hbar$. (c) How large is $\xi$ for 3p? At which outer field is the level 3p in the middle between weak and strong?
:::

::: exercise exr:ptb-strong (Hydrogen in a strong magnet) {level=1 kind=computation}
Hydrogen atoms in the level 2p are in a field of $\qty{5.0}{T}$. (a) Compare $\mu_\mathrm{B}B$ with $\xi = \qty{30.2}{\micro eV}$. Which case is it? (b) Calculate the shifts of all six states with @eq:ptb-strong. (c) How large is the error that you make if you leave out $\xi$?
:::

::: exercise exr:ptb-sodium (The two yellow lines) {level=2 kind=data}
The yellow lines of sodium come from the levels $3\mathrm{p}_{3/2}$ and $3\mathrm{p}_{1/2}$, and both end on $3\mathrm{s}_{1/2}$. The numbers $g_j$ are the same as for $n = 2$ in hydrogen. In a step $m_j$ changes by 0 or by 1. @fig:ptb-ex-sodium shows the two lines in a magnetic field. (a) Find the places of all parts for both lines, in units of $\mu_\mathrm{B}B/h$. (b) Which pattern belongs to which line? (c) How strong is the field? (d) The two levels lie $\qty{515}{GHz}$ apart. Is the field weak?
:::

::: figure fig:ptb-ex-sodium {fig=q2-11-ex-sodium width=0.95}
The two yellow lines of sodium in a magnetic field. The frequency is counted from the place without a field. For @exr:ptb-sodium.
:::
