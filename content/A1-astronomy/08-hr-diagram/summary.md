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
- Weighing stars. Mass shows only through gravity, so we weigh stars in binaries. The two stars orbit their barycentre, the heavier on the smaller ellipse (@eq:hrd-orbit-ratio), and the third law gives the total mass (@eq:hrd-third-law). Sirius A has $2.06\,M_\odot$ and Sirius B, a white dwarf, $1.02\,M_\odot$ (@ex:hrd-sirius-mass).
- Spectroscopic and eclipsing binaries. Two velocity curves give the ratio of the masses, $K_2/K_1$, and their sum times $\sin^3 i$ (@eq:hrd-sb-mass, @fig:hrd-velocity-curves). An eclipse shows that $i$ is near $\qty{90}{°}$, and the durations of its dips give the two radii (@eq:hrd-eclipse-radii, @fig:hrd-light-curve). Torres and others list 190 stars weighed in this way to about 1 percent.
- Mass and luminosity. On the main sequence $L/L_\odot = (M/M_\odot)^a$ (@eq:hrd-mass-luminosity). The stars of the list give $a = 3.86$ (@fig:hrd-mass-luminosity), with a slope that falls from about 4.2 for light stars to 3.2 for heavy ones. The main sequence is a sequence of mass, from $0.08\,M_\odot$ to about $150\,M_\odot$ (@fig:hrd-ms-mass).
- Lifetimes. The fuel goes as $M$ and is spent at the rate $L$, so $t_\mathrm{MS} \propto M^{-2.5}$, about ten billion years for the Sun (@eq:hrd-lifetime, @fig:hrd-lifetime). A star of $2\,M_\odot$ lives 1.8 billion years, and one of $0.5\,M_\odot$ 57 billion years, longer than the age of the Universe (@ex:hrd-lifetimes).
- Clusters. The stars of a cluster share one age and one distance. Its main sequence ends at the turn-off, where the stars whose lifetime equals the age are leaving it (@eq:hrd-turn-off-mass, @fig:hrd-clusters). The turn-off of M67 gives an age of about 3.4 billion years (@ex:hrd-cluster-age).
- An HR diagram from Gaia. The absolute magnitude is $M_G = G + 5 \log_{10} \varpi - 10$ for $\varpi$ in mas, with the error $\sigma_{M_G} = 2.17\,\sigma_\varpi/\varpi$ (@eq:hrd-gaia-mg, @eq:hrd-gaia-error, @ex:hrd-gaia-star). The lab takes a random 2.21 percent of the stars within $\qty{100}{pc}$ and keeps those with $\sigma_\varpi/\varpi < 0.1$. That leaves 7765 stars: 6523 on the main sequence, 1218 below the line of the white dwarfs and 24 giants (@fig:hrd-lab-diagram). At the colour of the Sun the main sequence spreads by about 0.47 mag on each side, far more than the errors, and the Hyades make a narrower band (@fig:hrd-lab-hyades). A loose cut lets spoiled faint sources fill the gap above the white dwarfs, and a strict one loses the faint white dwarfs.

| Quantity | Symbol | Formula | Unit |
| --- | --- | --- | --- |
| colour index | $B - V$ | $m_B - m_V$ | mag |
| luminosity from the bolometric magnitude | $L/L_\odot$ | $10^{-0.4\,(M_\mathrm{bol} - 4.74)}$ | 1 |
| bolometric correction | $BC_V$ | $M_\mathrm{bol} - M_V$ | mag |
| Boltzmann factor of a level | | $e^{-\Delta E / k_\mathrm{B} T}$ | 1 |
| radius from luminosity and temperature | $R/R_\odot$ | $\sqrt{L/L_\odot}\,(T_\odot/T_\mathrm{eff})^2$ | 1 |
| total mass of a visual binary | $(m_1 + m_2)/M_\odot$ | $(a/\qty{1}{au})^3/(P/\qty{1}{yr})^2$ | 1 |
| ratio of the masses | $m_1/m_2$ | $K_2/K_1$ | 1 |
| masses of a spectroscopic binary | $(m_1 + m_2) \sin^3 i$ | $P\,(K_1 + K_2)^3/(2\pi G)$ | kg |
| radii from an eclipse | $R_\mathrm{L}$, $R_\mathrm{S}$ | $(v/4)\,(t_{14} \pm t_{23})$ | m |
| mass-luminosity relation | $L/L_\odot$ | $(M/M_\odot)^a$ | 1 |
| main-sequence lifetime | $t_\mathrm{MS}$ | $\qty{1.0e10}{yr} \times (M/M_\odot)^{-2.5}$ | yr |
| mass at the turn-off | $M_\mathrm{to}/M_\odot$ | $(t/\qty{1.0e10}{yr})^{-0.4}$ | 1 |
| absolute magnitude from Gaia, $\varpi$ in mas | $M_G$ | $G + 5 \log_{10} \varpi - 10$ | mag |
| its error from the parallax | $\sigma_{M_G}$ | $(5/\ln 10)\,\sigma_\varpi/\varpi$ | mag |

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
| $m_1$, $m_2$ | the masses of the two stars of a binary | @sec:hrd-binary-masses |
| $a_1$, $a_2$ | the semi-major axes of the orbits of the two stars around their barycentre | @sec:hrd-binary-masses |
| $a$ | the semi-major axis of the orbit of one star around the other | @sec:hrd-binary-masses |
| $P$ | the period of a binary | @sec:hrd-binary-masses |
| $i$ | the inclination of an orbit to the plane of the sky | @sec:hrd-binary-masses |
| $K_1$, $K_2$ | the amplitudes of the radial velocities of the two stars of a binary | @sec:hrd-binary-masses |
| $R_\mathrm{L}$, $R_\mathrm{S}$ | the radii of the larger and the smaller star of an eclipsing binary | @sec:hrd-binary-masses |
| $t_{14}$, $t_{23}$ | the times from the first to the fourth and from the second to the third contact of an eclipse | @sec:hrd-binary-masses |
| $M$ | the mass of a star | @sec:hrd-mass-luminosity |
| $a$ | the exponent of the mass-luminosity relation | @sec:hrd-mass-luminosity |
| $t_\mathrm{MS}$ | the main-sequence lifetime of a star | @sec:hrd-lifetimes |
| $M_\mathrm{to}$ | the mass of the stars at the turn-off of a cluster | @sec:hrd-lifetimes |
| $\sigma_{M_G}$ | the error of $M_G$ from the error of the parallax | @sec:hrd-gaia-lab |
