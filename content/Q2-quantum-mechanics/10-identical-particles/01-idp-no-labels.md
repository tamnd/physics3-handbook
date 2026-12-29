---
title: No labels
---

Two electrons come together, one from the left and one from the right. A moment later one flies up and the other one down. Which of them came from the left? With two billiard balls you could tell. With two electrons you cannot, and this has nothing to do with bad eyes. This section shows how much follows when a question has no answer.

## Two balls and two electrons

Take two white billiard balls, as alike as a factory can make them. There are two ways to keep them apart. You can paint a small dot on one of them. Or you leave them as they are and film them. Each ball has a path, and you follow it from picture to picture, @fig:idp-balls (a). The path does the work of a name.

With electrons both ways fail. There is no place for a dot. All electrons have the same mass, the same charge and the same size of the spin. No experiment has ever found another property in which two of them could differ. If you could mark an electron, it would be a new kind of particle. And there is no film. An electron has no path that you could follow, it has a wave. When two electrons come close, their waves overlap, @fig:idp-balls (b). Behind the meeting you find one electron at the top and one at the bottom. Nothing in the world has kept the record of who is who.

::: figure fig:idp-balls {fig=q2-10-balls width=1}
(a) Two balls meet. Each has a path, so you know at the end which one came from the left. (b) Two electrons meet. In the shaded region you may find either of them, and no path leads through it.
:::

Particles that agree in all their fixed properties are called **identical particles**. A fixed property is one that you cannot change without making another kind of particle, such as the mass or the charge. The place, the speed and the direction of the spin are not fixed. They belong to the state. All electrons are identical, the ones in your finger and the ones in a star. So are all protons, and so are all neutrons. Whole atoms can be identical too. Any two atoms of helium 4 are identical particles. If one of them is in a higher level, this belongs to its state.

## One function for two

How do we describe two electrons? One electron on a line has a wave function $\psi(x)$. For two electrons we need a function of two places, $\psi(x_1, x_2)$. The square $|\psi(x_1, x_2)|^2$ is the probability density for finding the first electron at $x_1$ and the second one at $x_2$. It is one function for the pair. You have seen this with two spins, where four amplitudes belonged to the pair and not to its members (@sec:spn-two-spins).

It helps to draw a plane with $x_1$ to the right and $x_2$ upwards, @fig:idp-plane-points. A point of this plane is not a place in the room. It stands for an arrangement of both electrons. The point P says: the first one is at 0.2 and the second one at 0.7. The point P′ says it the other way round. The two points are mirror images, and the mirror is the line $x_1 = x_2$.

::: figure fig:idp-plane-points {fig=q2-10-plane-points width=1}
(a) Two arrangements of two particles on a line of length $L$. (b) The same two arrangements as points of the plane. A swap of the particles is a reflection in the dashed line. On this line both particles are at the same place.
:::

But for two electrons P and P′ are the same arrangement. There is an electron at 0.2 and an electron at 0.7, and nothing more can be said. The numbers 1 and 2 are only names that we use to write the function down. So the function must not care about them. How strong is this demand?

::: derivation der:idp-sign (Swap twice)
*Once.* Swap the two numbers. The new function has the value $\psi(x_2, x_1)$ where the old one had $\psi(x_1, x_2)$. It must describe the same state. Two functions describe the same state if they differ only by a common factor. So there is a number $c$ with
$$ \psi(x_2, x_1) = c\,\psi(x_1, x_2) \quad \text{for all } x_1 \text{ and } x_2 . $$

*Twice.* The rule holds for all places, so it also holds with the two places exchanged: $\psi(x_1, x_2) = c\,\psi(x_2, x_1)$. Put the first line into it:
$$ \psi(x_1, x_2) = c^2\,\psi(x_1, x_2) . $$

*The factor.* The function is not zero everywhere, so $c^2 = 1$. Only two numbers have the square 1.
:::

So every state of two identical particles has a sign:
$$ \psi(x_2, x_1) = +\psi(x_1, x_2) \qquad \text{or} \qquad \psi(x_2, x_1) = -\psi(x_1, x_2) . $$ {#eq:idp-sign}
In the first case the function is symmetric, and in the second case it is antisymmetric. The square is the same at P and at P′ in both cases, as it should be. A minus sign seems to be a small thing, because the density does not show it. But it cannot be removed, and you will see that the whole of chemistry hangs on it.

One thing has to be added. Electrons have a spin, and the spin belongs to what an electron brings along. A swap exchanges everything: the places and the spins. As long as both spins point the same way, you see only the places change, and @eq:idp-sign is complete. We stay with this case until we come to the Pauli principle.

::: example ex:idp-product (A state that knows too much)
Two electrons with the same spin are in a box from 0 to $L$. A friend proposes the state $\psi(x_1, x_2) = \psi_1(x_1)\,\psi_2(x_2)$, with the two lowest states of the box. Is it allowed?

*Test.* Take the two mirror points with $x_1 = \frac14L$, $x_2 = \frac12L$ and with the places exchanged. The states are $\psi_1 = \sqrt{2/L}\,\sin(\pi x/L)$ and $\psi_2 = \sqrt{2/L}\,\sin(2\pi x/L)$.

*First point.* In the middle of the box $\psi_2$ has its node. So $\psi(\frac14L, \frac12L) = 0$.

*Second point.* Here $\psi_1(\frac12L) = \sqrt{2/L}$ and $\psi_2(\frac14L) = \sqrt{2/L}$. The product is $2/L$, and the density is $4/L^2$.

*Read it.* At one point the density is zero, and at its mirror image it is as large as it can be. No factor $c$ makes one out of the other. The state is not allowed. It says that electron 1 is in the lowest state and electron 2 in the next one, and this is a label.
:::

## The sign stays

Can a pair change its sign in the course of time? The Hamiltonian of the pair contains two kinetic energies, the forces from outside, and the force between the two. Electrons with the same charge and the same mass enter it in the same way. So nothing changes in $\hat{H}$ when you swap the numbers. Do something to a system, and its law stays the same: then you have a conserved quantity (@sec:cmt-conserved). Here it is the sign. A pair that is antisymmetric today was antisymmetric yesterday and will be so tomorrow, whatever fields you switch on.

So the sign is not a property that you can prepare, like a momentum or the direction of a spin. It belongs to the kind of particle. Every pair of electrons that has ever been looked at has the minus sign. No pair of electrons with the plus sign has been found. For photons it is the other way round. The next section shows what the two signs do.

::: check chk:idp-no-labels
1. Three functions of $x_1$ and $x_2$ contain the factor $e^{-(x_1^2 + x_2^2)/w^2}$. In front of it stands (a) $x_1 - x_2$, (b) $x_1$, (c) $x_1x_2$. Which of them can be states of two identical particles, and with which sign?
2. Two electrons in a magnet have opposite spins, one up and one down. Are they still identical particles?
3. A hydrogen atom consists of two particles. Must its state have a sign when you swap them?
:::
