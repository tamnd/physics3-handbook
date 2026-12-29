---
title: Exercises
---

## The invariant mass

::: exercise exr:cld-two-photons {level=1 kind=computation}
A detector sees two photons of \qty{400}{MeV} and \qty{150}{MeV}. At what angle between them would their invariant mass equal the rest energy of a neutral pion, \qty{134.977}{MeV}?
:::

::: exercise exr:cld-jpsi-event {level=1 kind=computation}
Row 94 of `events.csv` holds event 75612982 of run 165617. Its muons have $E_1 = \qty{7.5544}{GeV}$ and $E_2 = \qty{3.8416}{GeV}$, and the momenta times $c$, in GeV, $(1.2913, -5.3588, -5.1646)$ and $(-0.9896, -3.4548, -1.3534)$. (a) Find the invariant mass of the pair, and compare it with the value \qty{3.1004}{GeV} in the column `M`. (b) How fast does the centre-of-momentum frame move? (c) Which particle decayed?
:::

::: exercise exr:cld-cm-frame {level=3 kind=derivation}
A particle of mass $m_a$ and energy $E_a$ hits a particle of mass $m_b$ at rest. Their invariant mass is $M$. (a) Show that the centre-of-momentum frame moves with the Lorentz factor $\gamma_\mathrm{cm} = (E_a + m_b c^2)/Mc^2$. (b) Show that in that frame the particle $b$ has the energy $E_b^* = (M^2 + m_b^2 - m_a^2)c^2/2M$. (c) Check both results on the antiproton threshold of @ex:cld-antiproton.
:::

## Decays

::: exercise exr:cld-kaon-mu {level=1 kind=computation}
A positive kaon, of rest energy \qty{493.677}{MeV}, decays at rest into a muon and a neutrino. Find the momentum, the energy, the kinetic energy and the speed of the muon. The rest energy of the muon is \qty{105.658}{MeV}.
:::

::: exercise exr:cld-pion-e {level=2 kind=computation}
A pion at rest can also decay into a positron and a neutrino, $\pi^+ \to e^+ + \nu$, though it seldom does. (a) Find the momentum and the energy of the positron, with $m_e c^2 = \qty{0.511}{MeV}$. (b) Find its Lorentz factor, and how far below $c$ its speed lies. (c) Compare the momentum with that of the muon in @ex:cld-pion-decay, and explain why it is larger.
:::

::: exercise exr:cld-flight-range {level=2 kind=computation}
A J/ψ, of rest energy \qty{3096.9}{MeV}, has the momentum \qty{20}{GeV}/$c$ along $x$ and decays into two muons. (a) Find the energy and the momentum of each muon in the rest frame of the J/ψ. (b) Find the smallest and the largest energy of a muon in the laboratory. (c) What is the sum of the two energies of one decay?
:::

::: exercise exr:cld-ellipse-focus {level=3 kind=derivation}
The momenta of the products of a decay in flight end on the ellipse of @eq:cld-ellipse. (a) Show that for photons, $E^* = p^* c$, the origin is a focus of the ellipse. (b) For a product with mass, $E^* > p^* c$. Show that the origin lies inside the ellipse if $\beta < p^* c/E^*$, and outside it if $\beta > p^* c/E^*$. (c) What does case (b) mean for the directions in which the products can fly in the laboratory?
:::

## Thresholds

::: exercise exr:cld-pion-threshold {level=1 kind=computation}
A proton hits a proton at rest and makes a neutral pion, $\mathrm{p} + \mathrm{p} \to \mathrm{p} + \mathrm{p} + \pi^0$. (a) Find the threshold energy, with $m_\mathrm{p} c^2 = \qty{938.272}{MeV}$ and $m_\pi c^2 = \qty{134.977}{MeV}$. (b) What kinetic energy does each beam need in a collider of two equal proton beams?
:::

::: exercise exr:cld-photoproduction {level=2 kind=computation}
A photon hits a proton at rest and makes a neutral pion, $\gamma + \mathrm{p} \to \mathrm{p} + \pi^0$. (a) Use @eq:cld-threshold with $m_a = 0$ to find the threshold energy of the photon. (b) Show that it equals $m_\pi c^2\,(1 + m_\pi/2m_\mathrm{p})$. (c) Why is it larger than $m_\pi c^2$?
:::

