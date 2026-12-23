---
title: Solutions
---

## Check yourself

::: answer chk:hrd-ready
1. P is brighter. Five magnitudes are a factor of $10^{0.4 \times 5} = 100$ in flux.
2. $M_V = 5.0 - 5 \log_{10}(\qty{100}{pc}/\qty{10}{pc}) = 0.0$.
3. $\lambda_\mathrm{max} = \const{b} / \qty{6000}{K} = \qty{483}{nm}$, in the blue-green.
4. $\qty{13.6}{eV} \times (1 - 1/4) = \qty{10.2}{eV}$ to lift it to $n = 2$, and $\qty{13.6}{eV}$ to remove it.
5. $L \propto T_\mathrm{eff}^4$ at the same radius, so $2^4 = 16$ times.
:::

::: answer chk:hrd-colour-temperature
1. P is hotter, because its $B - V$ is smaller. Q sends more of its light in $V$ for each unit in $B$: it is the redder star.
2. Its flux falls by 4, so $m_V$ grows by $2.5 \log_{10} 4 = 1.51$. Both bands fall by the same factor, so $B - V$ does not change.
3. Its light peaks at $b/T = \qty{72}{nm}$, so both bands lie far on the long side of the peak. There the shape of the Planck curve hardly changes with temperature, and $B - V$ changes by only a few hundredths over thousands of kelvin.
4. $M_\mathrm{bol} = 1.0 - 2.0 = -1.0$, and $L/L_\odot = 10^{-0.4\,(-1.0 - 4.74)} = 10^{2.30} = 200$.
:::

::: answer chk:hrd-spectral-classes
1. B5, A0, F2, G8, K2, M5.
2. At $\qty{30000}{K}$ nearly all the hydrogen is ionized, and an ion has no electron to absorb a Balmer line. At $\qty{4000}{K}$ the hydrogen is neutral, but almost no atom has its electron in $n = 2$.
3. Class O. Only the hottest stars can lift the electron of $\text{He}^+$ to the level that absorbs the line.
4. The K0 III giant is larger. Its gas is thinner and its atoms collide less often, so it has the narrower lines.
:::

::: answer chk:hrd-the-diagram
1. A cool, luminous star lies at the upper right, among the giants. A hot, faint star lies at the lower left, among the white dwarfs.
2. A luminous star looks bright from far away, so it is seen from a far larger volume than a faint star. The list of the brightest stars therefore gathers the luminous stars of a huge volume.
3. At the same temperature $R \propto \sqrt{L}$, so $\sqrt{400} = 20$ times.
4. $R/R_\odot = \sqrt{4 \times 10^{-4}} \times (5772/11544)^2 = 0.02 \times 0.25 = 0.005$, about $\qty{3500}{km}$. It is hot and faint and lies at the lower left, among the white dwarfs.
:::

## Problems

::: answer exr:hrd-two-colours
(a) The star with $B - V = 0.30$. (b) $\qty{7460}{K}$ and $\qty{5280}{K}$. (c) Classes F and G, the first near the border with A and the second near the border with K.
:::

::: solution exr:hrd-two-colours
(a) A smaller $B - V$ means more blue light, so the star with 0.30 is hotter. (b) For $B - V = 0.30$, $0.92 \times 0.30 = 0.276$, and
$$ T_\mathrm{eff} = \qty{4600}{K} \left( \frac{1}{1.976} + \frac{1}{0.896} \right) = \qty{4600}{K} \times (0.5061 + 1.1161) = \qty{7460}{K} . $$
For $B - V = 0.80$, $0.92 \times 0.80 = 0.736$, and
$$ T_\mathrm{eff} = \qty{4600}{K} \left( \frac{1}{2.436} + \frac{1}{1.356} \right) = \qty{4600}{K} \times (0.4105 + 0.7375) = \qty{5280}{K} . $$
(c) By the table, F runs from 6000 to $\qty{7500}{K}$ and G from 5200 to $\qty{6000}{K}$. The first star is an early F star, the second a late G star. The fit is good to a few percent, so the first could also be a late A star.
:::

::: answer exr:hrd-bv-limit
(a) 0.60, $-0.27$ and $-0.37$. (b) By 0.10 for a factor of 3.3, and by 0.22 for a factor of 1.2. (c) Both bands lie on the long side of the peak, where the shape of the curve no longer changes.
:::

