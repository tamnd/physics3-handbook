---
title: When the order matters
---

You can put milk into the tea and then sugar, or first sugar and then milk. The cup does not care. But to open the window and then put your head out is not the same as the other way round. Quantum mechanics is full of instructions of the second kind. Before we look at $x$ and $p$, we practise with things that you can hold in your hand.

## Two turns of a book

Lay a book in front of you on the table, closed, with the cover up. Learn two instructions. $T$ is a quarter turn on the table, against the hands of a clock as you look down on it. $K$ is a tip: lift the edge that is far from you and bring it towards you, until the book stands. That is also a quarter turn, about an axis from left to right.

First do $T$ and then $K$. Put the book back, and do $K$ and then $T$. @fig:cmt-book shows both ways. In the first case the book stands on its spine, and its cover looks at you. In the second case it stands on its short edge, and its cover looks to the right. The same two turns lead to two different places.

::: figure fig:cmt-book {fig=q2-06-book width=1 interactive=cmt-order}
A book and two quarter turns, a turn $T$ on the table and a tip $K$ towards you. (a) First $T$, then $K$. (b) First $K$, then $T$. The side with the two lines is the cover, and the dot marks its upper left corner. In the moving figure, choose the two turns yourself, and see how the difference shrinks when the turns are small.
:::

Is this true for all turns? Two turns about the same axis may be exchanged. So may two half turns about axes at a right angle, which is a small surprise (@exr:cmt-half-turns). For most pairs the order matters. And if both turns are small, it matters only a little. With two turns of $10°$ the two results differ by a turn of only about $1.7°$. With $1°$ the difference is $0.017°$. It shrinks like the product of the two angles. We shall need this in Chapter 7.

We write the two instructions as a product. As in Chapter 4, the right one is done first. So $KT$ means: turn, then tip. The two orders are the products $KT$ and $TK$.

## Two films in two orders

Now the same with a photon. An ideal film takes the state of the photon and keeps only the part along its axis. This is the projection of the last chapter (@eq:brk-projection). A film at $0°$ keeps the first component and drops the second. A film at $45°$ keeps the shadow on the direction $45°$. In the basis of $\lvert\mathrm{H}\rangle$ and $\lvert\mathrm{V}\rangle$ the two have the matrices
$$ \hat{P}_0 = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix} , \qquad \hat{P}_{45} = \frac12\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix} . $$ {#eq:cmt-films}

Send photons with the direction $0°$ onto the pair, @fig:cmt-films. If the film at $0°$ comes first, every photon passes it, and half of them pass the film at $45°$. If the film at $45°$ comes first, only a half passes it, and only a half of these pass the film at $0°$. A quarter is left. The order decides about the number of photons, and also about their state. In the first case they leave with the direction $45°$, in the second case with $0°$.

::: figure fig:cmt-films {fig=q2-06-films width=1}
Two films in two orders. The photons come from the left with the direction $0°$. The numbers are the parts of the photons that are still there. (a) The film at $0°$ first. (b) The film at $45°$ first.
:::

The matrices know this. How do you multiply two of them? The product must do to every column what the two matrices do one after the other. So let the left matrix act on each column of the right one, and put the results side by side:
$$ \hat{P}_{45}\,\hat{P}_0 = \frac12\begin{pmatrix} 1 & 0 \\ 1 & 0 \end{pmatrix} , \qquad \hat{P}_0\,\hat{P}_{45} = \frac12\begin{pmatrix} 1 & 1 \\ 0 & 0 \end{pmatrix} . $$ {#eq:cmt-two-films}
The first one turns the column $(1, 0)$ into $\frac12(1, 1)$. This arrow has the direction $45°$, and the square of its length is $\frac12$. The second one makes $\frac12(1, 0)$ of it, with the square $\frac14$. Both agree with the count.

You can see a product of matrices, @fig:cmt-square. Take the matrix $\hat{S}$ that stretches a drawing to twice its width, and $\hat{R}$ that turns it by a quarter turn. First stretched and then turned, a square becomes a tall box. First turned and then stretched, it becomes a wide one.

::: figure fig:cmt-square {fig=q2-06-square width=1}
Two matrices act on a square with a mark in one corner. $\hat{S}$ stretches to the double width, and $\hat{R}$ makes a quarter turn. (a) First $\hat{S}$, then $\hat{R}$: the product $\hat{R}\hat{S}$. (b) First $\hat{R}$, then $\hat{S}$: the product $\hat{S}\hat{R}$.
:::

## The difference gets a name

Whether the order matters is a question with the answers yes and no. It is more useful to ask how much it matters. So we subtract. The operator
$$ [\hat{A}, \hat{B}] = \hat{A}\hat{B} - \hat{B}\hat{A} $$ {#eq:cmt-define}
is called the **commutator of two operators**, here of $\hat{A}$ and $\hat{B}$. From now on we say commutator for short. If it is zero, the order does not matter, and we say that the two operators commute. The name comes from a Latin word for "exchange". The commutator of an electric motor exchanges the current in a coil, and has nothing else to do with ours.

For the two films it is
$$ [\hat{P}_0, \hat{P}_{45}] = \frac12\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} . $$
A commutator is an operator again, not a number. It can act on a state, and it has a mean value.

::: example ex:cmt-crystals (Two crystals and a third quantity)
The crystal at $0°$ and the crystal at $45°$ have the matrices of @eq:brk-crystal:
$$ \hat{A} = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} , \qquad \hat{B} = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} . $$
Find their commutator.

