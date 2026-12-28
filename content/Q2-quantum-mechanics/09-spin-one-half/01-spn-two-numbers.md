---
title: Two beams, two numbers
---

Send silver atoms through a magnet whose field gets stronger along $z$. You get two beams and nothing in between (@sec:stg-experiment). Turn the magnet to any other direction. Again you get two beams. This is the simplest thing in the world that has a direction, and Chapter 5 has prepared all the tools for it. We only have to translate.

## The column that was left over

In Chapter 7 three commutators gave a whole list of ladders (@thm:agm-values). For $l = \frac12$ the ladder has two rungs, at $+\frac12\hbar$ and $-\frac12\hbar$. No motion in space can use it, because its functions break (@eq:agm-half-step). The electron uses it all the same. Its angular momentum does not come from a motion. It belongs to the electron, as its mass and its charge do.

You cannot speed it up or slow it down. The square of the length is
$$ S^2 = \tfrac12\bigl(\tfrac12 + 1\bigr)\hbar^2 = \tfrac34\hbar^2 $$ {#eq:spn-length}
for every electron at every time. A ball that turns about itself can turn faster or slower. A spin can only change its direction. Protons and neutrons have the spin one half too. A silver atom has it from its last electron, and we forget the tiny magnet of its nucleus.

## One state, two amplitudes

Call an atom that gives $+\frac12\hbar$ along $z$ for sure $\lvert{+z}\rangle$, and one that gives $-\frac12\hbar$ for sure $\lvert{-z}\rangle$. The two exclude each other, and there is no third result. So they are a basis, and each state is a sum of them:
$$ \lvert\psi\rangle = a\,\lvert{+z}\rangle + b\,\lvert{-z}\rangle , \qquad |a|^2 + |b|^2 = 1 . $$ {#eq:spn-state}
A magnet along $z$ sends the atom up with the probability $|a|^2$ and down with $|b|^2$. A list of two complex numbers that describes a spin one half is called a **spinor**. We write it as a column, or in a line as $(a, b)$.

This is the state of a photon in new clothes. There the two answers were "horizontal" and "vertical" (@eq:brk-ket). So everything that you know about photons holds here as well: the bracket, the Born rule, the projection. Only one thing is different. In space, the opposite of "horizontal" is a direction at $90°$. The opposite of "up" is "down", and it lies at $180°$. We will meet this factor of two again and again.

## The lists for the other directions

Which list belongs to an atom from the beam $+x$? It gives a sure answer in a magnet along $x$. In a magnet along $z$ it goes up or down with the probability $\frac12$ each (@sec:stg-filters). So both numbers have the size $1/\sqrt2$, and only their phases are open. A common phase cannot be seen. The angle between the two hands can, and we must choose where to start counting it. We choose equal phases for $+x$. The state for $-x$ must be orthogonal to it, so there the second number has the opposite sign:
$$ \lvert{+x}\rangle = \frac{1}{\sqrt2}\bigl(\lvert{+z}\rangle + \lvert{-z}\rangle\bigr) , \qquad \lvert{-x}\rangle = \frac{1}{\sqrt2}\bigl(\lvert{+z}\rangle - \lvert{-z}\rangle\bigr) . $$ {#eq:spn-x}

Now comes the third direction. An atom from the beam $+y$ must give an open answer along $z$ and also along $x$.

::: derivation der:spn-y (A state that is open along $z$ and along $x$)
*Along $z$.* As before both sizes are $1/\sqrt2$. Take the first number real and positive. Then the second one is $e^{i\phi}/\sqrt2$ with an angle $\phi$ that we do not know yet.

*Along $x$.* The bracket with $\lvert{+x}\rangle$ is $\frac12(1 + e^{i\phi})$. The square of its size must be $\frac12$. It is
$$ \tfrac14\,(1 + e^{-i\phi})(1 + e^{i\phi}) = \tfrac14\,(2 + 2\cos\phi) = \tfrac12\,(1 + \cos\phi) . $$
So $\cos\phi = 0$. There are two solutions, $\phi = 90°$ and $\phi = -90°$, and then $e^{i\phi}$ is $i$ or $-i$.
:::

One solution belongs to $+y$ and the other one to $-y$:
$$ \lvert{+y}\rangle = \frac{1}{\sqrt2}\bigl(\lvert{+z}\rangle + i\,\lvert{-z}\rangle\bigr) , \qquad \lvert{-y}\rangle = \frac{1}{\sqrt2}\bigl(\lvert{+z}\rangle - i\,\lvert{-z}\rangle\bigr) . $$ {#eq:spn-y}
The three conditions do not tell which is which. Section 2 shows that this choice fits the usual sense of $x$, $y$ and $z$.

Look at what has happened. With real numbers only there is room for $z$ and for $x$, and then for nothing more. Space has a third direction, and a magnet along $y$ is as good as the others. So the amplitudes of a spin must be complex. The $i$ is no trick of calculation here. It makes room for one direction of space. @fig:spn-six shows all six states as pairs of hands.

::: figure fig:spn-six {fig=q2-09-six width=1}
The six states of the three axes. The left clock shows the component along $\lvert{+z}\rangle$ and the right clock the one along $\lvert{-z}\rangle$. A phase of zero points to the right. Without its hand a clock has the amplitude zero.
:::

## What the two numbers know

Two numbers are enough for every magnet, however it is turned. The sizes tell the chances along $z$. The angle between the hands tells the chances across.

::: example ex:spn-list (Three questions to one list)
A spin has the list $(0.8, 0.6i)$. What do magnets along $z$, $x$ and $y$ show?

*Along $z$.* The probability of $+\frac12\hbar$ is $0.8^2 = 0.64$, and the other one is 0.36.

*Along $x$.* The bracket with $\lvert{+x}\rangle$ is $(0.8 + 0.6i)/\sqrt2$. The square of its size is $(0.64 + 0.36)/2 = 0.50$. The answer is open.

*Along $y$.* The bra of $\lvert{+y}\rangle$ has the entries $(1, -i)/\sqrt2$, with the star. So the bracket is $(0.8 - i \cdot 0.6i)/\sqrt2 = 1.4/\sqrt2 = 0.990$. The probability is 0.98.

*Read it.* The spin points nearly along $+y$, and a little upwards. This guess is good, and Section 3 makes it exact.
:::

::: figure fig:spn-three-magnets {fig=q2-09-three-magnets width=1}
The spin of @ex:spn-list in three magnets. In each pair the left bar is the probability of $+\frac12\hbar$ and the right bar the one of $-\frac12\hbar$. One list of two numbers fixes all six bars.
:::

How many real numbers are in the list? Two complex numbers have four real parts. The length 1 fixes one of them, and the common phase does not count. So two are left. A direction in space needs two numbers as well, for example a height above the horizon and a compass angle. That is a hint, and it is worth following.

Is something missing in the list? An atom from the beam $+z$ gives an open answer along $x$. You may think that the atom has a hidden component along $x$, and that we do not know it. But no list gives sure answers along $x$ and $z$ together. A sure answer along $x$ needs two numbers of the same size, and a sure answer along $z$ needs a zero. By the rules of Chapter 5 the list is the whole description. Could something hidden stand behind it all the same? Volume Q5 shows how experiments with pairs of particles test this.

::: check chk:spn-two-numbers
1. A spin has the list $(1, -1)/\sqrt2$. What does a magnet along $x$ show? What does a magnet along $z$ show?
2. Which of these lists describe the same state: $(1, i)/\sqrt2$, $(i, -1)/\sqrt2$, $(1, -i)/\sqrt2$?
3. A photon in the state $\lvert\mathrm{H}\rangle$ and a photon in the state $\lvert\mathrm{V}\rangle$ stand at $90°$. Which angle lies between two spin states that exclude each other?
:::
