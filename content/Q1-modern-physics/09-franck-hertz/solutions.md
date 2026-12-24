---
title: Solutions
---

## Check yourself

::: answer chk:frh-collisions
1. By @eq:frh-elastic-fraction with $M = \qty{4.0026}{u}$ and $m_\mathrm{e} = \qty{5.48579909065e-4}{u}$, the share is $5.48 \times 10^{-4}$. This is 50 times the share for mercury, but still small.
2. Mercury has no level below about $\qty{4.7}{eV}$. An electron of $\qty{4.5}{eV}$ can only bounce, and each bounce costs it about $1.1 \times 10^{-5}$ of its energy. An electron of $\qty{5}{eV}$ is above the threshold. In one inelastic collision it can give an atom nearly all its energy and keep only a few tenths of an electronvolt.
3. At a fixed temperature the density $n$ doubles, so by @eq:frh-free-path the mean free path halves. By @eq:frh-survival the share that crosses $\qty{1}{mm}$ is then $e^{-2x/\ell}$, the square of the old share. A share of 0.1 becomes 0.01.
:::

::: answer chk:frh-experiment
1. An electron that excites an atom just before the grid has little energy left. The retarding voltage turns it back, so it does not reach the meter, and the current falls sharply. With $V_\mathrm{r} = 0$ such slow electrons still drift to the collector, and the falls become shallow.
2. The spacing is $\qty{9.96}{V} - \qty{4.99}{V} = \qty{4.97}{V}$. The first peak lies at $E_\mathrm{x}/e + V_\mathrm{c}$, so $V_\mathrm{c} = \qty{4.99}{V} - \qty{4.97}{V} = \qty{0.02}{V}$.
3. The electrons leave the cathode with a spread of energies, and their free paths after the threshold differ at random. So at any voltage some of them excite atoms early enough to gain more than $eV_\mathrm{r}$ before the grid. Others pass the grid without a hit.
:::

::: answer chk:frh-meaning
1. The energy is $\qty{1239.842}{eV.nm}/\qty{184.9}{nm} = \qty{6.705}{eV}$. An electron that has fallen through $\qty{5.5}{V}$ has only $\qty{5.5}{eV}$, so it cannot lift an atom to $6^1P_1$.
2. The spacing of the dips 9 and 10 is $\Delta V_{10}$, and that of the dips 1 and 2 is $\Delta V_2$. Their ratio is $(1 + 19 \times 0.005)/(1 + 3 \times 0.005) = 1.079$, so the first is 7.9 percent larger.
3. The slope falls. A hotter oven gives a denser vapour and so a shorter $\ell$, and $S = 2(E_\mathrm{x}/e)\,\ell/L$. In the lab it falls from $\qty{0.0479}{V}$ to $\qty{0.0200}{V}$.
:::

::: answer chk:frh-neon
1. It can excite only the 3s group, from 16.619 to $\qty{16.848}{eV}$, since the 3p group starts at $\qty{18.382}{eV}$. It keeps at least $\qty{17.5}{eV} - \qty{16.848}{eV} = \qty{0.65}{eV}$. The threshold of @eq:frh-threshold adds less than $\qty{0.001}{eV}$.
2. In vacuum the wavelength is $\qty{640.22}{nm} \times 1.00028 = \qty{640.399}{nm}$, so the photon carries $\qty{1239.842}{eV.nm}/\qty{640.399}{nm} = \qty{1.9360}{eV}$. The line starts at $\qty{16.6191}{eV} + \qty{1.9360}{eV} = \qty{18.5551}{eV}$, the 3p level at $\qty{149657.0392}{cm^{-1}}$.
3. A neon atom in a 3p level falls to 3s with red, orange or yellow light, which passes the glass. The mercury level that the collisions reach gives ultraviolet light of $\qty{253.7}{nm}$, which the eye does not see. Mercury has visible lines too, but they start on levels near $\qty{7.7}{eV}$. The electrons lose their energy at 4.7 to $\qty{4.9}{eV}$ long before they reach such energies.
:::

