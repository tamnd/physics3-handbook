---
title: Solutions
---

## Check yourself

::: answer chk:rgs-ready
1. $p = RT/V = 8.314 \times 300/(1.0 \times 10^{-3}) = \qty{2.49e6}{Pa}$, or \qty{24.9}{bar}.
2. $p = -\partial F/\partial V$ at a fixed temperature.
3. For gases whose energy depends only on the temperature, such as the ideal gas.
4. The slope is $3x^2 - 6x + 3 = 3(x-1)^2$. It is zero at $x = 1$. The second derivative $6x - 6$ is zero there too.
5. $\tfrac43\pi \times (0.15 \times 10^{-9})^3 = \qty{1.4e-29}{m^3}$.
:::

::: answer chk:rgs-virial
1. More. $n = pV/(ZRT)$ is larger when $Z$ is below 1, here by a factor of 1.25.
2. At a high density the molecules touch. Then their size keeps the volume from shrinking, and no attraction can make up for that.
3. $Bp/(RT) = -42 \times 10^{-6} \times 10^6/(8.314 \times 300) = -0.017$, so $Z = 0.983$.
4. Yes. At the Boyle temperature the effect of the attraction and the effect of the size on the pressure are equally large.
5. Only helium, with \qty{11.8}{cm^3/mol}. Nitrogen has \qty{-4.6}{cm^3/mol} and carbon dioxide \qty{-121}{cm^3/mol}. But a sign of $B$ decides only at low density.
:::

::: answer chk:rgs-van-der-waals
1. Make $a$ larger. The pressure goes down.
2. The size raises the pressure by $b/V_\mathrm{m} = 0.0386/24.9 = \qty{0.16}{\%}$. The attraction takes away $0.137/(24.9 \times 10^{-3})^2 = \qty{221}{Pa}$, or \qty{0.22}{\%} of a bar. What is left is less than a thousandth.
3. Hard balls store no energy when they touch. If they spread out at a fixed temperature, they move just as fast as before.
4. Liquid turns to gas. There is more gas and less liquid, but the density of each stays the same.
5. Run in the right direction, the cycle would give work from one room at one temperature. The second law forbids that.
:::

::: answer chk:rgs-critical
1. $T_\mathrm{c}$ goes with $a/b$, so it is the same. $p_\mathrm{c}$ goes with $a/b^2$, so it is half as large for gas A.
2. No. The room is far above the critical temperature, so at any pressure there is one fluid.
3. $154.6 \times 300/304.1 = \qty{152.5}{K}$.
4. No. Above \qty{31}{°C} there is only one fluid in the bottle, and it has no surface that could splash. When the bottle cools, the liquid is back.
5. Gas and liquid are the same kind of disorder at different densities. In ice the molecules stand in rows. A substance has such an order or it has not, and there is no smooth way between the two.
:::

::: answer chk:rgs-andrews-lab
1. At \qty{13.1}{°C} much of the carbon dioxide is liquid, and the pressure stays level. There the equation is at its worst. At \qty{48.1}{°C} there is one fluid at every volume.
2. The densest one, with \qty{88.0}{cm^3/mol}. In a thin gas $b$ is a small part of the volume, and a change of $b$ can be made good by $a$.
3. An ideal gas has $RT/V_\mathrm{m} = p$, so $a$ would be zero in every row.
4. $V_\mathrm{m} = 232.5 \times 1.3096 = \qty{304.5}{cm^3/mol}$ and $p = \qty{57.6}{bar}$. With $T = \qty{308.6}{K}$ the bracket is $97.3 - 57.6 = \qty{39.7}{bar}$, and $a = \qty{0.368}{Pa.m^6/mol^2}$. That is \qty{6}{\%} more than the mean at \qty{48.1}{°C}.
:::

