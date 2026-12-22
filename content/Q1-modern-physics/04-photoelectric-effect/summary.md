---
title: Summary
---

- What the experiments show. Light frees electrons from a metal: the photoelectric effect. In a phototube a source sets the potential $V$ of the anode with respect to the cathode, and the current stops at $V = -V_0$, where $V_0$ is the stopping potential. The largest kinetic energy of the electrons is $K_\mathrm{max} = eV_0$ (@eq:pho-kmax). A current that stops at $\qty{-0.76}{V}$ means electrons of up to $\qty{1.22e-19}{J}$ and $\qty{5.2e5}{m/s}$. A saturation current of $\qty{2.0}{\micro A}$ means $1.25 \times 10^{13}$ electrons each second. A model with planar electrodes, energies spread evenly and the directions of Lambert's law gives $I/I_\mathrm{s} = 1 - x + x\ln x$ (@eq:pho-retarding), which meets the axis without a corner, so $V_0$ is the hardest reading. The five results for a clean metal in a vacuum: the saturation current is proportional to the power; $V_0$ does not depend on the power; $V_0$ grows linearly with the frequency, with the same slope for all metals; below a threshold frequency $\nu_0$ no electrons leave; and they leave with no measured delay (@sec:pho-observations).
- Why waves fail. If a wave shared its energy equally among the atoms of the surface, an electron would wait $t = \phi/(Ia)$ (@eq:pho-delay). For potassium, with $a = \qty{1.78e-19}{m^2}$ per atom, this is $\qty{2.07}{s}$ at $\qty{1}{W/m^2}$ and about 24 days at $\qty{1e-6}{W/m^2}$. Lawrence and Beams found in 1928 that the electrons leave less than $\qty{3e-9}{s}$ after the light arrives. A wave gives a free electron the mean energy $\bar{K} = e^2I/(2c\varepsilon_0m_\mathrm{e}\omega^2)$ (@eq:pho-shaken), $\qty{1.5e-18}{eV}$ in violet light of $\qty{1}{W/m^2}$; it grows with the intensity and falls with the frequency, the opposite of the measurements. Resonance would give a peak, and Lenard's trigger does not give the slope, so by 1905 the wave theory explained none of results 2 to 5 (@sec:pho-waves-fail).
- Einstein's equation. From the entropy of radiation in the range of Wien's law, Einstein found in 1905 that light behaves like a gas of independent quanta, today photons. A photon has the energy $E = h\nu = hc/\lambda$ (@eq:pho-photon-energy), with $hc = \qty{1239.84}{eV.nm}$: visible light carries $\qty{1.63}{eV}$ to $\qty{3.26}{eV}$ per photon. One photon gives all its energy to one electron, which spends at least the work function $\phi$ to leave, so $K_\mathrm{max} = h\nu - \phi$ (@eq:pho-einstein), and the threshold is $\nu_0 = \phi/h$, $\lambda_0 = hc/\phi$ (@eq:pho-threshold). Sodium, $\phi = \qty{2.75}{eV}$, in light of $\qty{400}{nm}$ gives $V_0 = \qty{0.35}{V}$; caesium, $\phi = \qty{2.14}{eV}$, has $\lambda_0 = \qty{579}{nm}$. The alkali metals have work functions inside the visible band, most other metals $\qty{4}{eV}$ to $\qty{6}{eV}$. The stopping potential is a line in $\nu$ with the slope $h/e = \qty{4.1356677e-15}{V.s}$, the same for every metal (@thm:pho-line). The equation holds for a clean surface in a vacuum, one photon per electron, a metal with $k_\mathrm{B}T$ small against $h\nu - \phi$, and a $V_0$ corrected for the contact potential (@sec:pho-einstein-equation).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $V$ | potential of the anode with respect to the cathode | @sec:pho-observations |
| $I$ | current of a phototube | @sec:pho-observations |
| $V_0$ | stopping potential | @sec:pho-observations |
| $K_\mathrm{max}$ | largest kinetic energy of the photoelectrons | @sec:pho-observations |
| $I_\mathrm{s}$ | saturation current | @sec:pho-observations |
| $x$ | the ratio $e\lvert V\rvert/K_\mathrm{max}$ | @sec:pho-observations |
| $\nu_0$ | threshold frequency | @sec:pho-observations |
| $t$ | delay that a wave would give | @sec:pho-waves-fail |
| $\phi$ | work function | @sec:pho-waves-fail |
| $I$ | intensity of the light | @sec:pho-waves-fail |
| $a$ | area of the surface per atom | @sec:pho-waves-fail |
| $n$ | number of atoms per unit volume | @sec:pho-waves-fail |
| $E_0$ | amplitude of the electric field of the wave | @sec:pho-waves-fail |
| $\bar{K}$ | mean kinetic energy of a shaken free electron | @sec:pho-waves-fail |
| $S$ | entropy of radiation | @sec:pho-einstein-equation |
| $\mathcal{V}$ | volume that the radiation fills | @sec:pho-einstein-equation |
| $\lambda_0$ | threshold wavelength | @sec:pho-einstein-equation |
| $\delta$ | depth of an electron below the top of the sea | @sec:pho-einstein-equation |
