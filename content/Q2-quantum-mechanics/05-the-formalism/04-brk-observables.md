---
title: A quantity is a matrix
---

A film says yes or no. Most instruments say more: a meter shows a number, a scale shows a weight, a spectrum shows an energy. The states and brackets of the last sections contain no such numbers yet. This section puts them in. In the end a whole measurement, with all its possible results and all its chances, fits into a table with four entries.

## An apparatus with two exits

A film has a weak point. The photons that it stops are lost. A crystal of calcite does better. It has a mark on its face, and it splits a beam into two. A photon with its direction along the mark leaves through the upper exit. One with its direction across the mark leaves through the lower exit. E3 explains how the crystal does it. For us only the result counts: no photon is lost, and each one takes one of two exits.

Put a detector behind each exit, @fig:brk-crystal. When the upper one clicks, write down $+1$. When the lower one clicks, write down $-1$. Now we have a quantity, call it $A$, that can be measured on every photon and has two possible values. The numbers are our choice. With a meter for energies nature would choose them.

::: figure fig:brk-crystal {fig=q2-05-crystal width=1}
A quantity with two values. (a) A calcite crystal sends each photon to one of two detectors. The mark on its face stands at the angle $\theta$. (b) The results for thirty photons with $P_+ = 0.8$, simulated. Their mean is near 0.6, although no single result is 0.6.
:::

