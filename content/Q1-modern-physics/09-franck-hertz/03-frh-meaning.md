---
title: What the peaks mean
---

Section 2 found a spacing of $\qty{4.9}{V}$, but which energy of the mercury atom does it measure? It also left open why the spacings of a modern tube grow along the curve. The levels of the atom settle the first, and the mean free path of Section 1 settles the second.

## The levels of mercury

Franck and Hertz read their $\qty{4.9}{V}$ as the voltage that ionizes a mercury atom [@franck1914]. The level table of today rules that out. It takes $\qty{10.44}{eV}$ to remove an electron from a mercury atom, more than twice the spacing, @fig:frh-hg-levels. So the electrons do not ionize the atoms at the first peak. They lift them to an excited level. The **excitation energy** of a level is its energy above the ground state. In Sections 1 and 2, $E_\mathrm{x}$ stood for the excitation energy of the level that the collisions reach.

Mercury has three close levels at the bottom of its ladder, named $6^3P_0$, $6^3P_1$ and $6^3P_2$, at 4.667, 4.886 and $\qty{5.461}{eV}$ [@kramida2026]. Above them lies $6^1P_1$ at $\qty{6.704}{eV}$. Volume Q2 explains the names; here only the energies count. An atom in an excited level falls back and gives a photon of the energy $h\nu$ equal to the drop (@eq:pho-photon-energy). From $6^3P_1$ to the ground state this is the ultraviolet line at $\qty{253.7}{nm}$. From $6^1P_1$ it is the line at $\qty{184.9}{nm}$, deeper in the ultraviolet. The lowest level, $6^3P_0$, gives no line to the ground state at all, because the rules of Q2 forbid that jump with one photon. An atom there keeps its energy until a collision takes it away.

::: figure fig:frh-hg-levels {fig=q1-09-hg-levels width=1 alt="A level diagram of mercury on a vertical energy axis from 0 to 11 eV. The ground level is at 0. Three close levels labelled 6 3P0, 6 3P1 and 6 3P2 lie at 4.67, 4.89 and 5.46 eV, a level 6 1P1 at 6.70 eV, two levels near 7.7 and 7.9 eV and a group of thin levels near 8.6 to 8.9 eV. A dashed line at 10.44 eV is labelled ionization. On the left a dashed upward arrow from the ground level to 4.89 eV is labelled collision. Two solid downward arrows end on the ground level: one from 4.89 eV labelled 253.7 nm and one from 6.70 eV labelled 184.9 nm."}
The lowest levels of the mercury atom, from the NIST Atomic Spectra Database [@kramida2026]. A collision lifts the atom to a level (dashed arrow), and the atom falls back with a photon (solid arrows). The wavelengths are in vacuum. The ionization limit lies at $\qty{10.44}{eV}$, far above the first peak of the current.
:::

::: example ex:frh-photon (The light that follows a collision)
An electron lifts a mercury atom to $6^3P_1$, at $\qty{4.8865}{eV}$. The atom falls back to the ground state. Find the wavelength of the photon, and compare it with the wavelength for $\qty{4.9}{eV}$.

By @eq:pho-photon-energy, $\lambda = hc/E_\mathrm{x} = \qty{1239.842}{eV.nm}/\qty{4.8865}{eV} = \qty{253.728}{nm}$. This is the wavelength in vacuum. NIST lists $\qty{253.65}{nm}$ in air, shorter by the refractive index of air, as in Chapter 8. A spacing of exactly $\qty{4.9}{eV}$ would give $\qty{1239.842}{eV.nm}/\qty{4.9}{eV} = \qty{253.03}{nm}$. The two differ by 0.3 percent, less than the uncertainty of the spacing of 1914.
:::

Franck and Hertz saw this link themselves. In their first paper of 1914 they noted that $h\nu$ for the resonance line at $\qty{253.6}{nm}$ equals the energy of an electron after $\qty{4.84}{V}$. They wrote that this could hardly be chance [@franck1914]. They weighed whether the electrons might give their energy to that light without ionizing the atoms. They kept the ionization reading and planned a test in quartz, which lets the ultraviolet through. Later that year they heated mercury vapour to about $\qty{150}{°C}$ in a quartz vessel and sent electrons through it [@franck1914b]. The vapour gave out the line at $\qty{253.6}{nm}$ and no other mercury line. The line was there at $\qty{6}{V}$ and absent at $\qty{4}{V}$. From the critical voltage and the wavelength they found $h = \qty{6.59e-34}{J.s}$ within 2 percent, 0.5 percent below today's value.

