---
title: Mean values and a balance
---

The ground state has the energy $-\qty{13.6}{eV}$. This is a sum of two parts, the energy of the attraction and the energy of the motion. How is it divided? There is a rule for this, and it holds for every state of the atom. You need no wave function to find it.

## The mean of one over r

The potential energy of the electron is $-e^2/4\pi\varepsilon_0r$, that is $-2/\rho$ in units of $E_\mathrm{R}$. The electron is found at many distances, so we need the mean of $1/\rho$.

::: example ex:hyd-one-over (Two means that do not fit together)
In the ground state the mean distance is $1.5\,a$. Is the mean of $1/r$ then $1/(1.5\,a)$?

*Calculate.* With @eq:hyd-shell in units of $a$,
$$ \langle 1/\rho\rangle = \int_0^\infty \frac1\rho\;4\rho^2e^{-2\rho}\,\mathrm{d}\rho = 4\int_0^\infty \rho\,e^{-2\rho}\,\mathrm{d}\rho = 4 \times \frac14 = 1 . $$
So the mean of $1/r$ is $1/a$, half as much again as $1/(1.5\,a)$.

*Why.* Take two measurements, at $0.5\,a$ and at $2.5\,a$. The mean distance is $1.5\,a$. The mean of $1/\rho$ is $\frac12(2 + 0.4) = 1.2$. The places close to the proton count much more in the mean of $1/r$.

*The energy.* The mean potential energy is $-2E_\mathrm{R} = -\qty{27.2}{eV}$. The total is $-\qty{13.6}{eV}$, so the mean kinetic energy is $+\qty{13.6}{eV}$.
:::

So you may not put the mean distance into a formula for the energy. The energy has its own mean. And look at the result: the attraction gives twice the total energy, and the motion gives back half of it. The same happens on Bohr's circles (@exr:bhr-virial). Is it true for all states?

## The balance

Take any state with a sharp energy and stretch its cloud by a factor $b$, as in @fig:hyd-size. All waves become longer by the factor $b$, and all distances too.

::: derivation der:hyd-balance (How attraction and motion share the energy)
*Stretching.* The kinetic energy contains the wavelength squared in the denominator. So its mean value $\langle T\rangle$ becomes $\langle T\rangle/b^2$. The potential energy goes as $1/r$, so its mean value $\langle U\rangle$ becomes $\langle U\rangle/b$. The whole energy is
$$ E(b) = \frac{\langle T\rangle}{b^2} + \frac{\langle U\rangle}{b} . $$

*A small stretch changes nothing.* For $b = 1 + s$ with a small $s$ the wave function becomes $\psi + s\,\chi$ with some function $\chi$. The mean energy then changes by $2s\,\mathrm{Re}\,\langle\chi|\hat{H}\psi\rangle$, up to terms with $s^2$. But $\hat{H}\psi = E\psi$, so this is $2sE\,\mathrm{Re}\,\langle\chi|\psi\rangle$. The norm of the stretched state is still 1, so $\mathrm{Re}\,\langle\chi|\psi\rangle = 0$. The first change of the energy is zero.

*Result.* The slope of $E(b)$ at $b = 1$ is zero:
$$ -2\langle T\rangle - \langle U\rangle = 0 , \qquad \langle U\rangle = -2\langle T\rangle . $$ {#eq:hyd-balance}
:::

With $\langle T\rangle + \langle U\rangle = E_n$ you get both parts:
$$ \langle T\rangle = -E_n = \frac{E_\mathrm{R}}{n^2} , \qquad \langle U\rangle = 2E_n = -\frac{2E_\mathrm{R}}{n^2} . $$ {#eq:hyd-parts}
And since $\langle U\rangle = -2E_\mathrm{R}\,\langle1/\rho\rangle$, the mean of $1/\rho$ is $1/n^2$ in each state, whatever $l$ is. The mean distance does depend on $l$. This is why 3s, 3p and 3d can have different sizes and the same energy.

You have met this kind of balance before. A satellite that is slowed down by thin air sinks and gets faster (@eq:orbit-energy-axis). In the same way an electron that falls from $n = 2$ to $n = 1$ loses $\qty{20.4}{eV}$ of potential energy. Half of it, $\qty{10.2}{eV}$, goes into its motion. The other half leaves the atom as a photon.

::: figure fig:hyd-balance {fig=q2-08-balance width=1}
(a) The mean kinetic energy, the mean potential energy and their sum for the first three levels. (b) How the kinetic energy is divided between the motion in and out and the motion around the proton, for six states.
:::

## How fast?

The mean kinetic energy also gives a speed. For the ground state set $\frac12\mu v^2 = \qty{13.6}{eV}$. The result is $v = \qty{2.19e6}{m/s}$. This is Bohr's speed on his first circle (@eq:bhr-speed), and it is $\alpha c = c/137$. Here it is no speed on a path. It is the root of the mean of $v^2$ over many measurements of the momentum. In Section 9 you see how such measurements are made.

The ratio $v/c$ is small, and its square is only $5.3 \times 10^{-5}$. We have worked all the time with the kinetic energy of Newton. So our levels should be wrong by about one part in $10^5$. Section 10 looks for this error in measured lines.

## In and out, or around?

For $l = 0$ the electron does not go around the proton. So all of its kinetic energy is in the motion in and out. For $l \ge 1$ a part belongs to the motion around. This part is the mean of the hill, $l(l + 1)\langle1/\rho^2\rangle$ in units of $E_\mathrm{R}$. For it you need one more mean value.

::: derivation der:hyd-one-over-square (The mean of one over r squared)
*A small extra term.* Add $-\beta/\rho^2$ to the energy, as in @der:hyd-defect, but with a tiny $\beta$. The wave function changes a little. By the argument of @der:hyd-balance such a change has no effect on the mean energy in first order. So the level shifts by the mean value of the new term, $-\beta\,\langle1/\rho^2\rangle$.

*The exact answer.* From @eq:hyd-defect the level is $-1/(n - \delta)^2$. For a tiny $\delta$ this is $-1/n^2 - 2\delta/n^3$, and $\delta = \beta/(2l + 1)$.

*Compare.* The two shifts must be equal:
$$ \langle1/\rho^2\rangle = \frac{2}{n^3\,(2l + 1)} . $$ {#eq:hyd-one-over-square}
:::

For 2p this is $\frac1{12}$, and the hill gives $2 \times \frac1{12} = \frac16$. The whole kinetic energy is $\frac14$. So two thirds of it are in the motion around the proton. For 3p it is 44 percent, and for 3d it is 80 percent, @fig:hyd-balance (b). For the largest $l$ of a level, $l = n - 1$, the share is
$$ \frac{2(n - 1)}{2n - 1} . $$ {#eq:hyd-around}
It is 0 for $n = 1$ and 95 percent for $n = 10$, and it comes closer and closer to 1. So for large $n$ the states with the largest $l$ do nearly nothing but go around. They are Bohr's circles. His picture is worst for the ground state, where his numbers became famous, and best for the giant atoms of the next section.

::: check chk:hyd-means
1. How large are the mean kinetic and the mean potential energy of the state 3d, in electronvolts?
2. An electron falls from $n = 3$ to $n = 2$. Does it get faster or slower in the mean? How much energy does the photon get?
3. The states 2s and 2p have the same mean of $1/r$. Which one has the larger mean of $1/r^2$? Give the reason from @fig:hyd-shells, without a formula.
:::