::: answer chk:frh-ionization
1. To ionize sodium takes $\qty{5.139}{eV}$, and to excite neon to its highest 3p level takes $\qty{18.966}{eV}$. The neon step is larger by the factor 3.69.
2. $Z_\mathrm{eff} = 2\sqrt{5.392/13.606} = 1.259$.
3. A photon cannot. No level lies at $\qty{4.80}{eV}$: $6^3P_1$ lies at $\qty{4.886}{eV}$, and $6^3P_0$ at $\qty{4.667}{eV}$ cannot be reached by one photon from the ground state. An electron can. It excites $6^3P_0$ and keeps about $\qty{0.13}{eV}$.
:::

::: answer chk:frh-sticker
1. As far as energy goes, yes. A green photon of $\qty{525}{nm}$ carries $\qty{2.36}{eV}$, more than the $\qty{2.07}{eV}$ of an orange photon of $\qty{600}{nm}$. Whether it does depends on the excitation spectrum of that material.
2. The share of attempts that lift an electron out of the trap goes as $e^{-E_\mathrm{t}/(k_\mathrm{B}T)}$. For $\qty{0.65}{eV}$ it is $e^{-26} \approx 5 \times 10^{-12}$, and for $\qty{0.2}{eV}$ it is $e^{-8} \approx 3 \times 10^{-4}$. The shallow trap empties about $7 \times 10^{7}$ times faster, so its glow is over within a fraction of a second.
3. Blue gives $58.7/119.7 = 0.49$ of the glow of violet. The share comes from the excitation spectrum, which is 40.2 at $\qty{450}{nm}$ and 80.2 at $\qty{405}{nm}$, a ratio of 0.50.
:::

## Problems

::: answer exr:frh-neon-share
(a) The share is $1.087 \times 10^{-4}$, or $\qty{4.35e-4}{eV}$. (b) About 2650 collisions.
:::

::: solution exr:frh-neon-share
(a) By @eq:frh-elastic-fraction with $m_\mathrm{e} = \qty{5.48579909065e-4}{u}$ and $M = \qty{20.180}{u}$, the share is $f = 4m_\mathrm{e}M/(m_\mathrm{e} + M)^2 = 1.087 \times 10^{-4}$. The electron loses $f \times \qty{4.0}{eV} = \qty{4.35e-4}{eV}$. (b) Each collision multiplies the energy by $1 - f$. After $N$ collisions it is $\qty{4.0}{eV} \times (1 - f)^N$, and this reaches $\qty{3.0}{eV}$ when $N = \ln(0.75)/\ln(1 - f) = 2646$. Real collisions are not all head-on and lose less on average, so they need even more.
:::

::: answer exr:frh-proton-threshold
(a) $\qty{0.0056}{eV}$ more. (b) $\qty{20.39}{eV}$, about twice the level. (c) In the centre-of-mass frame the electron has nearly all its energy free, and the proton only about one half.
:::

::: solution exr:frh-proton-threshold
(a) By @eq:frh-threshold the extra energy is $E_\mathrm{x}m_\mathrm{e}/M = \qty{10.199}{eV} \times 5.48579909065 \times 10^{-4}/1.00783 = \qty{0.0056}{eV}$. (b) The same argument holds for any projectile of mass $m$: the energy in the centre-of-mass frame is $KM/(m + M)$, and it must reach $E_\mathrm{x}$. So $K_\mathrm{th} = E_\mathrm{x}(1 + m/M) = \qty{10.199}{eV} \times (1 + 1.00728/1.00783) = \qty{20.39}{eV}$. (c) Momentum must be kept. After the collision the centre of mass still moves, and its kinetic energy is lost to the atom. For a light electron this is a share $m_\mathrm{e}/(m_\mathrm{e} + M)$ of $K$, which is tiny. For a proton on a hydrogen atom it is about one half.
:::

::: answer exr:frh-free-path-1914
(a) $\ell = \qty{0.302}{mm}$. (b) About 130. (c) 0.036, or 3.6 percent.
:::

::: solution exr:frh-free-path-1914
(a) At $T = \qty{388.15}{K}$ the formula gives $p = \qty{84.56}{Pa}$, so $n = p/(k_\mathrm{B}T) = \qty{1.578e22}{m^{-3}}$. By @eq:frh-free-path, $\ell = 1/(n\sigma) = \qty{3.018e-4}{m} = \qty{0.302}{mm}$. (b) The gap holds $\qty{40}{mm}/\qty{0.302}{mm} = 132$ mean free paths, so an electron excites atoms many times before it reaches the net. (c) By @eq:frh-survival the share is $e^{-1/0.302} = 0.036$.
:::

