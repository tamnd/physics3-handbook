---
title: Summary
---

- The lines of hydrogen. Lines are measured in air above $\qty{200}{nm}$ and in vacuum below; with $n_\mathrm{air} = 1.00028$ the two wavelengths differ in the fourth figure. A rule for lines uses the wave number $\tilde{\nu} = 1/\lambda_\mathrm{vac} = \nu/c$ (@eq:bhr-wave-number). The 83 lines of @xp:bhr-lines follow Rydberg's formula $\tilde{\nu} = R_\mathrm{H}(1/m^2 - 1/n^2)$ (@law:bhr-rydberg). One line, H-alpha, gives $R_\mathrm{H} = \qty{1.096791e7}{m^{-1}}$, and with it the other Balmer lines come out within 9 parts in a million. Lines with the same $m$ form a series: Lyman in the ultraviolet, Balmer in the visible, Paschen, Brackett and Pfund in the infrared. Each crowds towards a series limit at $m^2/R_\mathrm{H}$. Each line is a difference of two terms (@eq:bhr-ritz), so H-beta minus H-alpha gives Paschen-alpha at $\qty{1875.15}{nm}$ in air, and NIST measures $\qty{1875.13(10)}{nm}$.
- Bohr's model. An electron on a circle held by the Coulomb force radiates only when it jumps between stationary states, whose angular momentum is $n\hbar$ (@law:bhr-postulates). The orbits have the radii $r_n = n^2a_0$, with the Bohr radius $a_0 = \const[4]{a_0}$, and the speeds $v_n = v_1/n$, with $v_1 = c/137.04$ (@eq:bhr-radius, @eq:bhr-speed). The energy levels are $E_n = \qty{-13.606}{eV}/n^2$ (@thm:bhr-levels), and a jump gives a photon with $h\nu = E_i - E_f$. This is Rydberg's formula with a constant made of $m_\mathrm{e}$, $e$, $\varepsilon_0$, $h$ and $c$. The model gives H-alpha at $\qty{656.11}{nm}$, 5 parts in $10^4$ short of the line. Cold hydrogen is in its ground state, so it absorbs only the Lyman lines. At large $n$ the light of a jump from $n$ to $n - 1$ has nearly the orbit frequency $f_n$ (@eq:bhr-orbit-frequency), as classical physics expects. Radio telescopes see such jumps near $n = 110$.
- The Rydberg constant. The constant of Bohr's formula is $R_\infty = m_\mathrm{e}e^4/(8\varepsilon_0^2h^3c)$ (@eq:bhr-rinf), with $hcR_\infty = \qty{13.605693}{eV}$. It is larger than the $R_\mathrm{H}$ of H-alpha by 5.30 parts in $10^4$, close to $m_\mathrm{e}/m_\mathrm{p}$. CODATA computes $m_\mathrm{e}$ and $\varepsilon_0$ from $R_\infty$ and $\alpha$, so the formula then returns its input. The test of 1913, with independent constants, agreed to 6 percent. $R_\infty$ is known to $1.1 \times 10^{-12}$, mainly from the 1S-2S frequency (@eq:bhr-1s2s). The size of the proton shifts the levels, so the lines must fix $R_\infty$ and $r_\mathrm{p}$ together. After muonic hydrogen gave $r_\mathrm{p} = \qty{0.84184(67)}{fm}$, CODATA 2018 lowered $R_\infty$ by $3.2 \times 10^{-11}$, 5.4 times its old uncertainty (@fig:bhr-rydberg-history).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $n_\mathrm{air}$ | refractive index of air | @sec:bhr-hydrogen-lines |
| $\lambda_\mathrm{vac}$ | wavelength in vacuum | @sec:bhr-hydrogen-lines |
| $\tilde{\nu}$ | wave number, $1/\lambda_\mathrm{vac}$ | @sec:bhr-hydrogen-lines |
| $R_\mathrm{H}$ | Rydberg constant of hydrogen, from the lines | @sec:bhr-hydrogen-lines |
| $m$ | whole number of the lower level of a line | @sec:bhr-hydrogen-lines |
| $n$ | whole number of a level, the principal quantum number | @sec:bhr-hydrogen-lines |
| $T_n$ | term of the level $n$, a wave number | @sec:bhr-hydrogen-lines |
| $L$ | angular momentum of the electron | @sec:bhr-bohr-model |
| $r_n$ | radius of the orbit $n$ | @sec:bhr-bohr-model |
| $v_n$ | speed on the orbit $n$ | @sec:bhr-bohr-model |
| $a_0$ | Bohr radius | @sec:bhr-bohr-model |
| $E_n$ | energy of the level $n$ | @sec:bhr-bohr-model |
| $E_i$, $E_f$ | energies of the first and the last state of a jump | @sec:bhr-bohr-model |
| $n_i$, $n_f$ | whole numbers of the first and the last level of a jump | @sec:bhr-bohr-model |
| $K$ | kinetic energy of the electron | @sec:bhr-bohr-model |
| $U$ | potential energy of the electron and the proton | @sec:bhr-bohr-model |
| $f_n$ | orbit frequency of the orbit $n$ | @sec:bhr-bohr-model |
| $R_\infty$ | Rydberg constant | @sec:bhr-rydberg-constant |
| $\alpha$ | fine-structure constant | @sec:bhr-rydberg-constant |
| $r_\mathrm{p}$ | radius of the charge of the proton | @sec:bhr-rydberg-constant |
| $\nu_\mathrm{1S\text{-}2S}$ | frequency of the 1S-2S line | @sec:bhr-rydberg-constant |