::: exercise exr:cld-tevatron {level=1 kind=computation}
The Tevatron near Chicago collided protons and antiprotons of \qty{0.98}{TeV} each. (a) Find $E_\mathrm{cm}$. (b) What energy would a proton beam on protons at rest need to give the same $E_\mathrm{cm}$?
:::

::: exercise exr:cld-gzk {level=3 kind=estimation}
Space is full of the photons of the cosmic microwave background, with a typical energy of $\qty{6.3e-4}{eV}$. A proton of extreme energy that meets one head-on can make a pion, $\mathrm{p} + \gamma \to \mathrm{p} + \pi^0$. (a) Find the least energy of the proton for this reaction. (b) What does this mean for protons of higher energy that come from far away?
:::

## Compton scattering

::: exercise exr:cld-cobalt-back {level=1 kind=computation}
Cobalt 60 sends out gamma rays of \qty{1173.228}{keV}. Find the energy of such a photon after it is scattered straight back by a free electron at rest.
:::

::: exercise exr:cld-compton-edge {level=2 kind=computation}
A detector of gamma rays records the energy that each photon leaves in it. When a photon of \qty{661.657}{keV} scatters once and then escapes, the detector records the kinetic energy of the electron. (a) Find the largest energy that it can record in this way. (b) At what angle does the photon then leave?
:::

::: exercise exr:cld-inverse-compton {level=3 kind=derivation}
An electron of energy $E$ and speed $\beta c$ meets a photon of energy $\varepsilon$ head-on. (a) With four-momenta, show that a photon scattered straight forward, along the electron, has the energy
$$ \varepsilon' = \frac{\varepsilon E (1 + \beta)}{E(1 - \beta) + 2\varepsilon} . $$
(b) For $E \gg mc^2$, show that $\varepsilon' \approx E x/(1 + x)$ with $x = 4\varepsilon E/(mc^2)^2$. (c) Green laser light of \qty{2.33}{eV} meets electrons of \qty{10}{GeV}. Find $\varepsilon'$.
:::

## Peaks

::: exercise exr:cld-z-lifetime {level=1 kind=computation}
The Z has the width $\Gamma = \qty{2.4955}{GeV}$. (a) Find its lifetime. (b) How far does light go in that time? Compare it with the radius of a proton, about \qty{0.84}{fm}.
:::

::: exercise exr:cld-upsilon-gaps {level=2 kind=computation}
The fit of @fig:cld-peaks puts the three Υ states at \qty{9.447}{GeV}, \qty{10.003}{GeV} and \qty{10.343}{GeV}. (a) Find the gaps between the 2S and the 1S and between the 3S and the 1S, and compare them with the Review. (b) Suppose every momentum in the file were too small by the same fraction $f$. Show that every mass would then be too small by about $f$, and find $f$ from the Υ(1S). (c) Correct the gaps with this $f$. Does the correction matter?
:::

::: exercise exr:cld-side-bands {level=2 kind=computation}
In `masses.csv` the window from \qty{9.30}{GeV} to \qty{9.60}{GeV} around the Υ(1S) holds 3025 events. The side bands from \qty{9.00}{GeV} to \qty{9.15}{GeV} and from \qty{9.75}{GeV} to \qty{9.90}{GeV} hold 481 and 725 events. The peak has the width $\sigma = \qty{0.102}{GeV}$. (a) Estimate the number $N_\mathrm{s}$ of events of the Υ(1S) in the window, as in @lab:cld-dimuons. It is the number in the window, not in the whole peak. (b) Find the uncertainty of its centre. (c) In this file the Υ(2S) lies at \qty{10.003}{GeV}, so the upper band ends \qty{0.10}{GeV} below it. What does that do to your answer to (a)? (d) The window reaches $1.5\sigma$ to each side of the centre and holds 86 percent of a bell curve. Use this to estimate the events of the whole peak, and compare with @sec:cld-peaks.
:::
