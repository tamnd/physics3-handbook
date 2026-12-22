---
title: Solutions
---

## Check yourself

::: answer chk:dst-luminosity
1. $m_V - M_V = 5.0$, so $\log_{10}(d/\qty{10}{pc}) = 1$ and $d = \qty{100}{pc}$.
2. The star at 5 pc looks brighter. Its modulus is $5 \log_{10} 0.5 = -1.5$ and that of the other is $5 \log_{10} 5 = 3.5$, so it is 5 magnitudes brighter, 100 times in flux. Ten times nearer always gives 5 magnitudes.
3. $10^{0.4 \times (4.81 + 0.2)} = 10^{2.00} = 100$ times as much, about.
4. Too large. The dust makes the star look fainter, so $m_V - M_V$ comes out 1 magnitude too large, and the distance $10^{1/5} = 1.58$ times too large.
:::

## Problems

::: answer exr:dst-vega
(a) $\qty{7.679}{pc}$, or $\qty{25.04}{ly}$. (b) $m_V - M_V = -0.574$ and $M_V = 0.604$. (c) About 48 times.
:::

::: solution exr:dst-vega
(a) $d = 1/0.13023 = \qty{7.679}{pc}$, and $7.679 \times 3.2616 = \qty{25.04}{ly}$. (b) By @eq:dst-distance-modulus, $m_V - M_V = 5 \log_{10} 0.7679 = -0.574$, so $M_V = 0.03 + 0.574 = 0.604$. The error of the parallax gives $2.17 \times 0.00036/0.13023 = 0.006$ magnitude. (c) By @eq:dst-absolute-luminosity, $L_V/L_{V,\odot} = 10^{-0.4 \times (0.604 - 4.81)} = 10^{1.683} = 48$. Vega sends out about 48 times as much light in $V$ as the Sun.
:::

::: answer exr:dst-sun-limit
(a) $\qty{17.3}{pc}$. (b) $m_V = 0.38$. (c) $m_V = 13.0$; no.
:::

::: solution exr:dst-sun-limit
(a) The Sun is at the limit when $6 - 4.81 = 5 \log_{10}(d/\qty{10}{pc})$, so $d = \qty{10}{pc} \times 10^{1.19/5} = \qty{17.3}{pc}$. That is where the line of @fig:dst-exr-sun-limit crosses the dashed one. Most of the stars of @fig:dst-neighbourhood are nearer than this, yet most of them are too faint to see, because they send out less light than the Sun. (b) $m_V = 4.81 + 5 \log_{10} 0.130 = 4.81 - 4.43 = 0.38$. From Proxima, the Sun would be one of the brightest stars of the sky, near Procyon. (c) $m_V = 4.81 + 5 \log_{10} 43.3 = 4.81 + 8.18 = 13.0$. That is 7 magnitudes past the limit of the eye, so an eye at Deneb could not see the Sun. By @eq:tel-gain, a telescope must gain 7 magnitudes on the pupil of $\qty{7}{mm}$, so it needs the aperture $\qty{7}{mm} \times 10^{7/5} = \qty{18}{cm}$.
:::

::: answer exr:dst-alpha-cen
(a) $\qty{1.346}{pc}$ and $-4.35$. (b) $M_V = 4.34$ for A and $5.68$ for B. (c) A sends out 1.54 times and B 0.45 times as much as the Sun; A sends out 3.4 times as much as B. (d) $4.06$ both ways.
:::

::: solution exr:dst-alpha-cen
(a) $d = 1/0.7430 = \qty{1.346}{pc}$, and $5 \log_{10} 0.1346 = -4.35$. (b) $M_V = -0.01 + 4.35 = 4.34$ for A and $M_V = 1.33 + 4.35 = 5.68$ for B. (c) $10^{-0.4 \times (4.34 - 4.81)} = 10^{0.188} = 1.54$ for A, and $10^{-0.4 \times (5.68 - 4.81)} = 10^{-0.348} = 0.45$ for B. The ratio is $10^{0.4 \times 1.34} = 3.4$, the same as the ratio of the apparent fluxes, because the two stars are at the same distance. A is a little brighter than the Sun and B a little fainter. (d) From the pair, $M_V = -0.29 + 4.35 = 4.06$. From A and B, @eq:tel-sum gives
<!-- phb:allow N002 the check reads log_10 as the natural log here; -2.5 log_10 (0.0183 + 0.0053) is 4.06 -->
$$ M_V = -2.5 \log_{10} \left( 10^{-0.4 \times 4.34} + 10^{-0.4 \times 5.68} \right) = -2.5 \log_{10} (0.0183 + 0.0053) = 4.06 . $$
The two agree, because the modulus adds the same number to every magnitude of the pair.
:::