::: answer exr:frh-two-hits
At $\qty{10.5}{V}$ the hits are at $0.467L$ and $0.933L$, and the electron turns back. At $\qty{12.0}{V}$ they are at $0.408L$ and $0.817L$, and it reaches the collector with $\qty{0.7}{eV}$.
:::

::: solution exr:frh-two-hits
The electron gains $eV_\mathrm{a}$ evenly over the length $L$, so it reaches $\qty{4.9}{eV}$ after the distance $(4.9/V_\mathrm{a})L$ from its last stop. At $\qty{10.5}{V}$ it excites atoms at $(4.9/10.5)L = 0.467L$ and at $0.933L$. In the last $0.067L$ it gains only $\qty{0.7}{eV}$, less than $eV_\mathrm{r} = \qty{1.5}{eV}$, so it turns back before the collector. This voltage lies just above the second fall. At $\qty{12.0}{V}$ the hits come at $0.408L$ and $0.817L$. The electron then gains $12.0 \times (1 - 0.817)\ \mathrm{eV} = \qty{2.2}{eV}$ before the grid and reaches the collector with $\qty{0.7}{eV}$.
:::

::: answer exr:frh-kurve3-fit
(a) $S = \qty{4.915}{V}$ and $A = \qty{-0.197}{V}$. (b) The residuals are $+0.042$, $-0.083$ and $\qty{+0.042}{V}$, their standard deviation is $\qty{0.102}{V}$, and the standard error of $S$ is $\qty{0.072}{V}$. (c) The reading error by itself gives $\qty{0.021}{V}$.
:::

::: solution exr:frh-kurve3-fit
(a) With $k = 1, 2, 3$ the mean order is 2 and the mean voltage is $\qty{9.633}{V}$. The slope is $S = \sum(k - 2)(V_k - 9.633)/\sum(k - 2)^2 = (14.59 - 4.76)/2\ \mathrm{V} = \qty{4.915}{V}$, and $A = 9.633 - 2 \times 4.915 = \qty{-0.197}{V}$. (b) The line gives 4.718, 9.633 and $\qty{14.548}{V}$, so the residuals are $+0.042$, $-0.083$ and $\qty{+0.042}{V}$. A line through three points leaves one degree of freedom, so $s = \sqrt{0.0104/1}\ \mathrm{V} = \qty{0.102}{V}$. The standard error of the slope is $s/\sqrt{\sum(k - 2)^2} = 0.102/\sqrt{2}\ \mathrm{V} = \qty{0.072}{V}$. (c) A reading error of $\qty{0.03}{V}$ by itself would give $0.03/\sqrt{2}\ \mathrm{V} = \qty{0.021}{V}$. The scatter is about three times larger. With one degree of freedom, though, $s$ itself is poorly known.
:::

::: answer exr:frh-which-levels
(a) $\qty{184.95}{nm}$. (b) At $\qty{5.0}{eV}$: $6^3P_0$ and $6^3P_1$. At $\qty{6.0}{eV}$: also $6^3P_2$, but not $6^1P_1$.
:::

::: solution exr:frh-which-levels
(a) By @eq:pho-photon-energy, $\lambda = \qty{1239.842}{eV.nm}/\qty{6.7037}{eV} = \qty{184.95}{nm}$. (b) An electron can lift an atom to any level up to its own kinetic energy. The threshold of @eq:frh-threshold is only a few parts in a million higher. At $\qty{5.0}{eV}$ it reaches $6^3P_0$ at $\qty{4.667}{eV}$ and $6^3P_1$ at $\qty{4.886}{eV}$. At $\qty{6.0}{eV}$ it also reaches $6^3P_2$ at $\qty{5.461}{eV}$. The level $6^1P_1$ at $\qty{6.704}{eV}$ stays out of reach.
:::

::: answer exr:frh-spacing-growth
(a) $\Delta V_2 = \qty{4.720}{V}$ and $\Delta V_{12} = \qty{5.054}{V}$. (b) $\qty{4.775}{V}$ and $\qty{4.845}{V}$, with the mean $\qty{4.810}{V}$. (c) Only roughly: it lies 1.8 standard errors below the value of 1914, and the model does not suit that tube well.
:::

