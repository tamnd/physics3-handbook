---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter. The films and crystals are ideal. All counts are simulated, and the six groups in @exr:cmt-groups are invented.

## The order of two instructions

::: exercise exr:cmt-half-turns (Half turns) {level=1 kind=computation}
A half turn about the axis $x$ brings the point $(x, y, z)$ to $(x, -y, -z)$. (a) Where does a half turn about the axis $y$ bring it? (b) Do both, in the two orders. Do they commute? Which single turn is the result? (c) A quarter turn about the axis $z$ brings $(x, y, z)$ to $(-y, x, z)$. Does it commute with the half turn about $x$? Follow the point $(1, 0, 0)$. (d) Try (b) and (c) with a book.
:::

::: exercise exr:cmt-two-films (Films at 0° and 30°) {level=1 kind=computation}
The film at the angle $\theta$ has the matrix
$$ \hat{P}_\theta = \begin{pmatrix} \cos^2\theta & \sin\theta\cos\theta \\ \sin\theta\cos\theta & \sin^2\theta \end{pmatrix} . $$
(a) Write it down for $30°$. (b) Find $[\hat{P}_0, \hat{P}_{30}]$. (c) Photons with the direction $30°$ meet the two films. Which part passes in each order? (d) For which angles $\theta$ does the film commute with the film at $0°$? Say in words why.
:::

::: exercise exr:cmt-unknown-films (Two films without a mark) {level=2 kind=data}
Someone has lost the marks on two films $F$ and $G$. You send 10000 photons with the direction $0°$ through both of them, in the two orders, and count. @fig:cmt-ex-counts shows the numbers. (a) Which angles with $0°$ are possible for the axis of $F$, and which for $G$? (b) The second film in each row gives one more number. Which angle do the two axes make with each other? Are they on the same side of $0°$? (c) How large is the spread of the count 1826, and how sure is the angle of $G$? (d) For which direction of the photons are the final counts of both orders equal? Do the films commute then?
:::

::: figure fig:cmt-ex-counts {fig=q2-06-ex-counts width=1}
Photons with the direction $0°$ and two films, for @exr:cmt-unknown-films. The numbers are counts.
:::

## Position and momentum

::: exercise exr:cmt-momentum-commutators (Powers of the momentum) {level=1 kind=computation}
(a) Find $[\hat{x}, \hat{p}^2]$ and $[\hat{x}, \hat{p}^3]$ with the product rule. (b) What do you expect for $[\hat{x}, \hat{p}^n]$? (c) Find $[\hat{p}, e^{ikx}]$ with a test function. (d) A state has the sharp momentum $p_0$. Multiply its wave function by $e^{ikx}$. Which momentum does it have now? Read it from (c).
:::

::: exercise exr:cmt-any-function (The momentum and a function of the place) {level=2 kind=derivation}
(a) Prove @eq:cmt-function for any function $f(x)$ with a derivative. (b) Find $[\hat{H}, \hat{p}]$ for a spring with $U = \frac12 kx^2$. (c) Do the same for a stone near the ground, $U = mgx$, where $x$ is the height. (d) A state of the stone has a sharp energy. Can its momentum be sharp as well? Use @eq:cmt-one-state. (e) What is different for the spring?
:::

::: exercise exr:cmt-nested (When the commutator is a number) {level=2 kind=derivation}
Suppose $[\hat{A}, \hat{B}] = c$ is a plain number. (a) Show that $[\hat{A}, \hat{B}^2] = 2c\,\hat{B}$ and $[\hat{A}, \hat{B}^3] = 3c\,\hat{B}^2$. (b) A function has the series $f(\hat{B}) = f_0 + f_1\hat{B} + f_2\hat{B}^2 + \dots$ Show that $[\hat{A}, f(\hat{B})] = c\,f'(\hat{B})$. (c) Use it for $[\hat{x}, e^{-i\hat{p}d/\hbar}]$. Which operator of Section 2 is the exponential? (d) For the ladder operators $[\hat{a}, \hat{a}^\dagger] = 1$. Find $[\hat{a}^\dagger\hat{a}, \hat{a}]$ and $[\hat{a}^\dagger\hat{a}, \hat{a}^\dagger]$. (e) Let $\hat{a}^\dagger\hat{a}$ act on $\hat{a}\,\lvert n\rangle$. What does (d) say about the level of this state?
:::

