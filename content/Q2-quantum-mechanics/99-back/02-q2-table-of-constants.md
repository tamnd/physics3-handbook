---
title: The constants
---

These are the constants behind the numbers of this book, with all their digits. The values come from `constants.yaml`, the same file that gives the values in the text (@sec:q2-how-to-use). An exact value has no uncertainty. For a measured value, the digits in brackets are the standard uncertainty of the last digits.

## Exact by the definition of the SI

| Constant | Symbol | Value | Source |
| --- | --- | --- | --- |
| speed of light in vacuum | $c$ | $\const[full]{c}$ | SI Brochure, 9th edition, 2019 |
| Planck constant | $h$ | $\const[full]{h}$ | SI Brochure, 9th edition, 2019 |
| elementary charge | $e$ | $\const[full]{e}$ | SI Brochure, 9th edition, 2019 |
| Boltzmann constant | $k_\mathrm{B}$ | $\const[full]{k_B}$ | SI Brochure, 9th edition, 2019 |
| reduced Planck constant | $\hbar$ | $\const[full]{hbar}$ | CODATA 2022, from the exact $h$ of the SI |

: The exact constants. {#tbl:q2-exact}

One more exact number belongs here. Since 1967 the second is defined by a line of caesium: its frequency is $\qty{9192631770}{Hz}$, with no uncertainty (@sec:tdp-pulses).

## Measured

| Constant | Symbol | Value | Source |
| --- | --- | --- | --- |
| vacuum electric permittivity | $\varepsilon_0$ | $\const[full]{epsilon_0}$ | CODATA 2022 |
| electron mass | $m_\mathrm{e}$ | $\const[full]{m_e}$ | CODATA 2022 |
| proton mass | $m_\mathrm{p}$ | $\const[full]{m_p}$ | CODATA 2022 |
| neutron mass | $m_\mathrm{n}$ | $\const[full]{m_n}$ | CODATA 2022 |
| atomic mass constant | $m_\mathrm{u}$ | $\const[full]{m_u}$ | CODATA 2022 |
| fine-structure constant | $\alpha$ | $\const[full]{alpha}$ | CODATA 2022 |
| Rydberg constant | $R_\infty$ | $\const[full]{R_inf}$ | CODATA 2022 |
| Bohr radius | $a_0$ | $\const[full]{a_0}$ | CODATA 2022 |
| Bohr magneton | $\mu_\mathrm{B}$ | $\const[full]{mu_B}$ | CODATA 2022 |

: The measured constants. {#tbl:q2-measured}

The Rydberg constant and the Bohr radius belong to an electron and a nucleus that does not move. For hydrogen you need the reduced mass $\mu = m_\mathrm{e}m_\mathrm{p}/(m_\mathrm{e} + m_\mathrm{p})$. It makes the levels of the atom weaker by one part in 1837, and its radius longer by the same share (@sec:hyd-one-particle).

## Combinations worth knowing

| Combination | Value | Good for |
| --- | --- | --- |
| $\hbar^2/(2m_\mathrm{e})$ | 0.03810 eV nm² | the kinetic energy of an electron from its wave number |
| $\hbar^2/m_\mathrm{e}$ | 0.07620 eV nm² | wells and boxes |
| $e^2/(4\pi\varepsilon_0)$ | 1.4400 eV nm | the energy of two elementary charges |
| $hc$ | 1239.84 eV nm | the energy of a photon from its wavelength |
| $\hbar$ | 0.65821 eV fs | the time scale of a level, the width of a line |
| $\hbar^2/(2m_\mathrm{e}a_0^2)$ | 13.6057 eV | the energies of atoms |
| $k_\mathrm{B}T$ at 300 K | 0.02585 eV | what heat can do |
| $\mu_\mathrm{B}/h$ | 13.996 GHz per tesla | an electron spin in a magnetic field, with the factor 2 of the spin to come |

: Combinations of constants in the units of atoms, rounded. {#tbl:q2-combinations}