::: answer chk:rgs-joule-thomson
1. The throttle keeps $H$, and for an ideal gas $H$ depends only on the temperature.
2. Helium and hydrogen. Both come out warmer.
3. $T_\mathrm{inv} = \tfrac{27}{4} \times 150.7 = \qty{1020}{K}$. The true value should be lower, as it is for nitrogen.
4. No. The liquid in the can boils to replace the vapour that leaves, and takes the heat from the can.
5. It shrinks. The gas carries some of the cold out of the machine. The \qty{10}{K} are worth \qty{0.29}{kJ/mol}, and $y$ falls to $(8.43 - 7.82)/(8.43 + 3.42) = 0.051$.
:::

## Exercises

::: answer exr:rgs-z-bottle
(a) \qty{7.8}{kg}. (b) \qty{1.47}{kg}. (c) For methane.
:::

::: solution exr:rgs-z-bottle
(a) An ideal gas would have $n = pV/(RT) = 2.00 \times 10^7 \times 0.050/(8.314 \times 300) = \qty{401}{mol}$. For methane $n = 401/0.828 = \qty{484}{mol}$, and with \qty{16.04}{g/mol} this is \qty{7.8}{kg}.

(b) For helium $n = 401/1.093 = \qty{367}{mol}$, or \qty{1.47}{kg}.

(c) The dealer thinks that every bottle holds \qty{401}{mol}. The bottle of methane holds \qty{484}{mol}, so the buyer gets a fifth more than was paid for. With helium it is the buyer who gets too little.
:::

::: answer exr:rgs-boyle-data
(a) About \qty{334}{K}. (b) $a = \qty{0.149}{Pa.m^6/mol^2}$ and $b = \qty{53.9}{cm^3/mol}$. (c) $-5.8$ and \qty{24.0}{cm^3/mol}.
:::

::: hint exr:rgs-boyle-data
For (b), subtract the two equations. The constant $b$ drops out, and what is left gives $a/R$.
:::

::: solution exr:rgs-boyle-data
(a) Between 300 and \qty{400}{K} the line rises by $9.1 + 4.6 = \qty{13.7}{cm^3/mol}$. It reaches zero after $4.6/13.7 = 0.34$ of the way, at \qty{334}{K}. The real curve is bent, and its zero is at \qty{326}{K}.

(b) The two equations are $-35.7 = b - (a/R)/200$ and $9.1 = b - (a/R)/400$, in \unit{cm^3/mol} and kelvins. The difference is $44.8 = (a/R)(1/200 - 1/400)$, so $a/R = \qty{17900}{K.cm^3/mol}$. This gives $a = 0.0179 \times 8.314 = \qty{0.149}{Pa.m^6/mol^2}$ and $b = 9.1 + 44.8 = \qty{53.9}{cm^3/mol}$.

(c) $53.9 - 17920/300 = \qty{-5.8}{cm^3/mol}$ and $53.9 - 17920/600 = \qty{24.0}{cm^3/mol}$. The measured values are $-4.6$ and \qty{21.1}{cm^3/mol}. Two constants that fit the cold gas come close in the hot gas too. But they are not the constants in the table of @sec:rgs-van-der-waals, which fit the critical point. No single pair fits everything.
:::

::: answer exr:rgs-argon-size
(a) \qty{0.147}{nm}. (b) About \qty{0.36}{nm}, against \qty{0.29}{nm}. (c) \qty{28.7}{cm^3/mol}, which is less than $b$.
:::

::: hint exr:rgs-argon-size
For (b), give each atom a small cube of its own. The side of the cube is about the distance between neighbours.
:::

::: solution exr:rgs-argon-size
(a) $v_0 = b/(4N_\mathrm{A}) = 32.2 \times 10^{-6}/(4 \times 6.022 \times 10^{23}) = \qty{1.34e-29}{m^3}$. So $r = (3v_0/4\pi)^{1/3} = \qty{1.47e-10}{m}$.

(b) One litre has $34.9 \times 6.022 \times 10^{23} = 2.10 \times 10^{25}$ atoms. Each has a cube of \qty{4.76e-29}{m^3}, with the side \qty{0.36}{nm}. The diameter from (a) is \qty{0.29}{nm}. The two are of the same size, so the atoms of the liquid nearly touch.

