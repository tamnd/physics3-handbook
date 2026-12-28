---
title: Invariants of two particles
---

The scalar product of two four-vectors is the same in every frame (@der:fvc-invariant). For two particles this gives numbers that every frame agrees on. Each of them has a plain meaning in one frame, and so it can be worked out in any frame that is convenient.

## The relative speed

Take two particles with the four-velocities $U_1$ and $U_2$. In the frame in which the first one rests, $U_1 = (c, 0, 0, 0)$, and the second moves with some speed $u_\mathrm{rel}$, so $U_2 = \gamma_\mathrm{rel}\,(c, \mathbf{u}_\mathrm{rel})$. Their scalar product in that frame is $c \times \gamma_\mathrm{rel} c$. It has the same value in every frame, so

$$
\gamma_\mathrm{rel} = \frac{U_1 \cdot U_2}{c^2} .
$$ {#eq:fvc-relative}

The speed of one particle as seen by the other follows from the four-velocities in any frame, with no boost.

::: example ex:fvc-head-on (Two protons head-on)
*Problem.* Two protons fly at each other, each at $0.6c$ in the frame of the laboratory. How fast does one move in the frame of the other?

*Solution.* With $\gamma = 1.25$, the four-velocities are $U_1 = 1.25\,(c, 0.6c, 0, 0)$ and $U_2 = 1.25\,(c, -0.6c, 0, 0)$. Their scalar product is $1.25^2\,(1 + 0.36)\,c^2 = 2.125\,c^2$. So $\gamma_\mathrm{rel} = 2.125$, and

$$
\beta_\mathrm{rel} = \sqrt{1 - \frac{1}{2.125^2}} = \sqrt{0.77855} = 0.88235 .
$$

*Check.* The rule of @eq:lrt-add-across gives $(0.6 + 0.6)/(1 + 0.36) = 1.2/1.36 = 0.88235$, the same.
:::

## The energy that one particle sees

Put a four-momentum in place of the second four-velocity. In the frame in which the first particle rests, $U_1 \cdot P_2 = c \times E_2^*/c$, where $E_2^*$ is the energy of the second particle in that frame. So

$$
E_2^* = U_1 \cdot P_2 = \frac{P_1 \cdot P_2}{m_1} .
$$ {#eq:fvc-energy-seen}

For the two protons of @ex:fvc-head-on, each has the energy \qty{1172.84}{MeV} in the laboratory. In the frame of one of them the other has $E^* = \gamma_\mathrm{rel}\,mc^2 = 2.125 \times 938.272 = \qty{1993.83}{MeV}$. Every frame agrees on that number, though each proton has a different energy in each frame.

## The norm of a sum

The sum of two four-momenta is a four-vector, and so its norm is an invariant too. Expand it with the rules of the scalar product, and use @eq:fvc-p-norm for each particle:

$$
(P_1 + P_2) \cdot (P_1 + P_2) = m_1^2 c^2 + m_2^2 c^2 + 2\,P_1 \cdot P_2 .
$$ {#eq:fvc-pair-norm}

Let the two particles be the products of a decay. By the conservation of four-momentum their sum is the four-momentum of the parent, whose norm is $M^2 c^2$. Write $P_1 \cdot P_2 = E_1 E_2/c^2 - p_1 p_2 \cos\theta$, with $\theta$ the angle between the two momenta, and multiply by $c^2$:

$$
(Mc^2)^2 = (m_1 c^2)^2 + (m_2 c^2)^2 + 2\left( E_1 E_2 - p_1 p_2 c^2 \cos\theta \right) .
$$ {#eq:fvc-pair-mass}

The right side holds only quantities that can be measured on the products. The left side is the mass of a parent that may leave no track at all. In panel (b) of @fig:fvc-decay the pions have $E_1 = 465.486$ and $E_2 = 156.528$ MeV, and the momenta 444.069 and $70.861$ MeV/$c$, in opposite directions. So $\cos\theta = -1$, and

$$
(Mc^2)^2 = 2 \times 139.570^2 + 2\,(72861.6 + 31467.2) = 38959.6 + 208657.6 = 247617.2 ,
$$

which gives $Mc^2 = \qty{497.61}{MeV}$, the kaon. Chapter 9 uses this rule to find new particles from the tracks of their daughters.

::: check chk:fvc-invariants
1. Two electrons move at $0.8c$ in the laboratory, in the same direction. Find $U_1 \cdot U_2$ and their relative speed.
2. A pion at rest is hit by a proton of energy \qty{1172.84}{MeV}. Find $P_\pi \cdot P_\mathrm{p}$, with the energies in MeV.
3. Two photons fly in the same direction. What is the norm of the sum of their four-momenta?
:::
