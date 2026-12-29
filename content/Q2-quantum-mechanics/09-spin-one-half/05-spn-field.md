---
title: A spin in a magnetic field
---

A field that is the same everywhere does not split a beam. The force on a magnet needs a field that changes from place to place (@eq:stg-force-z). Yet an even field is not idle. It turns the state, and in this way the neutron of the opening was turned. In this section you follow a spin through time.

## Two levels

A small magnet with the moment $\boldsymbol{\mu}$ has the energy $-\boldsymbol{\mu}\cdot\mathbf{B}$ in a field (@eq:mag-dipole-energy). The moment of a particle comes from its spin, and the two are proportional: $\boldsymbol{\mu} = \gamma\,\mathbf{S}$. The number $\gamma$ is the gyromagnetic ratio of the particle. Q1 used only its size. Here it also has a sign, @tbl:spn-gamma. For the electron and the neutron it is negative, so their moment points against their spin.

| Particle | $\gamma/2\pi$ | Moment and spin |
| --- | --- | --- |
| electron | $\qty{-28.0}{GHz/T}$ | opposite |
| neutron | $\qty{-29.2}{MHz/T}$ | opposite |
| proton | $\qty{+42.6}{MHz/T}$ | same direction |

: The gyromagnetic ratio of three particles [@mohr2025]. {#tbl:spn-gamma}

Let the axis $z$ point along the field. Then
$$ \hat{H} = -\gamma\,\hat{\mathbf{S}}\cdot\mathbf{B} = -\gamma B\,\hat{S}_z . $$ {#eq:spn-h}
The operator of the energy is $\hat{S}_z$ times a number. So the states with a sharp energy are $\lvert{+z}\rangle$ and $\lvert{-z}\rangle$, the two beams of a magnet along the field. Their energies are $-\frac12\gamma\hbar B$ and $+\frac12\gamma\hbar B$. The distance of the two levels is
$$ \Delta E = \hbar\,\omega_\mathrm{L} , \qquad \omega_\mathrm{L} = |\gamma|\,B . $$ {#eq:spn-larmor}
It grows in proportion to the field, @fig:spn-levels. For an electron $\lvert{-z}\rangle$ is the lower level. There the spin points against the field, and the moment points along it.

::: figure fig:spn-levels {fig=q2-09-levels width=1}
(a) The two levels of an electron in a field. At one tesla they are $\qty{116}{\micro eV}$ apart. (b) The spin (black) and the moment (red) in the two states. The lower level has its moment along the field.
:::

A photon with the energy $\hbar\omega_\mathrm{L}$ can lift the spin from the lower level to the upper one. At one tesla this is a microwave of $\qty{28.0}{GHz}$ for an electron, and a radio wave of $\qty{42.6}{MHz}$ for a proton. A hospital scanner with $\qty{1.5}{T}$ calls the protons of your body at $\qty{63.9}{MHz}$.

## The hands turn

What does a spin do that points neither along the field nor against it? Its state is a sum of the two levels, and each hand turns with its own energy (@eq:brk-evolution).

::: derivation der:spn-precession (Around the field)
Take an electron or a neutron. The level $\lvert{+z}\rangle$ has the energy $+\frac12\hbar\omega_\mathrm{L}$, and $\lvert{-z}\rangle$ has $-\frac12\hbar\omega_\mathrm{L}$. At the start the spin points along the direction with the angles $\theta$ and $\phi_0$ (@eq:spn-n-state). After the time $t$ the two amplitudes are
$$ a = \cos\tfrac{\theta}{2}\;e^{-i\omega_\mathrm{L}t/2} , \qquad b = e^{i\phi_0}\sin\tfrac{\theta}{2}\;e^{+i\omega_\mathrm{L}t/2} . $$ {#eq:spn-hands}
Take out the phase of the first one. Then $a$ is real again, and $b$ has the phase $\phi_0 + \omega_\mathrm{L}t$. This is again a state of a direction. Its angles are
$$ \theta(t) = \theta , \qquad \phi(t) = \phi_0 + \omega_\mathrm{L}t . $$ {#eq:spn-precession}
:::

So the direction keeps its angle to the field and runs around it, @fig:spn-precession (a). One turn takes the time $2\pi/\omega_\mathrm{L}$. This is the **Larmor precession**. For a proton the sign of $\gamma$ is the other one, and the direction runs the other way round.

The three means follow the direction (@eq:spn-mean-arrow):
$$ \langle S_x\rangle = \tfrac12\hbar\sin\theta\cos(\phi_0 + \omega_\mathrm{L}t) , \qquad \langle S_z\rangle = \tfrac12\hbar\cos\theta . $$ {#eq:spn-means-field}
The mean of $S_y$ is the same as that of $S_x$ with the sine in the place of the cosine. The component along the field stays, and the two others swing, @fig:spn-precession (b).

::: figure fig:spn-precession {fig=q2-09-precession width=1 interactive=spn-ball}
A spin with $\theta = 50°$ and $\phi_0 = 0$ in a field along $z$. (a) The tip of the arrow runs around the field. The dots are equally far apart in time. (b) The means of $S_x$ (red) and $S_z$ (black) in units of $\frac12\hbar$, for two turns. In the moving figure you set the start and the axis of the field, and you see the two amplitudes as well.
:::

Q1 found the same motion with a torque, as for a spinning top (@eq:stg-larmor). There it was the arrow of an orbit, with half of this rate. The electron has $g = 2.00$, so its spin turns twice as fast. Here nothing but the phases of two levels has turned. The means follow the law of the top because the energy is proportional to a component of the spin.

And if the spin points exactly along the field? Then there is only one level and one hand. Its phase is a common phase, and nothing happens at all. A field makes only those spins turn that are a sum of the two levels.

::: example ex:spn-earth-field (An electron in the field of the Earth)
The field of the Earth is about $\qty{50}{\micro T}$. An electron starts with its spin along $+x$, and the field points along $z$. (a) How long does one turn take? (b) When does a magnet along $x$ show $-\frac12\hbar$ for sure? (c) Compare the distance of the levels with the energy of the motion in warm air, $\qty{0.025}{eV}$.

*(a)* The rate is $\qty{28.0}{GHz/T} \times \qty{5.0e-5}{T} = \qty{1.40}{MHz}$. One turn takes $1/\qty{1.40}{MHz} = \qty{0.71}{\micro s}$.

*(b)* After half of a turn the spin points along $-x$. That is after $\qty{0.36}{\micro s}$, and then again after each full turn.

*(c)* The distance is $h \times \qty{1.40}{MHz} = \qty{5.8e-9}{eV}$. This is four million times smaller than $\qty{0.025}{eV}$. So in warm matter almost as many spins stand in the upper level as in the lower one. The turning goes on all the same, because it needs only the phases.
:::

## Turn a spin where you want it

You can choose the axis of the field. With it you can bring a spin to any point of the ball. Take atoms with the spin along $+z$ and switch on a field along $x$. The arrow now runs around $x$, from the upper pole through the equator to the lower pole. Switch the field off after a quarter of a turn, and the spin lies on the equator. After half of a turn it points along $-z$. No atom is lost on the way, and no question has been asked. Compare this with the 179 filters of @eq:spn-many.

For a beam you do not switch. The particle flies through a piece of field with the length $\ell$. It stays there for the time $\ell/v$, so its spin turns by the angle
$$ \alpha = \omega_\mathrm{L}\,\frac{\ell}{v} = \frac{|\gamma|\,B\ell}{v} . $$ {#eq:spn-angle}
Only the product of field and length counts.

::: example ex:spn-neutron-turn (How much field turns a neutron once?)
A neutron has the wavelength $\qty{0.18}{nm}$. (a) How fast is it? (b) Which product of field and length turns its spin once? (c) A magnet is $\qty{2.0}{cm}$ long. Which field turns the spin upside down?

*(a)* By @eq:dbw-de-broglie $v = h/(m\lambda) = \qty{6.626e-34}{J.s}/(\qty{1.675e-27}{kg} \times \qty{1.8e-10}{m}) = \qty{2198}{m/s}$.

*(b)* One turn takes $1/(\qty{29.16}{MHz/T} \times B)$. In this time the neutron flies the length $\ell$. So $B\ell = \qty{2198}{m/s}/\qty{29.16}{MHz/T} = \qty{7.54e-5}{T.m}$.

*(c)* Half of a turn needs half of it, $\qty{3.77e-5}{T.m}$. Over $\qty{2.0}{cm}$ this is $\qty{1.9}{mT}$, a third of the field of a weak kitchen magnet.
:::

::: check chk:spn-field
1. An electron stands in a field of $\qty{0.34}{T}$. Which frequency fits the distance of its two levels?
2. The spin of an electron points exactly against the field. How does it move?
3. An electron and a proton start together with the spin along $+x$ in the same field along $z$. How many times faster does the electron turn? Do both turn in the same sense?
:::