(c) One mole of the liquid takes $1000/34.9 = \qty{28.7}{cm^3}$. The van der Waals equation forbids any volume below $b = \qty{32.2}{cm^3}$. In the derivation each pair closes off a sphere of its own. In a dense liquid these spheres overlap, and the molecules close off less than $b$. The derivation is right only for a thin gas.
:::

::: answer exr:rgs-methane-bottle
(a) \qty{249}{bar}. (b) 438 and \qty{230}{bar}, so \qty{208}{bar}. (c) The ideal law is \qty{20}{\%} too high, and the van der Waals equation is right to about a bar.
:::

::: solution exr:rgs-methane-bottle
(a) $V_\mathrm{m} = \qty{1.00e-4}{m^3/mol}$ and $p = 8.314 \times 300/10^{-4} = \qty{249}{bar}$.

(b) $RT/(V_\mathrm{m} - b) = 2494/(0.569 \times 10^{-4}) = \qty{438}{bar}$ and $a/V_\mathrm{m}^2 = 0.230/10^{-8} = \qty{230}{bar}$. The difference is \qty{208}{bar}.

(c) The ideal law is $249/208 = 1.20$ times too high. The van der Waals equation hits the measured value. That is partly luck, as the numbers for helium and nitrogen in the text show.
:::

::: answer exr:rgs-size-or-pull
(a) Size. (b) Attraction. (c) Size. (d) Attraction. (e) Both, equally strong.
:::

::: solution exr:rgs-size-or-pull
(a) $Z > 1$ means that the gas takes more room than an ideal gas. The size does that. (b) A liquid is held together by attraction. (c) In a liquid the molecules touch already. The steep part of the isotherm at small volumes comes from $b$. (d) The molecules move apart against their attraction. That costs energy, and it comes from their motion. (e) \qty{326}{K} is the Boyle temperature of nitrogen. Both are at work, and their effects on the pressure cancel.
:::

::: answer exr:rgs-isothermal-work
(a) $W = RT\ln\dfrac{V_2 - b}{V_1 - b} - a\left(\dfrac{1}{V_1} - \dfrac{1}{V_2}\right)$. (b) $\Delta U = a(1/V_1 - 1/V_2)$, $Q = RT\ln[(V_2 - b)/(V_1 - b)]$ and $\Delta S = R\ln[(V_2 - b)/(V_1 - b)]$. (c) $W = \qty{3.97}{kJ}$ and $Q = \qty{7.26}{kJ}$, against \qty{5.93}{kJ} for both in an ideal gas.
:::

::: hint exr:rgs-isothermal-work
The work is the area under the isotherm. For the energy use @eq:rgs-internal, and then the first law.
:::

::: solution exr:rgs-isothermal-work
(a) The work is $\int_{V_1}^{V_2} p\,\mathrm{d}V$. The first term of @eq:rgs-vdw gives $RT\ln[(V_2 - b)/(V_1 - b)]$. The second gives $[a/V]_{V_1}^{V_2} = -a(1/V_1 - 1/V_2)$.

(b) By @eq:rgs-internal, $\Delta U = \int a/V^2\,\mathrm{d}V = a(1/V_1 - 1/V_2)$. The first law gives $Q = \Delta U + W = RT\ln[(V_2 - b)/(V_1 - b)]$. The expansion is slow, so $\Delta S = Q/T$. The entropy knows only about the room for the molecules, and $a$ does not appear in it.

(c) $(V_2 - b)/(V_1 - b) = 957.2/57.2 = 16.7$. So $Q = 8.314 \times 310 \times \ln 16.7 = \qty{7.26}{kJ}$. The energy grows by $0.366 \times (10^4 - 10^3) = \qty{3.29}{kJ}$, and $W = 7.26 - 3.29 = \qty{3.97}{kJ}$. An ideal gas gives $RT\ln 10 = \qty{5.93}{kJ}$, and takes in as much heat. The real gas takes in more heat and gives less work. The rest pulls the molecules apart.
:::

