---
title: Summary
---

- What the experiments show. Light frees electrons from a metal: the photoelectric effect. In a phototube a source sets the potential $V$ of the anode with respect to the cathode. The current stops at $V = -V_0$, where $V_0$ is the stopping potential. The largest kinetic energy of the electrons is $K_\mathrm{max} = eV_0$ (@eq:pho-kmax). A current that stops at $\qty{-0.76}{V}$ means electrons of up to $\qty{1.22e-19}{J}$ and $\qty{5.2e5}{m/s}$. A saturation current of $\qty{2.0}{\micro A}$ means $1.25 \times 10^{13}$ electrons each second. Take a model with planar electrodes, energies spread evenly and the directions of Lambert's law. It gives $I/I_\mathrm{s} = 1 - x + x\ln x$ (@eq:pho-retarding), which meets the axis without a corner, so $V_0$ is the hardest reading. A clean metal in a vacuum gives five results. The saturation current is proportional to the power, and $V_0$ does not depend on the power. But $V_0$ grows linearly with the frequency, with the same slope for all metals. Below a threshold frequency $\nu_0$ no electrons leave, and above it they leave with no measured delay (@sec:pho-observations).
- Why waves fail. If a wave shared its energy equally among the atoms of the surface, an electron would wait $t = \phi/(Ia)$ (@eq:pho-delay). For potassium, with $a = \qty{1.78e-19}{m^2}$ per atom, this is $\qty{2.07}{s}$ at $\qty{1}{W/m^2}$ and about 24 days at $\qty{1e-6}{W/m^2}$. But Lawrence and Beams found in 1928 that the electrons leave less than $\qty{3e-9}{s}$ after the light arrives. A wave gives a free electron the mean energy $\bar{K} = e^2I/(2c\varepsilon_0m_\mathrm{e}\omega^2)$ (@eq:pho-shaken), $\qty{1.5e-18}{eV}$ in violet light of $\qty{1}{W/m^2}$. This energy grows with the intensity and falls with the frequency, the opposite of the measurements. Resonance would give a peak, and Lenard's trigger does not give the slope. So by 1905 the wave theory explained none of results 2 to 5 (@sec:pho-waves-fail).
- Einstein's equation. In 1905 Einstein used the entropy of radiation in the range of Wien's law. He found that light behaves like a gas of independent quanta, today called photons. A photon has the energy $E = h\nu = hc/\lambda$ (@eq:pho-photon-energy), with $hc = \qty{1239.84}{eV.nm}$: visible light carries $\qty{1.63}{eV}$ to $\qty{3.26}{eV}$ per photon. One photon gives all its energy to one electron, which spends at least the work function $\phi$ to leave. So $K_\mathrm{max} = h\nu - \phi$ (@eq:pho-einstein), and the threshold is $\nu_0 = \phi/h$, $\lambda_0 = hc/\phi$ (@eq:pho-threshold). Sodium, $\phi = \qty{2.75}{eV}$, in light of $\qty{400}{nm}$ gives $V_0 = \qty{0.35}{V}$. Caesium, $\phi = \qty{2.14}{eV}$, has $\lambda_0 = \qty{579}{nm}$. The alkali metals have work functions inside the visible band, most other metals $\qty{4}{eV}$ to $\qty{6}{eV}$. The stopping potential is a line in $\nu$ with the slope $h/e = \qty{4.1356677e-15}{V.s}$, the same for every metal (@thm:pho-line). The equation holds under four conditions (@sec:pho-einstein-equation). The surface is clean and in a vacuum, and each electron takes one photon. The metal has $k_\mathrm{B}T$ small against $h\nu - \phi$, and $V_0$ is corrected for the contact potential.
- Millikan's measurement. Millikan cut fresh surfaces of the alkali metals in a vacuum. On sodium he measured the end of the current for six lines of mercury [@millikan1916]. Two metals in contact differ in potential by the contact potential $V_\mathrm{c} = (\phi_\mathrm{C} - \phi_\mathrm{E})/e$ (@eq:pho-contact). So the current stops at $P_\mathrm{s} = (h\nu - \phi_\mathrm{C})/e$, with the work function of the collector (@eq:pho-millikan-line). Near the end the current grows as the square of the distance from it (@eq:pho-end). So a line of $\sqrt{D}$ against $P$ gives the intercepts, from $\qty{-2.029}{V}$ to $\qty{+0.595}{V}$. The least-squares line (@eq:pho-lsq, @eq:pho-lsq-errors) has the slope $(4.171 \pm 0.057) \times 10^{-15}\ \mathrm{V/Hz}$, and $h = (6.683 \pm 0.091) \times 10^{-34}\ \mathrm{J\,s}$, 0.63 standard errors from the exact value (@xp:pho-millikan). Millikan's own $6.569 \times 10^{-34}\ \mathrm{J\,s}$ was low mainly because his $e$ was 0.61 percent low. With the contact potential of $\qty{2.51}{V}$, the threshold of the sodium is $(4.38 \pm 0.06) \times 10^{14}\ \mathrm{Hz}$. This uncertainty needs the covariance of the intercept and the slope. Without it, the uncertainty comes out twice too large (@sec:pho-millikan).
- Photons. A beam of the power $P$ carries $\dot{N} = P\lambda/(hc)$ photons each second (@eq:pho-flux). This is $2.68 \times 10^{15}$ for a laser pointer of $\qty{1}{mW}$ at $\qty{532}{nm}$. In sunlight above the air it is $6.53 \times 10^{17}$ on each square centimetre, with the mean energy $\qty{1.30}{eV}$. A photon has the momentum $p = h/\lambda$ (@eq:pho-momentum). A photomultiplier makes one photon into a pulse of $G = \delta^n$ electrons (@eq:pho-pmt-gain), about $10^6$. Its quantum efficiency is 20 to 30 percent at best. Taylor's fringes of 1909 stayed sharp in light with much less than one photon at a time. The wave gives the probability of a photon at each place, and the photon gives the event. Lewis named the photon in 1926 (@sec:pho-photons).
- Photocells, solar cells and the eye. In a semiconductor a photon with $h\nu \geq E_\mathrm{g}$ lifts an electron across the band gap, so the threshold is $\lambda_\mathrm{g} = hc/E_\mathrm{g}$ (@eq:pho-gap-threshold), $\qty{1107}{nm}$ for silicon. A solar cell loses the photons below the gap and the energy above $E_\mathrm{g}$ of each photon. Its ultimate efficiency $\eta_\mathrm{u} = E_\mathrm{g}\dot{N}(h\nu \geq E_\mathrm{g})/P$ (@eq:pho-ultimate) is 0.436 for silicon in sunlight above the air, with at most $\qty{53.2}{mA/cm^2}$. The count of a camera pixel scatters by $\sqrt{\bar{N}}$, the shot noise. In 1942 Hecht, Shlaer and Pirenne measured the threshold of vision. A flash of 54 to 148 photons at the cornea, 5 to 14 absorbed, is seen six times in ten. The shape of the curve of seeing, @eq:pho-seeing, gave 5 to 7 photons (@sec:pho-applications).
- Lab. An LED gives one photon for one electron, with $eV_\mathrm{on} \approx h\nu$ (@eq:pho-led), where the turn-on voltage $V_\mathrm{on}$ is the voltage at $\qty{1}{mA}$. The simulated sample record of six LEDs on a microcontroller board gives $h = (7.47 \pm 0.55) \times 10^{-34}\ \mathrm{J\,s}$, 13 percent high. This is because the offset $eV_\mathrm{on} - h\nu$ differs between the two materials of the LEDs. The choice of the current changes the result by several percent. The lab tests the growth of the photon energy with the frequency to about 15 percent (@lab:pho-led-planck).
- Misconceptions. Brighter light gives more electrons, not faster ones. Below the threshold no light frees electrons, except in the two-photon process of intense pulses. The photon is absorbed whole. The end of the current gives the work function of the collector. Einstein's Nobel Prize was for the law of the photoelectric effect. An LED measures $h$ only to about 15 percent (@sec:pho-misconceptions).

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
| $P$ | potential of the emitter with respect to the collector | @sec:pho-millikan |
| $P_\mathrm{s}$ | potential of the emitter at which the current stops | @sec:pho-millikan |
| $V_\mathrm{c}$ | contact potential | @sec:pho-millikan |
| $\phi_\mathrm{E}$ | work function of the emitter | @sec:pho-millikan |
| $\phi_\mathrm{C}$ | work function of the collector | @sec:pho-millikan |
| $D$ | deflection of the electrometer | @sec:pho-millikan |
| $\varepsilon$ | the distance $1 - x$ from the end of the current | @sec:pho-millikan |
| $a$ | intercept of a fitted line | @sec:pho-millikan |
| $b$ | slope of a fitted line | @sec:pho-millikan |
| $s$ | standard deviation of the residuals | @sec:pho-millikan |
| $\sigma_b$ | standard error of the slope | @sec:pho-millikan |
| $P$ | power of a beam of light | @sec:pho-photons |
| $\dot{N}$ | photon flux | @sec:pho-photons |
| $p$ | momentum of a photon | @sec:pho-photons |
| $G$ | gain of a photomultiplier | @sec:pho-photons |
| $\delta$ | electrons out for one in at a dynode | @sec:pho-photons |
| $E_\mathrm{g}$ | band gap | @sec:pho-applications |
| $\lambda_\mathrm{g}$ | threshold wavelength of a semiconductor | @sec:pho-applications |
| $\eta_\mathrm{u}$ | ultimate efficiency of a solar cell | @sec:pho-applications |
| $\bar{N}$ | mean number of photons or electrons in a pixel | @sec:pho-applications |
| $a$ | mean number of photons absorbed from a flash | @sec:pho-applications |
| $P_n$ | probability of seeing with at least $n$ photons | @sec:pho-applications |
| $V_\mathrm{on}$ | turn-on voltage of an LED | @sec:pho-led-lab |
| $V_\mathrm{b}$ | voltage across the LED | @sec:pho-led-lab |
| $V_5$ | voltage of the $\qty{5}{V}$ pin | @sec:pho-led-lab |
| $V_\mathrm{x}$ | voltage of the model LED at $\qty{1}{mA}$ with no series resistance | @sec:pho-led-lab |
| $R_\mathrm{s}$ | series resistance of the model LED | @sec:pho-led-lab |