::: exercise exr:cmt-grid (Position and momentum on a grid) {level=2 kind=data}
A computer knows a function only at the places $x_j = jh$. For the derivative it takes the two neighbours, so $(\hat{p}\psi)_j = -i\hbar\,(\psi_{j+1} - \psi_{j-1})/(2h)$. (a) Show that the commutator of $\hat{x}$ and $\hat{p}$ is then
$$ \bigl([\hat{x}, \hat{p}]\,\psi\bigr)_j = i\hbar\,\frac{\psi_{j+1} + \psi_{j-1}}{2} . $$
(b) Read the function in @fig:cmt-ex-grid (a). What does the commutator give at the places 0, 1 and 2, in units of $i\hbar$? Compare with $\psi$. (c) Do the same for (b). What has become of the commutator? (d) How does the table of this commutator look? Which trace does it have? (e) How do you make the error for a smooth function 100 times smaller?
:::

::: figure fig:cmt-ex-grid {fig=q2-06-ex-grid width=1}
Two functions on a grid with the step $h = 1$, for @exr:cmt-grid. They are not normalized. Outside the picture both are zero.
:::

::: exercise exr:cmt-scale (An operator that stretches) {level=3 kind=derivation}
Look at the operator $\hat{S} = \frac12(\hat{x}\hat{p} + \hat{p}\hat{x})$. (a) Is it Hermitian? (b) Show that $[\hat{S}, \hat{x}] = -i\hbar\,\hat{x}$ and $[\hat{S}, \hat{p}] = i\hbar\,\hat{p}$. (c) A particle has the energy $\hat{H} = \hat{T} + \hat{U}$ with $\hat{T} = \hat{p}^2/2m$ and $\hat{U} = c\,\hat{x}^n$. Find $[\hat{S}, \hat{H}]$. (d) Show that in a state with a sharp energy the mean of $[\hat{S}, \hat{H}]$ is zero, and find how $\langle T\rangle$ and $\langle U\rangle$ share the energy. (e) Check it for the oscillator. Which share is kinetic for $U = cx^4$?
:::

## Sharp together

::: exercise exr:cmt-pairs (Which pairs?) {level=1 kind=computation}
Say for each pair whether there is a common basis. If not, name the reason. (a) The energy and the momentum of an electron in empty space. (b) The energy and the place of an electron in empty space. (c) The crystals at $0°$ and at $90°$. (d) The crystal at $0°$ and the quantity $C$ of @eq:cmt-circle. (e) The mirror $\hat{M}\,\psi(x) = \psi(-x)$ and the place. (f) The mirror and the square of the place.
:::

::: exercise exr:cmt-cube (Eight wells at the corners of a cube) {level=2 kind=data}
An electron can sit in one of eight equal wells at the corners of a cube. It tunnels along the edges. In the unit of Section 3 the energy operator adds up the amplitudes of the three neighbours and changes the sign. @fig:cmt-ex-cube shows four lists of amplitudes, without their norm. (a) Check that all four belong to a sharp energy, and find it. (b) There are three mirrors: $M_1$ exchanges left and right, $M_2$ above and below, $M_3$ front and back. Which of the lists have a sharp value for all three? Give the values. (c) How does the energy follow from the three values? How many states has each energy? (d) You know that $E = -1$ and $M_1 = +1$. How many states fit? What else do you have to measure?
:::

::: figure fig:cmt-ex-cube {fig=q2-06-ex-cube width=1}
Four lists of amplitudes on the corners of a cube, for @exr:cmt-cube. A plus is $+1$, a minus is $-1$.
:::

::: exercise exr:cmt-after (One question after the other) {level=2 kind=computation}
An electron sits in the upper left one of the four wells of @fig:cmt-labels. (a) Write its state as a sum of the four common states. (b) The energy is measured. Which results are possible, and how often does each one come? (c) The result is 0. What is the state now? Where can the electron be? (d) Then the mirror $M_1$ is measured, with the result $+1$, and after it the energy again. What comes out? What is the state now? (e) Instead of the mirror, someone looks for the electron and finds it in the upper left well. What happens to the energy?
:::

