---
title: Counting the states
---

How many different states does a hydrogen atom have on one level? In a cube the first six levels have 1, 3, 3, 3, 1 and 6 states, and no simple rule is to be seen (@sec:agm-box). Hydrogen has a simple rule. It is so simple that you should ask why.

## Odd numbers make squares

For a level $n$ the number $l$ runs from 0 to $n - 1$. Each $l$ brings its $2l + 1$ values of $m_l$. So the level $n = 3$ has $1 + 3 + 5 = 9$ states: one 3s, three 3p and five 3d. The numbers $2l + 1$ are the odd numbers. Add the first $n$ of them, and you always get a square:
$$ \sum_{l = 0}^{n - 1}(2l + 1) = n^2 . $$ {#eq:hyd-squares}
You can see it without any algebra, @fig:hyd-squares. Around a square of $l \times l$ cells you can put a border of $2l + 1$ cells, and you get the next square.

::: figure fig:hyd-squares {fig=q2-08-squares width=1}
Each cell is one state. Each new value of $l$ puts a border around the square before it. The level $n$ has $n \times n$ states.
:::

An electron also has a spin with two settings (@sec:stg-spin). The Coulomb force does not care about it. So with the spin there are $2n^2$ states: 2, 8, 18, 32, and so on. You may know these numbers from chemistry. They come back in Chapter 10, when more than one electron must find a place.

## Two reasons for one energy

Why do nine states share an energy? For some of them the reason is known. All states with the same $l$ differ only in the direction of the angular momentum. The atom has no direction in itself, so the energy cannot depend on it. This holds for every force that points to a centre.

But why do 3s, 3p and 3d agree? Their functions of the distance are not alike at all. Their wells in @fig:hyd-wells are different, one with a hill and one without. A turn can never make a 3p out of a 3s. In a round well the levels with different $l$ do differ (@fig:agm-round-well). So this second agreement needs a second reason, and it must have to do with the force $1/r^2$.

Mechanics had the same riddle, and there you can see the reason. Take a planet on a circle and another one on an ellipse. They have the same energy if the long axis of the ellipse is as long as the diameter of the circle. The ellipse has less angular momentum. So one energy goes with many values of the angular momentum. And the ellipse closes: after one turn the planet is back at the same place, and its long axis points to the same star for ever, @fig:hyd-ellipses. A quantity stands behind this, the eccentricity vector (@eq:eccentricity-vector). It points along the long axis and does not change.

::: figure fig:hyd-ellipses {fig=q2-08-ellipses width=1}
(a) With the force $1/r^2$ an ellipse closes, whatever its form. The two orbits here have the same energy. The circle has the larger angular momentum. (b) A small extra attraction close to the centre. The orbit does not close any more, and its long axis turns.
:::

The same vector exists in quantum mechanics as an operator. It commutes with the Hamiltonian of hydrogen, and it does not commute with $\hat{L}^2$. So it can lead from a 3s state to a 3p state without a change of the energy. That is the second reason. Now disturb the force a little. The ellipse starts to turn, the vector is no longer constant, and the levels should move apart. Do they?

## Sodium: the same well with a deeper middle

A sodium atom has eleven electrons. Ten of them form a small core, and the last one moves mostly outside. There it feels the charge $+e$, as in hydrogen. But when it dives into the core, it feels more of the nucleus. The attraction close to the centre is stronger than $1/r$.

How does this change the levels? The real form of the extra attraction is complicated. So take a simple one for which we need no new calculation: add the term $-\beta/\rho^2$ with a small number $\beta$.

::: derivation der:hyd-defect (An extra attraction close to the centre)
*A new l.* The bracket of @eq:hyd-unitless is now $\frac{l(l + 1) - \beta}{\rho^2} - \frac2\rho$. Write the numerator as $l'(l' + 1)$ with a number $l'$ a little smaller than $l$. Call the difference $\delta$, so $l' = l - \delta$.

*The old solution.* The equation has the same form as before, with $l'$ in the place of $l$. Nowhere in Section 3 did we use that $l$ is a whole number. So the series ends if $\kappa\,(k + l' + 1) = 1$.

*The levels.* Now $k + l' + 1 = k + l + 1 - \delta = n - \delta$. So
$$ \varepsilon = -\frac{1}{(n - \delta)^2} . $$ {#eq:hyd-defect}
:::

The number $\delta$ is the quantum defect of @eq:bhr-quantum-defect. Rydberg had found it in the lines of sodium in 1890. Our simple model says two things about it. First, $\delta$ depends on $l$, because $\beta = \delta\,(2l + 1 - \delta)$: with the same $\beta$ a larger $l$ gives a smaller $\delta$. Second, $\delta$ does not depend on $n$.

::: example ex:hyd-sodium (Is the defect the same on every level?)
The last electron of sodium is bound with 5.139, 3.035 and $\qty{1.522}{eV}$ in 3s, 3p and 3d. In 4s, 4p and 4d it is bound with 1.948, 1.386 and $\qty{0.856}{eV}$ (@tbl:bhr-sodium-defects). Test the two statements.

*Method.* By @eq:hyd-defect, $n - \delta = \sqrt{\qty{13.606}{eV}/|E|}$.

*For $n = 3$.* The roots are 1.627, 2.117 and 2.990. So $\delta = 1.373$, 0.883 and 0.010 for s, p and d.

*For $n = 4$.* The roots are 2.643, 3.133 and 3.987. So $\delta = 1.357$, 0.867 and 0.013.

*Compare.* On the way from s to d the defect falls to almost nothing. From $n = 3$ to $n = 4$ it changes by about 1 or 2 percent for s and p. So both statements hold.

*Limits.* The size of the defect is another matter. For $l = 0$ the model allows no $\delta$ above $\frac12$, whatever $\beta$ is, and sodium has 1.37. The real core is far more than a small disturbance.
:::

@fig:hyd-sodium shows the reason in the wave functions. The hill of @fig:hyd-wells keeps an electron with $l = 2$ out of the core. An electron with $l = 0$ has no hill in front of it, and it goes in. In the hydrogen state 3s the electron is closer than $a$ in 10 of 1000 measurements. In 3p it is there in only 1 of 1000, and in 3d hardly ever. So 3s lies lowest, then comes 3p, then 3d. This is why sodium lamps are yellow: the light comes from the step from 3p to 3s, and in hydrogen this step does not exist.

::: figure fig:hyd-sodium {fig=q2-08-sodium width=1}
(a) The chance to find the electron at a distance $r$, for the hydrogen states 3s, 3p and 3d. The grey band goes out to $a$. Most of the core of sodium lies in it. (b) The levels $n = 3$ of hydrogen and of sodium.
:::

So the $n^2$ states on one level are a mark of one electron and a pure $1/r$. Any other atom breaks this rule. Even hydrogen breaks it, but only by parts in $10^5$. You will find out why in Chapter 11.

::: check chk:hyd-counting
1. How many states does the level $n = 5$ have, with the spin counted? How many of them have $l = 3$?
2. For which of the three wells of @fig:agm-centrifugal does the energy depend on $m_l$?
3. An orbit of a planet turns slowly in its plane. What do you learn about the force?
:::