So the 1914 spacing fits the level $6^3P_1$ and its line. But a spacing is not the same thing as an excitation energy, as the rest of this section shows. Nor is the first peak at $E_\mathrm{x}/e$. By @eq:frh-peaks every peak carries the offset $V_\mathrm{c}$. With $E_\mathrm{x} = \qty{4.9}{eV}$ and $V_\mathrm{c} = \qty{2}{V}$, the first peak lies at $\qty{6.9}{V}$ and the fifth at $5 \times 4.9 + 2 = \qty{26.5}{V}$. Only differences of peaks remove $V_\mathrm{c}$.

## Why the spacing grows

The nine dips of the modern curve do not lie on a straight line, @fig:frh-peak-order. The best line through them has the slope $\qty{4.893}{V}$, but the dips leave it in a U. They lie $\qty{0.22}{V}$ above it at $k = 4$, $\qty{0.16}{V}$ below it at $k = 8$ and $\qty{0.26}{V}$ above it at $k = 12$. A bend of this kind means that the spacing grows with the order. The three peaks of 1914 fit their line with the slope $\qty{4.915}{V}$, but three points cannot show a bend.

::: figure fig:frh-peak-order {fig=q1-09-peak-order width=1 alt="Two panels against the order k of a dip or a peak. Panel a: the voltage from 0 to 60 V against k from 0 to 12. Nine dots for the dips 4 to 12 of the modern curve lie on a straight line from about 19 V to about 59 V. Three squares for the peaks 1 to 3 of 1914 lie near 4.8, 9.6 and 14.6 V on a second line that passes close to the origin. Panel b: the residuals of the nine dots from their line, from minus 0.2 to plus 0.3 V, against k from 4 to 12. They form a U: positive at both ends and negative in the middle, and a parabola follows them."}
(a) The dips 4 to 12 of 2006 [@rapior2006] and the peaks of Kurve 3 of 1914 [@franck1914], each with its least-squares line. (b) The residuals of the dips from their line, with the best parabola through them. The U shape shows that the spacing grows with the order.
:::

