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

::: answer chk:hrd-binary-masses
1. The masses are in the inverse ratio of the orbits, by @eq:hrd-orbit-ratio, so the ratio is 3 to 1. The star on the smaller ellipse is 3 times heavier.
2. $(m_1 + m_2)/M_\odot = 4^3/4^2 = 4$, so $4\,M_\odot$.
3. Star 1 is heavier, by $K_2/K_1 = 2$. Both speeds we measure are the true speeds times $\sin i$, so the factor cancels in the ratio.
4. Star X. In the two dips the same area is covered, so the deeper dip hides the brighter surface, which belongs to the hotter star.
:::

::: answer chk:hrd-mass-luminosity
1. $2^{3.9} = 15$ times.
2. $M/M_\odot = 100^{1/3.9} = 10^{0.513} = 3.3$.
3. Sirius B is a white dwarf, not a star of the main sequence, and the relation holds only on the main sequence. With about the mass of the Sun, it sends out only $0.024\,L_\odot$.
:::

::: answer chk:hrd-lifetimes
1. $t \propto M^{-2.5}$, so Q lasts $4^{2.5} = 32$ times longer.
2. The longer the cluster lives, the more of its heavy stars use up the hydrogen at their centres. The stars left on the main sequence have smaller masses, and so lower luminosities.
3. $M_\mathrm{to}/M_\odot = (\qty{1e9}{yr}/\qty{1.0e10}{yr})^{-0.4} = 10^{0.4} = 2.5$.
4. The stars of a cluster share one age, one distance and one make-up, so they differ mainly in mass. The stars near the Sun mix all ages and make-ups.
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

::: answer exr:hrd-visual-binary
(a) $a = \qty{2.00}{″} = \qty{20}{au}$. (b) $\qty{40}{yr}$. (c) $5.0\,M_\odot$. (d) $m_\mathrm{A} = 3.5\,M_\odot$ and $m_\mathrm{B} = 1.5\,M_\odot$. (e) Star B moves fastest near star A.
:::

::: hint exr:hrd-visual-binary
At a distance of $d$ parsecs, an angle of one arcsecond spans $d$ astronomical units.
:::

::: solution exr:hrd-visual-binary
(a) The ellipse runs from $x = \qty{-3.0}{″}$ to $x = \qty{1.0}{″}$, so its major axis is $\qty{4.00}{″}$ and $a = \qty{2.00}{″}$. The parallax $\qty{0.100}{″}$ puts the pair at $\qty{10.0}{pc}$, where one arcsecond spans $\qty{10.0}{au}$, so $a = \qty{20}{au}$.

(b) Eight steps of 5 years take star B once around the orbit, so $P = \qty{40}{yr}$.

(c) By @eq:hrd-third-law, $(m_\mathrm{A} + m_\mathrm{B})/M_\odot = 20^3/40^2 = 8000/1600 = 5.0$.

(d) By @eq:hrd-orbit-ratio, star A moves on the smaller ellipse in the share $m_\mathrm{B}/(m_\mathrm{A} + m_\mathrm{B})$ of the relative orbit. That share is $0.60/2.00 = 0.30$, so $m_\mathrm{B} = 0.30 \times 5.0\,M_\odot = 1.5\,M_\odot$ and $m_\mathrm{A} = 3.5\,M_\odot$.

(e) By Kepler's second law, the line from A to B sweeps out equal areas in equal times. Near A the line is short, so B must cover a longer arc in each 5 years.
:::

::: answer exr:hrd-tilted-orbit
(a) $3.08\,M_\odot$ and $2.31\,M_\odot$. (b) No, it stays $4/3$. (c) $\sin^3 i \leq 1$.
:::

::: solution exr:hrd-tilted-orbit
(a) @ex:hrd-sb-masses found $(m_1 + m_2) \sin^3 i = 3.50\,M_\odot$, and the masses $2.00$ and $1.50\,M_\odot$ for $i = \qty{90}{°}$. With $\sin^3 \qty{60}{°} = 0.650$, the total is $3.50/0.650 = 5.39\,M_\odot$. The ratio $m_1/m_2 = K_2/K_1 = 4/3$ splits it into $m_1 = 3.08\,M_\odot$ and $m_2 = 2.31\,M_\odot$, each $1/0.650 = 1.54$ times the masses for $i = \qty{90}{°}$.

(b) No. The ratio $K_2/K_1$ does not depend on $i$, because both speeds carry the same factor $\sin i$.

(c) The curves give $(m_1 + m_2) \sin^3 i$. Since $\sin^3 i$ is at most 1, the true masses are at least the values found with $i = \qty{90}{°}$. They grow as the orbit turns towards face on.
:::

::: answer exr:hrd-eclipse-times
(a) $\qty{1.0}{h}$, $\qty{2.5}{h}$, $\qty{3.5}{h}$ and $\qty{5.0}{h}$. (b) $R_\mathrm{L} = 0.970\,R_\odot$ and $R_\mathrm{S} = 0.582\,R_\odot$. (c) 0.83.
:::

