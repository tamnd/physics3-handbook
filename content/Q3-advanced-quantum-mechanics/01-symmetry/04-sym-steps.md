---
title: From a small step to a big one
---

You can shift a state by a metre, by a millimetre or by a billionth of a millimetre. A mirror is different. It is there or it is not. This section is about changes that come in any size. They have a wonderful property: if you know the smallest step, you know them all. And the smallest step contains a quantity that you can measure.

## The smallest step

Take a family of changes $\hat{U}(s)$, where the number $s$ tells the size: the length of a shift, the angle of a turn, the time of a wait. For $s = 0$ nothing happens, and two steps in a row are one step of the total size. Such a change has halves, so $\hat{U}(s)$ is unitary. For a tiny $s$ it differs from 1 by a tiny amount, in proportion to $s$. We write this as
$$ \hat{U}(s) \approx 1 - \frac{i}{\hbar}\,s\,\hat{G} . $$ {#eq:sym-small}
The operator $\hat{G}$ says in which way the states begin to change. It is the **symmetry generator** of the family, or the generator for short. The factor $-i/\hbar$ is only a habit, but a clever one, as you see now.

::: derivation der:sym-generator (The generator is an observable)
$\hat{U}(s)$ is unitary, so $\hat{U}^\dagger\hat{U} = 1$. Put in the small step. In $\hat{U}^\dagger$ the $i$ gets its star:
$$ \Bigl(1 + \frac{i}{\hbar}\,s\,\hat{G}^\dagger\Bigr)\Bigl(1 - \frac{i}{\hbar}\,s\,\hat{G}\Bigr) = 1 + \frac{i}{\hbar}\,s\,\bigl(\hat{G}^\dagger - \hat{G}\bigr) + \ldots $$
The dots stand for a term with $s^2$, which is much smaller for a tiny $s$. The sum must be 1. So the bracket is zero:
$$ \hat{G}^\dagger = \hat{G} . $$ {#eq:sym-hermitian}
:::

So $\hat{G}$ is Hermitian, and it belongs to a quantity with real values. Every family of changes hides something that you can measure. You have met three of these pairs already. A small shift contains the momentum (@eq:cmt-small-move), and a small turn contains the angular momentum (@eq:agm-small-turn). A short wait contains the energy, for this is the Schrödinger equation. @tbl:sym-generators collects them. The $\hbar$ in @eq:sym-small is there so that the generator comes out in the usual unit. The product of $s$ and $G$ always has the unit of $\hbar$.

| Change | Size $s$ | Generator | Operator |
| --- | --- | --- | --- |
| shift along $x$ | length $b$ | momentum $\hat{p}$ | $\hat{T}(b) = e^{-ib\hat{p}/\hbar}$ |
| turn around $z$ | angle $\alpha$ | angular momentum $\hat{L}_z$, for a spin $\hat{S}_z$ | $e^{-i\alpha\hat{L}_z/\hbar}$, $e^{-i\alpha\hat{S}_z/\hbar}$ |
| waiting | time $t$ | energy $\hat{H}$ | $\hat{U}(t) = e^{-it\hat{H}/\hbar}$ |

: Three families of changes and their generators. {#tbl:sym-generators}

## Many small steps

Now go a long way in $N$ steps of the size $s/N$. The small step is used $N$ times:
$$ \hat{U}(s) \approx \Bigl(1 - \frac{i}{\hbar}\,\frac{s}{N}\,\hat{G}\Bigr)^N . $$
Let this act on a state in which $G$ has the sharp value $g$. Then the operator is a number, and we can draw it. With $\theta = sg/\hbar$ each step multiplies by $1 - i\theta/N$. On the page this is a small step at a right angle to the hand, @fig:sym-steps. One single step leads far away from the circle. With more steps the path hugs the circle, and in the limit the hand has turned by the angle $\theta$ and has kept its length. The number is $e^{-i\theta}$. This holds for every value $g$, so it holds for the operator:
$$ \hat{U}(s) = e^{-is\hat{G}/\hbar} . $$ {#eq:sym-finite}

::: figure fig:sym-steps {fig=q3-01-steps width=0.8}
A quarter turn in small steps, for $\theta = 90°$. The paths show the tip of the hand after each step, for 1, 3 and 10 steps. The hand is 1.86, 1.44 and 1.13 times as long at the end as at the start. The thin arc is the limit of many steps.
:::

The exponential of an operator is defined by its values, as in @eq:brk-function. You may also use the series
$$ e^{-is\hat{G}/\hbar} = 1 - \frac{is}{\hbar}\,\hat{G} + \frac{1}{2}\Bigl(\frac{is}{\hbar}\Bigr)^2\hat{G}^2 - \ldots $$ {#eq:sym-series}
For the shift this is an old friend. With $\hat{p} = -i\hbar\,\mathrm{d}/\mathrm{d}x$ the series becomes $\psi(x) - b\,\psi'(x) + \frac12b^2\,\psi''(x) - \ldots$, and this is the Taylor series of $\psi(x - b)$.

::: example ex:sym-gaussian (A big shift from derivatives)
Move the bell $\psi(x) = e^{-x^2/2}$ to the right by $b = 1$, and use only its derivatives. Does the series find the new value at $x = 0$?

*Expected.* The moved bell is $e^{-(x-1)^2/2}$. At $x = 0$ it has the value $e^{-1/2} = 0.6065$.

*Derivatives.* At $x = 0$ the bell has the value 1. Its second, fourth and sixth derivatives there are $-1$, $3$ and $-15$. The odd ones are zero.

*Sum.* The terms are
$$ 1 - \frac12 + \frac{3}{24} - \frac{15}{720} + \ldots = 1 - 0.5 + 0.125 - 0.0208 + \ldots $$
The sums after each term are 1, 0.5, 0.625 and 0.6042. The next term brings 0.6068.

*Read it.* The bell knows its derivatives at one point, and from there the operator finds the bell at another place. @fig:sym-push shows the whole curve. A few terms do well near the middle of the bell, and more terms are needed at its sides.
:::

::: figure fig:sym-push {fig=q3-01-push width=1}
A shift built from derivatives. The filled bell is the start, and the dashed one is the moved bell, for $b = 1$. (a) One small step too far: only the sum $\psi - b\,\psi'$. (b) The series with all terms up to $b^2$ (thin line) and up to $b^6$ (strong line).
:::

## The conserved quantity

So far we have used only the first test. Now let the change pass the second test too. By @eq:sym-test-two it does not matter whether you change first or wait first. So $\hat{U}(s)$ commutes with the operator of waiting, for each time $t$. Take a tiny time, and you find that it commutes with $\hat{H}$.

::: derivation der:sym-conserved (Symmetry and conservation are one statement)
*From the symmetry to the quantity.* $\hat{U}(s)$ commutes with $\hat{H}$ for each $s$. Take a tiny $s$. The 1 in @eq:sym-small commutes with everything, so $\hat{G}$ must commute with $\hat{H}$. By @eq:cmt-rate the mean of $G$ is constant in every state, and by @sec:cmt-conserved so is the probability of each of its values.

*From the quantity to the symmetry.* Let $\hat{G}$ commute with $\hat{H}$. Then each term of the series @eq:sym-series commutes with $\hat{H}$, and so does the whole of $\hat{U}(s)$.
:::

In short:
$$ \hat{U}(s)\,\hat{H} = \hat{H}\,\hat{U}(s) \;\text{ for all } s \qquad \Longleftrightarrow \qquad [\hat{G}, \hat{H}] = 0 . $$ {#eq:sym-noether}
In classical mechanics it takes some work to get from a symmetry to a conserved quantity [@noether1918]. Here the two are the same line, read from the left or from the right. The operator that makes the change *is* the conserved quantity, up to an exponential.

Use it as a recipe. Look at a system and ask which changes leave its law the same. An electron near a long straight wire may be shifted along the wire and turned around it. So $p_z$ and $L_z$ are conserved, and $p_x$ and $L_x$ are not. An electron in the field of a proton at rest may be turned around any axis, so all three components of $\hat{\mathbf{L}}$ are conserved. It may not be shifted, so its momentum changes all the time.

A mirror has no small steps, and so it has no generator. The turn of the ring by $120°$ has none either, for a turn by $1°$ is not a symmetry of the ring. For such changes the operator itself takes the place of the generator. It commutes with $\hat{H}$, and its values are constant in time. For the mirror these are $+1$ and $-1$. For the turn of the ring they are three complex numbers, as you see next.

## Shared energies

A symmetry says something about the levels too. Let $\hat{U}$ commute with $\hat{H}$, and let $\lvert E\rangle$ be a state with the sharp energy $E$. Then
$$ \hat{H}\,\bigl(\hat{U}\,\lvert E\rangle\bigr) = \hat{U}\hat{H}\,\lvert E\rangle = E\,\bigl(\hat{U}\,\lvert E\rangle\bigr) . $$ {#eq:sym-shared}
The changed state has the same energy. Either it is the old state again, up to a factor. Or it is a new one, and then two states share this energy, and the level has a [[degeneracy]]. Let us see both cases in the ring.

::: example ex:sym-ring (The levels of a ring from its symmetry)
An electron can sit on one of three atoms in a ring. It can go from each atom to its two neighbours, and the amplitude for this is described by one number $A > 0$. In $\hat{H}$ this puts $-A$ at all places beside the diagonal. Find the levels without solving an equation for them.

*The law as turns.* The turn $\hat{R}$ takes the electron one atom further, and $\hat{R}^\dagger$ takes it one atom back. Together they reach both neighbours. So
$$ \hat{H} = -A\,\bigl(\hat{R} + \hat{R}^\dagger\bigr) . $$

*The states of the turn.* Three turns are no turn, $\hat{R}^3 = 1$. So the values of $\hat{R}$ are the three numbers whose third power is 1. They have the size 1 and the angles $0°$ and $\pm120°$. The states are
$$ \lvert k\rangle = \frac{1}{\sqrt3}\,\bigl(1,\; e^{2\pi ik/3},\; e^{4\pi ik/3}\bigr) , \qquad \hat{R}\,\lvert k\rangle = e^{-2\pi ik/3}\,\lvert k\rangle , \qquad k = 0, +1, -1 . $$
These are the columns of @fig:sym-table. For $k = 0$ the three hands agree. For $k = \pm1$ they turn from atom to atom by $120°$, to the left or to the right. The electron runs around the ring in one sense or in the other.

*The energies.* $\hat{R}$ and $\hat{R}^\dagger$ give a number and its star, and their sum is twice the cosine:
$$ E_k = -2A\cos\frac{2\pi k}{3} : \qquad E_0 = -2A , \qquad E_{+1} = E_{-1} = +A . $$ {#eq:sym-ring-levels}

*Check.* The sum of the three energies is zero, as is the sum of the diagonal of $\hat{H}$. These are also the values of @exr:cmt-ring.

*Read it.* Why do two levels share an energy? The mirror turns an electron that runs to the left into one that runs to the right. It makes a new state, and by @eq:sym-shared the energy is the same. The state with $k = 0$ does not run at all, and all six changes leave it unchanged.
:::

@fig:sym-levels shows the levels, and it shows what happens when the symmetry gets lost. In (b) atom 1 is replaced by a different one, and its energy grows by $\varepsilon$. The turn is no symmetry any more, and the shared level splits into two. One of its two states stays where it was. It is the state $(0, 1, -1)/\sqrt2$, which is never on atom 1.

::: figure fig:sym-levels {fig=q3-01-levels width=1}
The levels of an electron on a ring of three atoms. (a) Equal atoms. The hands show the three amplitudes of each state. (b) The energy of atom 1 is raised by $\varepsilon$. The shared level splits, and the lines give all three energies.
:::

You can use this in both directions. If you know the symmetry, you know which levels must share an energy. If you find levels that share an energy, and you know no reason for it, look for a symmetry that you have missed. The levels of hydrogen were such a case. The states 2s and 2p share their energy, and no turn makes one into the other. There is a hidden symmetry behind it, the one that keeps the ellipses of the planets in place (@sec:hyd-counting).

::: check chk:sym-steps
1. Two particles attract each other with a force that depends only on their distance. Which operator shifts both of them by $b$? Which quantity is conserved?
2. An electron is in a uniform electric field along $z$. Which components of $\hat{\mathbf{p}}$ and of $\hat{\mathbf{L}}$ are conserved?
3. A level has one state only, and $\hat{U}$ commutes with $\hat{H}$. What can $\hat{U}$ do to this state?
:::