*Products.* $\hat{A}$ changes the sign of the second row, and $\hat{B}$ exchanges the two rows. So
$$ \hat{A}\hat{B} = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} , \qquad \hat{B}\hat{A} = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} . $$
Each one is the other with the opposite sign.

*Difference.* The commutator has the rows $(0, 2)$ and $(-2, 0)$. Take out the factor $2i$, and look what is left:
$$ [\hat{A}, \hat{B}] = 2i\begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix} = 2i\,\hat{C} . $$ {#eq:cmt-circle}
You know this table. It is the quantity of @ex:brk-spin, which asks in which sense the light turns. Two questions about directions have a commutator that asks about circles. In Chapter 9 the same three tables describe the spin of an electron.
:::

## The rules

You can calculate with commutators without looking inside. Write out the products in @eq:cmt-define, and you find
$$ [\hat{A}, \hat{A}] = 0 , \qquad [\hat{B}, \hat{A}] = -[\hat{A}, \hat{B}] , \qquad [\hat{A}, \hat{B} + \hat{C}] = [\hat{A}, \hat{B}] + [\hat{A}, \hat{C}] . $$ {#eq:cmt-rules}
A plain number may stand anywhere in a product. So it commutes with everything, and you can take it out as a factor. For products there is a rule that you will use more than all others.

::: derivation der:cmt-product (The commutator with a product)
We look for $[\hat{A}, \hat{B}\hat{C}] = \hat{A}\hat{B}\hat{C} - \hat{B}\hat{C}\hat{A}$. In the first term $\hat{A}$ stands at the left end, and in the second one at the right end. Let it walk through in two steps. Subtract the product with $\hat{A}$ in the middle, and add it again:
$$ \hat{A}\hat{B}\hat{C} - \hat{B}\hat{A}\hat{C} + \hat{B}\hat{A}\hat{C} - \hat{B}\hat{C}\hat{A} . $$
The first two terms are $[\hat{A}, \hat{B}]\,\hat{C}$. The last two are $\hat{B}\,[\hat{A}, \hat{C}]$. Each step past a neighbour costs one commutator.
:::

So
$$ [\hat{A}, \hat{B}\hat{C}] = [\hat{A}, \hat{B}]\,\hat{C} + \hat{B}\,[\hat{A}, \hat{C}] . $$ {#eq:cmt-product}
It looks like the product rule for derivatives. Keep an eye on the order: $\hat{C}$ stays at the right, and $\hat{B}$ stays at the left. From @eq:cmt-rules you get the rule for a product in the first place, $[\hat{A}\hat{B}, \hat{C}] = \hat{A}\,[\hat{B}, \hat{C}] + [\hat{A}, \hat{C}]\,\hat{B}$.

One more fact is needed in Section 4. In @eq:cmt-circle an $i$ came out, and what was left was an observable. This is no accident. Mirror a product at its diagonal and add stars, and the two factors change their places: from $\hat{A}\hat{B}$ you get $\hat{B}\hat{A}$, if both are Hermitian. So the commutator changes its sign. A table that does this is $i$ times a Hermitian table. The commutator of two observables is always
$$ [\hat{A}, \hat{B}] = i\,\hat{G} , \qquad \text{with } \hat{G} \text{ Hermitian} . $$ {#eq:cmt-hermitian}
Then its mean value is $i$ times a real number.

::: check chk:cmt-order
1. In @fig:cmt-films, send in photons with the direction $45°$ instead. Which part of them passes in each order?
2. Find $[\hat{A}, \hat{B}]$ for $\hat{A} = \begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}$ and $\hat{B} = \begin{pmatrix} 3 & 0 \\ 0 & 5 \end{pmatrix}$. What do you notice about all diagonal tables?
3. Someone computes $[\hat{A}, \hat{B}^2] = 2\hat{B}\,[\hat{A}, \hat{B}]$. When is this right, and what is the general result?
:::