::: exercise exr:cmt-ring (A ring of three) {level=3 kind=derivation}
Three equal wells stand at the corners of a triangle, and the electron tunnels between any two of them. $\hat{H}$ has zeros on the diagonal and $-1$ in all other places. The turn $\hat{R}$ makes $(w, u, v)$ of the list $(u, v, w)$. The mirror $\hat{M}$ exchanges the wells 1 and 2 and makes $(v, u, w)$ of it. (a) Show that $\hat{H}$ commutes with both. (b) Show that $\hat{R}$ and $\hat{M}$ do not commute, and find all lists for which the order does not matter. (c) Conclude without a calculation that some energy must have more than one state. (d) Find the energies and a common basis for $\hat{H}$ and $\hat{M}$. (e) Find a common basis for $\hat{H}$ and $\hat{R}$. Which numbers does $\hat{R}$ give?
:::

## The limit

::: exercise exr:cmt-three-limits (Three limits) {level=1 kind=computation}
(a) What does @eq:cmt-robertson say about $x$ and $p^2$? (b) What is this limit in a state of a box? (c) An electron moves with the mean velocity $\qty{1.0e6}{m/s}$, and its place has the spread $\qty{1.0}{nm}$. How small can the spread of its kinetic energy be, in electronvolts? (d) A photon has the components $(0.6, 0.8i)$. Find $\Delta A$, $\Delta B$ and the limit for the crystals at $0°$ and $45°$.
:::

::: exercise exr:cmt-groups (Six reports) {level=2 kind=data}
Six groups have each prepared electrons in some state. Each group reports the spread of the place and the spread of the momentum, with errors of 10 %, @fig:cmt-ex-groups. (a) Draw the line $\Delta x\,\Delta p = \hbar/2$ into the figure. Why is it straight? (b) Which report cannot be right? (c) Which electrons have a Gaussian wave function, as far as you can tell? (d) Groups D and E say that they used a box, one of them the lowest state and the other one the next. Which is which, and how wide are the boxes? (e) The point F lies below the line. Has the group made a mistake?
:::

::: figure fig:cmt-ex-groups {fig=q2-06-ex-groups width=0.85}
Reports of six groups, for @exr:cmt-groups. Both scales go up in equal factors. The bars are errors of 10 %.
:::

::: exercise exr:cmt-peak (A wave function with a peak) {level=2 kind=computation}
A narrow well holds an electron in the state $\psi(x) = \sqrt\kappa\,e^{-\kappa|x|}$. (a) Find $\Delta x$. Use $\int_0^\infty x^2 e^{-2\kappa x}\,\mathrm{d}x = 1/(4\kappa^3)$. (b) Find $\langle p^2\rangle$ from $\hbar^2\int |\psi'|^2\,\mathrm{d}x$, and the product $\Delta x\,\Delta p$. (c) The binding energy is $\hbar^2\kappa^2/(2m) = \qty{0.50}{eV}$. Find $\Delta x$ and $\Delta p$ in numbers. (d) A friend takes the mean of $-\hbar^2\psi''$ instead, with $\psi'' = \kappa^2\psi$, and finds $\langle p^2\rangle = -\hbar^2\kappa^2$. How can you see at once that this is wrong? What was overlooked?
:::

::: exercise exr:cmt-sum-of-squares (A limit that never sleeps) {level=3 kind=derivation}
For photons with a direction the uncertainty relation of the crystals at $0°$ and $45°$ says nothing. (a) Show that for any two quantities $(\Delta A)^2 + (\Delta B)^2 \ge |\langle[\hat{A}, \hat{B}]\rangle|$. (b) Show that every photon satisfies $\langle A\rangle^2 + \langle B\rangle^2 + \langle C\rangle^2 = 1$. (c) Find $(\Delta A)^2 + (\Delta B)^2$ from this. How small can it be? (d) Check the result for photons with the directions $0°$ and $22.5°$. (e) For which photons is it as large as possible?
:::

