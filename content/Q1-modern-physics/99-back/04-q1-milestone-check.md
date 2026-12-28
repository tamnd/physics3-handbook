---
title: The milestone check
---

The milestone of this book has two halves. In the first you get the Planck constant from Millikan's data of 1916 and from your LEDs. Then you compare both with the exact value (Chapter 4). In the second you compute the four visible lines of hydrogen from Bohr's model and compare them with the measured lines (Chapter 8). This page puts the results side by side and then gives four problems that join chapters. Before you read a row, find the result of your own run, or redo the analysis on paper. If a row puzzles you, read the section in brackets again.

## The Planck constant

| Source | Method | $h$ ($10^{-34}\ \mathrm{J\,s}$) | Gap from the exact value |
| --- | --- | --- | --- |
| Millikan 1916, fitted in @sec:pho-millikan | the end of the current against the frequency, for sodium and six lines of mercury | $6.683 \pm 0.091$ | 0.86 percent high, 0.63 standard errors |
| Millikan 1916, his own value | the same data, with his value of $e$ from 1913 | $6.569$ | 0.86 percent low |
| sample record of @lab:pho-led-planck, simulated | the turn-on voltages of six LEDs | $7.47 \pm 0.55$ | 12.8 percent high, 1.5 standard errors |

The exact value is $h = \const[full]{h}$. Millikan's line agrees with it within its standard error. His own value was low mainly because his $e$ was 0.61 percent low (@sec:pho-millikan).

The LED record is simulated, so only your own LEDs test the method. In the sample the result is high because the offset $eV_\mathrm{on} - h\nu$ differs between the two materials of the LEDs. The LEDs show that the energy of a photon grows in proportion to its frequency, to about 15 percent. Their standard error is six times that of Millikan's line.

## The lines of hydrogen

| Line | Bohr, in air (nm) | NIST, in air (nm) | Residual (ppm) | Residual in standard uncertainties |
| --- | --- | --- | --- | --- |
| H-alpha | 656.2883 | 656.279(3) | 14.2 | 3.1 |
| H-beta | 486.1380 | 486.135(5) | 6.1 | 0.6 |
| H-gamma | 434.0510 | 434.0472(6) | 8.7 | 6.3 |
| H-delta | 410.1777 | 410.1734(6) | 10.6 | 7.2 |

The model needs only two constants of @sec:q1-table-of-constants, $R_\infty$ and the ratio $m_\mathrm{e}/m_\mathrm{p}$ for the reduced mass, and Edlén's formula for the air (@sec:bhr-milestone). The residual is computed minus measured, in parts per million of the wavelength [@kramida2026]. Each line agrees with NIST within one unit of the fifth significant figure, better than the four figures that the milestone asked for.

But all four computed lines are too long, and two of them by more than six standard uncertainties. Chance does not do that. Bohr's model leaves out the fine structure, which shifts each level by a share of order $\alpha^2$. The centres of the fine structure, from the NIST levels, agree with the measured lines within 1.5 standard uncertainties.

## What the two halves share

In each half a model built from a few constants meets a measurement, and the size of the miss tells what the model leaves out. For Millikan's line the miss lies inside the error, so the data see nothing beyond Einstein's equation. For the LEDs the miss comes from the materials, which the rule $eV_\mathrm{on} \approx h\nu$ ignores. For hydrogen it is the fine structure, which Volume Q2 adds to the Schrödinger equation.

## Problems that join the chapters

Each problem needs the tools of two or more chapters. Solve it on paper before you read the answers below the four problems.

1. Light carries the momentum $E/c$ (@eq:fst-light-momentum), so the atom that emits H-alpha recoils. Find the share of the energy of the photon that goes to the atom. Take $\lambda = \qty{656.4696}{nm}$ in vacuum and $Mc^2 = \qty{938.783}{MeV}$ for the hydrogen atom. Compare the share with the residuals in the table above. (Chapters 2 and 8)
2. The light of a hydrogen lamp falls on caesium, whose work function is $\qty{2.14}{eV}$ (@fig:pho-work-functions). Find which of the four Balmer lines free electrons, and their stopping potentials. Decide first whether the wavelengths in air or in vacuum belong in $E = hc/\lambda$. (Chapters 4 and 8)
3. Take the nucleus as fixed. On the first orbit of Bohr the kinetic energy of the electron equals the ionization energy, $\qty{13.606}{eV}$ (@eq:bhr-energy). Find its de Broglie wavelength (@eq:dbw-de-broglie). Find the length of the box whose lowest level has the same kinetic energy (@eq:sch-box-energy). Compare the momentum with the estimate $p \approx \hbar/a_0$ of @sec:wpk-estimates. (Chapters 8, 11, 12 and 13)
4. An alpha particle of $\qty{7.7}{MeV}$ heads straight at a gold nucleus and turns back at $\qty{29.5}{fm}$ (@sec:rth-large-angles). Find its momentum with relativity (@eq:dbw-relativistic) and without it, with $m_\alpha c^2 = \qty{3727.379}{MeV}$. Find its de Broglie wavelength $\lambda$ and the reduced wavelength $\lambda/2\pi$, and compare them with the distance of closest approach. (Chapters 2, 6 and 11)

### Answers

1. The photon has $E = hc/\lambda = \qty{1.888651}{eV}$. The atom takes the kinetic energy $E^2/(2Mc^2) = \qty{1.90e-9}{eV}$, the share $E/(2Mc^2) = 1.01 \times 10^{-9}$ of the photon energy. So the recoil makes the line longer by only 0.0010 ppm. The residuals of 6 to 14 ppm are about ten thousand times larger, so the recoil does not explain them.
2. The energy of a photon is fixed by its frequency, and $c/\lambda$ gives the frequency only with the wavelength in vacuum. With the wavelengths of @sec:bhr-milestone, H-alpha has $\qty{1.889}{eV}$, less than the work function, so it frees no electron. H-beta, H-gamma and H-delta have $\qty{2.550}{eV}$, $\qty{2.856}{eV}$ and $\qty{3.022}{eV}$, so their stopping potentials are $\qty{0.41}{V}$, $\qty{0.72}{V}$ and $\qty{0.88}{V}$. The three points lie on a line of slope $h/e$, as in Millikan's experiment (@sec:pho-millikan).
3. The wavelength is $\lambda = h/\sqrt{2m_\mathrm{e}K} = \qty{0.33249}{nm}$, which is $2\pi a_0$, as in @sec:dbw-standing-waves. The lowest level of a box has $\lambda = 2L$, so $L = \qty{0.16625}{nm} = \pi a_0$, about 1.6 times the diameter of the orbit. The momentum $h/\lambda$ equals $\hbar/a_0$, the estimate of Chapter 12 with $r = a_0$.
4. With relativity, $pc = \sqrt{K^2 + 2Km_\alpha c^2} = \qty{239.710}{MeV}$. Without it, $pc = \sqrt{2Km_\alpha c^2} = \qty{239.586}{MeV}$, only 0.05 percent less. Then $\lambda = hc/(pc) = \qty{5.17}{fm}$ and $\lambda/2\pi = \qty{0.823}{fm}$, one part in 36 of $\qty{29.5}{fm}$. A particle follows a classical orbit when its reduced wavelength is small compared with the distances over which the force changes. So Rutherford could treat the alpha particle as a point on an orbit (Chapter 6).
