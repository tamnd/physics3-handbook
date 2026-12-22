---
title: Summary
---

- The colour index. The difference of two magnitudes, $B - V = m_B - m_V$, measures the ratio of the fluxes in a blue and a yellow-green band (@eq:hrd-colour-index). It does not depend on the distance, but dust makes a star look redder. A hotter star has a smaller $B - V$: 1.42 at $\qty{3850}{K}$, 0.65 for the Sun and 0 at $\qty{9700}{K}$ (@fig:hrd-colour-temperature). Gaia uses its own colour $G_\mathrm{BP} - G_\mathrm{RP}$.
- A thermometer. A fit calibrated on stars turns $B - V$ into $T_\mathrm{eff}$ to a few percent (@eq:hrd-ballesteros, @ex:hrd-colour-temperature): $B - V = 0.0$ gives about $\qty{10000}{K}$ and $B - V = 1.5$ about $\qty{3800}{K}$. $B - V$ fails for the hottest stars, whose two bands both lie far from the peak of the Planck curve.
- The whole light. The bolometric magnitude counts the light at all wavelengths, with $M_\mathrm{bol} = 4.74$ for the Sun (@eq:hrd-bol-luminosity). The bolometric correction links it to the band $V$, $M_\mathrm{bol} = M_V + BC_V$ (@eq:hrd-bc). It is near 0 at 6000 to $\qty{8000}{K}$ and large and negative for hot and cool stars (@fig:hrd-bc). Betelgeuse sends out about $10^5 L_\odot$ (@ex:hrd-betelgeuse-luminosity).
- Spectral classes. The Harvard classes O, B, A, F, G, K and M sort the stars by their spectral lines, from the hottest to the coolest (@fig:hrd-class-spectra). Each is cut into subclasses 0 to 9, and the Sun is G2.
- Why the lines change. A line needs atoms in the right stage of ionization and in the right level. The Boltzmann factor $e^{-\Delta E/k_\mathrm{B} T}$ fills the upper levels as the gas warms, and Saha's equation ionizes the atoms as it warms further (@fig:hrd-line-strength, @ex:hrd-hydrogen-share). So the Balmer lines peak in class A, ionized helium in O, neutral helium in B and ionized calcium in F to G. The stars are much alike in make-up, and mostly hydrogen.
- Luminosity classes. At one spectral class a giant has thinner gas and narrower lines than a dwarf. The classes I to V of Morgan, Keenan and Kellman read the size of a star from its lines. The Sun is G2 V and Betelgeuse M2 Ib (@fig:hrd-luminosity-classes).
- The HR diagram. Luminosity against temperature, with the temperature growing to the left (@fig:hrd-russell, @fig:hrd-gaia-100pc). Within $\qty{100}{pc}$, about 94 percent of the stars lie on the main sequence. Some 5 to 6 percent are white dwarfs at the lower left, and fewer than 1 percent are giants at the upper right. The stars near the Sun are mostly cool M dwarfs; the bright stars of the sky are mostly rare, luminous ones seen from far away.
- Radii. From $L = 4\pi R^2 \sigma T_\mathrm{eff}^4$, $R/R_\odot = \sqrt{L/L_\odot}\,(T_\odot/T_\mathrm{eff})^2$ (@eq:hrd-radius). The stars of one radius lie on a straight line of slope 4 in $\log L$ against $\log T_\mathrm{eff}$ (@fig:hrd-radius-lines). Betelgeuse has about $800\,R_\odot$, some $\qty{3.8}{au}$ (@ex:hrd-betelgeuse-radius), and Sirius B $0.0081\,R_\odot$, a little smaller than the Earth (@ex:hrd-sirius-b-radius, @fig:hrd-to-scale).

| Quantity | Symbol | Formula | Unit |
| --- | --- | --- | --- |
| colour index | $B - V$ | $m_B - m_V$ | mag |
| luminosity from the bolometric magnitude | $L/L_\odot$ | $10^{-0.4\,(M_\mathrm{bol} - 4.74)}$ | 1 |
| bolometric correction | $BC_V$ | $M_\mathrm{bol} - M_V$ | mag |
| Boltzmann factor of a level | | $e^{-\Delta E / k_\mathrm{B} T}$ | 1 |
| radius from luminosity and temperature | $R/R_\odot$ | $\sqrt{L/L_\odot}\,(T_\odot/T_\mathrm{eff})^2$ | 1 |

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $B$, $V$ | the magnitudes of a star in the bands $B$ and $V$ | @sec:hrd-colour-temperature |
| $B - V$ | the colour index of a star in the bands $B$ and $V$ | @sec:hrd-colour-temperature |
| $G_\mathrm{BP} - G_\mathrm{RP}$ | the colour index of a star in the blue and red bands of Gaia | @sec:hrd-colour-temperature |
| $M_G$ | the absolute magnitude of a star in the band $G$ of Gaia | @sec:hrd-colour-temperature |
| $M_\mathrm{bol}$ | the absolute bolometric magnitude, of the light at all wavelengths | @sec:hrd-colour-temperature |
| $BC_V$ | the bolometric correction of the band $V$ | @sec:hrd-colour-temperature |
| $A_V$ | the dimming by dust in the band $V$, in magnitudes | @sec:hrd-colour-temperature |
| $\Delta E$ | the energy of a level above the ground state | @sec:hrd-spectral-classes |
| $T_\odot$ | the effective temperature of the Sun | @sec:hrd-the-diagram |
