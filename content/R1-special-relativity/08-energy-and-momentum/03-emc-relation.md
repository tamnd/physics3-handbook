---
title: The energy-momentum relation and particles of zero mass
---

The momentum $\gamma_u m\mathbf{u}$ of @eq:emc-momentum and the energy $\gamma_u mc^2$ of @eq:emc-energy both hang on the speed through $\gamma_u$. Remove the speed, and a relation between $E$ and $p$ is left that holds for every particle, at every speed and in every frame.

## The relation

::: derivation der:emc-relation (Energy and momentum without the speed)
Square the energy and the momentum times $c$, and subtract:

$$
E^2 - (pc)^2 = \gamma_u^2 m^2 c^4 - \gamma_u^2 m^2 u^2 c^2 = \gamma_u^2 m^2 c^4 \left( 1 - \frac{u^2}{c^2} \right) .
$$

The product $\gamma_u^2 (1 - u^2/c^2)$ is 1, so

$$
E^2 = (pc)^2 + (mc^2)^2 .
$$ {#eq:emc-relation}
:::

@sec:fvc-four-momentum found the same relation as the norm of the four-momentum (@eq:fvc-energy-momentum). Here it follows from the two formulas that the collisions gave. The momentum and the energy also give the velocity. Divide @eq:emc-momentum by @eq:emc-energy, and $\gamma_u$ cancels: $\mathbf{p}/E = \mathbf{u}/c^2$, or

$$
\mathbf{u} = \frac{\mathbf{p}c^2}{E} .
$$ {#eq:emc-velocity}

## The triangle

@eq:emc-relation has the form of the theorem of Pythagoras. The rest energy $mc^2$ and $pc$ are the two legs of a right triangle, and $E$ is its long side (@fig:emc-triangle). Let $\theta$ be the angle between the long side and the leg $mc^2$. Then $\sin\theta = pc/E = \beta_u$ by @eq:emc-velocity, and $\cos\theta = mc^2/E = 1/\gamma_u$. At rest the leg $pc$ is zero, and the triangle shrinks to the upright leg, $E = mc^2$. As the speed grows, $\theta$ opens toward a right angle and $pc$ grows without bound. The leg $mc^2$ stays the same, so $E$ and $pc$ come closer: $E - pc = (mc^2)^2/(E + pc)$.

::: figure fig:emc-triangle {fig=r1-08-triangle width=1 interactive=emc-triangle}
The energy, the momentum and the mass of an electron. (a) The right triangle of an electron with $K = \qty{1}{MeV}$: the legs $mc^2 = \qty{0.511}{MeV}$ and $pc = \qty{1.422}{MeV}$, the long side $E = \qty{1.511}{MeV}$, and the angle $\theta = 70.2°$, with $\sin\theta = \beta_u = 0.941$. (b) The energy against $pc$ for the electron, solid, and for a particle of zero mass, $E = pc$, dashed. The dot marks the electron of (a). Newton's $E = mc^2 + p^2/2m$, dotted, lies above the solid curve, and at the $pc$ of the dot it gives \qty{2.49}{MeV}.
:::

::: example ex:emc-electron-mev (An electron of 1 MeV)
An electron has the kinetic energy \qty{1}{MeV}. Find its energy, its momentum and its speed.

*Solution.* By @eq:emc-energy, $E = K + mc^2 = 1 + 0.51100 = \qty{1.51100}{MeV}$. By @eq:emc-relation,

$$
pc = \sqrt{1.51100^2 - 0.51100^2} = \sqrt{2.28312 - 0.26112} = \sqrt{2.02200} = 1.42197 ,
$$

so $p = \qty{1.42197}{MeV}/c$. By @eq:emc-velocity the speed is $u/c = pc/E = 1.42197/1.51100 = 0.94108$. Newton's $\tfrac{1}{2}mu^2 = \qty{1}{MeV}$ would give $u/c = \sqrt{2/0.51100} = 1.978$.

*Check.* The Lorentz factor is $E/mc^2 = 1.51100/0.51100 = 2.9569$, and $\sqrt{1 - 1/2.9569^2} = 0.94108$, the same speed. @exr:fvc-electron-energy found the same numbers from the four-momentum.
:::

For a particle with $E \gg mc^2$, the gap between its speed and $c$ is small. By @eq:emc-velocity and the triangle,

$$
1 - \beta_u = \frac{E - pc}{E} = \frac{(mc^2)^2}{E\,(E + pc)} \approx \frac{1}{2}\left( \frac{mc^2}{E} \right)^2 .
$$ {#eq:emc-gap}

The protons of the Large Hadron Collider have $E = \qty{6.8}{TeV}$. Their gap is $\tfrac{1}{2}(0.938272/6800)^2 = 9.52 \times 10^{-9}$, so they move \qty{2.85}{m/s} slower than light.

## Particles of zero mass

For a particle of zero mass, @eq:emc-relation gives $E = pc$, and @eq:emc-velocity gives $u = c$. Such a particle moves at $c$ in every frame. It has no frame of rest, since at rest it would have neither momentum nor energy. The converse also holds: a particle that moves at $c$ has $E = pc$ by @eq:emc-velocity, and then $m = 0$. The triangle of such a particle is flat, with $\theta = 90°$.

The photon is such a particle, and light carries the momentum $E/c$. A beam of light that a surface absorbs gives it momentum at the rate of the power divided by $c$. Sunlight at 1 au brings \qty{1361}{W/m^2}, so it pushes on a black surface that faces the Sun with the pressure $1361/c = \qty{4.54e-6}{Pa}$. A mirror sends the light back and receives twice the momentum. The sail of IKAROS, launched to Venus in 2010, was a square 14 m on a side [@tsuda2011]. As a perfect mirror facing the Sun at 1 au, its 196 square metres would feel $2 \times 1361 \times 196/c = \qty{1.78e-3}{N}$. This is the weight of a fifth of a gram, yet in space nothing holds the sail back.

The mass of any particle follows from its energy and momentum, $mc^2 = \sqrt{E^2 - (pc)^2}$. Every frame finds the same value, as it should for the invariant mass of a particle.

::: check chk:emc-relation
1. A proton has $pc = \qty{938.272}{MeV}$, equal to its rest energy. Find its energy and its speed.
2. A particle has $E = \qty{5}{GeV}$ and $pc = \qty{4}{GeV}$. Find its mass and its speed.
3. Is there a frame in which a photon is at rest?
4. For which particles is the triangle of @fig:emc-triangle flat?
:::
