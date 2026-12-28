---
title: Near the nucleus and far away
---

@eq:hyd-unitless looks harmless, but no function that you know solves it at first sight. A good start is to look at the two ends. Close to the proton one term is larger than all others, and far away another one is. At each end the equation gets short. Then we try to join the two ends.

## Two short equations

*Close to the proton.* For $l \ge 1$ the hill $l(l + 1)/\rho^2$ beats everything else. You solved this case in @der:agm-near-centre, and the result was $u \propto \rho^{\,l + 1}$. For $l = 0$ the hill is missing. Then $2/\rho$ is the largest term. But $u$ starts from zero there like $\rho$, so $u'' = -2u/\rho$ stays finite, and $u$ begins as a straight line. The rule $\rho^{\,l + 1}$ holds for $l = 0$ too.

*Far away.* Both terms in the bracket go to zero. For a bound state $\varepsilon$ is negative, so write
$$ \varepsilon = -\kappa^2 , \qquad \kappa > 0 . $$ {#eq:hyd-kappa}
What is left is $u'' = \kappa^2u$. The solutions are $e^{-\kappa\rho}$ and $e^{+\kappa\rho}$. The second one puts the electron infinitely far away, and it is no state of an atom. So the state must end in the tail $e^{-\kappa\rho}$. A smaller binding energy means a longer tail.

::: figure fig:hyd-two-ends {fig=q2-08-two-ends width=1}
The two ends for $l = 1$. (a) Close to the proton the function starts as $\rho^2$ (dashed). (b) Far away it ends as $e^{-\kappa\rho}$. On this logarithmic scale a pure exponential function is a straight line (dashed), and the function bends slowly towards this slope.
:::

@fig:hyd-two-ends shows both ends for one state. In (b) the curve follows the straight line only slowly. The term $2/\rho$ dies out slowly, and it leaves a power of $\rho$ in front of the exponential function. We take care of this power in the next section.

## A lucky join

What is the simplest function with both ends right? Multiply them, $u = \rho^{\,l + 1}\,e^{-\kappa\rho}$, and see how far you come.

::: derivation der:hyd-top (The product of the two ends)
Differentiate twice with the product rule:
$$ u'' = \left(\frac{l(l + 1)}{\rho^2} - \frac{2\kappa(l + 1)}{\rho} + \kappa^2\right)u . $$
And what should it be? @eq:hyd-unitless asks for
$$ u'' = \left(\frac{l(l + 1)}{\rho^2} - \frac2\rho + \kappa^2\right)u . $$
The first term agrees, and so does the last one. The terms with $1/\rho$ agree if $\kappa(l + 1) = 1$.
:::

So this is more than an approximation. For one value of $\kappa$ the product is an exact solution. For each $l$ we have a state and its energy:
$$ u = \rho^{\,l + 1}\,e^{-\rho/(l + 1)} , \qquad \varepsilon = -\frac{1}{(l + 1)^2} . $$ {#eq:hyd-top}
It has no node, and a state without a node is the lowest one in its well (@sec:sst-shape). So the lowest energies for $l = 0$, 1 and 2 are $-1$, $-\frac14$ and $-\frac19$. In electronvolts they are $-13.6$, $-3.40$ and $-\qty{1.51}{eV}$. These are Bohr's first three levels.

## The ground state

For $l = 0$ the state is $u = \rho\,e^{-\rho}$. It has the energy $-E_\mathrm{R} = -\qty{13.6}{eV}$, and this is the lowest energy of all. The wave function itself is $u/r$ times the constant $Y_0^0$, so it is an exponential function and nothing else.

::: example ex:hyd-ground-state (The ground state and its norm)
Write down the wave function of the ground state with its factor in front. Then find the density at the proton and the chance to find the electron inside the proton.

*Factor.* Let $\psi = N\,e^{-r/a}$. The probability in the whole space must be 1. A shell with the radius $r$ has the volume $4\pi r^2\,\mathrm{d}r$, so
$$ 1 = N^2\int_0^\infty 4\pi r^2\,e^{-2r/a}\,\mathrm{d}r = N^2 \times 4\pi \times 2\left(\frac a2\right)^3 = N^2\,\pi a^3 . $$

*Result.*
$$ \psi = \frac{1}{\sqrt{\pi a^3}}\;e^{-r/a} . $$ {#eq:hyd-ground}

*At the proton.* The density there is $1/\pi a^3$, that is $2.1 \times 10^{-6}$ for each cubic picometre. It is the largest density of the whole cloud.

*Inside the proton.* The density changes by nothing worth a word over $\qty{0.84}{fm}$. So multiply it by the volume of the proton. The chance is $\frac43\,(\qty{0.84}{fm}/a)^3 = 5 \times 10^{-15}$. The electron is found inside the proton now and then, and that is no accident for either of them. It happens in 5 of $10^{15}$ measurements.
:::

@fig:hyd-ground shows $u$ in its well. Up to $\rho = 2$ the energy lies above the potential, and the curve bends towards the axis. From there on it bends away and becomes a tail. The curve of $\psi$ is different: it has a sharp peak at the proton. This peak has a reason too. The force on the electron has no limit there, and the wave function answers with a kink.

::: figure fig:hyd-ground {fig=q2-08-ground width=1}
The ground state. (a) The function $u = \rho\,e^{-\rho}$, drawn at the height of its energy in the well $-2/\rho$. The dot at $\rho = 2$ is the turning point, where the curve is straight for a moment. (b) A cut through the wave function $\psi$ along a line through the proton.
:::

## Why the electron does not fall in

A ball in a well without a bottom would fall and fall. A classical atom does this and is gone in $\qty{1.6e-11}{s}$ (@sec:cri-atoms). Our electron has settled at $-\qty{13.6}{eV}$ and goes no deeper. What holds it?

Let the size of the cloud be free, and look at the energy. Take a cloud of the same form with any size $b$, that is $u \propto \rho\,e^{-\rho/b}$. For $b = 1$ it is the ground state. For smaller $b$ the electron sits closer to the proton.

::: derivation der:hyd-size (The energy of a cloud of the size b)
*Norm.* We need integrals of the form $\int_0^\infty\rho^k\,e^{-2\rho/b}\,\mathrm{d}\rho = k!\,(b/2)^{k+1}$. For $k = 2$ this is $b^3/4$.

*Attraction.* The mean of $2/\rho$ is $2\int\rho\,e^{-2\rho/b}\,\mathrm{d}\rho$ divided by the norm. This is $2 \times \frac{b^2}{4} \big/ \frac{b^3}{4} = 2/b$.

*Kinetic energy.* It is the mean of $-u''$, and here $u'' = (1/b^2 - 2/(b\rho))\,u$. The mean of $1/\rho$ is $1/b$, as you have seen. So the mean of $-u''$ is $-1/b^2 + 2/b^2 = 1/b^2$.
:::

Together, in units of $E_\mathrm{R}$ and $a$:
$$ E(b) = \frac{1}{b^2} - \frac2b . $$ {#eq:hyd-size}

::: figure fig:hyd-size {fig=q2-08-size width=1}
The energy of a cloud against its size. The kinetic energy is the brown curve, the energy of the attraction is the blue one, and the black one is their sum. The dot marks the lowest total energy, at the size $b = 1$. A cloud of half this size has the total energy zero.
:::

Both terms get larger when the cloud shrinks, but not at the same rate, @fig:hyd-size. Make the cloud half as large. The gain from the attraction doubles, from 2 to 4 units. The price in kinetic energy goes up fourfold, from 1 to 4 units. Nothing is left, and an atom of this size would fall apart. Make the cloud twice as large, and you lose more attraction than you save in motion: the energy is $\frac14 - 1 = -\frac34$. In between, at $b = 1$, is the best bargain.

So the electron does not fall into the proton, because it would have to be squeezed. A narrow cloud means short waves, and short waves mean a large kinetic energy. Chapter 6 said the same with $\Delta x\,\Delta p$ (@thm:cmt-robertson). No force holds the electron away from the proton. Its own wave does.

This also answers the question about the size. An atom is as large as it is because the bargain is best there. For a heavier particle the motion is cheaper, and the atom gets smaller. With a muon in the place of the electron it is 186 times smaller, and such atoms have been made (@sec:bhr-limits).

::: check chk:hyd-ends
1. Two bound states have the energies $-\qty{3.4}{eV}$ and $-\qty{0.85}{eV}$. Which one has the longer tail, and by what factor?
2. @eq:hyd-top gives one state for each $l$. Why is it the lowest state with this $l$?
3. A cloud has the size $b = \frac23$. How large is its energy in electronvolts? Is it bound?
:::