::: answer exr:rgs-latent
(a) About \qty{5.5}{kJ/mol}. (b) It is \qty{15}{\%} too low. (c) \qty{33}{kJ/mol}, too low by a fifth.
:::

::: hint exr:rgs-latent
The latent heat at a fixed pressure is the change of the enthalpy. In the vapour $a/V_\mathrm{g}$ is small, and $p\,\Delta V$ is nearly $RT$.
:::

::: solution exr:rgs-latent
(a) The latent heat pays for the attraction, $a/V_\mathrm{l}$, and for the work $p(V_\mathrm{g} - V_\mathrm{l}) \approx RT$. For argon $0.136/(28.6 \times 10^{-6}) = \qty{4.76}{kJ/mol}$ and $RT = \qty{0.73}{kJ/mol}$, together \qty{5.5}{kJ/mol}.

(b) The measured value is \qty{6.4}{kJ/mol}. Constants from the critical point, where the liquid is thin, give the energy of the cold liquid to \qty{15}{\%}.

(c) For water $0.553/(18.8 \times 10^{-6}) = \qty{29.4}{kJ/mol}$ and $RT = \qty{3.1}{kJ/mol}$, together \qty{33}{kJ/mol} against 40.7. Water needs \qty{8}{kJ/mol} more than the equation knows of. Its molecules do not pull equally in all directions. Each one clings to its neighbours at a few fixed places, and in the cold liquid these bonds are at their best.
:::

::: answer exr:rgs-stretch
(a) $RT\,V_\mathrm{m}^2 - aV_\mathrm{m} + ab = 0$. (c) $T \le \tfrac{27}{32}T_\mathrm{c}$. For water this is \qty{546}{K}, or \qty{273}{°C}.
:::

::: hint exr:rgs-stretch
A quadratic equation has solutions if its discriminant is not negative. For (c), write $a/(Rb)$ with @eq:rgs-critical.
:::

::: solution exr:rgs-stretch
(a) Set $RT/(V_\mathrm{m} - b) = a/V_\mathrm{m}^2$ and multiply out: $RT\,V_\mathrm{m}^2 = aV_\mathrm{m} - ab$.

(b) The discriminant is $a^2 - 4RT\,ab$. It is not negative if $a \ge 4RTb$, so $T \le a/(4Rb)$.

(c) $a/(Rb) = \tfrac{27}{8}T_\mathrm{c}$, so the limit is $\tfrac{27}{32}T_\mathrm{c} = 0.844\,T_\mathrm{c}$. For water it is $0.844 \times 647 = \qty{546}{K}$. Below that the liquid can be stretched. The water in a tall tree is under a tension of ten bars and more, and holds.

(d) On the side of the gas the pressure falls towards zero as the volume grows, but it never goes below it. A gas has nothing to hold it together, so it cannot be pulled.
:::

::: answer exr:rgs-propane
(a) $a = \qty{0.939}{Pa.m^6/mol^2}$ and $b = \qty{90.4}{cm^3/mol}$. (b) $a$ is 4.1 times larger, $b$ 2.1 times. (c) A room is below \qty{370}{K}, and above \qty{191}{K}.
:::

::: solution exr:rgs-propane
(a) By @eq:rgs-ab-critical, $a = 27 \times (8.314 \times 369.9)^2/(64 \times 4.25 \times 10^6) = \qty{0.939}{Pa.m^6/mol^2}$. $b = 8.314 \times 369.9/(8 \times 4.25 \times 10^6) = \qty{9.04e-5}{m^3/mol}$.

(b) $0.939/0.230 = 4.1$ and $90.4/43.1 = 2.1$. The attraction grew by about the square of the size: every part of one molecule pulls on every part of the other. So $T_\mathrm{c}$, which goes with $a/b$, doubles.

(c) A kitchen at \qty{300}{K} is below the critical temperature of propane. A pressure of some \qty{10}{bar} makes it a liquid, and a thin steel bottle holds that. Methane is far above its critical temperature, so it stays a gas at any pressure. As a gas it is cheapest to send it through a pipe.
:::

