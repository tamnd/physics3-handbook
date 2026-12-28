---
title: States with one energy
---

An electron in the lowest state of a box has kinetic energy, and yet nothing about it changes. This section shows why. The reason is one line of algebra, and the rest of the chapter grows out of it.

## Two equations from one

Look for a solution of the Schrödinger equation in the form of a product. One factor depends only on the place, the other only on the time. Q1 took this step in Chapter 13, and it is worth doing once more by hand.

::: derivation der:sst-separate (A product of place and time)
Put $\Psi(x,t) = \psi(x)\,f(t)$ into the Schrödinger equation with a potential energy $U(x)$ that does not depend on time:
$$ i\hbar\,\psi\,\frac{\mathrm{d}f}{\mathrm{d}t} = \left(-\frac{\hbar^2}{2m}\,\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} + U\psi\right) f . $$
Divide both sides by $\psi f$:
$$ i\hbar\,\frac{1}{f}\,\frac{\mathrm{d}f}{\mathrm{d}t} = -\frac{\hbar^2}{2m}\,\frac{1}{\psi}\,\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} + U . $$
The left side depends only on $t$, the right side only on $x$. Change the time and keep the place: the right side does not change, so the left side cannot change either. Both sides are therefore one constant. It has the unit of an energy, and we call it $E$. The left side gives $\mathrm{d}f/\mathrm{d}t = -(iE/\hbar)f$, with the solution $f = e^{-iEt/\hbar}$. The right side gives the equation for $\psi$.
:::