::: solution exr:frh-spacing-growth
(a) Here $\ell/L = 0.025/7 = 0.003571$. By @eq:frh-spacing, $\Delta V_2 = 4.67 \times (1 + 3 \times 0.003571)\ \mathrm{V} = \qty{4.720}{V}$ and $\Delta V_{12} = 4.67 \times (1 + 23 \times 0.003571)\ \mathrm{V} = \qty{5.054}{V}$. (b) Now $\ell/L = 0.30/40 = 0.0075$, so $\Delta V_2 = 4.67 \times 1.0225\ \mathrm{V} = \qty{4.775}{V}$ and $\Delta V_3 = 4.67 \times 1.0375\ \mathrm{V} = \qty{4.845}{V}$. Their mean is $\qty{4.810}{V}$. (c) The difference from $\qty{4.90}{V}$ is $\qty{0.09}{V}$, which is $0.09/0.05 = 1.8$ standard errors. This does not by itself rule out the level at $\qty{4.67}{eV}$. But the tube of 1914 had a wire inside a cylindrical net, so its field was strongest near the wire and far from uniform. The model assumes a uniform field, so it gives only a rough guide for that tube.
:::

::: answer exr:frh-sigma-175
(a) $\ell = \qty{0.0285}{mm}$. (b) $p = \qty{999.7}{Pa}$, $n = \qty{1.616e23}{m^{-3}}$ and $\sigma = \qty{2.17e-19}{m^2}$. (c) $\ell = \qty{0.0407}{mm}$ and $\sigma = \qty{1.52e-19}{m^2}$.
:::

::: solution exr:frh-sigma-175
(a) By step 2 of the lab, $\ell = LS/(2E_\mathrm{x}/e) = \qty{7}{mm} \times 0.0380/(2 \times 4.67) = \qty{0.0285}{mm}$. (b) At $T = \qty{448.15}{K}$ the formula of @ex:frh-free-path gives $p = \qty{999.7}{Pa}$. Then $n = p/(k_\mathrm{B}T) = \qty{1.616e23}{m^{-3}}$ and $\sigma = 1/(n\ell) = \qty{2.17e-19}{m^2}$. (c) With $L = \qty{10}{mm}$, $\ell$ grows in the same ratio to $\qty{0.0407}{mm}$, the value that Table I of the paper prints as $\qty{0.041}{mm}$. Then $\sigma = 1/(n\ell) = \qty{1.52e-19}{m^2}$. The cross-section depends on $L$, and the paper gives two values for it.
:::

::: answer exr:frh-neon-uv
(a) $\qty{16.6708}{eV}$ and $\qty{16.8481}{eV}$. (b) $\qty{74.372}{nm}$ and $\qty{73.590}{nm}$. (c) The neon itself and every window material absorb it.
:::

::: solution exr:frh-neon-uv
(a) The energy of a level is $hc$ times its wavenumber, with $hc = \qty{1.239842e-4}{eV.cm}$. This gives $\qty{134459.2871}{cm^{-1}} \times hc = \qty{16.6708}{eV}$ and $\qty{135888.7173}{cm^{-1}} \times hc = \qty{16.8481}{eV}$. (b) The wavelength in vacuum is one over the wavenumber: $1/\qty{134459.2871}{cm^{-1}} = \qty{74.372}{nm}$ and $1/\qty{135888.7173}{cm^{-1}} = \qty{73.590}{nm}$. (c) Neon atoms in the ground state absorb these photons and give them out again, so the light leaves the gas only slowly (@sec:frh-neon). What reaches the wall is absorbed by the glass. No window passes light this short: even lithium fluoride, the most transparent material, stops light below about $\qty{105}{nm}$.
:::

::: answer exr:frh-layer-places
(b) At $\qty{40}{V}$: 0.648. At $\qty{60}{V}$: 0.385 and 0.770. At $\qty{80}{V}$: 0.274, 0.548 and 0.822. (c) $\qty{48.67}{V}$ and $\qty{67.67}{V}$.
:::