Let the mark stand at $0°$. A photon in the state $a\,\lvert\mathrm{H}\rangle + b\,\lvert\mathrm{V}\rangle$ gives $+1$ with the probability $|a|^2$ and $-1$ with $|b|^2$. So the mean of many results is
$$ \langle A\rangle = (+1)\,|a|^2 + (-1)\,|b|^2 . $$ {#eq:brk-two-values}
For a photon with the direction $\alpha$ this is $\cos^2\alpha - \sin^2\alpha = \cos 2\alpha$, the curve in @fig:brk-mean.

::: figure fig:brk-mean {fig=q2-05-mean width=0.85}
The mean value of the crystal at $0°$ for photons with the direction $\alpha$. The curve is $\cos 2\alpha$. Each dot is the mean of 100 results that are $+1$ or $-1$, simulated. The scatter is smallest where the result is sure.
:::

## The numbers move into a table

A *matrix* is a table of numbers that makes a new list from a list. Each row gives one new entry: multiply the row by the column, entry by entry, and add. For example
$$ \begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix} \begin{pmatrix} 1 \\ 2 \end{pmatrix} = \begin{pmatrix} 2\cdot1 + 1\cdot2 \\ 0\cdot1 + 3\cdot2 \end{pmatrix} = \begin{pmatrix} 4 \\ 6 \end{pmatrix} . $$
Now look at the mean value again. It can be written with a matrix that holds the two results:
$$ \langle A\rangle = \begin{pmatrix} a^* & b^* \end{pmatrix} \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} \begin{pmatrix} a \\ b \end{pmatrix} . $$
The matrix turns the column into $(a, -b)$, and the row makes $a^*a - b^*b$ of it. In the language of kets the matrix is an operator $\hat{A}$. It takes a ket and gives another ket. Here it does this:
$$ \hat{A}\,\lvert\mathrm{H}\rangle = \lvert\mathrm{H}\rangle , \qquad \hat{A}\,\lvert\mathrm{V}\rangle = -\lvert\mathrm{V}\rangle . $$
So the mean value is a bra, an operator and a ket:
$$ \langle A\rangle = \langle\psi\rvert\,\hat{A}\,\lvert\psi\rangle . $$ {#eq:brk-mean}
You have met this form before, in the mean momentum of @eq:wfn-mean-p-operator. There the operator was $-i\hbar\,\partial/\partial x$, and the row times the column was an integral.

A quantity that can be measured is called an **observable**. Its operator is a storage place for the answers. It knows the possible values, and it knows for each value the state that gives it for sure.

How do you find the matrix of an operator? Let it act on the first basis ket, and write the components of the result into the first column. The second basis ket gives the second column. With the numbers 1 and 2 for the basis kets, the entry in row $j$ and column $k$ is
$$ A_{jk} = \langle j\rvert\,\hat{A}\,\lvert k\rangle . $$ {#eq:brk-elements}
It is called a *matrix element*.

## Turn the crystal

Now turn the crystal, so that its mark stands at $\theta$. The quantity has changed. It gives $+1$ for sure in the state $\lvert\theta\rangle$, and $-1$ in $\lvert\theta + 90°\rangle$. In a basis along the mark its matrix is the old one. In our basis it is another one.

::: derivation der:brk-crystal (The matrix of a turned crystal)
In @der:brk-turn we have written $\lvert\mathrm{H}\rangle$ with the kets of a turned basis. With $\theta$ for $\beta$ it is $\cos\theta\,\lvert\theta\rangle - \sin\theta\,\lvert\theta + 90°\rangle$. The operator leaves the first ket as it is and changes the sign of the second one:
$$ \hat{A}\,\lvert\mathrm{H}\rangle = \cos\theta\,\lvert\theta\rangle + \sin\theta\,\lvert\theta + 90°\rangle . $$
Go back to our basis with @eq:brk-alpha. Along $\lvert\mathrm{H}\rangle$ this has the component $\cos^2\theta - \sin^2\theta = \cos 2\theta$, and along $\lvert\mathrm{V}\rangle$ it has $2\sin\theta\cos\theta = \sin 2\theta$. This is the first column.

In the same way $\hat{A}\,\lvert\mathrm{V}\rangle = \sin\theta\,\lvert\theta\rangle - \cos\theta\,\lvert\theta + 90°\rangle$ has the components $\sin 2\theta$ and $-\cos 2\theta$. This is the second column.
:::

So the matrix of the turned crystal is
$$ \begin{pmatrix} \cos 2\theta & \sin 2\theta \\ \sin 2\theta & -\cos 2\theta \end{pmatrix} . $$ {#eq:brk-crystal}
Test it with a photon in the state $\lvert\mathrm{H}\rangle$. @eq:brk-mean picks the entry at the upper left, $\cos 2\theta$. And this is right, because the angle between the photon and the mark is $\theta$.

## The values inside a matrix

Often the way goes in the other direction. Someone gives you a matrix, and you want to know what the instrument can show. Which states give a sure result?

Look at what the operator does to a state that gives the value $\lambda$ for sure. For the crystal it multiplies the state by the result, by $+1$ or by $-1$. So we look for states with
$$ \hat{A}\,\lvert\psi\rangle = \lambda\,\lvert\psi\rangle . $$ {#eq:brk-eigen}
A number $\lambda$ for which this has a solution is an *eigenvalue* of the operator, and the state is an *eigenvector*. The zero ket does not count. @fig:brk-ellipse shows what is special about it. A matrix turns most arrows to another direction. Along a few directions it only stretches them.

::: figure fig:brk-ellipse {fig=q2-05-ellipse width=1}
What a matrix does to arrows. (a) Eight arrows of length 1. (b) The same arrows after the matrix with the rows $(1, 0.5)$ and $(0.5, 1)$. The circle has become an ellipse. The two heavy arrows have kept their lines. One has grown to 1.5 and the other has shrunk to 0.5, and these are the eigenvalues.
:::

For a matrix with two rows you find the eigenvalues by hand. With the components $(a, b)$, @eq:brk-eigen says
$$ (A_{11} - \lambda)\,a + A_{12}\,b = 0 , \qquad A_{21}\,a + (A_{22} - \lambda)\,b = 0 . $$
Each line fixes the ratio of $a$ to $b$. The two lines must give the same ratio, otherwise only $a = b = 0$ is left. Multiply the first line by $A_{22} - \lambda$ and the second one by $A_{12}$, and subtract. The terms with $b$ go away, and what stands in front of $a$ must be zero:
$$ (A_{11} - \lambda)(A_{22} - \lambda) - A_{12}\,A_{21} = 0 . $$ {#eq:brk-det}
The left side is called the determinant of the table: one diagonal product less the other one. It is a quadratic equation for $\lambda$, so there are two eigenvalues.

::: example ex:brk-eigen (What can this instrument show?)
An instrument for photons has the matrix with the rows $(0.6, 0.8)$ and $(0.8, -0.6)$. Find its values, and the chances for a photon in the state $\lvert\mathrm{H}\rangle$.

*Values.* $(0.6 - \lambda)(-0.6 - \lambda) - 0.64 = \lambda^2 - 0.36 - 0.64 = 0$. So $\lambda = +1$ or $\lambda = -1$.

*States.* For $\lambda = +1$ the first line says $-0.4a + 0.8b = 0$, so $a = 2b$. With the length 1 the state is $(2, 1)/\sqrt5 = (0.894, 0.447)$. For $\lambda = -1$ it says $1.6a + 0.8b = 0$, and the state is $(-1, 2)/\sqrt5$. The two states are at a right angle.

*Chances.* The bracket of the first state with $\lvert\mathrm{H}\rangle$ is 0.894, so $+1$ comes with the probability 0.8, and $-1$ with 0.2. The mean is $0.8 - 0.2 = 0.6$. The entry at the upper left says the same.

The instrument is our crystal. The state $(0.894, 0.447)$ has the direction $26.6°$. With this $\theta$, @eq:brk-crystal gives $\cos 2\theta = 0.6$.
:::

You have solved @eq:brk-eigen many times already. The Schrödinger equation of a stationary state is $\hat{H}\psi = E\psi$. The levels of the box and of the spring are the eigenvalues of the energy, and the stationary states are its eigenvectors. In @sec:sst-matrix a computer found them from a matrix, now you know why this is allowed.

Here is the rule in general. A measurement of $A$ gives one of the eigenvalues $a_n$ of $\hat{A}$. For a state $\lvert\psi\rangle$, and with $\lvert a_n\rangle$ for the eigenvector that belongs to $a_n$, the probability of $a_n$ is
$$ P(a_n) = \bigl|\langle a_n\vert\psi\rangle\bigr|^2 . $$ {#eq:brk-prob}
@eq:brk-mean follows from it.

::: derivation der:brk-mean (The mean from the eigenvalues)
Let the eigenvectors be a basis. As in @eq:brk-parts, $\lvert\psi\rangle$ is the sum of all $\lvert a_n\rangle\,\langle a_n\vert\psi\rangle$. The operator multiplies each eigenvector by its eigenvalue:
$$ \hat{A}\,\lvert\psi\rangle = \sum_n a_n\,\lvert a_n\rangle\,\langle a_n\vert\psi\rangle . $$
Now multiply by the bra $\langle\psi\rvert$. In front of each term $\langle\psi\vert a_n\rangle$ appears, the star of $\langle a_n\vert\psi\rangle$. So
$$ \langle\psi\rvert\,\hat{A}\,\lvert\psi\rangle = \sum_n a_n\,\bigl|\langle a_n\vert\psi\rangle\bigr|^2 = \sum_n a_n\,P(a_n) . $$
This is each value times its probability, the mean.
:::

## Which tables are allowed

Not every table with four entries describes an instrument. A meter shows real numbers. And two different results exclude each other, so their states must be orthogonal. There is a simple property that guarantees both. Mirror the table at its diagonal and put a star at each entry. If the table is the same as before, it is called *Hermitian*:
$$ A_{jk} = A_{kj}^* . $$ {#eq:brk-hermitian}
On the diagonal the entries are then real. The table in @ex:brk-eigen has this property, and @eq:brk-crystal has it for every angle.

In a bracket the property means that you may exchange the two states if you add a star. Write out $\langle\phi\rvert\,\hat{A}\,\lvert\psi\rangle$ as the sum of all $\phi_j^*A_{jk}\psi_k$. The star of it is the sum of all $\phi_jA_{jk}^*\psi_k^* = \psi_k^*A_{kj}\phi_j$. So
$$ \langle\phi\rvert\,\hat{A}\,\lvert\psi\rangle^* = \langle\psi\rvert\,\hat{A}\,\lvert\phi\rangle . $$ {#eq:brk-hermitian-bracket}

::: derivation der:brk-real (The eigenvalues are real)
Let $\hat{A}\,\lvert\lambda\rangle = \lambda\,\lvert\lambda\rangle$, and let $\lvert\lambda\rangle$ have the length 1. Multiply by the bra $\langle\lambda\rvert$:
$$ \langle\lambda\rvert\,\hat{A}\,\lvert\lambda\rangle = \lambda\,\langle\lambda\vert\lambda\rangle = \lambda . $$
Take the star of both sides. By @eq:brk-hermitian-bracket the left side does not change when both states are the same. So the right side does not change either: $\lambda^* = \lambda$, and $\lambda$ is real.
:::

::: derivation der:brk-orthogonal (The eigenvectors stand at right angles)
Let $\lvert\lambda\rangle$ and $\lvert\mu\rangle$ be eigenvectors with different eigenvalues $\lambda$ and $\mu$. Compute $\langle\mu\rvert\,\hat{A}\,\lvert\lambda\rangle$ in two ways. First let the operator act on $\lvert\lambda\rangle$:
$$ \langle\mu\rvert\,\hat{A}\,\lvert\lambda\rangle = \lambda\,\langle\mu\vert\lambda\rangle . $$
Then use @eq:brk-hermitian-bracket, and let it act on $\lvert\mu\rangle$. We know already that $\mu$ is real:
$$ \langle\mu\rvert\,\hat{A}\,\lvert\lambda\rangle = \langle\lambda\rvert\,\hat{A}\,\lvert\mu\rangle^* = \bigl(\mu\,\langle\lambda\vert\mu\rangle\bigr)^* = \mu\,\langle\mu\vert\lambda\rangle . $$
The two results are equal, so $(\lambda - \mu)\,\langle\mu\vert\lambda\rangle = 0$. The first factor is not zero. So the second one is.
:::

These few lines hold for tables of every size. For states with endlessly many components they need some care, and we come back to that. There is one more fact, which we only name: a Hermitian matrix with $N$ rows always has $N$ orthogonal eigenvectors, enough for a basis (math3:A2, Chapter 9). So every state can be written with them, and the probabilities of all results add up to 1.

In Chapter 2 you found by a long integral that the states of a box are orthogonal. Now you see that it is no accident. They are eigenvectors of the energy with different eigenvalues.

::: example ex:brk-spin (A table with an $i$)
The rows $(0, -i)$ and $(i, 0)$ make a Hermitian table. Its determinant condition is $\lambda^2 - (-i)(i) = \lambda^2 - 1 = 0$. So this quantity has the values $+1$ and $-1$ too.

Let it act on $\lvert\mathrm{C}_+\rangle$ with the components $(1, i)/\sqrt2$. The first new entry is $-i \cdot i/\sqrt2 = 1/\sqrt2$, and the second one is $i/\sqrt2$. The state comes back unchanged. So $\lvert\mathrm{C}_+\rangle$ is the eigenvector with $+1$, and in the same way $\lvert\mathrm{C}_-\rangle$ is the one with $-1$.

This quantity asks in which sense the light turns. Multiply it by $\hbar$, and you have the angular momentum of the photon along its path. Richard Beth measured it in 1936. He sent circular light through a small plate on a thin thread, and the light turned the plate [@beth1936]. A photon in the state $\lvert\mathrm{H}\rangle$ has the mean value zero. Yet each single measurement gives $+\hbar$ or $-\hbar$, and never zero.
:::

One warning at the end. $\hat{A}\,\lvert\psi\rangle$ is not the state after the measurement. A measurement gives one result by chance. The operator does something without any chance: it multiplies each part by its eigenvalue and adds everything up. It is a tool for computing means and for finding values. What the measurement does to the state is the next question.

::: check chk:brk-observables
1. A matrix has the rows $(3, 1)$ and $(1, 3)$. Find its eigenvalues. Which directions does it only stretch?
2. An observable has the values 0 and 5. In a certain state its mean value is 2. How large are the two probabilities?
3. Which of these tables can belong to an observable? The first has the rows $(1, i)$ and $(i, 1)$. The second has $(1, i)$ and $(-i, 1)$. The third has $(1, 2)$ and $(3, 1)$.
:::