::: answer exr:rgs-krypton
(a) \qty{2.24}{MPa}. (b) \qty{0.66}{MPa}. (c) No.
:::

::: hint exr:rgs-krypton
Find $T_\mathrm{r}$ first, read $p_\mathrm{r}$ on the curve, and multiply by $p_\mathrm{c}$ of krypton.
:::

::: solution exr:rgs-krypton
(a) $T_\mathrm{r} = 180/209.5 = 0.859$. The curve gives $p_\mathrm{r} = 0.406$, so $p = 0.406 \times 5.525 = \qty{2.24}{MPa}$.

(b) $T_\mathrm{r} = 150/209.5 = 0.716$ and $p_\mathrm{r} = 0.119$, so $p = \qty{0.66}{MPa}$.

(c) Krypton follows argon to better than one per cent, since both are single round atoms. The molecule of ammonia has electric poles and pulls more strongly in some directions than in others. Its liquid holds together better at the same $T_\mathrm{r}$, and its vapour pressure lies lower. Water shows this best: at $T_\mathrm{r} = 0.70$ it has $p_\mathrm{r} = 0.04$ where argon has 0.10.
:::

::: answer exr:rgs-sealed
(a) 0.47. (b) It stays near the middle in the first, falls to the bottom in the second, and rises to the top in the third. (c) Only the first.
:::

::: hint exr:rgs-sealed
The mass in the tube is fixed. Write the mean density as $\varphi\rho_\mathrm{l} + (1-\varphi)\rho_\mathrm{g}$ with the share $\varphi$ of the volume that is liquid.
:::

::: solution exr:rgs-sealed
(a) With the share $\varphi$ of the volume, $468 = 773\varphi + 194(1 - \varphi)$, so $\varphi = 274/579 = 0.47$.

(b) On warming, the liquid gets thinner and the vapour denser. In the tube with the critical density the mean stays about half-way between them up to the end, so the surface stays near the middle. In the tube with less, the vapour reaches the mean density of the tube before the critical temperature. At that moment the last liquid is gone, at the bottom. In the tube with more, the liquid swells until its density has fallen to the mean density. Then it fills the tube, and the surface has reached the top.

(c) Only in the first tube do liquid and vapour become the same while both are there. In the second tube the liquid boils away, and in the third the last bubble is pushed out.
:::

::: answer exr:rgs-flat
(b) By 0.0015 of $p_\mathrm{c}$, or \qty{0.11}{bar}. An ideal gas would need about \qty{8}{bar}. (c) By about \qty{5}{\%}.
:::

::: hint exr:rgs-flat
Put $V_\mathrm{r} = 1 + v$ and bring both terms on one denominator, $(2 + 3v)(1+v)^2$. Everything below $v^3$ cancels.
:::

::: solution exr:rgs-flat
(a) With $T_\mathrm{r} = 1$ and $V_\mathrm{r} = 1 + v$,
$$ p_\mathrm{r} - 1 = \frac{8}{2 + 3v} - \frac{3}{(1+v)^2} - 1 = \frac{8(1+v)^2 - 3(2+3v) - (2+3v)(1+v)^2}{(2+3v)(1+v)^2} . $$
Multiplied out, the numerator is $-3v^3$. The denominator is close to 2, so $p_\mathrm{r} - 1 \approx -\tfrac32v^3$.

(b) With $v = -0.10$, $p_\mathrm{r} - 1 = 1.5 \times 10^{-3}$. This is $0.0015 \times 73.8 = \qty{0.11}{bar}$. An ideal gas at this pressure would need \qty{11}{\%} more pressure, about \qty{8}{bar}. Near its critical point a fluid is some seventy times softer.

