---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter. The points in @fig:sym-ex-map are simulated, and the curves in @fig:sym-ex-flux are calculated.

## What a symmetry is

::: exercise exr:sym-square (Four atoms in a square) {level=1 kind=computation}
Four equal atoms sit at the corners of a square, @fig:sym-ex-square (a). (a) In how many ways can you put the square onto itself? Describe them. (b) In how many ways can you give the four places new numbers? Give one of these ways that is not a symmetry, and say which distance shows it. (c) Do a quarter turn to the left first, and then the mirror that exchanges left and right. Which single change is this? What do you get in the other order? (d) Now the four atoms sit at the corners of a rectangle, @fig:sym-ex-square (b). Which of your changes are left?
:::

::: figure fig:sym-ex-square {fig=q3-01-ex-square width=0.8}
Four equal atoms at the corners of a square and of a rectangle. For @exr:sym-square.
:::

## Two kinds of operators

::: exercise exr:sym-three-tables (Three tables) {level=1 kind=computation}
Look at the tables
$$ \hat{A} = \frac{1}{\sqrt2}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} , \qquad \hat{B} = \frac12\begin{pmatrix} 1 + i & 1 - i \\ 1 - i & 1 + i \end{pmatrix} , \qquad \hat{C} = \begin{pmatrix} 0.8 & 0.6i \\ 0.6 & 0.8i \end{pmatrix} . $$
(a) Which of them are unitary? (b) Change one sign in the table that is not, so that it becomes unitary. (c) Calculate $\hat{B}\hat{B}$. What does the operator $\hat{B}$ do when it acts twice on $\lvert{+z}\rangle$? What does a magnet along $z$ show when it acts only once?
:::

::: exercise exr:sym-four-maps (Four changes of a spin) {level=2 kind=derivation}
Here are four changes of the state $(a, b)$ of a spin one half: P makes $(b, a)$, Q makes $(b^*, a^*)$, R makes $(|a|, |b|)$, and S makes $(a, ib)$. (a) One of them does not pass the test of @eq:sym-test-one. Find it, and find two states that show it. (b) For each of the other three say whether it is unitary or antiunitary. (c) Find out where each of the three sends the directions $x$, $y$ and $z$, and describe the change on the ball. (d) What is Q when it is done twice?
:::

::: exercise exr:sym-map (Two changes from their data) {level=2 kind=data}
Two changes of the states of a spin are tested. The spins are prepared along $x$, along $y$ and along $z$. After the change three magnets measure the mean spin along the three axes. @fig:sym-ex-map shows the results in units of $\frac12\hbar$. (a) Where does the change A send the three directions, and where does the change B send them? (b) Which of the two is antiunitary? (c) Find the axis and the angle of the other one, and write down its table. (d) Where does each change send a spin along the direction $(1, 1, 0)/\sqrt2$? (e) One of the two was done by a magnetic field, and the other one is only a comparison of two sets of spins. Which is which?
:::

::: figure fig:sym-ex-map {fig=q3-01-ex-map width=1}
The three components of the mean spin after two changes, in units of $\frac12\hbar$. Each group belongs to one direction before the change. The data are simulated, with 400 spins for each bar. For @exr:sym-map.
:::

## Small steps

::: exercise exr:sym-step-count (How many steps?) {level=2 kind=estimation}
In @fig:sym-steps a quarter turn was made with $N$ steps of the form $1 - i\theta/N$. (a) Show that the hand becomes longer by the factor $(1 + \theta^2/N^2)^{N/2}$, and that this is about $1 + \theta^2/2N$ for a large $N$. (b) How many steps do you need for an error of 1 percent in the length? (c) A computer must follow a wave for a million steps, and the length must not grow. Someone proposes the step $(1 - i\theta/2N)/(1 + i\theta/2N)$. Show that its length is exactly 1. (d) By which angle does the hand turn in 10 of these steps for $\theta = 90°$?
:::

::: exercise exr:sym-kick (Shifts of the momentum) {level=3 kind=derivation}
The operator $\hat{W}(q) = e^{iq\hat{x}/\hbar}$ multiplies a wave function by $e^{iqx/\hbar}$. (a) Show that it adds $q$ to the momentum. What is the generator of this family, if $q$ is the size of the step? (b) Does the change pass the first test? Does it pass the second test for a free particle? (c) Do a shift by $b$ first and then a kick by $q$. Then do it in the other order. Show that $\hat{W}\hat{T} = e^{iqb/\hbar}\,\hat{T}\hat{W}$. (d) For which kicks does the order not matter? Find the smallest one for $b = \qty{0.50}{nm}$, as a momentum and as the velocity of an electron. (e) A crystal is the same after each step of $b$. What do you know about electrons that are scattered by a crystal, and how does (d) fit?
:::

