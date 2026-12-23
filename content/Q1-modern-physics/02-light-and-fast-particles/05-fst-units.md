---
title: Electronvolts and the scales of particles
---

The joule is too large for one particle. The electron of Bertozzi's last run has $K = \qty{2.4e-12}{J}$, and an electron of $\qty{5}{MeV}$ has the momentum $\qty{2.9e-21}{kg.m/s}$. Physicists of atoms, nuclei and particles use units that make such numbers easy. The electronvolt is their unit of energy, and they build units for momentum and mass from it. Here we give these units in SI units, with the rest energies of the particles of this volume. Then we give a rule for when the formulas of relativity are necessary.

## Energy, momentum and mass in electronvolts

The electronvolt of E1 is the energy that a charge $e$ gains through the potential difference $\qty{1}{V}$, $\qty{1}{eV} = \const{e} \times \qty{1}{V}$ (@eq:pot-electronvolt). Its multiples are the keV ($10^3$ eV), the MeV ($10^6$ eV), the GeV ($10^9$ eV) and the TeV ($10^{12}$ eV). An electron that passes through a potential difference of $V$ volts gains $V$ electronvolts. So the voltage of an accelerator gives the energy of its electrons at once.

@eq:fst-energy-momentum has the three terms $E$, $pc$ and $mc^2$, all energies. So it is natural to give each of them in MeV. A momentum $p$ with $pc = \qty{1}{MeV}$ is written $\qty{1}{MeV}/c$, and a mass $m$ with $mc^2 = \qty{1}{MeV}$ is written $\qty{1}{MeV}/c^2$. In SI units,

