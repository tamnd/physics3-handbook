---
title: Summary
---

- Light between two parallel mirrors bounces back and forth. Each round trip weakens a beam by the factor $R$ and adds the phase $\delta = 4\pi nd\cos\theta/\lambda$. The transmitted beams form a geometric series, with the sum $E_\mathrm{t} = TE_0/(1 - Re^{i\delta})$.
- The transmitted part is the Airy function $(T/(1 - R))^2/[1 + F\sin^2(\delta/2)]$, with the coefficient of finesse $F = 4R/(1 - R)^2$. Mirrors that absorb nothing pass all the light at a peak, however well they reflect.
- On a phasor diagram the beams make a spiral. At a peak the phasors line up, and a small change of $\delta$ curls the spiral up. For $R$ near 1 about $1/(1 - R)$ beams count.
- A peak has the full width $\varepsilon = 4/\sqrt{F} = 2(1 - R)/\sqrt{R}$ in $\delta$. Mirrors of 99 percent give $F = 39\,600$ and peaks of 0.020 rad, a change of the gap of half a nanometre at \qty{633}{nm}.
- Mirrors that absorb the part $A$ give a peak of only $[T/(T + A)]^2$. Silver with $R = 0.90$ and $A = 0.05$ passes a quarter of the light at a peak.
- A Fabry-Pérot interferometer, or etalon, has peaks where $2nd\cos\theta = m\lambda$. Along the normal they lie $\Delta\nu_\mathrm{FSR} = c/(2nd)$ apart in frequency, the free spectral range. An etalon of \qty{5}{mm} in air has \qty{30.0}{GHz}.
- The finesse $\mathcal{F} = \pi\sqrt{R}/(1 - R)$ counts the peak widths in one free spectral range, so a peak is $\Delta\nu_\mathrm{FSR}/\mathcal{F}$ wide. It depends only on the mirrors, and on the flatness of the plates.
- The resolving power of an etalon is $\lambda/\delta\lambda = m\mathcal{F}$, the order times the finesse. An etalon of \qty{5}{mm} with mirrors of 95 percent reaches about a million. It shows the Zeeman split of the red line of cadmium in \qty{0.5}{T}.
- A lens behind an etalon turns each angle into a circle, so a lamp gives thin bright rings. Their radii obey $r_p^2 = (f^2\lambda/d)(p - 1 + q)$, so the squares grow by equal steps, and the first ring gives the excess $q$ of the order at the centre.
- In a quarter-wave stack of high and low index, all the reflected beams leave in step at $\lambda_0$. A quarter-wave film turns the ratio $y = cB/E$ behind it into $n^2/y$. So $N$ pairs on glass act as one face of index $Y_N = n_\mathrm{s}(n_\mathrm{H}/n_\mathrm{L})^{2N}$, with $R = [(Y_N - 1)/(Y_N + 1)]^2$.
- Ten pairs of titanium dioxide and silica reflect 99.98 percent at \qty{550}{nm}, in a dielectric mirror \qty{1.5}{\micro m} thick. The stop band has the full width $\Delta\nu/\nu_0 = (4/\pi)\arcsin[(n_\mathrm{H} - n_\mathrm{L})/(n_\mathrm{H} + n_\mathrm{L})]$, 30 percent for this pair.
- An interference filter is an etalon of films: two dielectric mirrors with a spacer half a wave thick. A design of 23 films passes 96 percent at \qty{532}{nm} in a band \qty{0.74}{nm} wide. It needs a blocker for the side bands, and a tilt moves its peak to shorter wavelengths.
- The green of many beetles comes from a stack of thin layers in the shell, not from a pigment. Its peak moves from green to blue as the angle grows, and this iridescence tells a stack from a pigment.
- Two mirrors a distance $L$ apart form an optical cavity. Its longitudinal modes have $2L = m\lambda$, so $\nu_m = mc/(2L)$, and they lie $c/(2L)$ apart. A helium-neon laser \qty{30}{cm} long has modes \qty{500}{MHz} apart, and two or three of them run under its gain curve.
- Light stored in a cavity dies away as $e^{-t/\tau}$, with the storage time $\tau = 2L/[c(1 - R_1R_2)]$. A peak of the cavity has the width $\delta\nu = 1/(2\pi\tau)$, which is $\Delta\nu_\mathrm{FSR}/\mathcal{F}$.
- With one mirror that passes the part $T$ and one that reflects all, $\mathcal{F} = 2\pi/T$ and the power inside builds up $4/T$ times. Each arm of LIGO, \qty{3994.5}{m} long with $T = 1.4$ percent and $\mathcal{F} = 450$, stores light for \qty{1.9}{ms}, about 72 round trips, and holds about \qty{750}{kW}.
- A glass plate in a cone of laser light sends back dark rings with $r_p^2 = (D^2n\lambda/d)(p - 1 + q)$. The step gives $n/d$, so a caliper reading of $d$ gives the index. The simulated lab finds $n = 1.52 \pm 0.03$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $R$ | the reflectance of each mirror | @sec:fpi-many-beams |
| $T$ | the transmittance of each mirror | @sec:fpi-many-beams |
| $A$ | the part of the light that a mirror absorbs | @sec:fpi-many-beams |
| $d$ | the gap between the mirrors | @sec:fpi-many-beams |
| $n$ | the index of the gap, or of one film | @sec:fpi-many-beams |
| $\theta$ | the angle of the beams from the normal | @sec:fpi-many-beams |
| $\delta$ | the phase gained in one round trip | @sec:fpi-many-beams |
| $E_0$ | the incident field | @sec:fpi-many-beams |
| $E_\mathrm{t}$ | the transmitted field | @sec:fpi-many-beams |
| $I_\mathrm{t}$ | the transmitted irradiance | @sec:fpi-many-beams |
| $F$ | the coefficient of finesse, $4R/(1 - R)^2$ | @sec:fpi-many-beams |
| $\varepsilon$ | the full width of a peak at half height, in $\delta$ | @sec:fpi-many-beams |
| $m$ | the order of a peak | @sec:fpi-etalon |
| $\Delta\nu_\mathrm{FSR}$ | the free spectral range in frequency | @sec:fpi-etalon |
| $\Delta\lambda_\mathrm{FSR}$ | the free spectral range in wavelength | @sec:fpi-etalon |
| $\mathcal{F}$ | the finesse | @sec:fpi-etalon |
| $\delta\nu$ | the full width of a peak in frequency | @sec:fpi-etalon |
| $\delta\lambda$ | the smallest difference of wavelength that an etalon resolves | @sec:fpi-etalon |
| $f$ | the focal length of the lens behind the etalon | @sec:fpi-etalon |
| $r_p$ | the radius of the $p$-th bright ring | @sec:fpi-etalon |
| $q$ | the excess of the order at the centre of the rings | @sec:fpi-etalon |
| $n_\mathrm{H}$ | the high index of a stack | @sec:fpi-filters-mirrors |
| $n_\mathrm{L}$ | the low index of a stack | @sec:fpi-filters-mirrors |
| $n_\mathrm{s}$ | the index of the glass under a stack | @sec:fpi-filters-mirrors |
| $\lambda_0$ | the wavelength for which a stack is made | @sec:fpi-filters-mirrors |
| $d_\mathrm{H}$ | the thickness of a film of high index | @sec:fpi-filters-mirrors |
| $d_\mathrm{L}$ | the thickness of a film of low index | @sec:fpi-filters-mirrors |
| $y$ | the ratio $cB/E$ of the fields at a plane in a stack | @sec:fpi-filters-mirrors |
| $Y_N$ | the value of $y$ at the front of $N$ pairs | @sec:fpi-filters-mirrors |
| $N$ | the number of pairs of films | @sec:fpi-filters-mirrors |
| $\nu_0$ | the frequency $c/\lambda_0$ | @sec:fpi-filters-mirrors |
| $L$ | the distance between the mirrors of a cavity | @sec:fpi-cavity |
| $\nu_m$ | the frequency of the mode $m$ of a cavity | @sec:fpi-cavity |
| $R_1$ | the reflectance of the first mirror of a cavity | @sec:fpi-cavity |
| $R_2$ | the reflectance of the second mirror of a cavity | @sec:fpi-cavity |
| $W$ | the energy stored in a cavity | @sec:fpi-cavity |
| $\tau$ | the storage time of a cavity | @sec:fpi-cavity |
| $r_1$ | the field reflection of the input mirror | @sec:fpi-cavity |
| $p$ | the number of a ring, counted from the centre | @sec:fpi-etalon |
| $D$ | the distance from the image of the focus to the card | @sec:fpi-plate-lab |
| $S$ | the step of $r_p^2$ from one ring to the next | @sec:fpi-plate-lab |