::: solution exr:hrd-eclipse-times
(a) The light starts to fall at $\qty{1.0}{h}$ (contact 1) and reaches the flat bottom at $\qty{2.5}{h}$ (contact 2). It starts to rise at $\qty{3.5}{h}$ (contact 3) and is back to 1 at $\qty{5.0}{h}$ (contact 4). So $t_{14} = \qty{4.0}{h}$ and $t_{23} = \qty{1.0}{h}$.

(b) By @eq:hrd-eclipse-radii, $R_\mathrm{L} = \qty{150}{km/s} \times \qty{18000}{s}/4 = \qty{6.75e5}{km} = 0.970\,R_\odot$ and $R_\mathrm{S} = \qty{150}{km/s} \times \qty{10800}{s}/4 = \qty{4.05e5}{km} = 0.582\,R_\odot$.

(c) At the bottom the small disk covers the share $(0.582/0.970)^2 = 0.36$ of the large disk. Every part of a disk is equally bright, so the light falls by 0.36 times the share of the large star. That share is $0.30/0.36 = 0.83$.
:::

::: answer exr:hrd-eclipse-chance
(b) 0.17, about 1 in 6. (c) $4.0 \times 10^{-4}$, about 1 in 2500. (d) Close pairs eclipse far more often.
:::

::: hint exr:hrd-eclipse-chance
Compare the range of $\cos i$ that gives eclipses with the whole range from 0 to 1. For (c), first write $a$ in solar radii.
:::

::: solution exr:hrd-eclipse-chance
(a) Since $\cos i$ is spread evenly from 0 to 1, the chance that it lies below a number $x$ between 0 and 1 is $x$. Here $x = (R_1 + R_2)/a$.

(b) $(1.80 + 1.40)/18.7 = 0.17$.

(c) $a = 19.8 \times 215\,R_\odot = 4260\,R_\odot$, and $(1.71 + 0.008)/4260 = 4.0 \times 10^{-4}$.

(d) By @eq:hrd-third-law, a short period means a small orbit, and a small orbit gives a large chance of eclipses. A pair with a period of a few days also shows its dips often, so a survey finds it in a short time.
:::

::: answer exr:hrd-sirius-relation
(a) $19.4\,L_\odot$. (b) 0.11, less than the scatter.
:::

::: solution exr:hrd-sirius-relation
(a) $\log_{10}(L/L_\odot) = 0.074 + 3.857 \times \log_{10} 2.063 = 0.074 + 3.857 \times 0.3145 = 1.287$, so $L = 19.4\,L_\odot$.

(b) $\log_{10} 24.74 = 1.393$, which lies $0.106$ above the line. That is two thirds of the scatter $s = 0.161$, so Sirius A is an ordinary star of the main sequence for its mass.
:::

::: answer exr:hrd-slopes
(a) $4.17 \pm 0.11$ below $1.5\,M_\odot$ (78 stars), $3.99 \pm 0.10$ from 1.5 to $5\,M_\odot$ (73 stars), $3.19 \pm 0.10$ above $5\,M_\odot$ (29 stars). (c) 9.1, against 14.5.
:::

::: hint exr:hrd-slopes
Pick the stars of each group by their mass, then fit $\log_{10} L$ against $\log_{10} M$ as in the lab. For (c), a star of twice the mass is $2^a$ times as luminous.
:::

::: solution exr:hrd-slopes
(a) Fit each group as in @lab:hrd-mass-luminosity, with $x = \log_{10}(M/M_\odot)$ and $y = \log_{10}(L/L_\odot)$. The three slopes and their uncertainties are $4.17 \pm 0.11$, $3.99 \pm 0.10$ and $3.19 \pm 0.10$.

(b) The slope falls as the mass grows, so on the log scales of @fig:hrd-mass-luminosity the points bend downwards from a straight line. The fall from the middle group to the heaviest is $0.80$, about six times its uncertainty of 0.14.

(c) With $a = 3.19$, $2^{3.19} = 9.1$. With $a = 3.86$, $2^{3.86} = 14.5$, so the single slope overstates the ratio by a factor of 1.6 among the heaviest stars.
:::

::: answer exr:hrd-b-star-life
(a) Fuel 6 times, luminosity 529 times. (b) $\qty{1.1e8}{yr}$, 110 million years. (c) About the same as the age of the Pleiades.
:::

::: solution exr:hrd-b-star-life
(a) The fuel grows as the mass, so it is 6 times that of the Sun. The luminosity is $6^{3.5} = 216 \times \sqrt{6} = 529$ times that of the Sun.

(b) $t_\mathrm{MS} = \qty{1.0e10}{yr} \times 6/529 = \qty{1.1e8}{yr}$, or $\qty{1.0e10}{yr} \times 6^{-2.5}$, the same.

(c) The lifetime of the stars of $6\,M_\odot$ equals the age of the Pleiades. So these stars sit at the turn-off of the cluster, at the top of its main sequence, and are starting to leave it.
:::

::: answer exr:hrd-mystery-cluster
(a) $M_G = 2.0$. (b) $L = 11.4\,L_\odot$, $M = 2.0\,M_\odot$, age $\qty{1.8e9}{yr}$. (c) It grows by about a fifth, to $\qty{2.2e9}{yr}$.
:::