The equation for the place is the time-independent Schrödinger equation,
$$ -\frac{\hbar^2}{2m}\,\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} + U(x)\,\psi = E\,\psi , $$ {#eq:sst-tise}
and the full state is
$$ \Psi(x,t) = \psi(x)\,e^{-iEt/\hbar} . $$ {#eq:sst-clock}

We write $\Psi$ for the full wave function and $\psi$ for its part that depends on the place. For a particle that cannot escape, @eq:sst-tise has a solution that can be normalized only at certain energies.

## One clock for all places

What does the factor $e^{-iEt/\hbar}$ do? Think of an arrow at each place $x$, as in @sec:wfn-two-slits. The factor turns the arrow by the angle $-Et/\hbar$ and leaves its length unchanged. All the arrows turn together, at the same rate, like the hands of many clocks driven by one wheel. @fig:sst-clock shows them.

::: figure fig:sst-clock {fig=q2-02-clock width=1}
The lowest state of a box at three times. The arrows are the values of $\Psi$ at five places, drawn in the complex plane with the real axis pointing up. In one period $h/E$ each arrow turns once, clockwise. Its length never changes. The dashed curve shows the lengths of the arrows. It is the same in the three panels.
:::

One turn takes the time $h/E$. For an energy of $\qty{1}{eV}$ this is $\qty{4.14}{fs}$. The square of the absolute value does not know about the turning:
$$ |\Psi(x,t)|^2 = |\psi(x)|^2\,|e^{-iEt/\hbar}|^2 = |\psi(x)|^2 . $$ {#eq:sst-still}
So the probability density stands still. Nothing that you compute from it can change in time: no probability of an interval, no mean place, no standard deviation. That is why the state is called stationary.

The turning itself cannot be seen, because it is a phase common to all places. Even its rate has no fixed meaning. Raise the floor of the potential everywhere by the same $U_0$. Then @eq:sst-tise has the same solutions $\psi$, and each energy grows by $U_0$. Every clock now turns faster, and no experiment shows a difference. Only a comparison of two clocks can show something. Keep this in mind for @sec:sst-motion.

## Still, but not at rest

A density that stands still sounds like a particle at rest. It is not. In the box the potential energy is zero, so the whole energy $E$ is kinetic. For an electron in a box of $\qty{1}{nm}$ the lowest state has $E = \qty{0.376}{eV}$. A ball with this mass and energy would run at $\qty{3.6e5}{m/s}$.

The mean momentum is zero all the same. By Ehrenfest's theorem it is the mass times the rate at which $\langle x \rangle$ changes (@sec:wfn-newton), and $\langle x \rangle$ does not change. The two facts fit together. A sine in a box is a sum of a wave to the right and an equal wave to the left. A measurement of the momentum finds the particle on its way to the right or on its way to the left, equally often. Nothing piles up on either side.

## The energy is sharp

The second special thing about the state is its energy. In @sec:wfn-momentum the kinetic energy came from a rule: apply $-(\hbar^2/2m)\,\partial^2/\partial x^2$ to $\Psi$, multiply by $\Psi^*$, and integrate. For the whole energy we add $U$:
$$ \langle E \rangle = \int_{-\infty}^{\infty} \Psi^*\left(-\frac{\hbar^2}{2m}\,\frac{\partial^2}{\partial x^2} + U\right)\Psi\,\mathrm{d}x . $$ {#eq:sst-mean-energy}

In a stationary state the bracket gives $E$ times $\Psi$, by @eq:sst-tise. So $\langle E \rangle = E\int|\Psi|^2\,\mathrm{d}x = E$. Apply the bracket twice, and you get $E^2$ times $\Psi$. So the mean of the square is $E^2$. The variance is then
$$ (\Delta E)^2 = \langle E^2 \rangle - \langle E \rangle^2 = E^2 - E^2 = 0 . $$ {#eq:sst-sharp}
Without scatter there is only one possible result. Every measurement of the energy gives $E$, each time.

So the two special things have one source. A state that turns with one clock has one energy, and it has a density that stands still.

## The states of a box

The box is the simplest case. Let $U = 0$ between $x = 0$ and $x = a$, and let the walls be so high that $\psi$ is zero outside. Q1 solved @eq:sst-tise for it in Chapter 13. A whole number $n$ of half waves must fit between the walls, as on a string (@sec:stw-string-modes):
$$ \psi_n(x) = \sqrt{\frac{2}{a}}\,\sin\frac{n\pi x}{a} , \qquad E_n = \frac{n^2\pi^2\hbar^2}{2ma^2} = \frac{n^2h^2}{8ma^2} , \qquad n = 1, 2, 3, \dots $$ {#eq:sst-box}
Q1 wrote $L$ for the width. Here it is $a$, for the box and for every well. @fig:sst-box-levels shows the first four states with their energies and their clocks.

::: figure fig:sst-box-levels {fig=q2-02-box-levels width=0.8}
The first four states of an electron in a box of $\qty{1}{nm}$. Each curve is $\psi_n$, drawn with its zero line at the height of its energy. The dial on the right shows how far the clock of the state turns in $\qty{0.5}{fs}$.
:::

::: example ex:sst-nanobox (An electron in a box of one nanometre)
Take $a = \qty{1.00}{nm}$ and $m_\mathrm{e} = \const{m_e}$. Find the first three energies and the period of the lowest clock.

@eq:sst-box gives
$$ E_1 = \frac{h^2}{8m_\mathrm{e}a^2} = \qty{6.02e-20}{J} , $$
which is $\qty{0.376}{eV}$. The others follow with $n^2$: $E_2 = 4E_1 = \qty{1.504}{eV}$ and $E_3 = 9E_1 = \qty{3.384}{eV}$. The clock of the lowest state needs
$$ \frac{h}{E_1} = \qty{1.10e-14}{s} $$
for one turn, or $\qty{11.0}{fs}$. The clock of the second state is four times as fast, and that of the third nine times.
:::

## Solve it once

The box of $\qty{1}{nm}$ and any other box differ only in scale. You see this when you measure each length in units of $a$. Write $x = a\xi$, where $\xi$ is a pure number from 0 to 1. Each derivative with respect to $x$ gives a factor $1/a$, and @eq:sst-tise becomes
$$ -\frac{\mathrm{d}^2\psi}{\mathrm{d}\xi^2} + \frac{U}{\varepsilon_0}\,\psi = \frac{E}{\varepsilon_0}\,\psi , \qquad \varepsilon_0 = \frac{\hbar^2}{2ma^2} . $$ {#eq:sst-units}
The mass, the width and $\hbar$ are now all inside one number, the energy $\varepsilon_0$. It is the natural unit of energy of the problem. In this unit every box has the same energies, $n^2\pi^2$, so $E_1 = 9.87\,\varepsilon_0$. @tbl:sst-units shows three boxes that are solved by the same calculation.

| Particle | Width $a$ | Unit $\varepsilon_0$ | Lowest energy $E_1$ |
|---|---|---|---|
| electron in a layer of a few atoms | $\qty{1}{nm}$ | $\qty{0.0381}{eV}$ | $\qty{0.376}{eV}$ |
| proton in a nucleus | $\qty{5}{fm}$ | $\qty{0.83}{MeV}$ | $\qty{8.2}{MeV}$ |
| dust grain of $\qty{1e-15}{kg}$ | $\qty{1}{\micro m}$ | $\qty{3.5e-23}{eV}$ | $\qty{3.4e-22}{eV}$ |

: The natural unit of energy for three boxes. {#tbl:sst-units}

The table tells you at a glance where quantum physics matters. Energies of electronvolts belong to atoms and light. Energies of megaelectronvolts belong to nuclei. For the dust grain the unit is far smaller than any energy that an experiment can resolve, and its levels look like a continuous line.

The same step helps with each new potential. Before you calculate, find the length $a$ of the problem and compute $\hbar^2/(2ma^2)$. Compare the other energies with it. For a well of the depth $U_0$, the number $U_0/\varepsilon_0$ decides everything, as you will see in @sec:sst-finite-well.

::: check chk:sst-one-energy
1. An electron is in a stationary state with $E = \qty{2.0}{eV}$. How long does one turn of its clock take? What do you see of this turning if you measure the place of many such electrons at different times?
2. A box is made half as wide. What happens to $E_1$, and to the period of its clock?
3. A friend says: "The density does not move, so the electron is at rest, and its kinetic energy is zero." Which part is right?
:::
