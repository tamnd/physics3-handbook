---
title: The proof for any two quantities
---

A commutator that is not zero forbids a common basis. But how much does it forbid? If $A$ is nearly sharp, how wide must $B$ be? Howard Robertson answered this in 1929, on two pages [@robertson1929]. His proof uses one picture that you know, the shadow of an arrow. We go through it in five steps, and we look at each one before we take the next.

## A spread is a length

Take a photon with the direction $20°$ and the crystal at $0°$. The operator $\hat{A}$ changes the sign of the second component. So $\hat{A}\,\lvert\psi\rangle$ is an arrow at $-20°$, @fig:cmt-spread (a). Split it into two parts, one along the old arrow and one across it. The part along $\lvert\psi\rangle$ is its shadow, $\langle\psi\rvert\,\hat{A}\,\lvert\psi\rangle$, and this is the mean value. For our photon it is $\cos 40° = 0.77$.

And the part across? If the state gave a sure result, $\hat{A}$ would only stretch the arrow, and there would be no part across. So this part must have to do with the spread. Call it $\lvert f\rangle$:
$$ \lvert f\rangle = \bigl(\hat{A} - \langle A\rangle\bigr)\,\lvert\psi\rangle . $$ {#eq:cmt-rest}

::: derivation der:cmt-length (Step 1: the spread is the length of the part across)
The square of the length of $\lvert f\rangle$ is $\langle f\vert f\rangle$. $\hat{A}$ is Hermitian and $\langle A\rangle$ is a real number. So by @eq:brk-hermitian-bracket the bracket can move from the bra to the ket:
$$ \langle f\vert f\rangle = \langle\psi\rvert\,\bigl(\hat{A} - \langle A\rangle\bigr)^2\,\lvert\psi\rangle . $$
This is the mean value of $(A - \langle A\rangle)^2$. Take the distance of each result from the mean, square it, and average: this is the square of the spread, as in @eq:wfn-spread. So $\langle f\vert f\rangle = (\Delta A)^2$.
:::

So an operator does two things to a state. It gives the mean value along the arrow, and the spread across it:
$$ \hat{A}\,\lvert\psi\rangle = \langle A\rangle\,\lvert\psi\rangle + \lvert f\rangle , \qquad \text{the length of } \lvert f\rangle \text{ is } \Delta A . $$ {#eq:cmt-split}
For the photon the part across has the length $\sin 40° = 0.64$. Check it with the results themselves. They are $+1$ and $-1$, so the mean of the squares is 1, and $\Delta A = \sqrt{1 - 0.77^2} = 0.64$.

::: figure fig:cmt-spread {fig=q2-06-spread width=1}
Mean and spread in one picture. (a) The state $\lvert\psi\rangle$ of a photon at $20°$, and the arrow that the crystal at $0°$ makes of it. The part along $\lvert\psi\rangle$ is the mean value, and the part across is the spread. (b) Step 2: the shadow of one arrow on another is never longer than the arrow. It has the same length only if both lie on one line.
:::

## Two arrows

Now take a second quantity $B$. It has such an arrow as well, $\lvert g\rangle = (\hat{B} - \langle B\rangle)\,\lvert\psi\rangle$, with the length $\Delta B$. We have to compare the product of two lengths with something, and @fig:cmt-spread (b) shows with what.

*Step 2: a shadow is not longer than its arrow.* In @der:brk-cauchy we saw that no bracket of two states of length 1 is larger than 1. Our two arrows have the lengths $\Delta A$ and $\Delta B$ instead, and the lengths go in front as factors. So
$$ \Delta A\;\Delta B \ge \bigl|\langle f\vert g\rangle\bigr| . $$ {#eq:cmt-schwarz}
This is the inequality of Cauchy and Schwarz (math3:A1, Chapter 10). It is an equality if $\lvert f\rangle$ and $\lvert g\rangle$ lie on one line, which means that one is a number times the other.

*Step 3: a complex number is not smaller than its imaginary part.* Write $z$ for $\langle f\vert g\rangle$. Draw $z$ in the plane of the complex numbers. $|z|$ is the long side of a triangle with a right angle, and the imaginary part is a short side. Subtract the star, and only the imaginary part is left, twice, with an $i$:
$$ |z| \ge |\operatorname{Im} z| = \tfrac12\,\bigl|z - z^*\bigr| . $$ {#eq:cmt-imaginary}

::: derivation der:cmt-robertson (Step 4: the difference is the commutator)
Write out $z$ with the two brackets. Again the first one moves over to the ket:
$$ z = \langle\psi\rvert\,\bigl(\hat{A} - \langle A\rangle\bigr)\bigl(\hat{B} - \langle B\rangle\bigr)\,\lvert\psi\rangle . $$
Multiply out. The first term is the mean of $\hat{A}\hat{B}$. The two mixed terms are $-\langle A\rangle\langle B\rangle$ each, and the last term is $+\langle A\rangle\langle B\rangle$. Together
$$ z = \langle\hat{A}\hat{B}\rangle - \langle A\rangle\langle B\rangle . $$
By @eq:brk-swap the star of $z$ is $\langle g\vert f\rangle$, the same with $A$ and $B$ exchanged. So $z^* = \langle\hat{B}\hat{A}\rangle - \langle A\rangle\langle B\rangle$. In the difference the product of the means drops out:
$$ z - z^* = \langle\hat{A}\hat{B} - \hat{B}\hat{A}\rangle = \bigl\langle[\hat{A}, \hat{B}]\bigr\rangle . $$
:::

*Step 5: put it together.* Read the steps from the top to the bottom, @fig:cmt-proof, and you have the result.

::: theorem thm:cmt-robertson (The uncertainty relation for two observables) {lean="none: Physlib has the relation with variance and covariance; the box for this handbook is not written yet"}
Prepare many copies of a system in one state $\lvert\psi\rangle$. Measure $A$ on some of them and $B$ on the others. The spreads of the two lists of results satisfy
$$ \Delta A\;\Delta B \ge \tfrac12\,\Bigl|\bigl\langle[\hat{A}, \hat{B}]\bigr\rangle\Bigr| . $$ {#eq:cmt-robertson}
:::

For the place and the momentum the commutator is $i\hbar$. Its mean value is $i\hbar$ in every state, and the right side is $\hbar/2$. @eq:wpk-heisenberg is back. This time we did not use any waves, and no Fourier transform. The whole relation comes from $[\hat{x}, \hat{p}] = i\hbar$ and from the fact that a shadow is not longer than its arrow.

::: figure fig:cmt-proof {fig=q2-06-proof width=1}
The proof as a ladder. Each line is not larger than the one above it. The numbers at the right are two examples. The photon has the components $(0.866, 0.5\,e^{i\varphi})$ with $\varphi = 60°$, and $A$ and $B$ are the crystals at $0°$ and $45°$. The box is in its lowest state, with $x$ and $p$, and its numbers are in units of $\hbar$.
:::

The two columns of numbers in @fig:cmt-proof show where a state loses something. The state of the box loses at step 2. Its arrows $\lvert f\rangle$ and $\lvert g\rangle$ do not lie on one line. The photon loses at step 3, because its $z$ has a real part. If you want a state that reaches the limit, you must avoid both losses. We come back to this.

## How close do real states come?

The proof tells us that no state has a product below $\hbar/2$. It does not say how far above it an ordinary state is.

::: example ex:cmt-box-product (The states of a box)
Find $\Delta x\,\Delta p$ for the state number $n$ of a box of the width $a$.

*Place.* @ex:wfn-box-mean has $\Delta x$ for $n = 1$. For any $n$ the same integrals give
$$ \Delta x = a\sqrt{\frac{1}{12} - \frac{1}{2n^2\pi^2}} . $$

*Momentum.* The particle goes to the right and to the left with equal chances, so $\langle p\rangle = 0$. All its energy is kinetic, $\langle p^2\rangle = 2mE_n$. With $E_n = n^2\pi^2\hbar^2/(2ma^2)$ this gives $\Delta p = n\pi\hbar/a$.

*Product.* The width $a$ cancels:
$$ \Delta x\,\Delta p = \hbar\,\sqrt{\frac{n^2\pi^2}{12} - \frac12} . $$ {#eq:cmt-box}
For $n = 1$ this is $0.568\,\hbar$, only 14 % above the limit. For $n = 2$ it is $1.67\,\hbar$, and for $n = 3$ it is $2.63\,\hbar$. For a large $n$ it grows like $0.91\,n\hbar$.
:::

@fig:cmt-eight shows eight states. The Gaussian is at the limit, as we know from @eq:wfn-gaussian-dp. The other states with one hill come close to it, although their shapes are different. Even a sharp peak costs only 41 % more. A state gets far away when it has nodes, or two separate parts. So $\hbar/2$ is a good estimate for the lowest state of almost anything, and Q1 used it so for the atom.

::: figure fig:cmt-eight {fig=q2-06-eight width=1}
The product of the spreads for eight wave functions, in units of $\hbar$. The dashed line is the limit $\frac12$. The formulas give the shapes without their norm.
:::

## The limit can depend on the state

For place and momentum the right side of @eq:cmt-robertson is a fixed number. This is the exception. In general the commutator is an operator, and its mean value changes from state to state.

Take the two crystals at $0°$ and $45°$ once more. By @eq:cmt-circle the limit is $|\langle C\rangle|$, and $C$ asks in which sense the light turns. Light with a direction does not turn at all. For such a photon $\langle C\rangle = 0$, and the relation only says that $\Delta A\,\Delta B$ is not negative. We knew that before.

Follow the photon with the components $(0.866, 0.5\,e^{i\varphi})$. For $\varphi = 0$ it has the direction $30°$. When $\varphi$ grows, the two parts of the field get out of step, and the light turns more and more. @fig:cmt-photon shows the product of the spreads and the limit. At $\varphi = 0$ the limit is zero and the product is not. At $\varphi = 90°$ they are equal.

::: figure fig:cmt-photon {fig=q2-06-photon width=0.85}
The two sides of the uncertainty relation for the crystals at $0°$ and $45°$. The photon has the components $(0.866, 0.5\,e^{i\varphi})$. The solid curve is the product $\Delta A\,\Delta B$, and the dashed one is the limit $\frac12|\langle[\hat{A}, \hat{B}]\rangle|$.
:::

And what about a photon with the direction $0°$? Its $\Delta A$ is zero, so the product is zero. But $\Delta B = 1$, as large as it can be. A product of zero does not mean that both quantities are sharp. It may mean that one is sharp, and the relation says nothing about the other one. For such pairs it is better to look at the sum of the squares, and @exr:cmt-sum-of-squares does this.

## What the relation says, and what it does not

The proof has not used any instrument. There is no light that kicks the particle, and no hand that shakes. Only one state is in it, and two operators. So $\Delta A$ and $\Delta B$ are properties of the state. They are the scatter in two long lists of results, each from fresh copies of the system. The relation does not forbid you to measure one place with the smallest error you like. It says that no way to prepare the copies makes both lists narrow.

What a measurement of $A$ does to the later results of $B$ is another question. It has its own relations, and they are younger. @thm:cmt-robertson is about the state and not about them.

::: check chk:cmt-robertson
1. A photon has the state $\lvert\mathrm{C}_+\rangle$. Find $\Delta A$ and $\Delta B$ for the crystals at $0°$ and $45°$, and compare the product with the limit.
2. In which step of the proof do we use that $\hat{A}$ and $\hat{B}$ are Hermitian?
3. Two quantities have $[\hat{A}, \hat{B}] = 0$. What does the relation say? Do both have to be sharp?
:::