::: solution exr:hrd-mystery-cluster
(a) The main sequence ends at the top near $M_G = 2.0$, at a colour of 0.3. Above it, the stars lead to the right, away from the main sequence.

(b) $L/L_\odot = 10^{-0.4\,(2.0 - 4.64)} = 10^{1.056} = 11.4$. The mass is $11.4^{1/3.5}\,M_\odot = 2.0\,M_\odot$, and $t_\mathrm{MS} = \qty{1.0e10}{yr} \times 2.0/11.4 = \qty{1.8e9}{yr}$. The cluster is about 1.8 billion years old.

(c) A turn-off 0.3 magnitudes fainter has $L$ smaller by $10^{-0.12} = 0.76$. The age goes as $M/L \propto L^{1/3.5 - 1} = L^{-0.71}$, so it grows by $0.76^{-0.71} = 1.22$, to $\qty{2.2e9}{yr}$.
:::

::: answer exr:hrd-globular
(a) $\qty{1.3e10}{yr}$, 13 billion years. (b) A little less. (c) About 11 to 15 billion years.
:::

::: solution exr:hrd-globular
(a) $t_\mathrm{MS} = \qty{1.0e10}{yr} \times 0.9^{-2.5} = \qty{1.0e10}{yr} \times 1.30 = \qty{1.3e10}{yr}$.

(b) 13 billion years is a little less than 13.8 billion years, so the cluster formed early in the history of the Universe.

(c) 15 percent of 13 billion years is 2 billion years, so the rule allows 11 to 15 billion years. The upper end is older than the Universe, so the rule is too rough to date the oldest clusters. For those, astronomers fit models of stars to the whole diagram.
:::

::: answer exr:hrd-faint-source
(a) $M_G = 14.98$ and $\sigma_{M_G} = 0.17$. (b) Yes; it falls on the main sequence by the borders. (c) About 33 times; the source is likely a spoiled faint one, not a red dwarf.
:::

::: solution exr:hrd-faint-source
(a) By @eq:hrd-gaia-mg, $M_G = 19.50 + 5 \log_{10} 12.5 - 10 = 19.50 + 5.4846 - 10 = 14.98$. The relative error is $1.0/12.5 = 0.080$, so by @eq:hrd-gaia-error $\sigma_{M_G} = 2.17 \times 0.080 = 0.17$. (b) The relative error 0.080 is below 0.1, so the source passes. The line of the white dwarfs lies at $10 + 2.5 \times 2.23 = 15.58$, below the source, and $M_G > 2.5$, so the borders call it a star of the main sequence. (c) It lies $14.98 - 9.29 = 5.69$ mag below the mean dwarf, and $5.69/0.17 = 33$ times its error. No error of the parallax explains that. With $G = 19.50$ it is near the faint limit of Gaia, like the sources that fill the gap below the main sequence in @fig:hrd-lab-diagram. Its parallax or its colour likely takes in the light of a neighbour, and a large `ruwe` would point the same way.
:::

::: answer exr:hrd-cut-shares
(a) 3.1, 4.4, 6.0, 15.7 and 30.6 percent. (b) 1250 stars join, and 826 of them, 66 percent, fall below the line. (c) 8.8 percent and 10.3 percent.
:::

::: solution exr:hrd-cut-shares
(a) The shares are $169/5381 = 3.1$ percent, $265/6019 = 4.4$ percent, $392/6515 = 6.0$ percent, $1218/7765 = 15.7$ percent and $3209/10479 = 30.6$ percent. (b) $7765 - 6515 = 1250$ stars join, and $1218 - 392 = 826$ of them are white dwarfs by the border, $826/1250 = 66$ percent. (c) The program keeps 6896 stars with 610 white dwarfs at 7.5 percent, and 7063 with 731 at 8 percent. The shares are $610/6896 = 8.8$ percent and $731/7063 = 10.3$ percent. The share stays near the 5 to 6 percent of the filtered diagram up to a cut of about 5 percent, then climbs fast. Most stars that a looser cut adds are spoiled faint sources, not white dwarfs.
:::

::: answer exr:hrd-hyades-depth
(a) About 0.25 mag on each side. (b) It is larger than the whole spread of 0.16 mag, so each star needs its own parallax. (c) Above the band, on the bright side.
:::

::: solution exr:hrd-hyades-depth
(a) $\sigma_{M_G} = 2.17 \times 5.4/47.15 = 0.25$ mag on each side. (b) The observed band is narrower than this, about 0.16 mag on each side. The depth of the cluster would widen the band more than everything else together. Each member has its own parallax, known to better than 3 percent, so its $M_G$ carries an error of at most 0.055 mag and no part of the depth. (c) A pair sends out twice the light of one star, $2.5 \log_{10} 2 = 0.75$ mag more, so it sits above the band. In @fig:hrd-lab-hyades a few red dots lie above the main sequence of the Hyades, between colours 2 and 3.5, and the band is wider on its bright side.
:::
