---
title: Misconceptions
---

The photoelectric effect is easy to state, so it is also easy to state wrongly. Six wrong ideas about it and about photons are common, in books as well as in class. Each one below comes with the evidence against it.

::: misconception mis:pho-brighter-faster (Brighter light gives faster electrons)
The power of the light sets the number of electrons, not their energy. In @fig:pho-iv-intensity the saturation current doubles when the power doubles, but both curves end at the same stopping potential (@sec:pho-observations). A brighter beam has more photons each second, but each photon still has $h\nu$. Only the frequency changes the largest energy: in Millikan's tube the stopping reading moved by $\qty{2.62}{V}$ from the line 5461 to the line 2535 (@xp:pho-millikan). A wave would give the opposite, a largest energy that grows with the intensity and does not depend on the frequency (@fig:pho-wave-vs-data).
:::

::: misconception mis:pho-wait-long-enough (Any light frees electrons if it is bright enough or shines long enough)
Below the threshold frequency no electrons leave, at any intensity and after any time. Millikan's sodium had its threshold near $\qty{684}{nm}$ (@sec:pho-millikan). Its red line at $\qty{623.5}{nm}$ gave a current, but light of wavelengths longer than the threshold gives none. Copper, with a work function of about $\qty{4.65}{eV}$, gives no current in any visible light. A photon of too little energy cannot free an electron. Two photons do not add their energies either, because in the light of a lamp one electron almost never takes two. The rule fails only in the short and intense pulses of a laser, where an electron can take two photons (@exr:pho-two-photon). Even there the energy comes in whole photons, and the largest energy is $2h\nu - \phi$.
:::

::: misconception mis:pho-photon-shares (A photon gives a part of its energy to the electron and goes on with the rest)
In the photoelectric effect the photon is absorbed: it gives all of its energy $h\nu$ to one electron and is gone (@law:pho-einstein, @sec:pho-einstein-equation). The electrons that leave with less than $K_\mathrm{max}$ did not receive less from the photon. They lost energy inside the metal, on their way to the surface. A photon that gives a part of its energy and goes on with a longer wavelength does exist. But that is a different process, the scattering of a photon by an electron, which Chapter 5 describes. A free electron cannot absorb a whole photon, because energy and momentum cannot both be conserved. So in the photoelectric effect the metal around the electron takes up the momentum of the photon.
:::

::: misconception mis:pho-stop-work-function (The stopping potential gives the work function of the emitter)
The potential that a source puts between the emitter and the collector is not the potential that the electrons see. The two metals differ in work function, and the contact potential $V_\mathrm{c}$ adds to the potential of the source (@eq:pho-contact, @sec:pho-millikan). By @eq:pho-millikan-line the end of the current gives $h\nu - \phi_\mathrm{C}$, with the work function of the collector. In Millikan's tube the line of the stopping readings crossed zero at $1.040 \times 10^{15}\ \mathrm{Hz}$, the threshold of the copper gauze. The threshold of the sodium was at $4.38 \times 10^{14}\ \mathrm{Hz}$. He found it only with the contact potential of $\qty{2.51}{V}$, which he measured on its own. The contact potential does not change the slope $h/e$, because it moves all the points by the same amount.
:::

::: misconception mis:pho-nobel-relativity (Einstein received the Nobel Prize for relativity)
Einstein received the Nobel Prize in Physics for 1921. It was "for his services to Theoretical Physics, and especially for his discovery of the law of the photoelectric effect". The citation does not name relativity. The law of the prize is @law:pho-einstein, which Millikan's measurements of 1916 had confirmed (@xp:pho-millikan, @sec:pho-millikan). The committee did not give the prize for the light quantum itself either. In 1921 most physicists still did not accept it, and the scattering of X-rays of Chapter 5 came two years later.
:::

::: misconception mis:pho-led-exact (The turn-on voltage of an LED is the energy of its photons over $e$)
@eq:pho-led is a model, not a law. The current of an LED grows smoothly with the voltage, so the turn-on voltage depends on the chosen current. The energy of the electrons and holes that meet depends on the material and on the temperature of the crystal. In the sample record of @lab:pho-led-planck, $eV_\mathrm{on}$ at $\qty{1}{mA}$ differs from $h\nu$ by $\qty{-0.18}{eV}$ to $\qty{+0.04}{eV}$. The slope comes out 13 percent too large. The lab shows that the energy of a photon grows with its frequency, with a slope near $h/e$. But it measures $h$ only to about 15 percent. Millikan's tube, in which each electron takes one photon and the end of the current is sharp, measured it to about 1 percent.
:::
