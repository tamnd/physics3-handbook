---
title: Decays at rest and in flight
---

A particle that decays into two others gives them energies that conservation fixes completely. This section finds those energies in the rest frame of the parent, then carries them into a frame in which the parent moves.

## Two products at rest

A particle of mass $M$ rests and decays into two particles of masses $m_1$ and $m_2$. Its momentum is zero, so the two products fly apart with opposite momenta of one size $p^*$. Its energy is $Mc^2$, so $E_1 + E_2 = Mc^2$. Two equations and the relation of energy and momentum for each product fix both energies.

::: derivation der:cld-two-body (Energies and momentum in a decay at rest)
Write $E_2 = Mc^2 - E_1$ and square both sides:

$$
E_2^2 = (Mc^2)^2 - 2Mc^2 E_1 + E_1^2 .
$$

By @eq:emc-relation, $E_1^2 = (p^* c)^2 + (m_1 c^2)^2$ and $E_2^2 = (p^* c)^2 + (m_2 c^2)^2$. The two products have the same $p^*$, so the difference of these is $E_2^2 - E_1^2 = (m_2^2 - m_1^2)\,c^4$. Move $E_1^2$ to the left side of the squared equation and put in this difference:

$$
(m_2^2 - m_1^2)\,c^4 = (Mc^2)^2 - 2Mc^2 E_1 .
$$

Solve for $E_1$:

