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
A narrow well holds an electron in the state $\psi(x) = \sqrt\kappa\,e^{-\kappa|x|}$. (a) Find $\Delta x$. Use $\int_0^\infty x^2 e^{-2\kappa x}\,\mathrm{d}x = 1/(4\kappa^3)$. (b) Find $\langle p^2\rangle$ from $\hbar^2\int |\psi'|^2\,\mathrm{d}x$, and the product $\Delta x\,\Delta p$. (c) The binding energy is $\hbar^2\kappa^2/(2m) = \qty{0.50}{eV}$. Find $\Delta x$ and $\Delta p$ in numbers. (d) A friend takes the mean of $-\hbar^2\psi''$ instead, with $\psi'' = \kappa^2\psi$, and finds $\langle p^2\rangle = -\hbar^2\kappa^2$. How can you see at once that this is wrong? What has she overlooked?
:::

::: exercise exr:cmt-sum-of-squares (A limit that never sleeps) {level=3 kind=derivation}
For photons with a direction the uncertainty relation of the crystals at $0°$ and $45°$ says nothing. (a) Show that for any two quantities $(\Delta A)^2 + (\Delta B)^2 \ge |\langle[\hat{A}, \hat{B}]\rangle|$. (b) Show that every photon satisfies $\langle A\rangle^2 + \langle B\rangle^2 + \langle C\rangle^2 = 1$. (c) Find $(\Delta A)^2 + (\Delta B)^2$ from this. How small can it be? (d) Check the result for photons with the directions $0°$ and $22.5°$. (e) For which photons is it as large as possible?
:::

::: exercise exr:cmt-stronger (Nothing thrown away) {level=3 kind=derivation}
In step 3 of the proof we threw away the real part of $z$. (a) Keep it, and show that
$$ (\Delta A)^2\,(\Delta B)^2 \ge \Bigl(\tfrac12\bigl|\langle[\hat{A}, \hat{B}]\rangle\bigr|\Bigr)^2 + \Bigl(\tfrac12\langle\hat{A}\hat{B} + \hat{B}\hat{A}\rangle - \langle A\rangle\langle B\rangle\Bigr)^2 . $$
(b) Check it for the photon in @fig:cmt-proof. (c) For photons this is always an equality. Why? (d) Show that the new term is zero for the place and the momentum, if $\psi$ is real. Which step of the proof makes the box lose, then?
:::
