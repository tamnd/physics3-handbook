---
title: The series that must end
---

The product of the two ends gave us one state for each $l$. Bohr's formula has many more levels than that, with $n = 1$, 2, 3 and so on. For $l = 0$ we have only the first one. Where are the others? You know the method from the oscillator (@sec:qho-series). Keep the two ends, put a power series between them, and look what it does far out.

## Step by step again

Write the function as the two ends times a power series that we do not know yet:
$$ u = \rho^{\,l + 1}\,e^{-\kappa\rho}\,\bigl(c_0 + c_1\rho + c_2\rho^2 + c_3\rho^3 + \dots\bigr) . $$ {#eq:hyd-series}

::: derivation der:hyd-recursion (The rule for the coefficients)
*The equation for the series.* Call the bracket $g$. Differentiate $u = \rho^{\,l + 1}\,e^{-\kappa\rho}\,g$ twice and put it into @eq:hyd-unitless. The terms with $l(l+1)/\rho^2$ and with $\kappa^2$ cancel, as in @der:hyd-top. Divide by the two ends and multiply by $\rho$:
$$ \rho\,g'' + 2\,(l + 1 - \kappa\rho)\,g' + 2\,\bigl(1 - \kappa(l + 1)\bigr)\,g = 0 . $$

*Terms with $\rho^k$.* The derivative lowers a power by one. So $\rho g''$ gives $(k + 1)k\,c_{k+1}$, and $2(l + 1)\,g'$ gives $2(l + 1)(k + 1)\,c_{k+1}$. The term $-2\kappa\rho g'$ gives $-2\kappa k\,c_k$, and the last one gives $2\,(1 - \kappa(l + 1))\,c_k$.

*Together.* The sum must be zero for each $k$. The two terms with $c_{k+1}$ have the common factor $k + 1$. So
$$ (k + 1)(k + 2l + 2)\,c_{k+1} = 2\,\bigl[\kappa\,(k + l + 1) - 1\bigr]\,c_k . $$ {#eq:hyd-recursion}
:::

This is a simpler machine than the one of the oscillator. Each coefficient gives the next one. Start with $c_0 = 1$, choose $\kappa$, and all others follow, @fig:hyd-recursion.

::: figure fig:hyd-recursion {fig=q2-08-recursion width=1}
The coefficients for $l = 0$, for three values of $\kappa$. In each row the number on the arrow is the factor from one coefficient to the next. (a) For $\kappa = 1$ the first factor is zero. (b) For $\kappa = \frac12$ the second one is zero. (c) For $\kappa = 0.6$ no factor is ever zero.
:::

::: example ex:hyd-second-level (Two states from one machine)
Take $\kappa = \frac12$, that is $\varepsilon = -\frac14$. Find the states with $l = 0$ and with $l = 1$.

*For $l = 0$.* With $k = 0$ the rule is $1 \times 2\,c_1 = 2\,[\frac12 - 1]\,c_0$, so $c_1 = -\frac12$. With $k = 1$ the bracket is $\frac12 \times 2 - 1 = 0$, so $c_2 = 0$. All later coefficients are zero too. The state is
$$ u = \rho\,\bigl(1 - \tfrac12\rho\bigr)\,e^{-\rho/2} . $$
It has a node at $\rho = 2$.

*For $l = 1$.* With $k = 0$ the bracket is already $\frac12 \times 2 - 1 = 0$. The series is $c_0$ and nothing more, and $u = \rho^2\,e^{-\rho/2}$. This is the state from @eq:hyd-top.

*Compare.* The two states have the same energy, $-\frac14E_\mathrm{R} = -\qty{3.40}{eV}$. One has a node and no angular momentum. The other one has no node and $l = 1$.
:::

## The chain that does not end

Usually the bracket in @eq:hyd-recursion is never zero, and the chain goes on for ever. What does $u$ do far out? There the high powers count. For large $k$ the rule is close to $c_{k+1} = (2\kappa/k)\,c_k$. The series of $e^{2\kappa\rho}$ has the same habit: its coefficients also change by a factor of about $2\kappa/k$. So $g$ grows like $e^{2\kappa\rho}$, and
$$ u \sim e^{2\kappa\rho}\,e^{-\kappa\rho} = e^{+\kappa\rho} . $$
We have been here before. We threw this solution out at the far end, and it comes back through the series.

::: figure fig:hyd-runaway {fig=q2-08-runaway width=1 interactive=hyd-tail}
Solutions of @eq:hyd-unitless for $l = 0$ that all start in the same way at the proton. The numbers are the values of $\varepsilon$. For $\varepsilon = -1$ (black) the curve ends in a tail. With a little less energy it runs up, and with a little more it runs down. In the moving figure, change the energy and see how the tail flips at each level.
:::

@fig:hyd-runaway shows some of these curves. An error of 1 % in the energy can be seen from about $\rho = 3$ on. With an error of one part in a million the curve holds on until about $\rho = 14$, and then it runs away too. An electron that is most likely infinitely far away belongs to no atom. So the series must end, and this is possible only for special energies.

## The levels

The chain ends after $c_k$ if $\kappa\,(k + l + 1) = 1$. Both $k$ and $l$ are whole numbers from zero on. So $k + l + 1$ is a whole number too, and it is at least 1. Call it
$$ n = k + l + 1 , \qquad n = 1, 2, 3, \dots $$ {#eq:hyd-n}
Then $\kappa = 1/n$, and the energy is $-\kappa^2$ in units of $E_\mathrm{R}$.

::: theorem thm:hyd-levels (The levels of hydrogen) {lean="none: a target of the Lean list of Q2, not written yet"}
The bound states of an electron and a proton with the Coulomb attraction have the energies
$$ E_n = -\frac{E_\mathrm{R}}{n^2} = -\frac{\mu}{2\hbar^2}\left(\frac{e^2}{4\pi\varepsilon_0}\right)^2\frac{1}{n^2} , \qquad n = 1, 2, 3, \dots $$ {#eq:hyd-levels}
For a level $n$ the number $l$ can be $0, 1, \dots, n - 1$. The function $u$ of the state has $n - l - 1$ nodes.
:::

The number $n$ is called the **principal quantum number**. It fixes the energy and nothing else does. The first levels are $-13.60$, $-3.40$, $-1.51$, $-0.85$ and $-\qty{0.54}{eV}$. Compare @eq:hyd-levels with Bohr's result in @eq:bhr-energy. With the reduced mass in it, it is the same formula, letter for letter.

But the meaning of $n$ is another one. For Bohr $n$ was the angular momentum in units of $\hbar$, and he had to demand that it is a whole number. Here $n$ is $k + l + 1$. Two things have been counted together: $l$ counts the lines of zero on a ball, and $k$ counts the nodes on the way out. Both are whole numbers because you cannot have half a node. Nobody has put them in by hand.

Why can $l$ not be larger than $n - 1$? The formula says that $k = n - l - 1$ would be negative. The bowls of @fig:hyd-wells say it in a picture. For $l = n$ the bottom of the bowl is at $-1/n(n + 1)$. That is higher than the level at $-1/n^2$, and a state below the bottom of its well is impossible.

::: figure fig:hyd-ladder {fig=q2-08-ladder width=1}
The levels of hydrogen, with one column for each $l$. The number at a line counts the values of $m_l$, that is, the states that lie there. Above zero every energy is allowed. The lines of the Balmer series end on the second level.
:::

@fig:hyd-ladder shows all levels up to $n = 5$. The names are the letters s, p, d and f from Chapter 7 with a number in front. In an atom this number is $n$. The state with $n = 3$ and $l = 1$ is 3p. This differs from the round well, where the number in front counted the levels in a column. So a hydrogen atom has no 1p and no 2d.

## Above zero

What if the energy is positive? Then @eq:hyd-kappa has no real $\kappa$, and far away the equation is $u'' = -\varepsilon u$. Its solutions are waves. They do not grow, whatever the energy is, so nothing has to end. Every positive energy is allowed. The electron comes from far away, passes the proton and leaves again. The atom has been taken apart, and the electron is free.

So the spectrum has two parts. The levels crowd together below zero, and above zero there are no gaps. If you give a hydrogen atom in its ground state $\qty{10.2}{eV}$ with one photon, it goes to the second level. With $\qty{11}{eV}$ nothing happens, because there is no level at this place. With $\qty{15}{eV}$ the electron leaves, and it takes $\qty{1.4}{eV}$ with it.

::: check chk:hyd-series
1. A state has $n = 4$ and $l = 1$. How many nodes does $u$ have? What is the highest power in the series?
2. In @fig:hyd-recursion the coefficients for $\kappa = 0.6$ become small. Why is the function still no state?
3. A student writes "the level 3f has the energy $-\qty{1.51}{eV}$". What is wrong?
:::