$$
E_1 = \frac{M^2 + m_1^2 - m_2^2}{2M}\,c^2 .
$$ {#eq:cld-e1}

The momentum follows from $(p^* c)^2 = E_1^2 - (m_1 c^2)^2$. Bring both terms to the denominator $4M^2$:

$$
(p^* c)^2 = \frac{(M^2 + m_1^2 - m_2^2)^2 - 4M^2 m_1^2}{4M^2}\,c^4 .
$$

The numerator is a difference of two squares. It factors into $(M^2 + m_1^2 - m_2^2 - 2Mm_1)(M^2 + m_1^2 - m_2^2 + 2Mm_1)$, and each bracket is again a difference of squares: $(M - m_1)^2 - m_2^2$ and $(M + m_1)^2 - m_2^2$. Factor both and take the square root:

$$
p^* c = \frac{c^2}{2M} \sqrt{(M - m_1 - m_2)(M - m_1 + m_2)(M + m_1 - m_2)(M + m_1 + m_2)} .
$$ {#eq:cld-p-star}
:::

Swap the labels 1 and 2 in @eq:cld-e1 to get $E_2$. The two energies add up to $Mc^2$, as they must. The first factor under the root in @eq:cld-p-star is positive only if $M > m_1 + m_2$. A particle can decay into two others only if it is heavier than the two together, which is @eq:cld-mass-bound once more.

A decay into exactly two particles is a **two-body decay**. In the rest frame of the parent its products have fixed energies, whatever the direction in which they fly. A decay into three particles is different: the three can share the energy in many ways, and the energy of each one has a range. In beta decay the electron comes out with a spread of energies. That spread showed that a third particle, the neutrino, leaves unseen.

::: example ex:cld-pion-decay (A pion decays at rest)
*Problem.* A positive pion at rest decays into a positive muon and a neutrino, $\pi^+ \to \mu^+ + \nu$. The rest energies are $m_\pi c^2 = \qty{139.570}{MeV}$ and $m_\mu c^2 = \qty{105.658}{MeV}$ [@navas2024], and the mass of the neutrino is small enough to neglect. Find the momentum, the energy, the kinetic energy and the speed of the muon.

*Solution.* Put $m_1 = m_\mu$ and $m_2 = 0$ in @eq:cld-p-star. The four factors become $(M - m_1)^2 (M + m_1)^2$, so $p^* c = (M^2 - m_1^2)c^2/2M$. With the rest energies in MeV, $M^2 c^4 = 19479.78$ and $m_1^2 c^4 = 11163.61$, so

$$
p^* c = \frac{19479.78 - 11163.61}{2 \times 139.570}\ \mathrm{MeV} = \frac{8316.17}{279.140}\ \mathrm{MeV} = \qty{29.792}{MeV} .
$$

By @eq:cld-e1 the energy of the muon is $E_\mu = (19479.78 + 11163.61)/279.140 = \qty{109.778}{MeV}$. Its kinetic energy is $109.778 - 105.658 = \qty{4.120}{MeV}$. By @eq:emc-velocity its speed is $p^* c/E_\mu = 29.792/109.778 = 0.2714$ times $c$.

*Check.* The neutrino has $E = p^* c = \qty{29.792}{MeV}$. The two energies add up to $109.778 + 29.792 = \qty{139.570}{MeV}$, the rest energy of the pion.
:::

Every muon from a pion at rest has a kinetic energy of \qty{4.120}{MeV}. In a photographic emulsion all these muons stop after the same length of track. That single length was one of the clues that the pion decays into two particles, not three.

## A photon does not decay

A photon has $M = 0$. The invariant mass of any products would also be zero, so by @eq:cld-mass-bound their masses would add up to zero. A photon cannot turn into an electron and a positron, whatever its energy. Its energy is not the issue: in the frame of the pair the total momentum is zero, while no frame gives the photon zero momentum. A photon of high energy makes a pair only near a nucleus or an electron, which takes up part of the momentum. Chapter 5 of Q1 treats this pair production.

## Decays in flight

Most particles decay while they move. Let the parent move at the speed $\beta c$ along $x$ in the laboratory. In its rest frame a product has the energy $E^*$ and the momentum $p^*$, at the angle $\theta^*$ to the $x$ axis. The boost from the rest frame to the laboratory is @eq:fvc-boost with $-\beta$ in place of $\beta$, so

$$
E = \gamma\left( E^* + \beta\,p^* c \cos\theta^* \right) , \qquad p_x c = \gamma\left( p^* c \cos\theta^* + \beta E^* \right) , \qquad p_y = p^* \sin\theta^* .
$$ {#eq:cld-flight}

A product that flies forward in the rest frame, $\theta^* = 0$, gains energy. A product that flies backward loses it. The energy in the laboratory ranges from $\gamma(E^* - \beta p^* c)$ to $\gamma(E^* + \beta p^* c)$.

A parent without spin sends its products into every direction with the same chance. Equal areas on a sphere then get equal numbers of products. The band of the sphere between $\theta^*$ and $\theta^* + d\theta^*$ has the area $2\pi \sin\theta^*\,d\theta^* = -2\pi\,d(\cos\theta^*)$. So $\cos\theta^*$ is spread evenly from $-1$ to 1. By @eq:cld-flight the energy $E$ is a linear function of $\cos\theta^*$, and so it too is spread evenly between its two limits. A beam of neutral pions of one energy gives photons whose energies form a flat box.

The momenta of @eq:cld-flight trace a curve as $\theta^*$ turns. Put $\cos\theta^* = (p_x - \gamma\beta E^*/c)/\gamma p^*$ and $\sin\theta^* = p_y/p^*$ into $\cos^2\theta^* + \sin^2\theta^* = 1$:

$$
\frac{\left( p_x - \gamma\beta E^*/c \right)^2}{\gamma^2 p^{*2}} + \frac{p_y^2}{p^{*2}} = 1 .
$$ {#eq:cld-ellipse}

In the rest frame the momenta end on a circle of radius $p^*$. In the laboratory they end on an ellipse, stretched by $\gamma$ along the motion and pushed forward by $\gamma\beta E^*/c$. @fig:cld-decay draws both for a neutral pion that decays into two photons.

::: figure fig:cld-decay {fig=r1-09-decay width=1 interactive=cld-decay}
A neutral pion decays into two photons, drawn as momenta times $c$ in MeV. (a) In the rest frame of the pion the photons fly apart with \qty{67.49}{MeV} each, here at $\theta^* = 45°$ and $225°$. Every direction ends on the circle. (b) In the laboratory the pion moves at $0.8c$ along $x$. The same photons have \qty{176.11}{MeV} and \qty{48.85}{MeV}, at $15.7°$ above and $77.6°$ below the motion. The momenta now end on an ellipse, and the origin is one of its foci.
:::

For photons $E^* = p^* c$, and then the distance from the centre of the ellipse to a focus is $\gamma\beta p^*$, the same as the shift of the centre. So the origin of the laboratory momenta is a focus of the ellipse (@exr:cld-ellipse-focus). The two momenta of one decay add up to the momentum of the pion, $2\gamma\beta p^*$ along $x$. Their tips are therefore the ends of a chord through the centre of the ellipse.

::: example ex:cld-pi0-flight (Photons from a fast neutral pion)
*Problem.* A neutral pion, of rest energy \qty{134.977}{MeV} [@navas2024], has the energy \qty{1}{GeV} in the laboratory. It decays into two photons. Find the range of the energies of the photons, and the angle between the two photons when they have equal energies.

*Solution.* The Lorentz factor of the pion is $\gamma = 1000/134.977 = 7.4087$, and its speed is $\beta = \sqrt{1 - 1/\gamma^2} = 0.99085$. In its rest frame each photon has $E^* = p^* c = \qty{67.488}{MeV}$, so $\gamma E^* = \qty{500.00}{MeV}$, half the energy of the pion. By @eq:cld-flight the smallest and the largest energy are

$$
500.00 \times (1 - 0.99085) = \qty{4.58}{MeV} , \qquad 500.00 \times (1 + 0.99085) = \qty{995.42}{MeV} .
$$

When the photons share the energy equally, each has \qty{500}{MeV}. By @eq:cld-two-photons, $(134.977)^2 = 2 \times 500^2 \times (1 - \cos\theta)$, so $1 - \cos\theta = 0.036437$ and $\theta = 15.51°$.

*Check.* With $E_1 = E_2 = E/2$, @eq:cld-two-photons becomes $(Mc^2)^2 = E^2 \sin^2(\theta/2)$, since $1 - \cos\theta = 2\sin^2(\theta/2)$. So $\sin(\theta/2) = 134.977/1000 = 0.13498$, $\theta/2 = 7.757°$ and $\theta = 15.51°$.
:::

Equal energies give the smallest angle between the two photons. Any other split of $E_1 + E_2 = E$ makes $E_1E_2$ smaller, so by @eq:cld-two-photons $1 - \cos\theta$ must be larger. The faster the pion, the narrower this smallest angle. At \qty{100}{GeV}, $\sin(\theta/2) = 134.977/100000$ and the smallest angle is $0.15°$, so a detector may see the two photons as one.

::: check chk:cld-decays
1. A particle of rest energy \qty{548}{MeV} decays at rest into two photons. Find the energy of each photon.
2. A parent moves at $0.6c$. In its rest frame it gives off photons of \qty{50}{MeV}. Find the smallest and the largest energy of these photons in the laboratory.
3. Why can a photon of \qty{10}{MeV} not turn into an electron and a positron in empty space?
:::