::: exercise exr:sym-hexagon (The ring of benzene) {level=2 kind=computation}
In benzene six electrons move around a ring of six equal carbon atoms, two in each state of the ring. An electron goes to a neighbour with the amplitude of @ex:sym-ring. (a) Show that the energies are $-2A\cos(2\pi k/6)$, and list all six. (b) There is a trick to find them without a formula. Draw the ring as a hexagon in a circle of the radius $2A$, with one corner at the bottom, @fig:sym-ex-hexagon. The heights of the corners are the energies. Why does it work? (c) Which levels share an energy, and which symmetry is the reason? (d) Fill in the six electrons from below. How much lower is their energy than that of three pairs, where each pair has only two atoms for itself?
:::

::: figure fig:sym-ex-hexagon {fig=q3-01-ex-hexagon width=0.8}
A hexagon in a circle with the radius $2A$, and the heights of its corners. For @exr:sym-hexagon.
:::

::: exercise exr:sym-flux (A magnetic field through the ring) {level=3 kind=data}
A magnetic field through the ring of @ex:sym-ring gives the electron a phase for each step around the ring. The energy becomes $\hat{H} = -A\,(e^{i\varphi}\hat{R} + e^{-i\varphi}\hat{R}^\dagger)$, where $\varphi$ grows in proportion to the field. @fig:sym-ex-flux shows the levels. (a) Which of the symmetries of the ring are left? (b) Find the energy of the state $\lvert k\rangle$, and say which curve belongs to which $k$. (c) Why does a weak field split the shared level? How large is the splitting for a small $\varphi$? (d) Read from the figure at which other $\varphi$ two levels share an energy. (e) At $\varphi = 120°$ the levels are the same as without a field. Find the reason. (Hint: which numbers are the third roots of 1 after you multiply all of them by $e^{i\varphi}$?)
:::

::: figure fig:sym-ex-flux {fig=q3-01-ex-flux width=0.85}
The three levels of a ring of three atoms in a magnetic field, against the phase $\varphi$ for each step. For @exr:sym-flux.
:::

## Parity

::: exercise exr:sym-signs (Odd or even?) {level=1 kind=computation}
Say for each quantity whether it changes its sign when all of space is inverted: (a) the torque, (b) the velocity of light in a beam, (c) the electric current in a wire, (d) the product $\mathbf{d}\cdot\mathbf{E}$, (e) the product $\boldsymbol{\mu}\cdot\mathbf{B}$, (f) the product $\mathbf{S}\cdot\mathbf{E}$, (g) the product $\mathbf{L}\cdot\mathbf{r}$. (h) Which of the products (d) to (g) may stand in the energy of an atom that has a mirror?
:::

::: exercise exr:sym-coil (A magnet in the mirror) {level=2 kind=context}
A current runs around a ring of wire, and a small compass needle hangs in its middle, @fig:sym-ex-coil. The needle points along the magnetic field of the ring. The mirror stands parallel to the axis of the ring. (a) In which sense does the current run in the image? (b) Where does the needle of the image point, if you take it as a painted arrow? (c) By the law of the magnetic field, where would a needle in the ring of the image have to point? (d) The answers (b) and (c) do not agree. Does this experiment break the mirror? Think about what is inside a magnet before you answer.
:::

::: figure fig:sym-ex-coil {fig=q3-01-ex-coil width=0.85}
A ring with a current and a compass needle in front of a mirror. The image is not drawn. For @exr:sym-coil.
:::

::: exercise exr:sym-zero (Which ones are zero?) {level=1 kind=computation}
The states $\lvert n\rangle$ are the states of a particle on a spring, and $\lvert n\rangle$ has the parity $(-1)^n$. (a) Which of these brackets are zero by parity: $\langle0\rvert\,\hat{x}^3\,\lvert0\rangle$, $\langle1\rvert\,\hat{x}\hat{p}\,\lvert2\rangle$, $\langle1\rvert\,\hat{p}\,\lvert2\rangle$, $\langle3\rvert\,\hat{x}^4\,\lvert1\rangle$, $\langle0\rvert\,\hat{x}^2\,\lvert4\rangle$? (b) One of the others is zero for a different reason. Which one, and why? (Think of the steps of the ladder.) (c) The spring is replaced by a force with $U = c\,x^4$. For which of your answers do you need no new calculation?
:::

::: exercise exr:sym-four-wells (Four wells in a row) {level=2 kind=computation}
An electron can sit in one of four equal wells in a row. In a suitable unit $\hat{H}$ has $-1$ between neighbours and zeros in all other places. @fig:sym-ex-wells shows the four states of sharp energy, in no special order. (a) Choose a basis of two even and two odd states. (b) Write down $\hat{H}$ in this basis. (c) Find the four energies. (d) Match the energies and the states of the figure. (e) How does the parity change from the lowest level to the highest?
:::

::: figure fig:sym-ex-wells {fig=q3-01-ex-wells width=1}
The amplitudes of four states for the four wells. For @exr:sym-four-wells.
:::
