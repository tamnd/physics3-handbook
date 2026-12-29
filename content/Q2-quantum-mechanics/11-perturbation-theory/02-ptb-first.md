---
title: First order
---

The guess of the last section used the old state to find the new energy. Was this luck, or is it a rule? To decide this, we need a way to sort the corrections by their size. Then we can say what the first correction is, what the second one is, and what each of them neglects.

## Turn it on slowly

Give the small term a knob. Multiply it by a number $\eta$ that you can turn from 0 to 1:
$$ \hat{H} = \hat{H}_0 + \eta\,\hat{H}' . $$ {#eq:ptb-knob}
At $\eta = 0$ you have the solved problem, and at $\eta = 1$ the real one. While you turn the knob, the level and its state change smoothly. So write both as power series in $\eta$ (math3:N1):
$$ E_n = E_n^{(0)} + \eta E_n^{(1)} + \eta^2E_n^{(2)} + \dots , $$ {#eq:ptb-series}
$$ \lvert\psi_n\rangle = \lvert n\rangle + \eta\,\lvert n^{(1)}\rangle + \eta^2\,\lvert n^{(2)}\rangle + \dots $$ {#eq:ptb-state-series}
Here $\lvert n\rangle$ is the state of the solved problem. The numbers in brackets count the order. $E_n^{(1)}$ is the change of first order, $E_n^{(2)}$ that of second order. This way of solving a problem by orders is **perturbation theory**. The word "perturbation" is an old one from astronomy. The planets disturb each other a little on their paths around the Sun, and their orbits were calculated in the same way.

::: figure fig:ptb-orders {fig=q2-11-orders width=1}
The equation $\hat{H}\lvert\psi_n\rangle = E_n\lvert\psi_n\rangle$, sorted by powers of $\eta$. Each layer holds for itself. The layer with $\eta^0$ is the solved problem. Red marks the terms with the new state and the new level of a layer, and the layers above it give all the rest.
:::

Put both series into $\hat{H}\lvert\psi_n\rangle = E_n\lvert\psi_n\rangle$ and multiply out. The two sides must agree for every small $\eta$, so they must agree for each power of $\eta$ separately, @fig:ptb-orders. The terms with $\eta$ to the first power give
$$ \hat{H}_0\,\lvert n^{(1)}\rangle + \hat{H}'\,\lvert n\rangle = E_n^{(0)}\,\lvert n^{(1)}\rangle + E_n^{(1)}\,\lvert n\rangle . $$ {#eq:ptb-order-one}
This one equation contains the first change of the level and the first change of the state.

## The change of the level

::: derivation der:ptb-first (The mean of the small term)
*Ask for the part along the old state.* Multiply @eq:ptb-order-one from the left with $\langle n\rvert$. The first term is $\langle n\rvert\hat{H}_0\lvert n^{(1)}\rangle$. Let $\hat{H}_0$ work to the left, as you may do with an observable (@eq:brk-hermitian-bracket). It gives $E_n^{(0)}\langle n|n^{(1)}\rangle$. The same term stands on the right side, and the two cancel.

*What is left.* On the left side only $\langle n\rvert\hat{H}'\lvert n\rangle$ remains, and on the right side $E_n^{(1)}\langle n|n\rangle = E_n^{(1)}$.
:::

::: theorem thm:ptb-first (The first change of a level) {lean="none: the case of a finite matrix is a target of the Lean list of Q2, not written yet"}
If no other state shares the level $E_n^{(0)}$, its shift of first order is the mean value of the small term in the old state,
$$ E_n^{(1)} = \langle n\rvert\hat{H}'\lvert n\rangle . $$ {#eq:ptb-first}
:::

So the guess was no luck. The unknown change of the state has dropped out of the equation. An error of first order in the state does no harm to the energy in first order. You met this fact in Chapter 8, when a cloud was stretched a little and its mean energy did not change (@der:hyd-balance).

If the small term is a potential $V(x)$, the mean value is an integral over the old density:
$$ E_n^{(1)} = \int V(x)\,|\psi_n(x)|^2\,\mathrm{d}x . $$ {#eq:ptb-first-integral}
Read it like this: how often is the electron at each place, and what does it pay there?

## A bump in the middle

Now you can answer the first question of the start. A bump of the width $b$ and the height $V$ stands in the middle of the box, @fig:ptb-bump. The integral of $\sin^2$ over the bump gives
$$ E_n^{(1)} = V\left(\frac{b}{L} \pm \frac{1}{n\pi}\sin\frac{n\pi b}{L}\right) , $$ {#eq:ptb-bump}
with the plus sign for $n = 1, 3, 5, \dots$ and the minus sign for $n = 2, 4, 6, \dots$

::: example ex:ptb-bump (Which level does it move?)
The box has the length $\qty{1.00}{nm}$. The bump is $\qty{0.10}{nm}$ wide and $\qty{0.20}{eV}$ high. Find the shifts of the first three levels.

*First level.* With $b/L = 0.1$ the sine is $\sin 18° = 0.309$, and $0.309/\pi = 0.0984$. The bracket is $0.1984$, and the shift is $\qty{39.7}{meV}$. If the electron were everywhere equally often, the bracket would be $0.1$. In the lowest state it is in the middle twice as often.

*Second level.* The sine is $\sin 36° = 0.588$, and $0.588/2\pi = 0.0935$. The bracket is $0.1 - 0.0935 = 0.0065$, and the shift is $\qty{1.3}{meV}$. This is about one thirtieth of the first shift, because the state 2 has a node in the middle.

*Third level.* The bracket is $0.1 + 0.0858 = 0.1858$, and the shift is $\qty{37.2}{meV}$.

*Test.* The exact shifts are 38.9, 1.3 and $\qty{37.3}{meV}$.
:::

::: figure fig:ptb-bump {fig=q2-11-bump width=1 interactive=ptb-bump}
A bump in the middle of a box. (a) to (c) The densities of the first three states. The red area is the part over the bump, and the shift is this area times the height $V$. On the web page you move the bump through the box, and the exact levels and the levels of first order are drawn together.
:::

So the first level moves most, the third one nearly as much, and the second one hardly at all. A bump at another place would give another list. If you know the shifts of many levels, you can find out where the bump is.

## The change of the state

The same equation tells how the state changes. This time ask for the part along another state.

::: derivation der:ptb-state (A little of each neighbour)
Multiply @eq:ptb-order-one from the left with $\langle m\rvert$, where $m$ is a state other than $n$. Now $\hat{H}_0$ gives $E_m^{(0)}$ to the left, and $\langle m|n\rangle = 0$. So
$$ E_m^{(0)}\,\langle m|n^{(1)}\rangle + \langle m\rvert\hat{H}'\lvert n\rangle = E_n^{(0)}\,\langle m|n^{(1)}\rangle . $$
Solve for the amplitude $\langle m|n^{(1)}\rangle$, and add up over all $m$.
:::

The result is
$$ \lvert n^{(1)}\rangle = \sum_{m \ne n}\frac{\langle m\rvert\hat{H}'\lvert n\rangle}{E_n^{(0)} - E_m^{(0)}}\,\lvert m\rangle . $$ {#eq:ptb-state}
The part along $\lvert n\rangle$ itself stays open. We set it to zero, and then the norm of the state changes only in second order.

Two things decide how much of a neighbour $m$ comes in. The first is the number $\langle m\rvert\hat{H}'\lvert n\rangle$ in the numerator. It says how strongly the small term connects the two states. The second is the distance of the two levels in the denominator. A close neighbour comes in easily, a distant one hardly. This is the exact form of what Section 1 called small: every fraction in the sum must be much smaller than 1.

::: figure fig:ptb-neighbours {fig=q2-11-neighbours width=1}
The lowest state of the box with a bump in the middle. The bump has the width $\qty{0.10}{nm}$ and the height $\qty{3.0}{eV}$. (a) The old state $\psi_1$ and the part of $\psi_3$ that comes in, with the amplitude 0.19. (b) Their sum (red) and the exact state (black). The electron keeps away from the bump.
:::

For the bump of @ex:ptb-bump the state 2 does not come in at all, because it has the wrong symmetry. The state 3 comes in with the amplitude $0.013$, and all others with less. To make the effect visible, @fig:ptb-neighbours shows a bump that is 15 times higher.

## The two electrons of helium

The method does not care how many particles there are. A helium atom has two electrons, and only their repulsion prevents an exact solution. So take the repulsion as the small term. Is it small? Look and see.

::: example ex:ptb-helium (Helium in one step)
Without repulsion each electron would sit in a 1s state around the charge $Z = 2$. Find the energy of the atom in first order.

*Zero order.* Each electron has $-Z^2E_\mathrm{R} = -\qty{54.4}{eV}$, and both together have $-\qty{108.8}{eV}$.

*The mean repulsion.* One electron moves in the field of the cloud of the other one. The charge of a 1s cloud gives the potential energy
$$ U(\rho) = 2ZE_\mathrm{R}\left[\frac1\rho - e^{-2\rho}\left(1 + \frac1\rho\right)\right] , \qquad \rho = \frac{Zr}{a_0} . $$
Far outside it is the energy of a point charge, and in the middle it stays finite. Now take the mean over the second cloud, with the shell density $4\rho^2e^{-2\rho}$ (@eq:hyd-shell). The three terms give $1$, $\frac18$ and $\frac14$. So the mean is
$$ E^{(1)} = 2ZE_\mathrm{R}\left(1 - \tfrac18 - \tfrac14\right) = \tfrac54ZE_\mathrm{R} . $$ {#eq:ptb-helium}
For $Z = 2$ this is $\qty{34.0}{eV}$.

*Result.* The energy is $-108.8 + 34.0 = -\qty{74.8}{eV}$. The measured value is the energy that removes both electrons, $24.6 + 54.4 = \qty{79.0}{eV}$, with a minus sign [@kramida2026].

*Read it.* The repulsion is a third of the whole energy, so it is not small. Even so, one step brings us to about 5 percent of the true value. And the result lies *above* the true value, as it did for the box with a step. In Chapter 12 you will see why this must be so, and how to come closer.
:::

::: check chk:ptb-first
1. The small term is a potential that is antisymmetric about the middle of the box, such as a sloping floor with zero in the middle. What is the shift of first order for every level?
2. A bump stands at one third of the length of the box. Which of the first four levels moves least?
3. Two states lie at a distance of $\qty{0.50}{eV}$, and the small term connects them with $\langle m\rvert\hat{H}'\lvert n\rangle = \qty{0.02}{eV}$. With which amplitude does the state $m$ come into the state $n$? How often do you find the state $m$ in a measurement?
:::
