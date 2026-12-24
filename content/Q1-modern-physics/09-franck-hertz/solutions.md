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