::: solution exr:frh-layer-places
(a) In a uniform field the energy that the electron gains grows in proportion to the distance it covers. Over the whole gap it would gain $e(V_\mathrm{a} - V_0)$, so it reaches $e\,\Delta V$ after the fraction $\Delta V/(V_\mathrm{a} - V_0)$ of the gap. There it excites an atom, the first layer glows, and it starts again from rest. Each later layer lies one such distance further, so the layer $k$ sits at $k\,\Delta V/(V_\mathrm{a} - V_0)$, as long as this is at most 1. (b) At $\qty{40}{V}$, $V_\mathrm{a} - V_0 = \qty{29.33}{V}$, and one layer lies at $19.00/29.33 = 0.648$. At $\qty{60}{V}$ the gap holds $\qty{49.33}{V}$, and the layers lie at 0.385 and 0.770. At $\qty{80}{V}$ it holds $\qty{69.33}{V}$, and they lie at 0.274, 0.548 and 0.822. (c) The first layer is in the middle when $V_\mathrm{a} - V_0 = 2\,\Delta V$, so at $\qty{48.67}{V}$. Two layers sit at one third and two thirds when $V_\mathrm{a} - V_0 = 3\,\Delta V$, at $\qty{67.67}{V}$. At these voltages a new layer has just formed at the grid. So they are points of the line, near the readings of 48 and $\qty{68}{V}$.
:::

::: answer exr:frh-neon-mix
(a) About 8 percent for $\qty{18.5}{V}$ and 23 percent for $\qty{18.2}{V}$. (b) The energy gained after the threshold makes the spacing too large, so the true shares are larger. (c) That every collision has the mean energy of its group.
:::

::: hint exr:frh-neon-mix
Write the mean loss as $f$ times the 3s energy plus $1 - f$ times the 3p energy, and solve for $f$. For (b), recall why the spacings of mercury grow with the order (@eq:frh-spacing).
:::

::: solution exr:frh-neon-mix
(a) Let $f$ be the share of collisions that end in 3s. The mean loss is then $f \times \qty{16.713}{eV} + (1 - f) \times \qty{18.656}{eV}$. Setting it equal to $e$ times the spacing gives $f = (18.656 - 18.5)/(18.656 - 16.713) = 0.080$ for $\qty{18.5}{V}$ and $f = (18.656 - 18.2)/1.943 = 0.235$ for $\qty{18.2}{V}$. (b) In mercury an electron goes on for about one mean free path after it passes the threshold, and gains energy there (@eq:frh-spacing). So the spacing is larger than the mean loss. The true mean loss is lower than the spacing, and so the true share of 3s is larger than these estimates. They are lower limits. (c) The weakest assumption is that the levels within each group are reached equally often. The 3p levels spread over $\qty{0.58}{eV}$, so a different weighting moves the mean loss by up to about $\qty{0.3}{eV}$. That changes $f$ by up to about 0.15. The two runs also differ in their control and retarding voltages, so the shares need not agree.
:::

::: answer exr:frh-photo-ionize
(a) $\qty{241.26}{nm}$. (b) $\qty{1.060}{eV}$. (c) No. Its photons carry only $\qty{2.10}{eV}$, but they are absorbed and lift the atom from 3s to 3p.
:::

::: solution exr:frh-photo-ionize
(a) The photon must carry at least $E_\mathrm{i}$, so $\lambda \le hc/E_\mathrm{i} = \qty{1239.842}{eV.nm}/\qty{5.13908}{eV} = \qty{241.26}{nm}$. (b) The photon carries $\qty{1239.842}{eV.nm}/\qty{200}{nm} = \qty{6.1992}{eV}$, and the electron keeps $\qty{6.1992}{eV} - \qty{5.1391}{eV} = \qty{1.060}{eV}$. (c) A photon of $\qty{589}{nm}$ carries $\qty{1239.842}{eV.nm}/\qty{589}{nm} = \qty{2.10}{eV}$, far below $E_\mathrm{i}$. It matches the step from the ground level 3s to the level 3p, so a cold sodium vapour absorbs it. This is the dark yellow line of sodium in the spectrum of the Sun (@sec:bhr-sun-and-flames).
:::

::: answer exr:frh-zeff-alkali
(a) 1.259, 1.844, 2.259, 2.770 and 3.210. (b) The values of $n^*$ are 1.589, 1.627, 1.770, 1.805 and 1.869, with the defects 0.411, 1.373, 2.230, 3.195 and 4.131. (c) $Z_\mathrm{eff}$ and the defect grow down the column, while $n^*$ stays below 2.
:::