(c) From the middle to the bottom the pressure rises by $\rho g h = 468 \times 9.81 \times 0.05 = \qty{230}{Pa}$, or $3.1 \times 10^{-5}$ of $p_\mathrm{c}$. So $v = -(3.1 \times 10^{-5}/1.5)^{1/3} = -0.027$, and at the top it is $+0.027$. The densities differ by about \qty{5}{\%}. Its own weight squeezes this fluid visibly. That is why the finest experiments on critical points are done in orbit.
:::

::: answer exr:rgs-two-readings
(a) $b = \qty{43.0}{cm^3/mol}$ and $a = \qty{0.364}{Pa.m^6/mol^2}$. (b) \qty{28}{°C}. (c) \qty{12}{°C}. The constants depend on how dense the gas is.
:::

::: hint exr:rgs-two-readings
Take the difference of the two values of $a$ at each $b$. It changes its sign between 42 and 44. The place of the zero follows from similar triangles.
:::

::: solution exr:rgs-two-readings
(a) With $b = 42$ the second reading gives $a = 0.3590$ and the third 0.3569. With $b = 44$ they give 0.3688 and 0.3707. The difference goes from $+0.0021$ to $-0.0019$, so it is zero close to the middle, at $b = \qty{43.0}{cm^3/mol}$. There $a = \qty{0.364}{Pa.m^6/mol^2}$.

(b) $T_\mathrm{c} = 8a/(27Rb) = 8 \times 0.364/(27 \times 8.314 \times 43.0\times 10^{-6}) = \qty{301.4}{K}$, or \qty{28}{°C}.

(c) $8 \times 0.403/(27 \times 8.314 \times 50.4 \times 10^{-6}) = \qty{285}{K}$, or \qty{12}{°C}. That is wrong, since Andrews saw a surface up to \qty{30.9}{°C}. The two pairs come from the same isotherm, and one substance has only one $a$ and one $b$ if the equation is exact. The thinner pair wants a larger $b$, as in @lab:rgs-andrews. In a dense gas the closed-off spheres overlap, and $b$ gets smaller.
:::

::: answer exr:rgs-cool-or-warm
(a) \qty{-2.1}{K}, \qty{-10.8}{K}, \qty{+0.63}{K} and \qty{+0.30}{K}. (b) About \qty{310}{K}. (c) No.
:::

::: solution exr:rgs-cool-or-warm
(a) The pressure changes by \qty{-10}{bar}, so $\Delta T = -10\,\mu_\mathrm{JT}$. That is \qty{-2.1}{K} for nitrogen, \qty{-10.8}{K} for carbon dioxide, \qty{+0.63}{K} for helium and \qty{+0.30}{K} for hydrogen.

(b) $\Delta T \approx 349 \times 0.030 = \qty{10}{K}$, so the jet has about \qty{310}{K}. The coefficient changes a little on the way, so only the size of the number counts.

(c) No. The jet would have to be more than \qty{500}{K} hotter. Leaks of hydrogen do sometimes catch fire with no flame in sight, but the cause is a spark from static charge or a shock wave.
:::

::: answer exr:rgs-valve-or-vacuum
(a) About \qty{-50}{K}. (b) About \qty{-31}{K}. (c) In the valve the gas takes in \qty{400}{J} more work than it gives. The measured change is \qty{-31}{K} too.
:::

::: hint exr:rgs-valve-or-vacuum
In (a) $U$ is the same before and after. In (b) it is $U + pV$. On the far side the gas is thin, so its $a/V_\mathrm{m}$ can be left out.
:::

::: solution exr:rgs-valve-or-vacuum
(a) The energy stays, and $a/V_\mathrm{m}$ falls from $0.137/(131.8\times 10^{-6}) = \qty{1040}{J/mol}$ to nearly zero. So $\tfrac52R\,\Delta T = \qty{-1040}{J/mol}$ and $\Delta T = -1040/20.8 = \qty{-50}{K}$.