Section 1 gives the reason. An electron that passes $E_\mathrm{x}$ does not hit an atom at once. On average it goes one mean free path $\ell$ further, and in that stretch the field still speeds it up, @fig:frh-energy-gain. Rapior, Sengstock and Baev built a simple model on this picture [@rapior2006]. Each step from one hit to the next covers the stretch in which the field gives $E_\mathrm{x}$, plus the length $\ell$. In a uniform field the energy gained per unit length is $e(V_\mathrm{a} - V_\mathrm{c})/L$. So the extra stretch $\ell$ adds the energy
$$
\delta_k = \frac{e(V_k - V_\mathrm{c})\,\ell}{L} \approx k E_\mathrm{x}\,\frac{\ell}{L}
$$ {#eq:frh-extra}
to each step at the $k$th dip. At that dip, $k$ steps just fill the gap: $e(V_k - V_\mathrm{c}) = k(E_\mathrm{x} + \delta_k)$.

::: figure fig:frh-energy-gain {fig=q1-09-energy-gain width=1 alt="Two panels of the kinetic energy of an electron against its place from the cathode at 0 to the grid at L. A dashed horizontal line marks E x. Panel a, one collision: the energy rises in a straight line, passes E x, goes on rising over a stretch labelled l to E x plus delta 1 and falls to 0 at the grid. Panel b, two collisions: the line is steeper; it passes E x, rises over a stretch l to E x plus delta 2, falls to 0, rises again in the same way and falls to 0 at the grid. Delta 2 is larger than delta 1."}
The model of Rapior, Sengstock and Baev, not to scale. (a) At the first dip the electron passes $E_\mathrm{x}$ and goes on for one mean free path $\ell$. It gains $\delta_1$ before its hit at the grid. (b) At the second dip the field is about twice as strong, so the same $\ell$ gives about twice the extra energy. The sketch takes $\ell/L = 0.12$; in a real tube it is near 0.005.
:::

The model treats each step as if it cost $E_\mathrm{x} + \delta_k$. In truth the atom takes exactly $E_\mathrm{x}$, and the electron starts its next step with $\delta_k$ already in hand. The hits also come at random distances, not at exactly $\ell$. So the model is a guide, not a derivation, and the data must test it. It gives
$$
V_k \approx V_\mathrm{c} + k\,\frac{E_\mathrm{x}}{e} + k^2\,\frac{E_\mathrm{x}}{e}\,\frac{\ell}{L},
$$ {#eq:frh-dips}
and so the spacing of the dips $k - 1$ and $k$ is
$$
\Delta V_k = V_k - V_{k-1} = \frac{E_\mathrm{x}}{e}\left[1 + (2k - 1)\frac{\ell}{L}\right].
$$ {#eq:frh-spacing}
These hold for a uniform field between the cathode and the grid and for $k\ell \ll L$. The spacing grows by $2(E_\mathrm{x}/e)\ell/L$ from one dip to the next. It contains no $V_\mathrm{c}$, and the line through the spacings reaches $E_\mathrm{x}/e$ at $k = 1/2$.

::: example ex:frh-quadratic (A parabola through the dips of 2006)
Fit $V_k = a_0 + a_1k + a_2k^2$ to the nine dips of @xp:frh-2006, and compare the result with @eq:frh-dips for $L = \qty{7}{mm}$.

The least-squares fit gives $a_0 = \qty{0.97(12)}{V}$, $a_1 = \qty{4.516(31)}{V}$ and $a_2 = \qty{0.0236(19)}{V}$. The residuals now have the standard deviation $\qty{0.034}{V}$, against $\qty{0.160}{V}$ for the straight line. By @eq:frh-dips, $a_1 = E_\mathrm{x}/e$ and $a_2 = a_1\ell/L$, so $\ell/L = a_2/a_1$ and $\ell = \qty{7}{mm} \times 0.0236/4.516 = \qty{0.0366}{mm}$. The vapour at $\qty{170}{°C}$ gives $\ell = \qty{0.0349}{mm}$ by @eq:frh-free-path, with $\sigma = \qty{2.1e-19}{m^2}$. The two agree.

The uncertainty of $a_2/a_1$ needs the covariance of $a_1$ and $a_2$, whose correlation is $-0.99$. With it, $\ell = \qty{0.0366(33)}{mm}$; without it, the error would come out 7 percent too small. The value $a_1 = \qty{4.52}{V}$ lies below every level of mercury. The reason is that $a_1$ is tied to $a_0$ as well, with the correlation $-0.98$. The dips start at $k = 4$, far from $k = 0$, so a small change of the curvature moves the slope and the offset together. The positions of nine dips at one temperature do not fix $E_\mathrm{x}$ well.
:::

## Lab: the spacings at four temperatures

The spacings remove the offset, and a change of temperature changes $\ell$ while $E_\mathrm{x}$ stays fixed. Rapior, Sengstock and Baev measured the spacings at nine temperatures. Their Fig. 7 shows four of them, and this lab fits those four.

::: lab lab:frh-spacing (The mean free path from the spacings of the dips) {kind=data data=rapior2006}
*Goal.* Find $E_\mathrm{x}$ and the mean free path $\ell$ at each of four temperatures from the spacings of the dips. Then find the cross-section $\sigma$ of the exciting collisions.

*Data.* The file `data/Q1/rapior2006/extract/fig7-spacings.csv` gives the spacings $\Delta V_k$ at 145, 160, 175 and $\qty{190}{°C}$ [@rapior2006]. They were read from the published figure to about $\qty{0.005}{V}$; none of them is simulated. The four temperatures give 3, 4, 8 and 7 spacings.

*Analysis.*

1. For each temperature fit the line $\Delta V_k = A + Sk$ by least squares. By @eq:frh-spacing, its value at $k = 1/2$ is $E_\mathrm{x}/e$, and its slope is $S = 2(E_\mathrm{x}/e)\,\ell/L$.
2. Compute $\ell = LS/(2E_\mathrm{x}/e)$ with $L = \qty{7}{mm}$ and $E_\mathrm{x} = \qty{4.67}{eV}$.
3. Compute the vapour pressure $p$ from the formula of @ex:frh-free-path and the density $n = p/(k_\mathrm{B}T)$. By @eq:frh-free-path, $\sigma = 1/(n\ell)$ at each temperature. Then fit $1/\ell = \sigma n$, a line through the origin, to the four points.

*Results.* @tbl:frh-spacing-fits gives the fits. Each standard error comes from the scatter of the points about their own line.

| $T$ (°C) | spacings | $S$ (V) | $\Delta V_{1/2}$ (V) | $\ell$ (mm) | $\sigma$ ($10^{-19}\ \mathrm{m^2}$) |
|---|---|---|---|---|---|
| 145 | 3 | 0.089(13) | 4.651(48) | 0.0667 | 2.72 |
| 160 | 4 | 0.0479(34) | 4.685(20) | 0.0359 | 2.90 |
| 175 | 8 | 0.0380(34) | 4.585(25) | 0.0285 | 2.17 |
| 190 | 7 | 0.0200(57) | 4.608(44) | 0.0150 | 2.54 |

: The line through the spacings at each temperature, the mean free path from its slope and the cross-section, with $L = \qty{7}{mm}$ and $E_\mathrm{x} = \qty{4.67}{eV}$. {#tbl:frh-spacing-fits}

The slope falls as the oven gets hotter, since a denser vapour gives a shorter $\ell$, @fig:frh-spacing. The four values of $\Delta V_{1/2}$ have the mean $\qty{4.632}{V}$ and the standard deviation $\qty{0.045}{V}$, so $E_\mathrm{x}/e = \qty{4.63(2)}{V}$. This lies close to $6^3P_0$ at $\qty{4.667}{eV}$ and far below $6^3P_1$ at $\qty{4.886}{eV}$. The line through the origin gives $\sigma = \qty{2.5e-19}{m^2}$. From all nine temperatures the paper finds $\qty{4.65(3)}{V}$ and $\sigma = \qty{2.1(1)e-19}{m^2}$, and it names $6^3P_0$ as the level that the electrons excite.

*Doubts.* The text of the paper gives $L = \qty{7}{mm}$, but its Table I follows from $L = \qty{10}{mm}$. Since $\ell$ grows with $L$, that choice gives $\sigma = \qty{1.74e-19}{m^2}$ instead. The fit at $\qty{145}{°C}$ rests on three points, so its slope is uncertain by 15 percent. The temperature of the vapour may differ from that of the oven. And the tube excites all three low levels to some extent. The fit gives one energy for all of them. The data allow the reading $6^3P_0$, but they do not force it.
:::

::: figure fig:frh-spacing {fig=q1-09-spacing width=1 alt="Two panels. Panel a: the spacing of neighbouring dips from 4.5 to 5.1 V against the order k from 0 to 12, for four temperatures, 145, 160, 175 and 190 degrees Celsius, each with its own marks and a straight line drawn back to k equal to 0.5. The lines rise, steeply at 145 degrees and gently at 190 degrees, and all start near 4.6 to 4.7 V at k equal to 0.5. Panel b: the mean free path from 0 to 0.08 mm against the temperature from 140 to 200 degrees Celsius. Four dots fall from 0.067 mm to 0.015 mm. A solid curve passes close to them, and a dashed curve lies a little higher. A key at the lower right of panel a names the temperatures."}
(a) The spacings of the dips at four temperatures, from Fig. 7 of Rapior, Sengstock and Baev [@rapior2006], with the least-squares line of each temperature drawn back to $k = 1/2$. (b) The mean free path from the slope of each line, with $L = \qty{7}{mm}$ (dots). The solid curve is @eq:frh-free-path with $\sigma = \qty{2.49e-19}{m^2}$ from the fit, and the dashed curve uses the $\qty{2.1e-19}{m^2}$ of the paper.
:::

So the collisions and the light tell one story. The level $6^3P_1$ gives the line that Franck and Hertz saw in 1914. The spacings of a modern tube point to an energy near $6^3P_0$. Both lie close to $\qty{4.9}{eV}$, and the slow rise of the spacing measures how far an electron flies before it gives its energy away.

::: check chk:frh-meaning
1. A photon of the line at $\qty{184.9}{nm}$ carries what energy? Can an electron that has fallen through $\qty{5.5}{V}$ give an atom that energy?
2. Take $\ell/L = 0.005$ in @eq:frh-spacing. By what percentage is the spacing of the dips 9 and 10 larger than that of the dips 1 and 2?
3. The oven goes from $\qty{160}{°C}$ to $\qty{190}{°C}$. Does the slope $S$ of the spacings rise or fall, and why?
:::