::: exercise exr:cmt-stronger (Nothing thrown away) {level=3 kind=derivation}
In step 3 of the proof we threw away the real part of $z$. (a) Keep it, and show that
$$ (\Delta A)^2\,(\Delta B)^2 \ge \Bigl(\tfrac12\bigl|\langle[\hat{A}, \hat{B}]\rangle\bigr|\Bigr)^2 + \Bigl(\tfrac12\langle\hat{A}\hat{B} + \hat{B}\hat{A}\rangle - \langle A\rangle\langle B\rangle\Bigr)^2 . $$
(b) Check it for the photon in @fig:cmt-proof. (c) For photons this is always an equality. Why? (d) Show that the new term is zero for the place and the momentum, if $\psi$ is real. Which step of the proof makes the box lose, then?
:::

## The least spread

::: exercise exr:cmt-atom-beam (Atoms that should stay together) {level=2 kind=computation}
A cloud of cold rubidium atoms moves freely for $\qty{0.10}{s}$. One atom has the mass $\qty{1.44e-25}{kg}$. (a) At the start the place of an atom has the spread $\qty{1.0}{\micro m}$. How small can the spread be at the end? (b) How small can it be if it should be the same at the start and at the end? (c) Take a Gaussian packet that is narrowest halfway, with the spread $s$ there. Use the formula above @eq:wfn-doubling and find the best $s$. Does this packet reach the limit of (b)? (d) What changes in (b) for an electron?
:::

::: exercise exr:cmt-breathing (Three ions that breathe) {level=2 kind=data}
Three equal ions swing in three equal traps. The mean place of each one rests in the middle. @fig:cmt-ex-breathing shows how the spread of the place changes in time, in units of $x_0$. (a) What is the frequency of the traps? (b) Read the smallest and the largest spread of the ions A and B. How large is the spread of the momentum at the moment when $\Delta x$ is smallest? (c) Which ion is at the limit $\hbar/2$ at this moment? Is it there all the time? (d) Which ions are in a squeezed state? (e) Find the mean energy of A and of B in units of $\hbar\omega$. (f) The curve of C is level. In which state can this ion be?
:::

::: figure fig:cmt-ex-breathing {fig=q2-06-ex-breathing width=1}
The spread of the place of three ions, for @exr:cmt-breathing.
:::

## Constant or not

::: exercise exr:cmt-which-constant (What stays?) {level=1 kind=computation}
Which of the quantities energy, momentum and parity are conserved? The parity belongs to the mirror at $x = 0$. (a) A free electron. (b) An ion on a spring with its middle at $x = 0$. (c) An electron in a constant electric field. (d) An electron in a box from $x = 0$ to $x = a$. (e) An electron in two equal wells at $x = \pm b$. (f) In (b) the ion is in the level $n = 3$. Which mean values are constant now?
:::

::: exercise exr:cmt-wells-in-time (Three wells and a clock) {level=2 kind=data}
At the time 0 an electron sits in the left one of the three wells of @ex:cmt-three-wells. @fig:cmt-ex-wells shows the probabilities of the three wells. (a) When is the electron in the right well for sure? (b) The start is a sum of the three states in @fig:cmt-three-wells. Find the probabilities of the three energies. (c) The steps between the energies are equal. Find their size in electronvolts from the time in (a). (d) Let $X$ be $-1$, 0 and $+1$ for the three wells. Read $\langle X\rangle$ and $\Delta X$ at $\qty{5}{ps}$. (e) At this time $\langle X\rangle$ grows at the rate $\pi/(\qty{10}{ps})$. Find $t_X$ and the product $\Delta E\,t_X$. (f) How large is the mean of the mirror $\hat{M}$ at the start, and how large is it at $\qty{7}{ps}$?
:::

::: figure fig:cmt-ex-wells {fig=q2-06-ex-wells width=1}
The probabilities of finding an electron in each of three wells, for @exr:cmt-wells-in-time.
:::