::: solution exr:hrd-bv-limit
(a) The line reads 0.60 at $\qty{5772}{K}$, $-0.27$ at $\qty{30000}{K}$ and $-0.37$ at $\qty{100000}{K}$. (b) From $\qty{30000}{K}$ to $\qty{100000}{K}$, a factor of 3.3 in temperature, $B - V$ falls by only 0.10. From $\qty{5000}{K}$ to $\qty{6000}{K}$, a factor of 1.2, it falls from 0.78 to 0.56, by 0.22. A colour index is a fine thermometer for cool and warm stars, and a poor one for the hottest. A small error in $B - V$, or a little dust, moves the temperature of a hot star by many thousands of kelvin. (c) By Wien's law the peak lies at $b/T = \qty{97}{nm}$ at $\qty{30000}{K}$ and $\qty{29}{nm}$ at $\qty{100000}{K}$. The bands $B$ and $V$, near 440 and $\qty{550}{nm}$, lie far on the long side of both peaks. There the Planck curve takes the same shape at every temperature, and only its height grows. The ratio of the fluxes in the two bands then tends to a fixed value, the dashed line at $-0.41$.
:::

::: answer exr:hrd-bolometric
(a) P: $M_\mathrm{bol} = -4.5$ and $L = 5.0 \times 10^3 L_\odot$. Q: $M_\mathrm{bol} = 7.8$ and $L = 0.060\,L_\odot$. (b) Too low by a factor of 10 for P and of 3.0 for Q.
:::

::: solution exr:hrd-bolometric
(a) For P, $M_\mathrm{bol} = -2.0 - 2.5 = -4.5$ and
$$ \frac{L}{L_\odot} = 10^{-0.4\,(-4.5 - 4.74)} = 10^{3.70} = 5.0 \times 10^3 . $$
For Q, $M_\mathrm{bol} = 9.0 - 1.2 = 7.8$ and $L/L_\odot = 10^{-0.4\,(7.8 - 4.74)} = 10^{-1.22} = 0.060$. (b) Using $M_V$ makes the magnitude too large by $-BC_V$. The luminosity is then too low by $10^{-0.4\,BC_V}$: $10^{1.0} = 10$ for P and $10^{0.48} = 3.0$ for Q. Both stars send much of their light outside the band $V$, the hot one in the ultraviolet and the cool one in the infrared.
:::

::: answer exr:hrd-four-spectra
(a) 3, 2, 1, 4. (b) Star 3 is an O star, star 2 an A star, star 1 a K star and star 4 an M star. The figure was drawn for O7, A2, K0 and M4.
:::

::: solution exr:hrd-four-spectra
Only star 3 shows the line of ionized helium at $\qty{468.6}{nm}$ and lines of neutral helium, with thin hydrogen lines. It is the hottest, of class O. Star 2 has the widest Balmer lines and only thin calcium lines, so it is an A star. Star 1 has no Balmer lines, wide lines H and K of ionized calcium, and a line of neutral calcium. It is cooler than the Sun, a K star. In star 4 the line of neutral calcium is the widest, the ionized calcium is weaker and there is no hydrogen. It is the coolest, an M star. The order from hot to cool is 3, 2, 1, 4.
:::

::: answer exr:hrd-hot-hydrogen
(a) $2.7 \times 10^{-3}$ at $\qty{20000}{K}$ and $5.0 \times 10^{-6}$ at $\qty{9700}{K}$, a factor of about 540. (b) At $\qty{20000}{K}$ nearly all the hydrogen is ionized.
:::

::: solution exr:hrd-hot-hydrogen
(a) $k_\mathrm{B} T = \qty{1.723}{eV}$ at $\qty{20000}{K}$, so $\Delta E / k_\mathrm{B} T = 5.918$ and $e^{-5.918} = 2.69 \times 10^{-3}$. At $\qty{9700}{K}$, $k_\mathrm{B} T = \qty{0.8359}{eV}$, $\Delta E / k_\mathrm{B} T = 12.20$ and $e^{-12.20} = 5.0 \times 10^{-6}$. The factor is 540 times larger in the B star. (b) The factor counts only the neutral atoms. The collisions in a gas of $\qty{20000}{K}$ tear the electron from nearly every hydrogen atom, since $\qty{13.6}{eV}$ is only 8 times $k_\mathrm{B} T$. So few neutral atoms remain, and fewer atoms absorb in the B star than in the A0 star, as in @fig:hrd-line-strength.
:::

::: answer exr:hrd-two-k0
(a) 120 times. (b) 11 times. (c) The giant.
:::

::: solution exr:hrd-two-k0
(a) The same bolometric correction makes the ratio of $L$ equal to the ratio in $V$: $10^{0.4 \times (5.9 - 0.7)} = 10^{2.08} = 120$. (b) At the same temperature $R \propto \sqrt{L}$, so $\sqrt{120} = 11$. (c) The giant spreads its mass over a larger volume. Its surface gas has a lower pressure, its atoms collide less often, and its lines are narrower.
:::

