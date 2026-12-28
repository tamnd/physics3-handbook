---
title: The invariant mass of a system
---

A particle has a four-momentum $P$, and its norm is $m^2 c^2$ (@eq:fvc-p-norm). A group of particles also has a four-momentum: the sum of theirs. Its norm gives a mass to the whole group. This section finds what that mass means and how to compute it.

## The mass of a group of particles

Let particles $1, 2, \dots, n$ have the energies $E_i$ and the momenta $\mathbf{p}_i$. Their total four-momentum is $P = P_1 + P_2 + \dots + P_n$. Its time component is $E/c$, with $E = \sum E_i$, and its space part is $\mathbf{p} = \sum \mathbf{p}_i$. The norm of $P$ defines a mass $M$ for the group:

$$
(Mc^2)^2 = \left( \sum_i E_i \right)^2 - \left| \sum_i \mathbf{p}_i \right|^2 c^2 .
$$ {#eq:cld-invariant-mass}

This $M$ is the **invariant mass** of the system. For one particle it is the mass $m$ of the particle. Two facts make it useful.

First, every frame finds the same $M$. A boost changes the energies and the momenta, but $P \cdot P$ is a scalar product, and a scalar product is the same in every frame (@der:fvc-invariant). Two observers who disagree on every $E_i$ and every $\mathbf{p}_i$ still compute one value of $M$.

Second, $M$ does not change when the particles collide or decay. The total four-momentum is conserved (@der:fvc-conservation), so its norm is conserved too. If a particle of mass $M_0$ decays, the invariant mass of its products is $M_0$, whatever their number and their masses. This is how the peaks of @fig:cld-opening find the masses of particles that nobody sees.

## The frame of zero momentum

In most frames the group has a total momentum. One frame has none. By @eq:emc-velocity a particle moves at $\mathbf{p}c^2/E$. Give the group the same rule:

$$
\mathbf{v}_\mathrm{cm} = \frac{\sum_i \mathbf{p}_i\,c^2}{\sum_i E_i} .
$$ {#eq:cld-v-cm}

Turn the axes so that $\mathbf{v}_\mathrm{cm}$ points along $x$, and boost to the frame that moves at $\mathbf{v}_\mathrm{cm}$. By @eq:fvc-boost the total momentum there is $p'_x = \gamma(p_x - v_\mathrm{cm} E/c^2)$, and by @eq:cld-v-cm the bracket is zero. The other components of $\mathbf{p}$ were zero already. This frame is the centre-of-momentum frame of the group. Quantities measured in it carry a star.

In this frame the second term of @eq:cld-invariant-mass vanishes, and the total energy is $E^* = Mc^2$. So the invariant mass is the total energy of the group in the frame in which it has no momentum, divided by $c^2$. For one particle that frame is its rest frame, and $E^* = mc^2$ is its rest energy.

## Not the sum of the masses

In the centre-of-momentum frame each particle still moves, and each has an energy of at least its rest energy. That fixes a lower bound on $M$.

::: derivation der:cld-not-sum (The invariant mass is at least the sum of the masses)
In the centre-of-momentum frame the total energy is $Mc^2$, so

$$
Mc^2 = \sum_i E_i^* .
$$

By @eq:emc-relation each energy is $E_i^* = \sqrt{(p_i^* c)^2 + (m_i c^2)^2}$. The square root is smallest when $p_i^* = 0$, so $E_i^* \ge m_i c^2$. Add the $n$ inequalities and divide by $c^2$:

$$
M \ge m_1 + m_2 + \dots + m_n .
$$ {#eq:cld-mass-bound}

The two sides are equal only if every $p_i^*$ is zero, that is, if all the particles rest in one frame and move together.
:::

The surplus $M - \sum m_i$, times $c^2$, is the kinetic energy of the particles in the centre-of-momentum frame. The warm lump of @sec:emc-energy is such a case: its mass exceeds that of the two cold lumps by their kinetic energy divided by $c^2$. A hydrogen atom goes the other way. It is lighter than a free proton and a free electron by its binding energy divided by $c^2$. @eq:cld-mass-bound holds for free particles, each with its own energy $E_i^*$.

Two photons give the simplest case. Each has $m = 0$, so @eq:cld-mass-bound says only that $M \ge 0$. Put $m_1 = m_2 = 0$ and $p_i c = E_i$ in @eq:fvc-pair-mass, where $\theta$ is the angle between the two momenta:

$$
(Mc^2)^2 = 2 E_1 E_2 (1 - \cos\theta) .
$$ {#eq:cld-two-photons}

Two photons that fly in one direction have $\theta = 0$ and $M = 0$. Any other angle gives $M > 0$: a pair of massless particles can have a mass. Two photons of \qty{1}{MeV} each that fly apart have $\cos\theta = -1$, so $Mc^2 = \sqrt{2 \times 1 \times 1 \times 2} = \qty{2}{MeV}$. In the frame of the photons the total momentum is already zero, and $Mc^2$ is their total energy, as it should be.

The formula also holds, to a good approximation, for any pair of particles whose energies are much larger than their rest energies. A muon has the rest energy \qty{105.66}{MeV} [@navas2024], which is small against the tens of GeV of the muons in a Z decay.

::: example ex:cld-z-event (The mass of the Z from one event)
*Problem.* Event 109883144 of run 165617 is row 3762 of the file `events.csv`. Its two muons have the energies $E_1 = \qty{48.3107}{GeV}$ and $E_2 = \qty{46.5572}{GeV}$. Their momenta, times $c$ and in GeV, are $(-42.9009, -21.8397, -4.0567)$ and $(45.2490, -3.2727, 10.4583)$. Find the invariant mass of the pair and the speed of its centre-of-momentum frame.

*Solution.* The total energy is $E = 48.3107 + 46.5572 = \qty{94.8679}{GeV}$. Add the momenta component by component:

$$
\mathbf{p}c = (2.3481, -25.1124, 6.4016)\ \mathrm{GeV} .
$$

The squares of the components are 5.5136, 630.6326 and 40.9805, and their sum is $|\mathbf{p}c|^2 = 677.1267$ GeV². The square of the energy is $E^2 = 8999.9185$ GeV². By @eq:cld-invariant-mass,

$$
(Mc^2)^2 = 8999.9185 - 677.1267 = 8322.792\ \mathrm{GeV}^2 ,
$$

and $Mc^2 = \qty{91.229}{GeV}$. By @eq:cld-v-cm the centre-of-momentum frame moves at $v_\mathrm{cm}/c = |\mathbf{p}c|/E = 26.0216/94.8679 = 0.2743$.

*Check.* Use @eq:cld-two-photons, which neglects the masses of the muons. The scalar product of the two momenta gives $\cos\theta = -0.85016$, an angle of $148.2°$. Then $2 \times 48.3107 \times 46.5572 \times 1.85016 = 8322.79$ GeV², the same as before to five figures. The Particle Data Group gives \qty{91.188}{GeV} for the mass of the Z [@navas2024]. One event lands within 0.05 percent of it.
:::

The Z has a width of \qty{2.5}{GeV} [@navas2024], so its events spread over a few GeV around \qty{91.2}{GeV}. Another event in the file could have given \qty{89}{GeV} or \qty{93}{GeV}. This one landed close by luck, and the peak of many events finds the mass better than any one of them.

::: check chk:cld-invariant-mass
1. Two photons of \qty{100}{MeV} and \qty{50}{MeV} fly at $60°$ to each other. Find their invariant mass. What would it be if they flew apart, at $180°$?
2. A positron of kinetic energy \qty{1}{MeV} hits an electron at rest. Each has the rest energy \qty{0.511}{MeV}. Find the invariant mass of the pair and the speed of its centre-of-momentum frame.
3. A friend says that two photons have no mass, so no particle can decay into two photons. What do you answer?
:::
