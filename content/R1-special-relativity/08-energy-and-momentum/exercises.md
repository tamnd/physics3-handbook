---
title: Exercises
---

## Momentum

::: exercise exr:emc-newton-fails {level=1 kind=computation}
Repeat the collision of @fig:emc-collision with $u = 0.3c$ and $v = 0.8c$. (a) Find the velocity and the speed of ball $B$ in $S$ before the collision. (b) Find the change of the total momentum of Newton along $y$ in $S$. (c) Find the change of $\gamma_u m u_y$ for each ball, and show that the two changes cancel.
:::

::: exercise exr:emc-middle {level=2 kind=derivation}
In the collision of @sec:emc-momentum, Bob's frame moves at $v$ along the $x$ axis of $S$. (a) Find the speed $v_m$ of the frame in which the two balls move along $x$ at equal and opposite speeds. Evaluate it for $v = 0.6c$ and $v = 0.8c$. (b) Show that in this frame the two balls also have equal and opposite velocities along $y$, before and after the collision. (c) Newton's momentum is conserved in this frame. Why does that not make it a law?
:::

::: exercise exr:emc-field {level=2 kind=computation}
An electric field of \qty{1}{MV/m} pushes an electron along $x$ from rest, as in @ex:emc-push. (a) At what time does $pc$ equal the rest energy, \qty{0.511}{MeV}? What is the speed then? (b) What is the kinetic energy then, and how far has the electron gone? Use the work $F\,x$. (c) Newton's electron reaches $c$ at the same time as in (a). Explain why.
:::

## Energy

::: exercise exr:emc-k-electron {level=1 kind=computation}
Find the kinetic energy of an electron at $0.5c$, $0.9c$ and $0.99c$, in MeV, and the value of $\tfrac{1}{2}mu^2$ at each speed.
:::

::: exercise exr:emc-speed-from-k {level=1 kind=computation}
Find the speed of (a) a proton of kinetic energy \qty{1}{GeV}, and (b) an electron of kinetic energy \qty{25}{keV}, as in the picture tube of an old television. In each case compare with Newton's speed.
:::

::: exercise exr:emc-one-percent {level=2 kind=computation}
(a) Use @eq:emc-k-series to estimate the speed at which Newton's $\tfrac{1}{2}mu^2$ falls short of the kinetic energy by 1%. (b) Solve $(\gamma_u - 1)/(\tfrac{1}{2}\beta_u^2) = 1.01$ for $\beta_u$ by trial, and compare. (c) Give the speed in km/s.
:::

::: exercise exr:emc-kettle {level=1 kind=estimation}
A kettle heats \qty{1.5}{kg} of water from \qty{20}{°C} to \qty{100}{°C}. The specific heat of water is \qty{4186}{J/(kg.K)}. By how much does the mass of the water grow? What part of its mass is that?
:::

::: exercise exr:emc-stick-rest {level=3 kind=derivation}
A lump of mass $m$ moves at $0.6c$ and hits an equal lump at rest. They stick. (a) Use the conservation of energy and of momentum to find the mass $M$ and the speed of the new lump. (b) Find the kinetic energy before and after, in units of $mc^2$. (c) Show that the kinetic energy that is lost equals $(M - 2m)c^2$.
:::

## The relation

::: exercise exr:emc-muon {level=1 kind=computation}
A muon, of rest energy \qty{105.658}{MeV}, has $pc = \qty{200}{MeV}$. Find its energy, its kinetic energy, its speed and its Lorentz factor.
:::

::: exercise exr:emc-lhc-lap {level=2 kind=computation}
A proton of \qty{6.8}{TeV} goes round the ring of the Large Hadron Collider, \qty{26.659}{km} long. (a) Find its Lorentz factor. (b) A flash of light runs beside it. How far ahead is the flash after one turn? (c) How many turns does the proton make each second? Check that the flash gains \qty{2.85}{m} each second.
:::