::: answer exr:hrd-five-stars
(a) A white dwarf, B giant, C supergiant, D and E main sequence. (b) A $0.0026$, B 36, C 1200, D 1.0 and E $0.23\,R_\odot$. (c) D has nearly the radius of the Sun. C would reach past the orbit of the Earth.
:::

::: solution exr:hrd-five-stars
(a) A is hot and faint, far below the main sequence, so a white dwarf. B lies above the main sequence at a cool temperature, among the giants. C is near the top right, a supergiant. D and E lie on the main sequence. (b) By @eq:hrd-radius: A, $\sqrt{0.001} \times (5772/20000)^2 = 0.0316 \times 0.0833 = 0.0026$; B, $\sqrt{300} \times (5772/4000)^2 = 17.3 \times 2.08 = 36$; C, $\sqrt{2 \times 10^5} \times (5772/3500)^2 = 447 \times 2.72 = 1200$; D, $\sqrt{1.2} \times (5772/6000)^2 = 1.10 \times 0.925 = 1.0$; E, $\sqrt{0.005} \times (5772/3200)^2 = 0.0707 \times 3.25 = 0.23$. (c) D is a star much like the Sun. C has $1200\,R_\odot$, and one solar radius is $0.004651$ au, so C reaches $\qty{5.6}{au}$, past the orbit of Jupiter as well.
:::

::: answer exr:hrd-how-far
(a) $\qty{5.5}{pc}$, $\qty{17}{pc}$ and $\qty{3800}{pc}$. (b) About $3 \times 10^8$. (c) The near stars are a census of a small volume; the bright stars come from a volume hundreds of millions of times larger.
:::

::: solution exr:hrd-how-far
(a) From @eq:dst-distance-modulus, $d = \qty{10}{pc} \times 10^{(m - M)/5}$. For the K5 dwarf, $10^{(6 - 7.3)/5} = 10^{-0.26}$, so $d = \qty{5.5}{pc}$. For the Sun, $10^{1.19/5} = 1.73$, so $\qty{17}{pc}$. For Rigel, $10^{12.9/5} = 380$, so $\qty{3800}{pc}$. (b) The volume goes as $d^3$: $(3800/5.5)^3 = 3.3 \times 10^8$. (c) The eye sees a K5 dwarf only in a small sphere around the Sun, but a star like Rigel across much of the Galaxy. So the brightest stars of the sky are mostly rare, luminous ones, while a census of a small volume finds faint dwarfs (@fig:hrd-russell). The dust in the plane of the Galaxy dims stars thousands of parsecs away, so the true reach for Rigel is shorter.
:::

::: answer exr:hrd-equal-radius
(a) $4^4 = 256$. (b) See the solution. (c) 4.
:::

::: solution exr:hrd-equal-radius
(a) At the same radius $L \propto T_\mathrm{eff}^4$, so the hotter star is $(12000/3000)^4 = 256$ times more luminous. (b) Take the logarithm of $L = 4 \pi R^2 \sigma T_\mathrm{eff}^4$:
$$ \log_{10} L = 4 \log_{10} T_\mathrm{eff} + 2 \log_{10} R + \log_{10} (4 \pi \sigma) . $$
For a fixed $R$, the last two terms are constant, so $\log_{10} L$ grows by 4 when $\log_{10} T_\mathrm{eff}$ grows by 1, a slope of 4. (c) The term $2 \log_{10} R$ changes by $2 \times 2 = 4$ from $1\,R_\odot$ to $100\,R_\odot$.
:::

::: answer exr:hrd-betelgeuse-angle
(a) $\qty{0.042}{″}$. (b) About 24 times. (c) $\qty{5.5e-5}{″}$.
:::

::: hint exr:hrd-betelgeuse-angle
Put the diameter and the distance in metres. Their ratio is the angle in radians, and a radian holds $\qty{206265}{″}$.
:::

::: solution exr:hrd-betelgeuse-angle
(a) The diameter is $2 \times 764 \times \const{R_sun} = \qty{1.063e12}{m}$, and the distance $168 \times \qty{3.0857e16}{m} = \qty{5.184e18}{m}$. The angle is $\qty{1.063e12}{m} / \qty{5.184e18}{m} = \qty{2.05e-7}{rad}$, and with $\qty{206265}{″}$ in a radian, $\qty{0.042}{″}$. (b) $1/0.042 = 24$. The air blurs the disk into a spot 24 times wider, so a telescope on the ground needs special methods to measure it. (c) The Sun is 764 times smaller: $\qty{0.0423}{″}/764 = \qty{5.5e-5}{″}$.
:::
