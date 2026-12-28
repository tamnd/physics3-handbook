---
title: Reading a wave function from a potential
---

Few wells can be solved with a formula. But every wave function follows a few rules of shape, and with them you can sketch it before a computer draws it. The sketch also protects you from errors: if the computer shows something else, one of you is wrong, and you will want to know which.

## Which way does it bend?

Write @eq:sst-tise with the second derivative on one side:
$$ \frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} = -\frac{2m}{\hbar^2}\,\bigl(E - U(x)\bigr)\,\psi . $$ {#eq:sst-curvature}
The second derivative says how a curve bends. So the sign of $E - U$ decides the shape at each place, as @fig:sst-curvature shows.

- Where $E > U$, $\psi''$ has the opposite sign to $\psi$. Above the axis the curve bends down, below the axis it bends up. It always bends back towards the axis. This makes waves.
- Where $E < U$, $\psi''$ has the same sign as $\psi$. The curve bends away from the axis. This makes tails, and it also makes curves that run off to infinity.
- Where $E = U$, the curve is straight for a moment. A ball with the energy $E$ would turn back there, so this is called a turning point.

The strength of the bending grows with $|E - U|$ and with $|\psi|$ itself. Near the axis every curve is nearly straight.

::: figure fig:sst-curvature {fig=q2-02-curvature width=0.8}
A bound state and its potential. Between the two turning points (dashed lines) the energy is above the potential, and the curve bends towards the axis. Outside it bends away from the axis and forms two tails.
:::

## Wavelength and height

Inside a wide well the wave has many bends, and you can speak of a local wavelength. The kinetic energy at the place $x$ is $E - U(x)$, so by de Broglie's relation
$$ \lambda(x) = \frac{h}{\sqrt{2m\,\bigl(E - U(x)\bigr)}} . $$ {#eq:sst-local-wavelength}
Where the well is deep the particle is fast, and the waves are short. Where the floor rises the waves get longer.

And the height of the waves? A bound state is a sum of a wave to the right and an equal wave to the left (@sec:sst-one-energy). The wave to the right carries a probability current, its density times its speed $v$ (@sec:wfn-current). In a stationary state nothing piles up, so this current is the same at every place. Then the density must be large where the speed is small:
$$ |\psi|^2 \propto \frac{1}{v(x)} , \qquad v(x) = \sqrt{\frac{2\,\bigl(E - U(x)\bigr)}{m}} . $$ {#eq:sst-slow}
Here $|\psi|^2$ means the density averaged over one wave. A ball does the same. It spends more time where it is slow, so a photograph taken at a random moment finds it there more often.

::: example ex:sst-ramp (A box with a sloping floor)
In a box of $\qty{2.0}{nm}$ the floor rises evenly from 0 at the left wall to $\qty{6.0}{eV}$ at the right wall. An electron is in the state number 8, with the energy $E = \qty{9.14}{eV}$. Compare the waves at the two walls.

At the left wall the kinetic energy is $K_1 = \qty{9.14}{eV}$, at the right wall $K_2 = \qty{3.14}{eV}$. By @eq:sst-local-wavelength the wavelengths stand in the ratio
$$ \frac{\lambda_2}{\lambda_1} = \sqrt{\frac{K_1}{K_2}} = 1.71 . $$
By @eq:sst-slow the density at the right is also 1.71 times that at the left. The amplitude is its square root, 1.31 times larger. @fig:sst-ramp shows the computed state. Its last bump is 1.25 times as high as its first one. The two bumps sit a little away from the walls, and for their places the rule also gives 1.25.
:::

::: figure fig:sst-ramp {fig=q2-02-ramp width=0.8}
The state number 8 of an electron in a box with a sloping floor. To the right the electron is slower: the waves are longer and higher. The dashed curves show the height that @eq:sst-slow predicts.
:::

So the answer to the last question of the start is: more probable where it is slow. But look at the condition. The reasoning needs a potential that changes little over one wavelength. High states with many waves obey it well. The lowest state of a well has only half a wave, and there the rule can fail completely. A ball on a spring is fastest in the middle and most often found near the ends. The lowest state of an electron in the same potential is most probable in the middle.

## Why only some energies fit

Why does a well allow only certain energies? You can watch it happen. Choose an energy $E$, start on the far left in the forbidden region with a small tail, and follow @eq:sst-curvature step by step to the right. This is called shooting.

@fig:sst-shooting shows three shots. With a little too little energy the curve bends too weakly inside the well. It comes out on the right too high and too flat, bends away from the axis, and runs up to infinity. With a little too much energy it bends too strongly, crosses the axis, and runs down to infinity. Only between the two is there one energy at which the curve lands on the axis and stays there. That energy is a level.

::: figure fig:sst-shooting {fig=q2-02-shooting width=1}
Three shots into the well of @ex:sst-well, from left to right. (a) The energy $\qty{0.92}{eV}$ is too low, and the curve runs up. (b) At the level $\qty{0.961}{eV}$ it ends in a tail. (c) At $\qty{1.00}{eV}$ it is too high, and the curve runs down.
:::

Now raise the energy further. The curve bends faster and faster, and its crossings with the axis move to the left. Each time one more crossing has come in from the far right, the curve once more lands on the axis, and there is a new level. So the levels are ordered by their number of nodes:

- the lowest state has no node inside the well;
- the next state has one node, the third has two;
- the state number $n$ has $n - 1$ nodes.

The end points at hard walls do not count. This holds for the bound states of every potential in one dimension (math3:N4). It is a strong check. If a computer gives you a "first excited state" with two nodes, it has missed a level.

## Mirrors

Many wells look the same in a mirror: $U(-x) = U(x)$, with $x = 0$ in the middle. What does this say about the states?

::: derivation der:sst-parity (Even or odd, and nothing else)
First, no two different bound states have the same energy. Take two solutions $\psi$ and $\phi$ for one energy $E$. By @eq:sst-curvature the derivative of $\psi\phi' - \psi'\phi$ is $\psi\phi'' - \psi''\phi$, and this is zero, because both second derivatives have the same factor. So $\psi\phi' - \psi'\phi$ is constant. Far outside both functions go to zero, so the constant is zero. Then $\phi'/\phi = \psi'/\psi$, and $\phi$ is a number times $\psi$. The two are the same state.

Now take a bound state $\psi(x)$ in a well with a mirror at $x = 0$. Its mirror image $\psi(-x)$ solves the same equation with the same energy. By the first step it is a number times the state itself, $\psi(-x) = c\,\psi(x)$. Use the mirror twice, and you must be back where you started: $c^2 = 1$. So $c$ is $1$ or $-1$.
:::

Each bound state of such a well is either even, $\psi(-x) = \psi(x)$, or odd, $\psi(-x) = -\psi(x)$. This property of a state is its **parity**. M2 found the same for the modes of a chain (@sec:chn-symmetry). An odd state has a node at $x = 0$, and an even one has none there. With the rule of the nodes, the states must alternate: even, odd, even, odd, starting with even.

Parity saves work. For a mirror well you solve only the right half. The slope at the middle is zero for the even states, and the value is zero for the odd ones. It also gives integrals for nothing. In a state with a parity the density $|\psi|^2$ is even, so the mean position is the middle.

A superposition of an even and an odd state has no parity, and its density can lean to one side. This is what the state of @fig:sst-slosh does.

## A recipe for a sketch

To sketch the state number $n$ in a potential $U(x)$:

1. Draw $U(x)$ and a horizontal line at a guessed energy $E$. Mark the turning points.
2. Between the turning points, draw $n - 1$ nodes. Put them closer together where $E - U$ is larger.
3. Make the bumps higher where $E - U$ is smaller.
4. Outside, add tails that never cross the axis. Make a tail short where $U - E$ is large. At a hard wall the curve ends at zero with a corner.
5. If the well has a mirror, check the parity: even for odd $n$, odd for even $n$.

@fig:sst-gallery shows the result for four wells. Cover the curves with your hand, sketch them, and compare.

::: figure fig:sst-gallery {fig=q2-02-gallery width=1}
The three lowest states of four wells, computed. Each is drawn with its zero line at the height of its energy. (a) Hard walls. (b) The potential of a spring. (c) A well with a step in its floor. (d) A hard wall on the left and an even slope on the right, as for a ball above a floor.
:::

::: check chk:sst-shape
1. A bound state has four nodes. Which number does it have, counted from the lowest state? What is its parity, if the well has a mirror?
2. At some place $U$ is larger than $E$, and $\psi$ is negative there. Does the curve bend up or down?
3. In @fig:sst-gallery (c), on which side of the well does the lowest state have its bump, and why?
:::