::: answer exr:dst-antares
(a) $\qty{170}{pc}$, between $\qty{145}{pc}$ and $\qty{204}{pc}$. (b) No: $+35$ and $-25$ pc. (c) $M_V = -5.09$, between $-4.75$ and $-5.49$. (d) The rule gives $\pm 0.37$; the true spread is $+0.34$ and $-0.40$.
:::

::: hint exr:dst-antares
(b) Read the three distances off the curve of @fig:dst-exr-antares. Is the curve a straight line?
:::

::: solution exr:dst-antares
(a) $d = 1000/5.89 = \qty{169.8}{pc}$, $1000/6.89 = \qty{145.1}{pc}$ and $1000/4.89 = \qty{204.5}{pc}$. (b) The range runs $\qty{34.7}{pc}$ above the middle and $\qty{24.7}{pc}$ below it. The curve $d = 1/\varpi$ bends, and it is steeper at the small parallaxes, so the same step in $\varpi$ gives a larger step in $d$ there. (c) $M_V = 1.06 - 5 \log_{10} 16.98 = -5.09$; at $\qty{145.1}{pc}$, $M_V = -4.75$; at $\qty{204.5}{pc}$, $M_V = -5.49$. (d) $2.17 \times 1.00/5.89 = 0.37$, close to the mean of $0.34$ and $0.40$. The rule takes the curve of @fig:dst-exr-antares as straight over the band. For Sirius the error is 0.4 percent of the parallax and the band is narrow; for Antares it is 17 percent, and the bend of the curve shows. This is why @sec:dst-gaia treats large errors with more care.
:::

::: answer exr:dst-dust
(a) $\qty{1000}{pc}$. (b) $\qty{631}{pc}$; (a) was 1.58 times too large. (c) $\qty{718}{pc}$.
:::

::: hint exr:dst-dust
(b) With dust, $m_V - M_V = 5 \log_{10}(d/\qty{10}{pc}) + A_V$. (c) Put $A_V = a\,d$ into the same equation. Try $d = \qty{700}{pc}$ and $d = \qty{750}{pc}$, see on which side of 10 each lands, and halve the gap.
:::

::: solution exr:dst-dust
(a) $5 \log_{10}(d/\qty{10}{pc}) = 10.0$ gives $d = \qty{10}{pc} \times 10^2 = \qty{1000}{pc}$. (b) The dust adds $A_V$ to the apparent magnitude and so to $m_V - M_V$:
$$ m_V - M_V = 5 \log_{10} \frac{d}{\qty{10}{pc}} + A_V . $$
Then $5 \log_{10}(d/\qty{10}{pc}) = 9.0$ and $d = \qty{10}{pc} \times 10^{1.8} = \qty{631}{pc}$. The answer of (a) was $10^{0.2} = 1.58$ times too large. (c) A path of $d$ kiloparsecs dims the light by $a\,d$ magnitudes, so $A_V = a\,d$, and the equation of (b) becomes $5 \log_{10}(d/\qty{10}{pc}) + a\,d = 10.0$. It has no solution in closed form. At $\qty{700}{pc}$ the left side is $9.226 + 0.700 = 9.93$, and at $\qty{750}{pc}$ it is $9.375 + 0.750 = 10.13$. The answer lies between, at about $\qty{718}{pc}$, where $9.281 + 0.718 = 10.00$. This is where the dashed curve of @fig:dst-exr-dust crosses the level line. The answer of (a) was 1.39 times too large.
:::
