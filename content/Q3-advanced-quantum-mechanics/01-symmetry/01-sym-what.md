---
title: What a symmetry is
---

You wake up in a laboratory without windows. During the night somebody may have moved the building by a kilometre, or turned it a little. You have every instrument that you like. Can you find out what has happened?

You measure the levels of hydrogen. You let a mass swing on a spring. You send electrons through a crystal and look at the pattern. Every result is the one that you know from yesterday. The laws of nature do not say where they hold, and they do not name a direction. But there is a compass on the table, and its needle points to another wall now. So you did notice the turn after all. The reason is that the needle feels the Earth, and nobody has turned the Earth.

This gives us the first lesson. A change goes unnoticed only if it is done to everything that takes part. A symmetry is a change that no experiment *inside* the changed system can notice.

## The first test: probabilities

What can an experiment notice at all? In quantum mechanics it is always the same thing. One device prepares a state $\lvert\psi\rangle$. A second device asks whether the system is in a state $\lvert\phi\rangle$. The yes comes with the probability $|\langle\phi\vert\psi\rangle|^2$.

Now change both devices in the same way, for example by a turn. The first one prepares a new state $\lvert\psi'\rangle$, and the second one asks for a new state $\lvert\phi'\rangle$. If the turn cannot be noticed, the probability must be the old one:
$$ |\langle\phi'\vert\psi'\rangle|^2 = |\langle\phi\vert\psi\rangle|^2 . $$ {#eq:sym-test-one}
This must hold for every pair of states. @fig:sym-devices shows it for spins. Turn both magnets, and the same share of the atoms passes. Turn only one of them, and the share changes. That is no wonder, because then something has been left behind.

::: figure fig:sym-devices {fig=q3-01-devices width=1}
Two magnets in a row, seen along the beam. Atoms leave the first one with their spin along its arrow. The bar shows the share that also passes the second one. (a) The arrows make an angle of $60°$. (b) Both magnets are turned by $40°$. (c) Only the second magnet is turned by $40°$. Short lines mark the old directions.
:::

## The second test: the law

Between the two devices time passes, and the state moves. This gives an experiment a second chance to notice the change. Take the state, change it, and let it run for the time $t$. Or let it run first, and change it then. If the law is the same for the changed system, both ways lead to the same state:
$$ \hat{U}(t)\,\lvert\psi'\rangle = \bigl(\hat{U}(t)\,\lvert\psi\rangle\bigr)' . $$ {#eq:sym-test-two}
Here $\hat{U}(t)$ is the operator that moves a state by the time $t$ (@eq:brk-evolution), and the prime stands for the change. You know this picture from @fig:cmt-symmetry, where a packet was moved first and waited then, or the other way round.

A change of all states that passes both tests is a **symmetry transformation** of the system. The word *all* is important. You must say what happens to each state, not only to the one that you like.

The two tests are independent. Take the electron of a hydrogen atom and move its wave function by $\qty{0.1}{nm}$ to the side, but leave the proton where it is. All brackets between states of the electron stay as they are, so the first test is passed. But the electron in its ground state would stay at rest, and the moved one falls back towards the proton. The second test fails. Now move the electron and the proton together. Both tests are passed.

The first test is only about the states and their probabilities. The next two sections find out which changes pass it. The second test is about the law. You need it from Section 4 on.

::: example ex:sym-stretch (Can you make everything larger?)
Imagine that every atom became twice as wide overnight. Could you notice it?

*The change.* A wave function $\psi(x)$ becomes the function $\psi'(x) = \psi(x/2)/\sqrt2$. It has the same shape and twice the width. The factor $1/\sqrt2$ keeps the total probability at 1.

*The first test.* In the bracket of two changed functions put $x = 2u$:
$$ \int_{-\infty}^{\infty}\frac{\phi^*(x/2)}{\sqrt2}\,\frac{\psi(x/2)}{\sqrt2}\,\mathrm{d}x = \int_{-\infty}^{\infty}\phi^*(u)\,\psi(u)\,\mathrm{d}u . $$
All brackets stay the same, so the first test is passed.

*The second test.* The ground state of hydrogen rests. A state twice as wide is no state of sharp energy. It starts to move at once, so the second test fails.

*Read it.* An atom has a size of its own, and $\hbar$, the mass and the charge of the electron fix it. So "everything twice as large" is not a symmetry of nature. You could tell in the morning.
:::

One more word about the way in which we speak. This book always changes the *thing* and leaves the axes where they are. A shift by $b$ moves the state to the right. Some books leave the thing at rest and move the axes to the left. The numbers are the same in the end, but the signs in the formulas on the way are opposite. When you compare two books, look at this first.

## A ring of three atoms

In the thin gas between the stars there is a molecule of three hydrogen atoms that has lost one electron. Takeshi Oka first saw its infrared spectrum in the laboratory [@oka1980], and later it was found in clouds between the stars [@geballe1996]. Its three protons sit at the corners of a triangle with equal sides, about $\qty{0.09}{nm}$ long. Which changes does this ring allow?

The law of the molecule knows only the distances between its particles. So a change of the ring is fine if it keeps all distances. You can count these changes on your fingers, @fig:sym-ring. You can do nothing. You can turn the ring by $120°$ or by $240°$. And you can reflect it in one of three lines, where each line runs through one corner. That makes six.

::: figure fig:sym-ring {fig=q3-01-ring width=1}
The six symmetries of a ring of three equal atoms. The numbers show where each atom has gone. The upper row shows the ring as it was, a turn by $120°$ and a turn by $240°$. The lower row shows the three mirrors. A dashed line is the line of the mirror.
:::

Now give an electron to the ring, as in @exr:cmt-ring. Its state is a list of three amplitudes $(u, v, w)$, one for each atom. The turn $\hat{R}$ takes the amplitude of atom 1 to the place 2. The amplitude of 2 goes to the place 3, and that of 3 goes to the place 1. The mirror $\hat{M}_3$ leaves the atom 3 in its place and exchanges the other two. As tables they are
$$ \hat{R} = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix} , \qquad \hat{M}_3 = \begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{pmatrix} . $$ {#eq:sym-ring-tables}

Do two of the six changes in a row. No experiment notices the first, and none notices the second, so none can notice both. The result must be one of the six again. Try it. First the mirror and then the turn make $(w, v, u)$ of $(u, v, w)$, and this is the mirror that leaves the atom 2 in its place. First the turn and then the mirror make $(u, w, v)$, which is the mirror of the atom 1. So the order matters. Each change can also be undone by one of the six. Mathematicians call such a collection a *group*, and there is a whole theory of groups (math3:A3).

## The law has it, not each state

Put the electron on atom 1. Its state $(1, 0, 0)$ is not symmetric at all. The turn makes another state of it, $(0, 1, 0)$. Does this break the symmetry of the ring?

It does not. A symmetry does not say that every state looks the same after the change. It says that the changed state is possible too, and that everything it does is a changed copy of what the old one does. Suppose that an electron on atom 1 needs a certain time to reach atom 2. Then an electron on atom 2 needs the same time to reach atom 3. The force of the Sun is the same in all directions, and still no planet runs on an exact circle. Its orbit can lie in any direction, and this is what the symmetry promises.

Some states stay the same under all six changes, for example $(1, 1, 1)/\sqrt3$. Such a state is special. In the ring it is the ground state, as you will see in Section 4.

::: check chk:sym-what
1. Your laboratory is turned by $90°$ on its side, so that the old wall is the floor now. Which experiments notice it? What would have to be turned as well?
2. The turn $\hat{R}$ is done four times in a row. Which of the six changes is this?
3. An electron moves in a box. You move its wave function to the side by a tenth of the box, and the box stays. Which of the two tests fails?
:::