::: exercise exr:emc-sn1987a {level=3 kind=estimation}
The supernova SN 1987A, 168 000 light years away, sent out a burst of neutrinos. The detectors Kamiokande II and IMB caught 19 of them within 13 seconds, with energies between 7.5 and 40 MeV [@hirata1987; @bionta1987]. (a) A neutrino of mass $m$ and energy $E \gg mc^2$ arrives later than light by the time $t\,(1 - \beta_u)$, where $t$ is the time light takes. Find the delay for $mc^2 = \qty{1}{eV}$ and $E = \qty{10}{MeV}$. (b) If the neutrinos left at one moment, what mass would spread the arrivals of neutrinos of 10 and 20 MeV over 13 seconds? (c) What does this say about the mass of the neutrino?
:::

## Bertozzi's electrons

::: exercise exr:emc-proton-race {level=1 kind=computation}
A proton, of rest energy \qty{938.272}{MeV}, gets the kinetic energy \qty{15}{MeV} and flies over Bertozzi's track of \qty{8.4}{m}. Find its speed by @eq:emc-beta-k and the time of flight. Compare them with the electron of the same energy, and with Newton's speed of the proton.
:::

::: exercise exr:emc-weigh-electron {level=2 kind=computation}
The runs of @sec:emc-bertozzi can be read the other way, to weigh the electron. (a) From the run at \qty{0.5}{MeV}, with $t = \qty{3.23e-8}{s}$, find $u/c$, then $\gamma_u$, then $mc^2 = K/(\gamma_u - 1)$. (b) Repeat for the run at \qty{4.5}{MeV}, with $t = \qty{2.84e-8}{s}$, and again with $t$ shorter and longer by $\qty{0.01e-8}{s}$. (c) Why do the fast runs weigh the electron so badly?
:::

::: exercise exr:emc-field-track {level=2 kind=computation}
An electron starts from rest in the field of \qty{1}{MV/m} of @ex:emc-push. (a) How far must it go to reach the kinetic energy \qty{15}{MeV} of Bertozzi's fastest run? (b) How long does that take? Use @eq:emc-constant-force. (c) Find its mean speed on the way.
:::

## Nuclear masses

::: exercise exr:emc-dd {level=1 kind=computation}
Two nuclei of deuterium can fuse in two ways: $^2\mathrm{H} + {}^2\mathrm{H} \to {}^3\mathrm{He} + \mathrm{n}$ and $^2\mathrm{H} + {}^2\mathrm{H} \to {}^3\mathrm{H} + {}^1\mathrm{H}$. The atomic masses are \qty{2.014101778}{u} for hydrogen 2, \qty{3.016029322}{u} for helium 3, \qty{3.016049281}{u} for hydrogen 3 and \qty{1.007825032}{u} for hydrogen 1, and the neutron has \qty{1.008664916}{u} [@wang2021]. Find $Q$ for each way. How do the helium 3 and the neutron share the energy of the first?
:::

::: exercise exr:emc-deuteron-split {level=3 kind=derivation}
A gamma ray can split a nucleus of deuterium at rest into a proton and a neutron: $\gamma + {}^2\mathrm{H} \to \mathrm{p} + \mathrm{n}$. Use the masses of @exr:emc-dd. (a) Find the binding energy $B$ of the deuteron by @eq:emc-binding. (b) Show that the gamma ray needs the energy $E_\gamma = (M_\mathrm{f}^2 - M^2)\,c^2/(2M)$ at least, where $M$ is the mass of the deuteron and $M_\mathrm{f}$ the sum of the masses of the proton and the neutron. (c) Evaluate it, and show that it exceeds $B$ by $B^2/(2Mc^2)$. Where does the extra energy go?
:::

::: exercise exr:emc-sun-life {level=2 kind=estimation}
The Sun burns $\qty{5.98e11}{kg}$ of hydrogen each second (@sec:emc-nuclear). About 70 percent of its mass of $\qty{1.99e30}{kg}$ was hydrogen, and about a tenth of the hydrogen lies in the core, hot enough to burn. (a) How long is the whole life of the Sun at the power of today, from its start until the hydrogen of the core is gone? (b) What share of its mass will it have lost by the end?
:::