$$
1\ \mathrm{MeV}/c = \frac{\qty{1.602e-13}{J}}{\const{c}} = \qty{5.344e-22}{kg.m/s}, \qquad 1\ \mathrm{MeV}/c^2 = \qty{1.783e-30}{kg}.
$$ {#eq:fst-mev-units}

With these units the factors of $c$ take care of themselves. The electron of @ex:fst-five-mev has $pc = \qty{5.487}{MeV}$, so $p = 5.487\ \mathrm{MeV}/c = 5.487 \times \qty{5.344e-22}{kg.m/s} = \qty{2.93e-21}{kg.m/s}$.

## Rest energies

The rest energy of the electron is $m_\mathrm{e}c^2 = \const{m_e} \times (\const{c})^2 = \qty{8.187e-14}{J}$, or $\qty{0.511}{MeV}$. For the proton and the neutron the values are $m_\mathrm{p}c^2 = \qty{938.272}{MeV}$ and $m_\mathrm{n}c^2 = \qty{939.565}{MeV}$ [@mohr2025]. So the proton is 1836 times heavier than the electron. The neutron is heavier than the proton by $\qty{1.293}{MeV}/c^2$, a difference that matters for the beta decay of Chapter 7.

For the masses of atoms and nuclei, chemistry and nuclear physics use one more unit. The **unified atomic mass unit**, symbol u, is one twelfth of the mass of an atom of carbon-12 at rest in its lowest state:

$$
\qty{1}{u} = \frac{m(^{12}\mathrm{C})}{12} = \const{m_u} = \qty{931.494}{MeV}/c^2.
$$ {#eq:fst-mass-unit}

In this unit the proton has the mass $\qty{1.007276}{u}$, the neutron $\qty{1.008665}{u}$ and the electron $\qty{0.000549}{u}$. The unit is handy because of the mole. The molar mass of a substance in grams per mole is the mass of one of its molecules in u. This works because $N_A$ is fixed so that $N_A \times \qty{1}{u}$ is $\qty{1}{g}$, to better than a part in $10^9$. Chapter 6 uses u to find the energy that holds a nucleus together.

@fig:fst-masses shows the rest energies of the particles of this volume and of some heavier ones, on a log scale. The values are those of the Particle Data Group [@navas2024]. They range over six powers of ten, from the electron to the top quark. The neutrinos have masses less than $\qty{1}{eV}/c^2$, too small for the scale of the figure. The mass of the photon is zero.

::: figure fig:fst-masses {fig=q1-02-masses width=1 alt="A horizontal bar chart of the rest energy m c squared in MeV, on a log axis from 0.1 to 1 000 000 MeV. From the bottom: electron 0.511, muon 105.7, charged pion 139.6, proton 938.3, neutron 939.6, alpha particle 3727, W boson 80 369, Z boson 91 188, Higgs boson 125 200 and top quark 172 570. The bars of the proton and the neutron have nearly the same length."}
The rest energies $mc^2$ of some particles, in MeV, on a log scale, from the tables of the Particle Data Group [@navas2024]. The electron, the proton, the neutron and the alpha particle appear in most chapters of this volume, and the muon in Chapter 8.
:::

## The scales of energy

@fig:fst-energy-scales puts the energies of this volume on one log axis. The thermal energy $k_\mathrm{B}T$ at room temperature is $\qty{0.026}{eV}$. Visible light, in Chapter 4, carries $\qty{1.65}{eV}$ to $\qty{3.26}{eV}$ per photon, and the bonds of molecules hold a few eV. The electron of hydrogen is bound by $\qty{13.6}{eV}$ (Chapter 8). X-rays (Chapter 5) have tens of keV. Nuclei give gamma rays of about $\qty{1}{MeV}$ and hold each proton and neutron with about $\qty{8}{MeV}$ (Chapter 6). The largest accelerator, the Large Hadron Collider, gives each proton $\qty{6.8}{TeV}$.

::: figure fig:fst-energy-scales {fig=q1-02-energy-scales width=1 alt="A horizontal log axis of energy from 0.01 eV to 10 TeV, with marks at each power of 1000: 0.01 eV, 10 eV, 10 keV, 10 MeV, 10 GeV and 10 TeV. Labels above the axis: thermal energy at 300 K, 0.026 eV; visible light, a band from 1.65 to 3.26 eV; hydrogen bound, 13.6 eV; X-rays, a band from 10 to 100 keV; a gamma ray of a nucleus, 1 MeV; the binding of a nucleon, 8 MeV; the protons of the Large Hadron Collider, 6.8 TeV. Labels below the axis mark the rest energies of the electron, 0.511 MeV, and of the proton, 938 MeV."}
The scales of energy of this volume on one log axis, from the thermal energy at room temperature to the protons of the Large Hadron Collider. Below the axis: the rest energies of the electron and of the proton. A particle needs relativity when its kinetic energy is not small compared with its rest energy.
:::

## When is relativity necessary?

The answer depends on the ratio $K/(mc^2)$, not on the value of $K$ by itself. For a slow body, @eq:fst-k-series and $v^2/c^2 \approx 2K/(mc^2)$ give the error of $\frac{1}{2}mv^2$ as a kinetic energy at a given speed:

$$
\frac{K}{\frac{1}{2}mv^2} - 1 \approx \frac{3}{4}\frac{v^2}{c^2} \approx \frac{3}{2}\frac{K}{mc^2} \qquad (K \ll mc^2).
$$ {#eq:fst-newton-error}

The error is 1 percent at $K/(mc^2) = 0.0067$, which is the speed $v = 0.115c$. For an electron that is $K = \qty{3.4}{keV}$, and for a proton $\qty{6.3}{MeV}$. So there are three ranges.

- $K/(mc^2) < 0.0067$: Newton's formulas are good to 1 percent. The electrons of atoms, with energies of a few eV, are in this range. So are the alpha particles of radium, with about $\qty{5}{MeV}$ and $K/(mc^2) = 0.0013$.
- $K$ comparable with $mc^2$: use the formulas of relativity. The electrons of an old television tube, with $\qty{25}{keV}$, are off by 7.4 percent in $K$ at a given speed. The electrons of Bertozzi and of beta decay, with about $\qty{1}{MeV}$, are far from Newton.
- $K \gg mc^2$: $E \approx pc$ and $v \approx c$, @eq:fst-near-c. The electron of $\qty{15}{MeV}$ and the protons of the Large Hadron Collider are in this range.

::: example ex:fst-which-formula (Which formula?)
An electron and a proton both have the kinetic energy $\qty{10}{keV}$. Find $K/(mc^2)$ for each, and decide which one needs relativity at the level of 1 percent.

For the electron, $K/(m_\mathrm{e}c^2) = \qty{0.010}{MeV}/\qty{0.511}{MeV} = 0.0196$, and @eq:fst-newton-error gives an error of $1.5 \times 0.0196 = 2.9$ percent: use relativity. For the proton, $K/(m_\mathrm{p}c^2) = \qty{0.010}{MeV}/\qty{938.3}{MeV} = 1.07 \times 10^{-5}$, an error of $1.6 \times 10^{-5}$: Newton is enough. The same energy is fast for the light particle and slow for the heavy one.
:::

::: check chk:fst-units
1. Find the mass of the muon, $\qty{105.7}{MeV}/c^2$, in kilograms and in units of $m_\mathrm{e}$.
2. A proton has the momentum $\qty{100}{MeV}/c$. Find $pc$ and $p$ in SI units.
3. Above what kinetic energy does an alpha particle, $mc^2 = \qty{3727}{MeV}$, need relativity at the level of 1 percent?
:::