::: exercise exr:cmt-falling-packet (A packet of any shape that falls) {level=3 kind=derivation}
A constant force $F$ acts on a particle, so $\hat{H} = \hat{p}^2/2m - F\hat{x}$. (a) Let the operators move. Show that $\hat{p}_t = \hat{p} + Ft$ and $\hat{x}_t = \hat{x} + \hat{p}\,t/m + Ft^2/2m$. (b) Show for any packet that $\Delta x_t$ does not depend on the force. (c) Show that
$$ (\Delta x_t)^2 = (\Delta x)^2 + \frac{2t}{m}\,K + \Bigl(\frac{\Delta p\,t}{m}\Bigr)^2 , \qquad K = \tfrac12\langle\hat{x}\hat{p} + \hat{p}\hat{x}\rangle - \langle x\rangle\langle p\rangle . $$
(d) What does it mean for the packet if $K$ is negative? When is it narrowest then? (e) A neutron falls for $\qty{1.0}{s}$. At the start its height has the spread $\qty{10}{\micro m}$. What is the smallest spread at the end? How far did it fall?
:::

## Energy and time

::: exercise exr:cmt-widths (Lifetimes and widths) {level=1 kind=computation}
Use $\Gamma = \hbar/\tau$. (a) The $\Delta(1232)$ particle has a width of $\qty{117}{MeV}$ [@navas2024]. How long does it live? How far does light get in this time? (b) A muon lives for $\qty{2.2}{\micro s}$. How wide is its rest energy of $\qty{105.7}{MeV}$? (c) The level 2s of hydrogen lives for $\qty{0.12}{s}$, because it can only decay with two photons. Give its width in hertz. (d) For which of the three would you measure the lifetime with a clock, and for which one the width?
:::

::: exercise exr:cmt-line-shape (Two lines of the same width) {level=2 kind=data}
@fig:cmt-ex-line shows two lines with equal height and equal width. One comes from atoms at rest. The other one comes from a warm gas of atoms that live long, and there the motion of the atoms makes the width. (a) Read the width at half height. (b) Read both lines at $\qty{3}{MHz}$ from the middle. Which one is the line of the atoms at rest? (c) Find the lifetime of these atoms. (d) For the line @eq:cmt-line the mean square of $E - E_0$ in a window from $-W$ to $+W$ is about $\Gamma W/\pi$. Here $W$ must be much larger than $\Gamma$. What does this say about the standard deviation? (e) Can you find the lifetime of the atoms in the warm gas from the other line?
:::

::: figure fig:cmt-ex-line {fig=q2-06-ex-line width=1}
Two spectral lines, for @exr:cmt-line-shape. The frequency is counted from the middle of the lines.
:::

::: exercise exr:cmt-speed-limit (A speed limit for every state) {level=3 kind=derivation}
How fast can a state become a different one? Let $P(t)$ be the probability of finding the state of the start again. (a) $P$ is the mean value of the projection $\hat{A} = \lvert\psi(0)\rangle\langle\psi(0)\rvert$. Show that $\Delta A = \sqrt{P(1 - P)}$. (b) Show that $|\mathrm{d}P/\mathrm{d}t| \le (2\,\Delta E/\hbar)\sqrt{P(1 - P)}$. (c) Write $P = \cos^2\varphi$, and conclude that $\varphi$ cannot grow faster than $\Delta E/\hbar$. This is the dashed curve in @fig:cmt-needs-time (b). (d) How long does it take at least until the state is orthogonal to the start? (e) Compare with the nitrogen atom, and with the electron of @exr:cmt-wells-in-time. (f) A computer switches a bit with $\Delta E = \qty{1.0}{eV}$. How often can it do this in a second, at most?
:::

::: exercise exr:cmt-loan (The story of the borrowed energy) {level=2 kind=computation}
Many books tell this story: "Two protons exchange a pion. Its rest energy of $\qty{140}{MeV}$ is borrowed for the time $\hbar/\Delta E$. It cannot get further than light does in this time, and this is the range of the force." (a) Compute this range. (b) Which sentence of the story is against @eq:cmt-rate? (c) Tell the same story about an electron that goes into a wall $\qty{1.0}{eV}$ higher than its energy. Take the time $\hbar/(2\,\Delta E)$ and the speed that belongs to $\qty{1.0}{eV}$. How deep does it get? (d) Now use what you know from Chapter 3: the wave in the wall falls as $e^{-\kappa x}$. Compute $1/\kappa$. (e) Why does a wrong story give the right length?
:::