::: solution exr:frh-zeff-alkali
(a) From $E_\mathrm{i} = \qty{13.6057}{eV} \times Z_\mathrm{eff}^2/n^2$, $Z_\mathrm{eff} = n\sqrt{E_\mathrm{i}/\qty{13.6057}{eV}}$. For lithium this is $2\sqrt{5.39172/13.6057} = 1.259$. Sodium, potassium, rubidium and cesium give 1.844, 2.259, 2.770 and 3.210. (b) With $Z_\mathrm{eff} = 1$, $n^* = \sqrt{\qty{13.6057}{eV}/E_\mathrm{i}}$. This gives 1.589, 1.627, 1.770, 1.805 and 1.869. The quantum defects $n - n^*$ are 0.411, 1.373, 2.230, 3.195 and 4.131. The reduced mass changes these values by less than one unit in the last figure. (c) The ionization energies fall only from 5.4 to $\qty{3.9}{eV}$ down the column, although $n$ grows from 2 to 6. A bare charge $e$ would give a fall from 3.4 to $\qty{0.38}{eV}$. Each heavier atom has a larger core with more charge in it. The outer s electron spends part of its time inside that core and feels more of the nuclear charge, so $Z_\mathrm{eff}$ grows. The defect grows by nearly one for each new shell, so $n^*$ stays below 2.
:::

::: answer exr:frh-sticker-leds
(a) $\qty{2.049}{eV}$ and $\qty{2.101}{eV}$. (b) No. (c) $\qty{2.638}{eV}$. It lies inside the range from 2.36 to $\qty{2.76}{eV}$ where the record places the threshold, and beyond the measured curve.
:::

::: solution exr:frh-sticker-leds
(a) $E_\mathrm{ph} = \qty{1239.842}{eV.nm}/\qty{605}{nm} = \qty{2.049}{eV}$ for orange and $\qty{1239.842}{eV.nm}/\qty{590}{nm} = \qty{2.101}{eV}$ for yellow. (b) Both lie below the $\qty{2.36}{eV}$ of the green LED, which already gave no glow. They also lie below the $\qty{2.38}{eV}$ of the green photon that would come out. So neither should charge the sticker, at any brightness. (c) The blue LED gives $\qty{1239.842}{eV.nm}/\qty{470}{nm} = \qty{2.638}{eV}$. The record only fixes the threshold between 2.36 and $\qty{2.76}{eV}$, and $\qty{470}{nm}$ lies beyond $\qty{450}{nm}$, where the excitation curve of @fig:frh-sticker-spectra ends. Only a measurement with that LED can tell.
:::

::: answer exr:frh-sticker-freezer
(a) About 46. (b) About 92 hours, nearly four days. (c) About 84 percent. When it warms up it glows about as brightly as half an hour after a fresh charge. (d) The traps have a spread of depths.
:::

::: hint exr:frh-sticker-freezer
The ratio of the two rates is $\exp[(E_\mathrm{t}/k_\mathrm{B})(1/T_1 - 1/T_2)]$, with the temperatures in kelvin. The half-life grows in the same ratio as the rate falls.
:::

::: solution exr:frh-sticker-freezer
(a) The ratio of the rates is $\exp[(E_\mathrm{t}/k_\mathrm{B})(1/T_1 - 1/T_2)]$ with $T_1 = \qty{255.15}{K}$ and $T_2 = \qty{293.15}{K}$. Here $E_\mathrm{t}/k_\mathrm{B} = \qty{0.65}{eV}/k_\mathrm{B} = \qty{7543}{K}$ and $1/T_1 - 1/T_2 = \qty{5.081e-4}{K^{-1}}$, so the ratio is $e^{3.832} = 46.2$. (b) The half-life grows in the same ratio, to $\qty{2}{h} \times 46.2 = \qty{92}{h}$. (c) In 24 hours at the half-life of $\qty{92.3}{h}$ the share left is $2^{-24/92.3} = 0.835$. In the freezer the glow is 46 times fainter than at room temperature and hard to see. Once the sticker is warm again, the glow returns with 0.835 of its fresh brightness. At $\qty{20}{°C}$ it would reach that share after $\qty{2}{h} \times 24/92.3 = \qty{0.52}{h}$, about half an hour. (d) One depth gives one exponential. Shallow traps empty first and give the fast early fall, and deep traps give the slow tail. A real sticker therefore has traps of many depths, and $\qty{0.65}{eV}$ is a typical one.
:::