(b) Now $U + pV$ stays. Before the valve $p_1V_1 = 2.00\times 10^{7} \times 131.8\times 10^{-6} = \qty{2636}{J}$, and after it $p_2V_2 = RT_2$. So
$$ \tfrac52R \times 300 - 1040 + 2636 = \tfrac52RT_2 + RT_2 , $$
which gives $T_2 = (6236 - 1040 + 2636)/29.1 = \qty{269}{K}$, a change of \qty{-31}{K}.

(c) In the valve the gas gets \qty{2636}{J} of work from behind and gives $8.314 \times 269 = \qty{2236}{J}$ ahead. The \qty{400}{J} that are left over warm it. In the empty vessel no work is done at all. The measured \qty{269}{K} agrees, better than so simple an equation deserves at this density.
:::

::: answer exr:rgs-precooling
(a) 0.23. (b) 4.3 moles, against 13.5. (c) A negative share: there is no liquid.
:::

::: solution exr:rgs-precooling
(a) $y = (5.80 - 3.65)/(5.80 + 3.42) = 0.233$.

(b) For one mole of liquid $1/y$ moles pass the valve. That is 4.3 here and $1/0.074 = 13.5$ in @ex:rgs-linde. The compressor has three times less to do, but the machine that cools to \qty{200}{K} needs work too.

(c) Above the inversion temperature the gas at high pressure has more enthalpy than the gas at \qty{1}{bar}. Then the difference on top is negative, and so is $y$. No share of the gas can turn to liquid. This is why hydrogen has to be cooled first.
:::

::: answer exr:rgs-inversion-curve
(c) At $T_\mathrm{r} = 6.75$ and 0.75. The highest point has $p_\mathrm{r} = 9$ at $T_\mathrm{r} = 3$. (d) 852 and \qty{95}{K}, and \qty{306}{bar} at \qty{379}{K}. The measured curve ends at \qty{607}{K} and reaches about \qty{385}{bar} near \qty{280}{K}.
:::

::: hint exr:rgs-inversion-curve
At a fixed pressure $(\partial V/\partial T)_p = -(\partial p/\partial T)_V/(\partial p/\partial V)_T$. For (b), write $s = 1 - b/V_\mathrm{m}$ and express both $T$ and $p$ through $s$.
:::

::: solution exr:rgs-inversion-curve
(a) On the curve $T(\partial V/\partial T)_p = V$. With the hint and the van der Waals equation this is
$$ \frac{RT}{V-b} = V\left[\frac{RT}{(V-b)^2} - \frac{2a}{V^3}\right] , \qquad\text{so}\qquad \frac{RT\,b}{(V-b)^2} = \frac{2a}{V^2} . $$
Multiply by $(V-b)^2/(2a)$ to get $(1 - b/V)^2 = RTb/(2a)$.

(b) With $s = 1 - b/V$, part (a) says $RTb/a = 2s^2$. In reduced units $RTb/a = 8T_\mathrm{r}/27$, so $s = 2\sqrt{T_\mathrm{r}/27}$. The pressure is
$$ p_\mathrm{r} = \frac{27b^2}{a}\left[\frac{RT}{V-b} - \frac{a}{V^2}\right] = 27\left[2s(1-s) - (1-s)^2\right] = 27\,(1-s)(3s-1) = 108s - 81s^2 - 27 . $$
Put in $s$: $108s = 24\sqrt{3T_\mathrm{r}}$ and $81s^2 = 12T_\mathrm{r}$.

(c) $p_\mathrm{r} = 0$ for $s = 1$ and $s = \tfrac13$, which are $T_\mathrm{r} = 27/4$ and $3/4$. Between them the parabola is highest at $s = \tfrac23$, where $p_\mathrm{r} = 27 \times \tfrac13 \times 1 = 9$ and $T_\mathrm{r} = 3$.

(d) The ends lie at $6.75 \times 126.2 = \qty{852}{K}$ and $0.75 \times 126.2 = \qty{95}{K}$, and the top at $9 \times 34.0 = \qty{306}{bar}$ and \qty{379}{K}. The measured curve has the same shape, but it is lower at the hot end and reaches a higher pressure, at a lower temperature. The equation tells the story and misses the numbers.
:::
