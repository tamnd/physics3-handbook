---
title: Four-momentum and its conservation
---

In a collision of billiard balls the sum of the momenta $m\mathbf{u}$ is the same before and after. Velocities add by the rules of @eq:lrt-add-across, so a sum of $m\mathbf{u}$ that is conserved in one frame is not conserved in another. A law that every frame accepts must be written with four-vectors. If two four-vectors are equal in one frame, the same matrix turns them into equal columns in every other frame. So a sum of four-vectors that is the same before and after a collision in one frame is the same in all of them.

## The definition

The mass of a particle is measured in the frame in which it rests, so every frame agrees on it. Multiply the four-velocity by this number.

::: definition def:fvc-four-momentum (Four-momentum)
The **four-momentum** of a particle of mass $m$ that moves with the velocity $\mathbf{u}$ is

$$
P^\mu = m\,U^\mu = (\gamma_u m c, \gamma_u m \mathbf{u}) .
$$ {#eq:fvc-four-momentum}
:::

A four-vector times an invariant number is a four-vector, so $P^\mu$ changes from frame to frame by the Lorentz matrix. It points along the world line of the particle, as $U^\mu$ does.

## Energy and momentum

At low speed the components take a form we know. By the binomial expansion, $\gamma_u = (1 - u^2/c^2)^{-1/2} \approx 1 + u^2/2c^2$ for $u \ll c$. The space part is then $\gamma_u m \mathbf{u} \approx m\mathbf{u}$, the momentum of Newton. The time part times $c$ is

$$
\gamma_u m c^2 \approx m c^2 + \tfrac{1}{2} m u^2 ,
$$

the kinetic energy of Newton plus the constant $mc^2$. These limits give the components their names. The space part is the momentum $\mathbf{p} = \gamma_u m \mathbf{u}$, and $c$ times the time part is the energy $E = \gamma_u m c^2$:

$$
P^\mu = \left( \frac{E}{c}, \mathbf{p} \right) .
$$ {#eq:fvc-p-energy}

At rest the energy is $mc^2$, and the kinetic energy is the rest of it, $K = E - mc^2 = (\gamma_u - 1)\,mc^2$. Chapter 8 finds the same momentum and energy from a collision seen in two frames, and tests them on fast electrons.

Particle physicists give energies in MeV or GeV, momenta in MeV/$c$ and masses in MeV/$c^2$. A proton has the rest energy \qty{938.272}{MeV}. At $0.6c$ its Lorentz factor is 1.25, so its energy is $1.25 \times 938.272 = \qty{1172.84}{MeV}$ and its momentum is $1.25 \times 0.6 \times 938.272 = \qty{703.70}{MeV}/c$. Its kinetic energy is \qty{234.57}{MeV}, while $\tfrac{1}{2}mu^2$ would give $0.18 \times 938.272 = \qty{168.89}{MeV}$.

## The norm is $m^2c^2$

By @eq:fvc-u-norm the norm of the four-velocity is $c^2$. The norm of the four-momentum is $m^2$ times that:

$$
P \cdot P = m^2\,U \cdot U = m^2 c^2 .
$$ {#eq:fvc-p-norm}

Write the left side with the components of @eq:fvc-p-energy, $P \cdot P = E^2/c^2 - p^2$, and multiply by $c^2$:

$$
E^2 = (pc)^2 + (mc^2)^2 .
$$ {#eq:fvc-energy-momentum}

With energies in MeV, momenta in MeV/$c$ and masses in MeV/$c^2$, the factors of $c$ drop out of the numbers, and $E^2 = p^2 + m^2$.

::: example ex:fvc-beam-proton (A proton of the beam)
*Problem.* In 1972 the proton synchrotron of CERN sent protons of momentum $\qty{24}{GeV}/c$ into a bubble chamber [@woithe2018]. Find the energy, the kinetic energy, the Lorentz factor and the speed of such a proton.

*Solution.* By @eq:fvc-energy-momentum, in GeV, $E = \sqrt{24^2 + 0.938272^2} = \sqrt{576.880354} = \qty{24.0183}{GeV}$. The kinetic energy is $24.0183 - 0.9383 = \qty{23.0801}{GeV}$. The Lorentz factor is $E/mc^2 = 24.0183/0.938272 = 25.598$. The speed follows from the two components, $\beta = pc/E = 24/24.0183 = 0.999237$.

*Check.* For $pc \gg mc^2$ the root is close to $pc + (mc^2)^2/2pc = 24 + 0.880354/48 = \qty{24.0183}{GeV}$, the same.
:::

A particle with no mass has $P \cdot P = 0$, so its four-momentum is lightlike. Then $E = pc$, and its speed is $pc^2/E = c$. Light is made of such particles, the photons. A photon of green light has the energy \qty{2.3}{eV} and the momentum $\qty{2.3}{eV}/c$. Its four-momentum lies on the light cone, in every frame.

## Conservation

In a decay or a collision of particles that nothing outside acts on, the sum of the four-momenta after is the sum before. The sum before and the sum after are four-vectors, and so is their difference $\Delta P^\mu$. The law says that every component of $\Delta P^\mu$ is zero. By the argument at the start of this section, it then holds in every frame. It also contains a surprise.

::: derivation der:fvc-conservation (Momentum conserved in every frame conserves energy)
Suppose that momentum is conserved in every inertial frame, and ask nothing of the energy. In $S$ the space components of the difference are then zero, $\Delta P^1 = \Delta P^2 = \Delta P^3 = 0$. Let $S'$ move at $\beta c$ along $x$. By @eq:fvc-boost the $x$ component in $S'$ is

$$
\Delta P'^1 = \gamma\,(\Delta P^1 - \beta\,\Delta P^0) = -\gamma\beta\,\Delta P^0 .
$$

Momentum is also conserved in $S'$, so $\Delta P'^1 = 0$. The factor $\gamma\beta$ is not zero, so $\Delta P^0 = 0$. The energy is conserved too.
:::

So the conservation of momentum, asked of every frame, brings the conservation of energy with it. The energy that is conserved is the whole of $E = \gamma_u mc^2$, the rest energy included. The masses and the kinetic energies need not be conserved one by one. @fig:fvc-decay shows a decay in which part of the rest energy becomes kinetic energy.

::: figure fig:fvc-decay {fig=r1-07-decay width=1}
The decay of a neutral kaon into two pions, on axes of the momentum along $x$ and the energy, both in MeV. (a) In the frame of the kaon the pions fly apart with the momenta $\pm\qty{206.0}{MeV}/c$, and their four-momenta, drawn one after the other, add up to the four-momentum of the kaon at rest, $(0, 497.6)$. (b) In a frame in which the kaon moves at $0.6c$ the arrows have new components, $(444.1, 465.5)$ and $(-70.9, 156.5)$, and they still add up to that of the kaon, $(373.2, 622.0)$.
:::

::: example ex:fvc-kaon (A decay at rest)
*Problem.* A neutral kaon at rest, of rest energy \qty{497.611}{MeV}, decays into two charged pions, each of rest energy \qty{139.570}{MeV} [@navas2024]. Find the energy, the momentum and the kinetic energy of each pion.

*Solution.* The kaon has no momentum, so the pions fly apart with equal and opposite momenta. Equal momenta and equal masses give equal energies by @eq:fvc-energy-momentum. The energies add up to the energy of the kaon, so each pion has $E = 497.611/2 = \qty{248.806}{MeV}$. Its momentum is

$$
pc = \sqrt{248.806^2 - 139.570^2} = \sqrt{42424.6} = \qty{205.97}{MeV} ,
$$

and its kinetic energy is $248.806 - 139.570 = \qty{109.24}{MeV}$.

*Check.* The two kinetic energies add up to \qty{218.47}{MeV}, and the rest energy lost is $497.611 - 2 \times 139.570 = \qty{218.47}{MeV}$. The sum of the masses is not conserved, but the energy is.
:::

::: check chk:fvc-four-momentum
1. Find the energy and the momentum of an electron, of rest energy \qty{0.511}{MeV}, that moves at $0.6c$.
2. A particle has $E = \qty{5}{GeV}$ and $pc = \qty{4}{GeV}$. Find its mass and its speed.
3. Can a four-momentum be spacelike?
4. In the decay of @ex:fvc-kaon, which quantities are the same before and after: the sum of the energies, the sum of the masses, the sum of the kinetic energies?
:::
