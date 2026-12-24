---
title: Summary
---

- The lines of hydrogen. Lines are measured in air above $\qty{200}{nm}$ and in vacuum below; with $n_\mathrm{air} = 1.00028$ the two wavelengths differ in the fourth figure. A rule for lines uses the wave number $\tilde{\nu} = 1/\lambda_\mathrm{vac} = \nu/c$ (@eq:bhr-wave-number). The 83 lines of @xp:bhr-lines follow Rydberg's formula $\tilde{\nu} = R_\mathrm{H}(1/m^2 - 1/n^2)$ (@law:bhr-rydberg). One line, H-alpha, gives $R_\mathrm{H} = \qty{1.096791e7}{m^{-1}}$, and with it the other Balmer lines come out within 9 parts in a million. Lines with the same $m$ form a series: Lyman in the ultraviolet, Balmer in the visible, Paschen, Brackett and Pfund in the infrared. Each crowds towards a series limit at $m^2/R_\mathrm{H}$. Each line is a difference of two terms (@eq:bhr-ritz), so H-beta minus H-alpha gives Paschen-alpha at $\qty{1875.15}{nm}$ in air, and NIST measures $\qty{1875.13(10)}{nm}$.
- Bohr's model. An electron on a circle held by the Coulomb force radiates only when it jumps between stationary states, whose angular momentum is $n\hbar$ (@law:bhr-postulates). The orbits have the radii $r_n = n^2a_0$, with the Bohr radius $a_0 = \const[4]{a_0}$, and the speeds $v_n = v_1/n$, with $v_1 = c/137.04$ (@eq:bhr-radius, @eq:bhr-speed). The energy levels are $E_n = \qty{-13.606}{eV}/n^2$ (@thm:bhr-levels), and a jump gives a photon with $h\nu = E_i - E_f$. This is Rydberg's formula with a constant made of $m_\mathrm{e}$, $e$, $\varepsilon_0$, $h$ and $c$. The model gives H-alpha at $\qty{656.11}{nm}$, 5 parts in $10^4$ short of the line. Cold hydrogen is in its ground state, so it absorbs only the Lyman lines. At large $n$ the light of a jump from $n$ to $n - 1$ has nearly the orbit frequency $f_n$ (@eq:bhr-orbit-frequency), as classical physics expects. Radio telescopes see such jumps near $n = 110$.
- The Rydberg constant. The constant of Bohr's formula is $R_\infty = m_\mathrm{e}e^4/(8\varepsilon_0^2h^3c)$ (@eq:bhr-rinf), with $hcR_\infty = \qty{13.605693}{eV}$. It is larger than the $R_\mathrm{H}$ of H-alpha by 5.30 parts in $10^4$, close to $m_\mathrm{e}/m_\mathrm{p}$. CODATA computes $m_\mathrm{e}$ and $\varepsilon_0$ from $R_\infty$ and $\alpha$, so the formula then returns its input. The test of 1913, with independent constants, agreed to 6 percent. $R_\infty$ is known to $1.1 \times 10^{-12}$, mainly from the 1S-2S frequency (@eq:bhr-1s2s). The size of the proton shifts the levels, so the lines must fix $R_\infty$ and $r_\mathrm{p}$ together. After muonic hydrogen gave $r_\mathrm{p} = \qty{0.84184(67)}{fm}$, CODATA 2018 lowered $R_\infty$ by $3.2 \times 10^{-11}$, 5.4 times its old uncertainty (@fig:bhr-rydberg-history).
- The reduced mass and heavy hydrogen. The electron and the nucleus both circle their centre of mass. Bohr's model then holds with the reduced mass $\mu = m_\mathrm{e}M/(m_\mathrm{e} + M)$ in place of $m_\mathrm{e}$ (@eq:bhr-reduced-mass). Each atom has its own constant $R_M = R_\infty/(1 + m_\mathrm{e}/M)$ (@eq:bhr-rm), and $R_\mathrm{H} = \qty{1.0967758e7}{m^{-1}}$ matches H-alpha to 1.4 parts in $10^5$. Deuterium has a nucleus of $3670.48\,m_\mathrm{e}$, so its lines are shorter by $2.720 \times 10^{-4}$ (@eq:bhr-isotope-shift). D-alpha lies $\qty{0.179}{nm}$ below H-alpha. Urey found these faint lines in 1932, and his nine shifts give a nucleus of $2.004$ proton masses with the standard error 0.016 (@lab:bhr-urey). The Pickering lines of He⁺ follow $4R_\mathrm{He}$, which is 4.00163 times $R_\mathrm{H}$. Positronium has $\mu = m_\mathrm{e}/2$ and half the constant.
- The milestone. With $R_\mathrm{H}$, @eq:bhr-balmer-vac gives the Balmer lines in vacuum. NIST lists them in standard air, and Edlén's formula gives the index of air at each wavelength (@eq:bhr-edlen), $1.000276$ at H-alpha. The model then gives $\qty{656.2883}{nm}$, $\qty{486.1380}{nm}$, $\qty{434.0510}{nm}$ and $\qty{410.1777}{nm}$, and each agrees with NIST within one unit of the fifth significant figure (@tbl:bhr-milestone). All four are too long by 6 to 14 parts in a million, which is 6.3 and 7.2 uncertainties for H-gamma and H-delta. The fine structure, of the order of $\alpha^2$, splits each line into close components. The centres of these blends agree with the measured lines within 1.5 uncertainties (@fig:bhr-milestone).
- Hydrogen-like ions and the limits of the model. For one electron and a nucleus of charge $Ze$, the radii shrink as $1/Z$ and the energies grow as $Z^2$ (@eq:bhr-ions). The ionization energies of He⁺ and Li²⁺ come out low by 4.5 and 10.4 parts in $10^5$, a share that grows as $Z^2$. The speed on the first orbit is $Z\alpha c$, with the fine-structure constant $\alpha = e^2/(4\pi\varepsilon_0\hbar c) \approx 1/137.036$ (@eq:bhr-alpha). So relativity matters for heavy nuclei. The model explains Moseley's law and the X-rays of muonic hydrogen. It fails for helium, whose ring of two electrons is bound 5.5 percent too strongly, and for the angular momentum of the ground state. Its link to classical physics at large $n$, the correspondence principle, guided the step to quantum mechanics.
- The Sun and flames. One pair of levels gives a bright line in emission and a dark line in absorption at the same wavelength (@fig:bhr-absorption). Which one you see depends on what lies behind the gas. An atom absorbs only from the level it sits in, and the Boltzmann factor sets the shares of the levels (@eq:bhr-populations). At $\qty{5772}{K}$ only 5 hydrogen atoms in $10^9$ sit in $n = 2$, yet H$\alpha$ is one of the strongest dark lines of the Sun. In a candle flame nearly every sodium atom sits in 3s, so its resonance lines are the strongest. The outer electron of sodium has levels like those of hydrogen with $n^* = n - \delta$ (@eq:bhr-quantum-defect). The quantum defect $\delta$ is about 1.36 for s levels, 0.87 for p and 0.01 for d. The step from 3p to 3s, $\qty{2.104}{eV}$, is the yellow D light. Flames show the resonance lines of metals, and the bands of CaOH and SrOH colour the flames of calcium and strontium. The heat motion widens H$\alpha$ in the Sun to $\qty{0.0356}{nm}$ (@eq:bhr-doppler-width), but the measured line is 3.9 times wider.
- The lab. A neon glow lamp adds four yellow and red lines to the five of mercury, and a cubic fits the nine with $s = \qty{0.26}{nm}$ (@eq:bhr-cubic). At H$\alpha$ the quadratic of Chapter 1 would be $\qty{10.7}{nm}$ too long. In the simulated sample record, three dips in sunlight and the bright D line of a salted flame agree with NIST within their uncertainties. The coefficients of the fit are strongly correlated, and the covariance terms cut $\sigma_\mathrm{fit}$ at H$\alpha$ from $\qty{2.33}{nm}$ to $\qty{0.17}{nm}$. The bright and the dark D lines differ by $\qty{-0.15(39)}{nm}$, so they lie at one place, as Kirchhoff found. H$\alpha$ gives $R_\mathrm{H} = \qty{1.09713(47)e7}{m^{-1}}$.
- Misconceptions. No measurement follows an electron along a circle, and an atom gives out light only in a jump, with the difference of two levels. A larger $n$ means a looser electron, not a tighter one. The model holds only for one electron, and the wavelengths in air and in vacuum differ already in the fourth figure.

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
| $\mu$ | reduced mass | @sec:bhr-reduced-mass |
| $M$ | mass of the nucleus | @sec:bhr-reduced-mass |
| $R_M$ | Rydberg constant of an atom whose nucleus has the mass $M$ | @sec:bhr-reduced-mass |
| $m_\mathrm{d}$ | mass of the deuteron | @sec:bhr-reduced-mass |
| $R_\mathrm{D}$ | Rydberg constant of deuterium | @sec:bhr-reduced-mass |
| $\lambda_\mathrm{H}$, $\lambda_\mathrm{D}$ | wavelengths of the same line of hydrogen and of deuterium | @sec:bhr-reduced-mass |
| $R_\mathrm{He}$ | Rydberg constant of ionized helium | @sec:bhr-reduced-mass |
| $m_\alpha$ | mass of the nucleus of helium | @sec:bhr-reduced-mass |
| $\lambda_\mathrm{air}$ | wavelength in air | @sec:bhr-milestone |
| $\sigma$ | wave number in vacuum in inverse micrometres, in Edlén's formula | @sec:bhr-milestone |
| $Z$ | charge number of the nucleus | @sec:bhr-limits |
| $E_\mathrm{u}$, $E_\mathrm{l}$ | energies of the upper and the lower level of a line | @sec:bhr-sun-and-flames |
| $N_\mathrm{u}$, $N_\mathrm{l}$ | numbers of atoms in the upper and the lower level | @sec:bhr-sun-and-flames |
| $g$ | number of states of a level | @sec:bhr-sun-and-flames |
| $T$ | temperature | @sec:bhr-sun-and-flames |
| $E_\infty$ | energy of the ionization limit | @sec:bhr-sun-and-flames |
| $R_\mathrm{Na}$ | Rydberg constant of sodium | @sec:bhr-sun-and-flames |
| $n^*$ | effective whole number of a level | @sec:bhr-sun-and-flames |
| $\delta$ | quantum defect | @sec:bhr-sun-and-flames |
| $m_\mathrm{a}$ | mass of an atom | @sec:bhr-sun-and-flames |
| $v$ | typical speed of the atoms along the line of sight | @sec:bhr-sun-and-flames |
| $\Delta\lambda_\mathrm{D}$ | Doppler width of a line, full width at half depth | @sec:bhr-sun-and-flames |
| $X$ | position of a line on the photo, in pixels | @sec:bhr-spectra-lab |
| $X_\mathrm{c}$ | centre of the calibration, in pixels | @sec:bhr-spectra-lab |
| $x$ | position on the photo from the centre of the calibration | @sec:bhr-spectra-lab |
| $b_0$, $b_1$, $b_2$, $b_3$ | coefficients of the cubic calibration | @sec:bhr-spectra-lab |
| $s$ | standard deviation of the residuals of a fit | @sec:bhr-spectra-lab |
| $\sigma_\mathrm{fit}$ | uncertainty of a wavelength from the fit | @sec:bhr-spectra-lab |
