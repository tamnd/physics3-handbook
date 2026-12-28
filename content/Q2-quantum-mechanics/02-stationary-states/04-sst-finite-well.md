---
title: The finite well by hand
---

No real wall is infinitely high. The wall around an electron in a metal or in a thin crystal layer is a few electronvolts high, sometimes less than one. This section lowers the walls. Two things change. The wave leaks out a little, and only a few states remain. You can find all of them with a circle and a pocket calculator.

## The well and its three pieces

Take a well of the width $a$ and the depth $U_0$, @fig:sst-well-states. It helps to put $x = 0$ in the middle. The potential energy is 0 from $-a/2$ to $a/2$, and $U_0$ everywhere else. We count the energy from the floor of the well.

We look for states with $0 < E < U_0$. A ball with such an energy can never leave. The states are the ones that stay near the well, and they can be normalized. Such a state is a **bound state**. Above $U_0$ the particle can be anywhere on the line, every energy is allowed, and the waves are those of Chapter 3.

In each piece the potential is constant, and @eq:sst-tise is easy to solve.

- Inside the well, $\psi'' = -k^2\psi$ with $k = \sqrt{2mE}/\hbar$. The solutions are $\cos kx$ and $\sin kx$.
- Outside, $\psi'' = \kappa^2\psi$ with $\kappa = \sqrt{2m(U_0 - E)}/\hbar$. The solutions are $e^{\kappa x}$ and $e^{-\kappa x}$. On the right side only $e^{-\kappa x}$ can be normalized, and on the left side only $e^{\kappa x}$.

So the wave has a tail outside. It falls by the factor $e$ over the length $1/\kappa$. Q1 met this tail in Chapter 13.

At the edges the pieces must fit. The function $\psi$ must be continuous, and so must its slope $\psi'$. Why the slope? By @eq:sst-tise the change of the slope over a short step is $2m(U - E)\psi/\hbar^2$ times the length of the step. With a finite $U$ this goes to zero as the step goes to zero. A wave function has a corner only where the potential jumps to infinity, as at the walls of the box.

## Fit the pieces

The well is the same when you look at it in a mirror at $x = 0$. @sec:sst-shape shows that each state then is either even, like the cosine, or odd, like the sine. So we need to fit only the right edge.

::: derivation der:sst-well (The condition for a bound state)
Take the even states first. Inside, $\psi = \cos kx$. Outside on the right, $\psi = Ce^{-\kappa x}$. At $x = a/2$,
$$ \cos\frac{ka}{2} = Ce^{-\kappa a/2} , \qquad -k\sin\frac{ka}{2} = -\kappa Ce^{-\kappa a/2} . $$
Divide the second by the first, and $C$ drops out: $k\tan(ka/2) = \kappa$. Now use two pure numbers instead of $k$ and $\kappa$,
$$ z = \frac{ka}{2} , \qquad \zeta = \frac{\kappa a}{2} . $$
The condition is $\zeta = z\tan z$. For the odd states, with $\sin kx$ inside, the same steps give $\zeta = -z\cot z$.

There is a second relation between the two numbers. From their definitions,
$$ z^2 + \zeta^2 = \frac{a^2}{4}\,\frac{2m}{\hbar^2}\,(E + U_0 - E) . $$
The energy cancels.
:::

