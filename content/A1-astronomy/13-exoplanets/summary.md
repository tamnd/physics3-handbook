---
title: Summary
---

- Exoplanets. A planet of another star is an exoplanet. Until 1992 none had been confirmed, and now more than 6000 are known. Nearly all were found from the light of their star, not seen in pictures.
- The wobble. A star and its planet orbit their centre of mass, and the star moves on a small circle of radius $a_\star = m a/(M + m)$ (@eq:exo-barycentre, @fig:exo-barycentre). Its radial velocity swings as a sine with the semi-amplitude $K$ (@eq:exo-velocity-curve, @fig:exo-velocity-curve).
- The semi-amplitude. $K = (2\pi G/P)^{1/3}\, m \sin i/(M + m)^{2/3}$ (@eq:exo-k). Jupiter swings the Sun at $\qty{12.5}{m/s}$ and the Earth at $\qty{0.089}{m/s}$ (@ex:exo-sun-k, @fig:exo-sun-wobble).
- The minimum mass. The velocity curve gives $m \sin i$, not $m$ (@eq:exo-min-mass, @fig:exo-inclination). For half of all orbits, $\sin i > 0.87$. 51 Pegasi b, found in 1995, has $m \sin i = 0.48\,M_\mathrm{J}$ at only $\qty{0.053}{au}$ (@ex:exo-51peg, @fig:exo-51peg). It was the first hot Jupiter.
- Precision. Spectrographs reach $\qty{1}{m/s}$, less than a thousandth of a pixel, by averaging thousands of lines in a steady instrument.
- Transits. A planet in front of its star dims it by $\delta = (R_\mathrm{p}/R_\star)^2$ (@eq:exo-depth, @fig:exo-depth): 1 percent for Jupiter and 84 parts in a million for the Earth (@ex:exo-depths). The four contacts mark the start and end of the dip (@fig:exo-transit).
- Duration and chance. A central transit lasts about $P R_\star/(\pi a)$, 13 hours for the Earth (@eq:exo-duration). Only the share $R_\star/a$ of orbits transit, 1 in 215 for the Earth and 1 in 11 for a hot Jupiter (@eq:exo-chance, @ex:exo-chance, @fig:exo-chance).
- Limb darkening. The edge of a star is darker than its middle, so a real dip has a round floor and is deeper in the middle than $k^2$ (@fig:exo-limb).
- The density of the star and of the planet. The shape of the dip gives $a/R_\star$, and with the period that gives the density of the star (@eq:exo-star-density). With the mass from the wobble, the radius gives the density of the planet (@ex:exo-radius).
- Kepler and TESS. Kepler watched about 150 000 stars in one field for four years and found more than 2600 planets. TESS covers most of the sky in strips of 27 days (@fig:exo-fields).
- Other methods. Pulsar timing found the first planets, in 1992 (@fig:exo-pulsar). Direct imaging shows young giants far from their stars (@fig:exo-hr8799). Microlensing finds cold planets once (@fig:exo-microlens), and astrometry with Gaia measures the circle of the star on the sky (@eq:exo-astrometry).
- The census. The archive held 6488 planets on 23 December 2026, three quarters of them found by transits (@fig:exo-census-mass, @fig:exo-census-radius). Each method sees its own part of the plot, and none of them easily finds an Earth around a star like the Sun.
- Hot Jupiters. They orbit about 1 percent of stars like the Sun, but they were found early, because the wobble and the transits find them most easily.
- The radius valley. Near 1.8 Earth radii there are only about half as many planets as on either side (@fig:exo-valley). Below lie super-Earths of rock, above lie mini-Neptunes wrapped in hydrogen and helium.
- How common. On average a star has more than one planet. For stars like the Sun, Kepler gives between 0.4 and 0.6 rocky planets in the habitable zone for each star, each uncertain by a factor of about two.
- The equilibrium temperature. A balance of the absorbed and the emitted power gives $T_\mathrm{eq} = T_\star (1 - A)^{1/4} \sqrt{R_\star/(2a)}$ (@eq:exo-teq, @fig:exo-teq). For the Earth it is $\qty{255}{K}$, and the greenhouse effect adds $\qty{33}{K}$ (@ex:exo-teq).
- The habitable zone. Water can be liquid on the surface between about 0.99 and $\qty{1.70}{au}$ from the Sun. The zone scales as $\sqrt{L}$ (@eq:exo-hz, @ex:exo-hz, @fig:exo-hz). Two planets of TRAPPIST-1, e and f, lie in its zone at a few hundredths of an au, and g lies a little beyond (@fig:exo-hz).
- Air in transit. The air of a planet makes it look larger at the wavelengths where its gases absorb. The signal grows with the scale height $H = k_\mathrm{B} T/(\mu m_\mathrm{u} g)$ (@eq:exo-scale-height). JWST found carbon dioxide on the hot giant WASP-39 b (@fig:exo-jwst).
- Biosignatures. A gas made by life, such as oxygen or methane, is a sign only when no other process can make it. A claim made in 2025 for K2-18 b is disputed by other teams.
- The lab. In a simulated record, a ball under a lamp makes dips of the predicted depth, with a slope of 0.94 against $(dH/Dh)^2$ (@fig:exo-lab-depths). The TESS light curve of HD 209458 gives $P = \qty{3.52473}{d}$, $k = 0.1219$ with limb darkening, and $R_\mathrm{p} = 1.37\,R_\mathrm{J}$ (@fig:exo-lab-fold).

| Quantity | Symbol | Formula | Unit |
| --- | --- | --- | --- |
| radius of the star's circle | $a_\star$ | $m a/(M + m)$ | $\mathrm{m}$ |
| semi-amplitude | $K$ | $(2\pi G/P)^{1/3}\, m \sin i/(M + m)^{2/3}$ | $\mathrm{m/s}$ |
| minimum mass | $m \sin i$ | $K (P/2\pi G)^{1/3} M^{2/3}$ | $\mathrm{kg}$ |
| transit depth | $\delta$ | $(R_\mathrm{p}/R_\star)^2$ | 1 |
| transit duration | $T_{14}$ | $(P R_\star/\pi a) \sqrt{(1 + k)^2 - b^2}$ | $\mathrm{s}$ |
| chance of a transit | $p$ | $R_\star/a$ | 1 |
| density of the star | $\rho_\star$ | $(3\pi/G P^2)(a/R_\star)^3$ | $\mathrm{kg/m^3}$ |
| angular radius of the star's circle | $\alpha$ | $(m/(M + m))\, a/d$ | $\mathrm{rad}$ |
| equilibrium temperature | $T_\mathrm{eq}$ | $T_\star (1 - A)^{1/4} \sqrt{R_\star/(2a)}$ | $\mathrm{K}$ |
| edge of the habitable zone | $d$ | $d_\odot \sqrt{L/L_\odot}$ | $\mathrm{au}$ |
| scale height | $H$ | $k_\mathrm{B} T/(\mu m_\mathrm{u} g)$ | $\mathrm{m}$ |
| depth on the desk | $\delta$ | $(dH/Dh)^2$ | 1 |
