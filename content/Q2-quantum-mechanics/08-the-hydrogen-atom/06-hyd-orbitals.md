---
title: Pictures of an atom
---

In many classrooms there is a poster with coloured balls and dumbbells, and under it stands the word "atoms". Is that what an atom looks like? The poster is not wrong. But it answers one question and hides the answers to others. You now have the exact wave functions, so you can draw the pictures yourself and say what each one shows.

## A name with a trap in it

A wave function of one electron in an atom is called an **atomic orbital**. The word is a short form that Robert Mulliken proposed in 1932 [@mulliken1932]. It was made from "orbit", and there is the trap. An orbital is no path and no track. It is a function with a value at each point of space.

The name of an orbital has a number and a letter. The number is $n$. The letter stands for $l$: s, p, d, f for 0, 1, 2, 3. After these four the alphabet goes on with g and h. The first letters come from the names that people gave to lines of light: sharp, principal, diffuse and fundamental. They say nothing about the form.

For $l \ge 1$ a third fact is needed, the direction. You can give $m_l$, or you can take the real functions of @sec:agm-sum and name the axis. So $2\mathrm{p}_z$ is the state with $n = 2$ and $l = 1$ whose dumbbell points along $z$. It is the state with $m_l = 0$.

## First picture: a cut

A wave function fills space, and a page is flat. So cut the atom through the middle, and colour the cut. @fig:hyd-cuts does this for nine states with $m_l = 0$. Red means that $\psi$ is positive and grey that it is negative. A stronger tone means a larger value.

::: figure fig:hyd-cuts {fig=q2-08-cuts width=1}
Nine orbitals with $m_l = 0$, cut through the proton. Red: $\psi$ is positive. Grey: $\psi$ is negative. The three tones begin at 3, 10 and 30 percent of the largest value. The axis $z$ points up. Each panel has its own scale, and the bar shows it.
:::

Look at the borders between red and grey. There $\psi$ is zero, and the electron is never found. The borders come in two kinds.

- *Circles.* They come from the nodes of $R$. There are $n - l - 1$ of them. In space each circle is a sphere.
- *Straight lines through the proton.* They come from the zeros of $Y_l^{m_l}$, and there are $l$ of them. In space a line is a plane or a cone.

Together these are $n - 1$ borders. So the number of all borders fixes $n$, and the number of straight ones fixes $l$. Go one panel to the right, and one circle more appears. Go one panel down, and one line more appears.

::: example ex:hyd-read (Reading a picture)
A picture of an orbital shows two circles and one straight line. Which state is it, and how much energy frees the electron?

*The numbers.* One line means $l = 1$. Two circles mean $n - l - 1 = 2$, so $n = 4$. The state is 4p.

*The energy.* $E_4 = -\qty{13.6}{eV}/16 = -\qty{0.85}{eV}$. So $\qty{0.85}{eV}$ is needed.

*What you did not need.* The colours do not matter for the answer. If you exchange red and grey everywhere, $\psi$ becomes $-\psi$, and this is the same state.
:::

## Second picture: a cloud of dots

A cut shows $\psi$. An experiment does not find $\psi$, it finds electrons at places. The second picture imitates this. Take many atoms in the same state, measure in each one where the electron is, and put a dot there. All dots in one drawing make a cloud, as in @fig:hyd-opening.

::: figure fig:hyd-three-pictures {fig=q2-08-three-pictures width=1 interactive=hyd-dots}
The state $2\mathrm{p}_z$ in three pictures of the same scale. (a) A cut with the sign of $\psi$. (b) The results of 900 measurements, seen from the side. (c) A surface that holds the electron in 90 of 100 measurements. In the moving figure you choose a state and let the dots come one after the other. You can also look down on the cloud from above.
:::

The cloud shows the density, and with it all spheres and planes that stay empty. It does not show the sign of $\psi$. And it is easy to misread. The dots are many results, but there is one electron in the atom. It is not spread out like fog, and it is not running from dot to dot. Each dot belongs to a new atom that was prepared in the same way.

## Third picture: a surface

The balls and dumbbells of the poster are surfaces, @fig:hyd-three-pictures (c). Take all points at which $|\psi|^2$ has one chosen value, and choose this value so that the electron is inside in 90 of 100 measurements. Inside, the density is larger everywhere, and outside it is smaller.

A surface is easy to draw and shows the directions at one look. Chemists need this most. But it has the largest traps:

- *It looks like a skin.* There is none. In 10 of 100 measurements the electron is outside. For the ground state the 90 percent ball has the radius $2.66\,a$. For 99 percent it is $4.20\,a$. The edge is a choice of the person who draws.
- *It hides the inside.* The surface of 2s is a sphere, like that of 1s. The empty sphere at $r = 2a$ is not to be seen.
- *Its colours look like charges.* They show the sign of $\psi$. The charge of the electron is negative in both halves of the dumbbell.

| Picture | It shows | It hides |
| --- | --- | --- |
| cut | sign of $\psi$, all nodes | what lies in front of the cut and behind it |
| cloud of dots | the results of measurements | the sign of $\psi$ |
| surface | direction and rough size | nodes inside, and the thin tail |

: Three pictures of one state. {#tbl:hyd-pictures}

## So does an atom look like a dumbbell?

A hydrogen atom in the state $2\mathrm{p}_z$ has the density of a dumbbell. But somebody must have prepared it so that its axis is $z$. Take a gas in which all three p states are equally likely. Then the dots of all atoms together make a round cloud (@eq:agm-full). No direction in the gas is special, so no direction can come out.

Can the places without dots be seen in an experiment? For a similar case this was done in 2013 [@stodolna2013]. A laser lifted the electrons of hydrogen atoms in an electric field to a state from which they leaked out slowly. An electric lens threw them onto a screen, one after the other. After many electrons the screen showed bright and dark rings. The dark rings are the nodes of the wave function in the atom, enlarged until the eye could see them.

::: check chk:hyd-orbitals
1. Draw the cut of a 3p state with $m_l = 0$. How many circles and how many lines without $\psi$ does it have?
2. A book shows two balls of different size and writes "1s" and "2s" under them. Which difference between the two states is missing?
3. Somebody says that the electron in $2\mathrm{p}_z$ must fly through the plane $z = 0$ to get from one half to the other. What do you answer?
:::