So a bound state is a point $(z, \zeta)$ that lies on two curves. The first curve is a circle,
$$ z^2 + \zeta^2 = z_0^2 , \qquad z_0 = \frac{a}{2\hbar}\sqrt{2mU_0} . $$ {#eq:sst-circle}
The second is one of the branches
$$ \zeta = z\tan z \quad \text{(even)} , \qquad \zeta = -z\cot z \quad \text{(odd)} , \qquad \zeta > 0 . $$ {#eq:sst-branches}

The mass, the depth and the width enter only through the radius $z_0$. It is the depth in natural units: with the $\varepsilon_0$ of @eq:sst-units, $z_0 = \tfrac12\sqrt{U_0/\varepsilon_0}$. The branches are the same for every well in the world. You draw them once, and each new well is one new circle, as in @fig:sst-circle.

::: figure fig:sst-circle {fig=q2-02-circle width=0.8 interactive=sst-well}
The circle construction. The solid branches belong to even states, the dashed ones to odd states. The three circles are wells of the width $\qty{0.5}{nm}$ with the depths 1, 10 and $\qty{20}{eV}$ for an electron. Each crossing (dot) is one bound state.
:::

## Count before you solve

Look at @fig:sst-circle. A new branch starts on the axis at $z = 0, \pi/2, \pi, 3\pi/2, \dots$ A circle crosses each branch that starts inside it, exactly once. So the number of bound states is the number of these starting points inside the radius:
$$ N = 1 + \left\lfloor \frac{2z_0}{\pi} \right\rfloor . $$ {#eq:sst-count}
The bracket means "round down to a whole number". @fig:sst-count shows the staircase. The states alternate: the lowest is even, the next odd, then even again.

Before any calculation you now know how many states there are. For an electron in a well of $\qty{0.5}{nm}$ and $\qty{10}{eV}$, $z_0 = 4.05$. Then $2z_0/\pi = 2.58$, and $N = 3$.

::: figure fig:sst-count {fig=q2-02-count width=0.8}
The number of bound states against $z_0$. At each multiple of $\pi/2$ a new state appears. The dots are the wells of @fig:sst-circle.
:::

## Solve with a calculator

The energies follow from the crossings, because $E/U_0 = (z/z_0)^2$. There is no formula for the crossing itself, but a short loop on a calculator finds it.

On the even branches $\zeta = z\tan z$. Put this into the circle: $z^2(1 + \tan^2 z) = z_0^2$, which is $|\cos z| = z/z_0$. In the same way the odd branches give $|\sin z| = z/z_0$. Both become one formula. On the branch number $n$, which starts at $(n - 1)\pi/2$,
$$ z_n = \frac{n\pi}{2} - \arcsin\frac{z_n}{z_0} , \qquad n = 1, 2, \dots, N . $$ {#eq:sst-iterate}
The unknown stands on both sides. Guess a value, put it in on the right, and you get a better one on the left. Repeat until the digits stop changing. In a box with infinite walls $z_n$ is $n\pi/2$. The arcsine is the correction for the finite walls, and it always lowers the energy.

::: example ex:sst-well (Three states)
An electron is in a well of the width $a = \qty{0.50}{nm}$ and the depth $U_0 = \qty{10.0}{eV}$. Find its lowest energy.

With $m = \const{m_e}$,
$$ z_0 = \frac{a}{2\hbar}\sqrt{2mU_0} = 4.050 . $$
Set the calculator to radians, and start with $z = 1.3$. The right side of @eq:sst-iterate with $n = 1$ gives 1.244. Put this in, and you get 1.259, then 1.255, 1.256, 1.256. So $z_1 = 1.256$, and
$$ E_1 = U_0\left(\frac{z_1}{z_0}\right)^2 = \qty{0.961}{eV} . $$
The other two come in the same way, with $n = 2$ and 3: $z_2 = 2.482$ and $z_3 = 3.611$. The energies are $\qty{3.76}{eV}$ and $\qty{7.95}{eV}$. A box of this width with infinite walls would have 1.50, 6.02 and $\qty{13.5}{eV}$.
:::

::: figure fig:sst-well-states {fig=q2-02-well-states width=0.8}
The three bound states of the well of @ex:sst-well. Each state is drawn with its zero line at the height of its energy. The tail outside the well is longer for a higher state.
:::

## How much is outside?

@fig:sst-well-states shows tails in a region where a ball with this energy can never be. Let us find the probability $P_\mathrm{out}$ to find the electron there. The integrals of @exr:sst-tail give a short result:
$$ P_\mathrm{out} = \frac{E/U_0}{1 + \zeta} . $$ {#eq:sst-outside}
For the three states of the example, $P_\mathrm{out}$ is 0.02, 0.09 and 0.28. The highest state spends more than a quarter of its probability outside the well.

The same integrals show something useful. The state is normalized as if it filled a box that is wider by one tail length $1/\kappa$ on each side. This gives a fast estimate of the energy: use the formula of the box with the width $a + 2/\kappa$. For the lowest state $1/\kappa = \qty{0.065}{nm}$. The wider box of $\qty{0.63}{nm}$ has the lowest energy $\qty{0.95}{eV}$, close to the true 0.961. The estimate is good for states deep in the well and poor near the top.

## A shallow well keeps one state

Now make the well less and less deep. The circle shrinks. One state after another reaches the top of the well and is lost. But the first branch starts at the origin, so every circle crosses it, however small. The lowest state never disappears. That answers the fourth question of the start: there is no such depth.

The state does change its look. For a small $z_0$ the crossing lies near $z = z_0$, and there $\zeta \approx z\tan z \approx z_0^2$. The electron is bound by the energy
$$ B = U_0 - E = U_0\,\frac{\zeta^2}{z_0^2} \approx z_0^2\,U_0 . $$ {#eq:sst-shallow}
The binding energy falls as the square of the depth, and the tail gets long. @fig:sst-shallow shows the state of the next example.

::: example ex:sst-shallow (A well of a tenth of an electronvolt)
The well of $\qty{0.50}{nm}$ now has the depth $U_0 = \qty{0.100}{eV}$. How strongly is an electron bound?

Its $z_0$ is ten times smaller than in @ex:sst-well, because the depth is a hundred times smaller: $z_0 = 0.405$. The formula @eq:sst-shallow gives
$$ B = z_0^2\,U_0 = \qty{0.0164}{eV} . $$
The exact crossing gives $\qty{0.0135}{eV}$. The tail is $\qty{1.68}{nm}$ long, more than three times the width of the well, and $P_\mathrm{out} = 0.75$. The electron is held by a well in which it is found only a quarter of the time.
:::

::: figure fig:sst-shallow {fig=q2-02-shallow width=0.8}
The density of the state of @ex:sst-shallow. The well is the grey strip. Three quarters of the area lie outside it.
:::

This result belongs to one dimension. A hole in three dimensions must have a certain depth before it holds anything at all. @exr:sst-deuteron shows why, for the simplest nucleus, which is only barely bound.

::: check chk:sst-finite-well
1. A well has $z_0 = 6$. How many bound states does it have, and is the highest one even or odd?
2. You make a well twice as wide and four times less deep. What happens to the number of bound states?
3. For the third state of @ex:sst-well, start the loop of @eq:sst-iterate at $z = 3.5$ and make three steps.
:::
