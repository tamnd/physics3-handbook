---
title: How much of one state is in another
---

Every experiment with a film asks one question: how much of the state that the film lets through is in the state that arrives? For two arrows the shadow gives the answer. This section finds the shadow for all states, also for those that you cannot draw. The result is one short sign, and behind it stands every probability of quantum mechanics.

## The shadow of an arrow

Two arrows of length 1 have the components $(u_1, u_2)$ and $(v_1, v_2)$. Their scalar product $u_1v_1 + u_2v_2$ is the cosine of the angle between them. This is the length of the shadow that one throws on the other, @fig:brk-shadow. For a photon at $\alpha$ and a film at $\theta$ it gives
$$ \cos\theta\cos\alpha + \sin\theta\sin\alpha = \cos(\theta - \alpha) , $$
and this is the amplitude to pass. You multiply entry by entry, and you add.

::: figure fig:brk-shadow {fig=q2-05-shadow width=1}
The shadow of one state on another. The photon has the direction $\alpha = 70°$. The film stands at (a) $30°$, (b) $-20°$ and (c) $120°$. The heavy line is the shadow on the axis of the film. In (b) the two are at a right angle, and nothing is left of it. In (c) the shadow is as long as $\cos 50°$.
:::

## Why one list needs a star

Now try the same with a circular state. How much of $\lvert\mathrm{C}_+\rangle$ is in $\lvert\mathrm{C}_+\rangle$ itself? The answer must be 1. But entry by entry we get
$$ \frac{1}{\sqrt2}\cdot\frac{1}{\sqrt2} + \frac{i}{\sqrt2}\cdot\frac{i}{\sqrt2} = \frac12 - \frac12 = 0 . $$
Something is missing. The squares of @eq:brk-one show what it is. $|a|^2$ is $a^*a$ and not $a^2$. So one of the two lists must get stars. For the states $\lvert\phi\rangle$ with the components $(\phi_1, \phi_2)$ and $\lvert\psi\rangle$ with $(\psi_1, \psi_2)$ we define the *inner product*
$$ \langle\phi\vert\psi\rangle = \phi_1^*\,\psi_1 + \phi_2^*\,\psi_2 . $$ {#eq:brk-inner}
With more components the sum has more terms. Dirac cut the sign in the middle. The left half $\langle\phi\rvert$ is called a *bra*, and together the two halves make a bracket. The bra is the list of $\lvert\phi\rangle$ with a star at each entry. We write it as a row and the ket as a column. Then @eq:brk-inner is a row times a column:
$$ \begin{pmatrix} \phi_1^* & \phi_2^* \end{pmatrix} \begin{pmatrix} \psi_1 \\ \psi_2 \end{pmatrix} = \phi_1^*\,\psi_1 + \phi_2^*\,\psi_2 . $$

::: example ex:brk-bra (A bracket with complex entries)
Take $\lvert\psi\rangle$ with the components $(0.6, 0.8i)$, and $\lvert\mathrm{C}_+\rangle$ with $(1, i)/\sqrt2$. The bra of $\lvert\mathrm{C}_+\rangle$ is $(1, -i)/\sqrt2$. So
$$ \langle\mathrm{C}_+\vert\psi\rangle = \frac{0.6 + (-i)(0.8i)}{\sqrt2} = \frac{0.6 + 0.8}{\sqrt2} = 0.990 . $$
If you forget the star, you get $(0.6 - 0.8)/\sqrt2 = -0.141$. This is the bracket with the other circular state, $\lvert\mathrm{C}_-\rangle$. A forgotten star gives a number that looks fine and belongs to another question.
:::

Three facts follow at once from @eq:brk-inner. If you exchange the two states, each product gets its star on the other side:
$$ \langle\phi\vert\psi\rangle = \langle\psi\vert\phi\rangle^* . $$ {#eq:brk-swap}
A state with itself gives $\langle\psi\vert\psi\rangle = 1$, because the length is 1. And if $\langle\phi\vert\psi\rangle = 0$, the two states exclude each other. We say that they are at right angles, or orthogonal. $\lvert\mathrm{H}\rangle$ and $\lvert\mathrm{V}\rangle$ are orthogonal, and here it is a real right angle. $\lvert\mathrm{C}_+\rangle$ and $\lvert\mathrm{C}_-\rangle$ are orthogonal too, although no one can draw an angle between them.

## The rule for every state

A film lets one state pass and stops the state that is orthogonal to it. Many other apparatuses do the same for other states, and one line describes them all. If the system is in the state $\lvert\psi\rangle$, and you test it for the state $\lvert\phi\rangle$, the probability of a "yes" is
$$ P = \bigl|\langle\phi\vert\psi\rangle\bigr|^2 . $$ {#eq:brk-born}
This is the [[born-rule]] in its general form. The old one, for a place, is the case where $\lvert\phi\rangle$ is the state of one cell. $\langle\phi\vert\psi\rangle$ is the amplitude to find $\lvert\phi\rangle$ in $\lvert\psi\rangle$.

Does the result depend on whose films you use? It must not. The next step shows it.

::: derivation der:brk-same (Every basis gives the same bracket)
Write $c$ for $\cos\beta$ and $s$ for $\sin\beta$. By @eq:brk-turn your friend computes
$$ (\phi_1c + \phi_2s)^*\,(\psi_1c + \psi_2s) + (-\phi_1s + \phi_2c)^*\,(-\psi_1s + \psi_2c) . $$
Multiply out. The terms with $\phi_1^*\psi_1$ have $c^2 + s^2 = 1$ in front, and so have the terms with $\phi_2^*\psi_2$. The mixed terms have $cs - sc = 0$. What is left is @eq:brk-inner.
:::

A probability must not be larger than 1. Does @eq:brk-born respect this, for all states?

::: derivation der:brk-cauchy (No bracket is larger than 1)
Take away from $\lvert\psi\rangle$ its shadow on $\lvert\phi\rangle$. With $z = \langle\phi\vert\psi\rangle$ the rest is
$$ \lvert r\rangle = \lvert\psi\rangle - z\,\lvert\phi\rangle . $$
In the bra of the rest the number $z$ gets a star. So
$$ \langle r\vert r\rangle = \langle\psi\vert\psi\rangle - z\,\langle\psi\vert\phi\rangle - z^*\langle\phi\vert\psi\rangle + z^*z\,\langle\phi\vert\phi\rangle . $$
By @eq:brk-swap $\langle\psi\vert\phi\rangle = z^*$. So the four terms are $1 - |z|^2 - |z|^2 + |z|^2 = 1 - |z|^2$. The left side is a sum of squares $|r_1|^2 + |r_2|^2$, and it is never negative. So $|z| \le 1$.
:::

The components are brackets too. Multiply @eq:brk-ket by the bra $\langle\mathrm{H}\rvert$. The first term gives $a$ and the second one gives 0, so $a = \langle\mathrm{H}\vert\psi\rangle$. In the same way $b = \langle\mathrm{V}\vert\psi\rangle$. So every state can be written as
$$ \lvert\psi\rangle = \lvert\mathrm{H}\rangle\langle\mathrm{H}\vert\psi\rangle + \lvert\mathrm{V}\rangle\langle\mathrm{V}\vert\psi\rangle . $$ {#eq:brk-parts}
Read it as a recipe: ask for each basis state how much of it is there, and put it together again.

## Circular light at a film

A photon in the state $\lvert\mathrm{C}_+\rangle$ comes to a film at the angle $\theta$. The bra of the film is $(\cos\theta, \sin\theta)$, and
$$ \langle\theta\vert\mathrm{C}_+\rangle = \frac{\cos\theta + i\sin\theta}{\sqrt2} = \frac{e^{i\theta}}{\sqrt2} . $$
The square of the size is $\frac12$ for every $\theta$. You can turn the film as you like, and half of the photons pass, @fig:brk-circle-film. The angle of the film has gone into the phase of the amplitude, where this experiment cannot see it.

::: figure fig:brk-circle-film {fig=q2-05-circle-film width=0.85}
The probability to pass a film against its angle. The photons are in the state $\lvert 45°\rangle$ (dashed), in the state $(0.6, 0.8i)$ (dotted) and in the circular state $\lvert\mathrm{C}_+\rangle$ (solid).
:::

The light of a lamp does the same. It has no direction, and half of it passes any film. Is it circular light? No. For circular light there is a test that every photon passes, an apparatus that lets only $\lvert\mathrm{C}_+\rangle$ through. (E3 builds it from a film and a thin clear plate.) Of the lamp light this test passes a half, as every other test does. A state is not known from one test. You must ask in several ways.

## Rows of films and wave functions

Take the three films once more. A photon goes from $\lvert\mathrm{H}\rangle$ through the state $\lvert\theta\rangle$ to $\lvert\mathrm{V}\rangle$. Its amplitude is a product of two brackets:
$$ \langle\mathrm{V}\vert\theta\rangle\,\langle\theta\vert\mathrm{H}\rangle = \sin\theta\cos\theta . $$ {#eq:brk-chain}
Read it from right to left, as you read $\hat{a}^\dagger\hat{a}$ in the last chapter. The square is @eq:brk-third. Without the middle film the amplitude is $\langle\mathrm{V}\vert\mathrm{H}\rangle = 0$.

For wave functions the inner product is an old friend. By @eq:brk-grid the entries are $\phi_j\sqrt h$ and $\psi_j\sqrt h$. The two roots give an $h$, and the sum over narrow cells is an integral:
$$ \langle\phi\vert\psi\rangle = \sum_j \phi_j^*\,\psi_j\,h \;\to\; \int\phi^*(x)\,\psi(x)\,\mathrm{d}x . $$ {#eq:brk-integral}
This is the overlap of @eq:sst-overlap. The amplitude of a level is $c_n = \langle\psi_n\vert\Psi\rangle$, the shadow of the state on the axis $n$. @tbl:brk-words puts the three languages side by side.

| | Arrow in a plane | Photon | Wave function |
| --- | --- | --- | --- |
| list | $(v_1, v_2)$ | $(a, b)$ | $\psi_j\sqrt h$, or $\psi(x)$ |
| length 1 | $v_1^2 + v_2^2 = 1$ | $\vert a\vert^2 + \vert b\vert^2 = 1$ | $\int\vert\psi\vert^2\,\mathrm{d}x = 1$ |
| shadow | $u_1v_1 + u_2v_2$ | $\phi_1^*\psi_1 + \phi_2^*\psi_2$ | $\int\phi^*\psi\,\mathrm{d}x$ |
| a second basis | turned axes | turned films, circular states | the states $\psi_n$ of a box |

: One idea in three languages. The bracket $\langle\phi\vert\psi\rangle$ stands for the shadow in all of them. {#tbl:brk-words}

::: check chk:brk-inner-product
1. Find the bra of $\bigl(\lvert\mathrm{H}\rangle + 2i\,\lvert\mathrm{V}\rangle\bigr)/\sqrt5$.
2. A photon in the state $\lvert\mathrm{C}_+\rangle$ passes a film at $20°$ and then meets an apparatus that lets only $\lvert\mathrm{C}_-\rangle$ through. With which probability does it pass both?
3. $\langle\phi\vert\psi\rangle = 0.6i$. What is $\langle\psi\vert\phi\rangle$, and how large is the probability to find $\lvert\phi\rangle$ in $\lvert\psi\rangle$?
:::
