---
title: Solutions
---

## Check yourself

::: answer chk:dsp-phase-group
1. $v_\mathrm{g} = \mathrm{d}\omega/\mathrm{d}k = \qty{2.0}{m/s}$ for every $k$. The phase velocity is $v_\mathrm{p} = \omega/k = (\qty{50}{rad/s})/k + \qty{2.0}{m/s}$: $\qty{7.0}{m/s}$ at $k = \qty{10}{rad/m}$ and $\qty{2.5}{m/s}$ at $k = \qty{100}{rad/m}$. Yes: the phase velocity depends on $k$, so the medium has dispersion, although its graph is a straight line. The line does not pass through the origin.
2. The crests move at about $\bar{\omega}/\bar{k} = (\qty{20.3}{rad/s})/(\qty{10.25}{rad/m}) = \qty{1.98}{m/s}$. The envelope moves at $\Delta\omega/\Delta k = (\qty{0.6}{rad/s})/(\qty{0.5}{rad/m}) = \qty{1.20}{m/s}$.
3. Zero. $\qty{45.0}{Hz}$ is the highest frequency of the cord, at $k = \pi/a$, where $v_\mathrm{g} = a\sqrt{\kappa/m}\cos(\pi/2) = 0$. The beads move as a standing wave, and no energy moves along the cord.
:::

::: answer chk:dsp-packets
1. The packet \qty{2}{km} wide. The spreading time $t_\mathrm{s} = w_0^2/(2|\omega''|)$ grows as $w_0^2$, so it is 4 times longer.
2. It does not change. On a uniform string $\omega = vk$, so $\omega'' = 0$, and by @der:dsp-no-dispersion the packet moves at $v$ with its shape.
3. The peak stays in its place, because $v_\mathrm{g} = a\sqrt{\kappa/m}\cos(\pi/2) = 0$. The packet spreads, because $\omega'' = -(a^2/2)\sqrt{\kappa/m}\sin(ka/2) = -(a^2/2)\sqrt{\kappa/m}$ at $k_0 = \pi/a$, which is not zero.
:::

::: answer chk:dsp-stiff-string
1. Short waves. By @eq:dsp-stiff-string, $v_\mathrm{p} = \sqrt{v^2 + \beta k^2}$ grows with $k$. The bending force grows as $k^4$ and the tension force only as $k^2$, so bending adds the most restoring force to short waves.
2. By 4. With $L$ and $f_1$ fixed, $F_\mathrm{T} = \mu(2Lf_1)^2$ and $\mu \propto d^2$, so $F_\mathrm{T} \propto d^2$. Then $B \propto d^4/F_\mathrm{T} \propto d^2$.
3. Partial $n$ has $k_n = n\pi/L$. The ratio of the bending term to the tension term is $\beta k_n^2/v^2 = Bn^2$, so it is 100 times larger for $n = 10$ than for $n = 1$. By @eq:dsp-overtone-ratio the 10th partial is sharp by about $B(n^2 - 1)/2 = 49.5\,B$ of its frequency.
:::

::: answer chk:dsp-water
1. Between. The water is shallow for this wave below $\lambda/21 = \qty{0.48}{m}$ and deep above $\lambda/2 = \qty{5}{m}$. Here $kh = 1.26$ and $\tanh(kh) = 0.85$. The phase velocity is $\qty{3.64}{m/s}$, between the deep value $\qty{3.95}{m/s}$ and the shallow value $\qty{4.43}{m/s}$.
2. A tsunami is so long that the ocean is shallow water for it. Then $v = \sqrt{gh}$ by @eq:dsp-shallow, which does not depend on $k$ or on the period. A swell is in deep water, where $v_\mathrm{p} = g/\omega$ depends on the period.
3. Backward. A wavelength of $\qty{5}{mm}$ is shorter than $\qty{1.71}{cm}$, so these are mostly capillary waves, with $v_\mathrm{g} > v_\mathrm{p}$ ($v_\mathrm{g} = 1.42\,v_\mathrm{p}$ at $\qty{5}{mm}$). The group moves faster than its crests, so the crests appear at the front of the group and move back through it.
:::

::: answer chk:dsp-swell-wake
1. The waves of $\qty{18}{s}$. In deep water $v_\mathrm{g} = gT/(4\pi)$ grows with the period: $\qty{14.05}{m/s}$ for $\qty{18}{s}$ and $\qty{9.37}{m/s}$ for $\qty{12}{s}$. The waves of $\qty{12}{s}$ need 1.5 times as long.
2. Buoy Y, by a factor of 2. By @eq:dsp-swell-ridge the slope is $g/(4\pi D)$, so the distance is in proportion to $1/m$.
3. The angle does not change: the half-angle stays $19.47^\circ$ and the full angle about $39^\circ$. The crests across the track have $\lambda = 2\pi U^2/g$, so their distance grows by a factor of 4.
4. It is the angle between the track and one edge of the wake. The full angle, from edge to edge, is $2 \times 19.47^\circ = 38.9^\circ$, about $39^\circ$.
:::

## Problems

::: answer exr:dsp-crystal-chain
(a) $\qty{3950}{m/s}$. (b) $\qty{5.03e12}{Hz}$. (c) $v_\mathrm{p} = \qty{3560}{m/s}$ and $v_\mathrm{g} = \qty{2.80e3}{m/s}$. (d) $\lambda = 3a = \qty{0.75}{nm}$.
:::

::: solution exr:dsp-crystal-chain
(a) $\sqrt{\kappa/m} = \qty{1.581e13}{rad/s}$, so long waves move at $v = a\sqrt{\kappa/m} = \qty{3950}{m/s}$. This is close to the speed of sound in many solids. (b) The highest angular frequency is $2\sqrt{\kappa/m}$, so the highest frequency is $f = 2\sqrt{\kappa/m}/(2\pi) = \qty{5.03e12}{Hz}$. (c) For $\lambda = 4a$, $ka = \pi/2$. By @eq:dsp-chain-velocities, $v_\mathrm{p} = v\sin(\pi/4)/(\pi/4) = 0.900\,v = \qty{3560}{m/s}$ and $v_\mathrm{g} = v\cos(\pi/4) = 0.707\,v = \qty{2.80e3}{m/s}$. (d) $\cos(ka/2) = 1/2$ gives $ka/2 = \pi/3$, so $k = 2\pi/(3a)$ and $\lambda = 3a = \qty{0.75}{nm}$.
:::

::: answer exr:dsp-power-law
(a) See the solution. (b) All four have the same phase velocity $\omega_1/k_1$. The group velocity is largest for $n = 2$, then $n = 3/2$, $n = 1$ and $n = 1/2$. (c) Only $n = 1$. Deep water has $n = 1/2$, and a string has $n = 1$.
:::

::: solution exr:dsp-power-law
(a) $v_\mathrm{g} = \mathrm{d}\omega/\mathrm{d}k = nCk^{n - 1} = n\,(Ck^n)/k = n\,\omega/k = n\,v_\mathrm{p}$. (b) All four curves pass through $(k_1, \omega_1)$, so the chord from the origin is the same line for all of them, and $v_\mathrm{p} = \omega_1/k_1$. By (a), $v_\mathrm{g} = n\,\omega_1/k_1$, so the steepest tangent at the point belongs to $n = 2$ and the least steep to $n = 1/2$. (c) The packet spreads through $\omega'' = n(n - 1)Ck^{n - 2}$, which is zero for $n = 1$. ($n = 0$ gives the same $\omega$ for all $k$ and no travelling wave.) Deep water, $\omega = \sqrt{g}\,k^{1/2}$, has $n = 1/2$ and $v_\mathrm{g} = v_\mathrm{p}/2$. A string, $\omega = vk$, has $n = 1$. Other examples are short ripples on water, $\omega^2 \propto k^3$ with $n = 3/2$, and a stiff rod with no tension, $\omega \propto k^2$ with $n = 2$.
:::

::: answer exr:dsp-pond-ripples
The spreading time is about $\qty{13}{s}$. The ring doubles its width after about $\qty{22}{s}$, when it has moved about $\qty{4}{m}$. Yes: by then the radius of the ring is about 10 times its width.
:::

::: solution exr:dsp-pond-ripples
With $\lambda = \qty{10}{cm}$, $k_0 = 2\pi/\lambda = \qty{62.8}{rad/m}$ and $\omega = \sqrt{gk_0} = \qty{24.8}{rad/s}$. Follow @ex:dsp-swell-spread: $v_\mathrm{g} = \omega/(2k_0) = \qty{0.198}{m/s}$ and $|\omega''| = \tfrac{1}{4}\sqrt{g}\,k_0^{-3/2} = \qty{1.57e-3}{m^2/s}$, so $t_\mathrm{s} = w_0^2/(2|\omega''|) = \qty{12.7}{s}$. The width doubles at $\sqrt{3}\,t_\mathrm{s} = \qty{22.0}{s}$, and in that time the ring moves $v_\mathrm{g} \times \qty{22.0}{s} = \qty{4.35}{m}$. The band of wave numbers is $k_0 \pm 2/w_0 = k_0 \pm \qty{10}{rad/m}$, narrow enough for the Taylor series of @eq:dsp-taylor. Surface tension changes $\omega^2$ by only about 3 percent at this wavelength.
:::

::: answer exr:dsp-snapshots
(a) $\lambda = \qty{8}{cm}$ and $\qty{40}{cm}$ between nodes; $\bar{k} = \qty{78.5}{rad/m}$ and $\Delta k = \qty{15.7}{rad/m}$. (b) $v_\mathrm{p} = \qty{0.20}{m/s}$ and $v_\mathrm{g} = \qty{0.30}{m/s}$; $\bar{\omega} = \qty{15.7}{rad/s}$ and $\Delta\omega = \qty{4.7}{rad/s}$. (c) Up; $n = 3/2$.
:::

::: solution exr:dsp-snapshots
(a) There are 5 crests from one node to the next, and the nodes are $\qty{40}{cm}$ apart, so the carrier has the wavelength $\qty{8}{cm}$ and $\bar{k} = 2\pi/\qty{0.08}{m} = \qty{78.5}{rad/m}$. In @eq:dsp-two-wave-sum the envelope $\cos(\Delta k\,x/2)$ has its nodes $2\pi/\Delta k$ apart, so $\Delta k = 2\pi/\qty{0.40}{m} = \qty{15.7}{rad/m}$. (b) The crest moves from $\qty{40}{cm}$ to $\qty{42}{cm}$. It cannot have moved $\qty{6}{cm}$ back, because that is more than half a wavelength. So $v_\mathrm{p} = \qty{0.020}{m}/\qty{0.10}{s} = \qty{0.20}{m/s}$. The nodes move from $\qty{20}{cm}$ to $\qty{23}{cm}$, so $v_\mathrm{g} = \qty{0.030}{m}/\qty{0.10}{s} = \qty{0.30}{m/s}$. Then $\bar{\omega} = v_\mathrm{p}\bar{k} = \qty{15.7}{rad/s}$ and $\Delta\omega = v_\mathrm{g}\Delta k = \qty{4.71}{rad/s}$. (c) $v_\mathrm{g} > v_\mathrm{p}$: the tangent is steeper than the chord, so the graph bends up. By @exr:dsp-power-law, $n = v_\mathrm{g}/v_\mathrm{p} = 1.5$.
:::

::: answer exr:dsp-late-packet
(a) and (b) See the hint. (c) $\qty{13.3}{s}$ at $\qty{80}{h}$ and $\qty{10.7}{s}$ at $\qty{100}{h}$, on the curve of @fig:dsp-opening (b) for $\qty{3000}{km}$.
:::

::: hint exr:dsp-late-packet
(a) Near a wave number $k_\ast$, $\phi(k) \approx \phi(k_\ast) + \phi'(k_\ast)(k - k_\ast)$ with $\phi'(k) = x - v_\mathrm{g}(k)\,t$. Where $\phi'$ is not zero, the phase turns through many cycles across the band when $x$ and $t$ are large, and the waves cancel. Only the waves near $\phi'(k) = 0$, that is $v_\mathrm{g}(k) = x/t$, add in step. In words: each wave number has travelled at its own group velocity from the start. (b) On deep water $v_\mathrm{g} = g/(2\omega) = gT/(4\pi)$. Put $v_\mathrm{g} = D/t$. (c) At $\qty{53.4}{h}$ the formula gives $\qty{20.0}{s}$, which checks it.
:::

::: answer exr:dsp-guitar-string
(a) $\mu = \qty{3.86e-4}{kg/m}$, $v = \qty{427}{m/s}$, $F_\mathrm{T} = \qty{70.4}{N}$. (b) $B = 1.3 \times 10^{-5}$. (c) 1.1 cents. The guitar string has about 56 times less inharmonicity than the A4 string of the piano.
:::

::: solution exr:dsp-guitar-string
(a) $\mu = \rho\pi d^2/4 = \qty{7860}{kg/m^3} \times \pi \times (\qty{0.25e-3}{m})^2/4 = \qty{3.86e-4}{kg/m}$. The fundamental has half a wavelength on the string, so $v = 2Lf_1 = 2 \times \qty{0.648}{m} \times \qty{329.6}{Hz} = \qty{427}{m/s}$, and $F_\mathrm{T} = \mu v^2 = \qty{70.4}{N}$. (b) By @eq:dsp-inharmonicity,
$$ B = \frac{\pi^3 Y d^4}{64\,F_\mathrm{T}L^2} = \frac{\pi^3 \times \qty{2.0e11}{Pa} \times (\qty{0.25e-3}{m})^4}{64 \times \qty{70.4}{N} \times (\qty{0.648}{m})^2} = 1.28 \times 10^{-5}. $$
(c) By @eq:dsp-overtone-ratio the 10th partial is sharp by the fraction $B(n^2 - 1)/2 = 6.3 \times 10^{-4}$, which is $865.6 \times B \times 99 = 1.1$ cents. That is too small to hear. The piano string of A4 has $B = 7.2 \times 10^{-4}$, about 56 times more: its wire is almost four times as thick, and $B$ grows as $d^4$.
:::

::: answer exr:dsp-partials-data
(a) The slope is $B$. (b) $B = 1.5 \times 10^{-4}$, the same as the value of the authors. (c) The rounding error of $\qty{0.5}{Hz}$ is a larger fraction of a low frequency.
:::

::: solution exr:dsp-partials-data
(a) Square @eq:dsp-overtone-ratio: $(f_n/(nf_1))^2 = (1 + Bn^2)/(1 + B)$. This is a straight line in $n^2$ with the slope $B/(1 + B) \approx B$, and it passes through 1 at $n = 1$. (b) The last point has $f_{20}/(20f_1) = 2019/1960 = 1.0301$, so $(f_{20}/(20f_1))^2 = 1.0611$ at $n^2 = 400$. The slope from the first point is $(1.0611 - 1)/(400 - 1) = 1.53 \times 10^{-4}$. A least squares line through the point $(1, 1)$ gives the same value to two digits, $B = 1.5 \times 10^{-4}$, which agrees with the $0.00015$ of the authors. (c) Each frequency can be wrong by up to $\qty{0.5}{Hz}$. For the 5th partial, near $\qty{490}{Hz}$, that is a fraction $1.0 \times 10^{-3}$ of the frequency and $2 \times 10^{-3}$ in its square, while the effect of $B$ there is only $24B = 3.7 \times 10^{-3}$. At the 20th partial the rounding gives $5 \times 10^{-4}$ in the square, against an effect of $0.061$.
:::

::: answer exr:dsp-finite-depth-group
(a) See the solution. (b) $\sinh(2kh)$ grows much faster than $2kh$ for large $kh$, and equals $2kh$ for small $kh$. (c) $v_\mathrm{g}/v_\mathrm{p} = 0.78$.
:::

::: solution exr:dsp-finite-depth-group
(a) Take the derivative of $\omega^2 = gk\tanh(kh)$ with respect to $k$:
$$ 2\omega\,\frac{\mathrm{d}\omega}{\mathrm{d}k} = g\tanh(kh) + \frac{gkh}{\cosh^2(kh)}. $$
Divide by $2\omega$ and take out the factor $g\tanh(kh)/\omega = \omega/k = v_\mathrm{p}$:
$$ v_\mathrm{g} = \frac{v_\mathrm{p}}{2}\left(1 + \frac{kh}{\sinh(kh)\cosh(kh)}\right) = \frac{v_\mathrm{p}}{2}\left(1 + \frac{2kh}{\sinh(2kh)}\right), $$
with $2\sinh x\cosh x = \sinh 2x$. (b) For $kh \gg 1$, $\sinh(2kh) \approx e^{2kh}/2$, which is much larger than $2kh$, so the bracket is 1 and $v_\mathrm{g} = v_\mathrm{p}/2$, as in @eq:dsp-gravity-group. For $kh \ll 1$, $\sinh(2kh) \approx 2kh$, so the bracket is 2 and $v_\mathrm{g} = v_\mathrm{p}$, as in @eq:dsp-shallow. (c) At $kh = 1$, $\sinh 2 = 3.627$, so $v_\mathrm{g}/v_\mathrm{p} = (1 + 2/3.627)/2 = 0.78$.
:::

::: answer exr:dsp-tsunami-shelf
(a) $\qty{4.21}{h} + \qty{1.77}{h} = \qty{5.98}{h}$, about 6 hours. (b) $\qty{238}{km}$ over the ocean and $\qty{37.6}{km}$ over the shelf; yes, $kh = 0.017$. (c) The wavelength shrinks by $\sqrt{40} = 6.3$.
:::

::: solution exr:dsp-tsunami-shelf
(a) Over the ocean $v = \sqrt{gh} = \qty{198}{m/s}$, so the time is $\qty{3.0e6}{m}/\qty{198}{m/s} = \qty{1.51e4}{s} = \qty{4.21}{h}$. Over the shelf $v = \sqrt{\qty{9.81}{m/s^2} \times \qty{100}{m}} = \qty{31.3}{m/s}$, so the time is $\qty{2.0e5}{m}/\qty{31.3}{m/s} = \qty{6.39e3}{s} = \qty{1.77}{h}$. The total is $\qty{5.98}{h}$. The last $\qty{200}{km}$ take 30 percent of the time. (b) With $T = \qty{1200}{s}$, $\lambda = vT = \qty{238}{km}$ over the ocean and $\qty{37.6}{km}$ over the shelf. On the shelf $kh = 2\pi \times \qty{100}{m}/\qty{37.6}{km} = 0.017$, so it is still a wave in shallow water. (c) The water at the edge of the shelf moves up and down at one rate, so the crests arrive at and leave the edge at the same rate: the frequency cannot change. Then $\lambda = vT$ shrinks in proportion to $v$, by $\sqrt{4000/100} = 6.3$.
:::

::: answer exr:dsp-octave-stretch
About 11 cents (10.6 cents).
:::

::: hint exr:dsp-octave-stretch
Each octave is wider than 2 by the sharpness of the second partial of its lower note, $865.6 \times 3B$ cents for small $B$. Find $B$ for C4, C5 and C6 (0, 12 and 24 semitones above C4) from the rule of Young, and add the three stretches. You should find about 0.9, 2.5 and 7.2 cents.
:::

::: answer exr:dsp-swell-sixteen
(a) $v_\mathrm{p} = \qty{25.0}{m/s}$, $v_\mathrm{g} = \qty{12.49}{m/s}$, $\lambda = \qty{400}{m}$. (b) $\qty{111}{h}$, or 4.63 days.
:::

::: solution exr:dsp-swell-sixteen
(a) By @eq:dsp-swell-vg, $v_\mathrm{p} = gT/(2\pi) = \const{g} \times \qty{16}{s}/(2\pi) = \qty{24.98}{m/s}$ and $v_\mathrm{g} = v_\mathrm{p}/2 = \qty{12.49}{m/s}$. The wavelength is $\lambda = v_\mathrm{p}T = gT^2/(2\pi) = \qty{400}{m}$. (b) The energy travels at $v_\mathrm{g}$, so by @eq:dsp-swell-arrival $t = D/v_\mathrm{g} = \qty{5.0e6}{m}/(\qty{12.49}{m/s}) = \qty{4.00e5}{s} = \qty{111}{h}$, which is 4.63 days. The crests move twice as fast, but the swell as a whole arrives with its energy.
:::

::: answer exr:dsp-two-buoys
(a) A: $\qty{0.016}{Hz}$ per day, $D_\mathrm{A} = \qty{4.2e3}{km}$. B: $\qty{0.008}{Hz}$ per day, $D_\mathrm{B} = \qty{8.4e3}{km}$. (b) Day 0.5, 12:00 UTC on 1 March, for both: one storm. (c) Day 6.75.
:::

::: solution exr:dsp-two-buoys
(a) For A, $\dot{f}_\mathrm{A} = (\qty{0.080}{Hz} - \qty{0.040}{Hz})/(2.5\ \text{days}) = \qty{0.016}{Hz}$ per day $= \qty{1.85e-7}{Hz/s}$. By @eq:dsp-swell-ridge, $D_\mathrm{A} = g/(4\pi \dot{f}_\mathrm{A}) = \qty{4.22e6}{m}$. For B, $\dot{f}_\mathrm{B} = \qty{0.040}{Hz}/(5.0\ \text{days}) = \qty{0.008}{Hz}$ per day, half the slope, so $D_\mathrm{B} = 2D_\mathrm{A} = \qty{8.43e6}{m}$. (b) Line A reaches $f = 0$ at $3.0 - 0.040/0.016 = 0.5$ days. Line B reaches it at $5.5 - 0.040/0.008 = 0.5$ days. Both lines start from the same time, 12:00 UTC on 1 March, so the two buoys most likely saw the same storm. (c) By @eq:dsp-swell-arrival the travel time is in proportion to $D$. At A the swell of $\qty{20}{s}$ ($f = \qty{0.05}{Hz}$) took $3.625 - 0.5 = 3.125$ days. B is twice as far, so there it takes $6.25$ days and arrives on day 6.75. Check on line B: $0.5 + 0.05/0.008 = 6.75$.
:::

::: answer exr:dsp-buoy-data
(a) $D = \qty{9.99e3}{km}$, about $\qty{10000}{km}$. (b) About 18:45 UTC on 19 November 2024. (c) $D = \qty{10630}{km}$, 6 percent more: the choice of the window is the main uncertainty.
:::

::: solution exr:dsp-buoy-data
(a) The slope is $\dot{f} = (\qty{0.0656}{Hz} - \qty{0.0521}{Hz})/(2\ \text{days}) = \qty{0.00675}{Hz}$ per day $= \qty{7.81e-8}{Hz/s}$. By @eq:dsp-swell-ridge, $D = g/(4\pi \dot{f}) = \const{g}/(4\pi \times \qty{7.81e-8}{Hz/s}) = \qty{9.99e6}{m}$. (b) The line reaches $f = 0$ at $0.0521/0.00675 = 7.72$ days before 12:00 UTC on 27 November, which is about 18:45 UTC on 19 November. (c) With the ridge of @sec:dsp-swell-buoy and the window from $\qty{30}{h}$ to $\qty{108}{h}$, the fit gives $D = \qty{10630}{km}$, 6 percent more than the fit of @ex:dsp-swell-buoy. The early points, near $t = \qty{30}{h}$, lie before the swell stands out from the background, and the late points lie where it fades. Each choice of window gives a slightly different slope, and the spread of these fits, about $\qty{700}{km}$, is a fairer uncertainty than the $\qty{200}{km}$ of one fit.
:::

::: answer exr:dsp-wake-photo
(a) $\qty{3.53}{m/s}$, about $\qty{12.7}{km/h}$. (b) In deep water the angle is the same for every speed. (c) $\qty{64}{m}$; the brightest crests lie in a wedge narrower than $39^\circ$.
:::

::: hint exr:dsp-wake-photo
(a) The crests across the track keep pace with the boat, so $v_\mathrm{p} = U$ and $\lambda = 2\pi U^2/g$ (@eq:dsp-kelvin-pace with $\theta = 0$). Solve for $U$. (b) Look for $U$ in @eq:dsp-kelvin-angle. (c) The distance grows as $U^2$. Compare $U$ with $\sqrt{gL}$ for $L = \qty{5}{m}$, before and after: Rabaud and Moisy found the narrow wakes when $U/\sqrt{gL}$ is more than about $0.5$.
:::

::: answer exr:dsp-tray-depth
(a) $0.9955$. (b) $\lambda = \qty{5.15}{cm}$. (c) $\qty{5.7}{Hz}$; below about $\qty{6}{Hz}$.
:::

::: solution exr:dsp-tray-depth
(a) $kh = 2\pi h/\lambda = 2\pi \times 1.5/3.09 = 3.05$, and $\tanh 3.05 = 0.9955$. By @eq:dsp-water, $\omega$ changes by the factor $\sqrt{0.9955} = 0.9978$, about 0.2 percent. (b) $\tanh(kh) = 0.95$ at $kh = 1.832$, so $k = 1.832/\qty{0.015}{m} = \qty{122.1}{rad/m}$ and $\lambda = 2\pi/k = \qty{5.15}{cm}$. (c) $gk = \qty{1198}{s^{-2}}$ and $\gamma_\mathrm{s}k^3/\rho = \qty{0.0728}{N/m} \times (\qty{122.1}{rad/m})^3/\qty{998}{kg/m^3} = \qty{133}{s^{-2}}$. So $\omega^2 = 0.95 \times \qty{1331}{s^{-2}} = \qty{1264}{s^{-2}}$, $\omega = \qty{35.6}{rad/s}$ and $f = \omega/(2\pi) = \qty{5.7}{Hz}$. Below about $\qty{6}{Hz}$ the water of the lab is no longer deep for the ripples, and the lab must use the full relation with $\tanh(kh)$.
:::

::: answer exr:dsp-ripple-strobe
(a) In one frame each crest moves one wavelength. (b) $\qty{0.84}{cm/s}$, away from the tip. (c) $\qty{0.88}{cm/s}$, toward the tip.
:::

::: solution exr:dsp-ripple-strobe
(a) The time between two frames is one thirtieth of a second, one period of the tone. In one period each crest moves one wavelength, to the place of the next crest. So each frame shows the same pattern, and the ripples look still. (b) Between two frames the tone goes through $31/30$ periods, so each crest moves $\lambda + \lambda/30$. The eye follows the nearest crest, which seems to move only $\lambda/30$ in each frame, away from the tip. In one second, 30 frames, it seems to move $\lambda = \qty{0.84}{cm}$: the crests seem to move outward at $\qty{0.84}{cm/s}$. The true speed is $f\lambda = \qty{0.26}{m/s}$, 31 times larger. (c) Now each crest moves $\lambda - \lambda/30$ between frames, so the nearest crest seems to move $\lambda/30$ back in each frame. The crests seem to move toward the tip at $\qty{0.88}{cm/s}$.
:::

::: answer exr:dsp-ripple-soap
(a) $\gamma_\mathrm{s} = \qty{0.0303}{N/m}$, 42 percent of the value for clean water. (b) $\lambda_\mathrm{c} = \qty{1.11}{cm}$ and $v_\mathrm{min} = \qty{0.186}{m/s}$, against $\qty{1.76}{cm}$ and $\qty{0.227}{m/s}$. (c) The error of $\gamma_\mathrm{s}$ is about 7 percent at $\qty{30}{Hz}$ and about 13 percent at $\qty{8}{Hz}$.
:::

::: solution exr:dsp-ripple-soap
(a) $k = 2\pi/\qty{0.0066}{m} = \qty{952}{rad/m}$ and $\omega = 2\pi \times \qty{30}{Hz} = \qty{188.5}{rad/s}$, so $\omega^2/k = \qty{37.32}{m/s^2}$. By @eq:dsp-lab-line, $\gamma_\mathrm{s}/\rho = (\omega^2/k - g)/k^2 = (\qty{37.32}{m/s^2} - \qty{9.81}{m/s^2})/(\qty{952}{rad/m})^2 = \qty{3.04e-5}{m^3/s^2}$, and $\gamma_\mathrm{s} = \qty{998}{kg/m^3} \times \qty{3.04e-5}{m^3/s^2} = \qty{0.0303}{N/m}$. This is 42 percent of the $\qty{0.0722}{N/m}$ of the lab. (b) By @eq:dsp-crossover, $\lambda_\mathrm{c} = 2\pi\sqrt{\gamma_\mathrm{s}/(\rho g)} = \qty{1.11}{cm}$, and by @eq:dsp-min-speed, $v_\mathrm{min} = (4g\gamma_\mathrm{s}/\rho)^{1/4} = \qty{0.186}{m/s}$. The slowest ripples are shorter and slower than the $\qty{1.76}{cm}$ and $\qty{0.227}{m/s}$ of the lab. (c) Write $y = \omega^2/k$, which is in proportion to $\lambda$ at a fixed $f$. Then $\gamma_\mathrm{s} = \rho(y - g)/k^2$, and an error $\delta$ in $\lambda$ gives the error $\left(y/(y - g) + 2\right)\delta$ in $\gamma_\mathrm{s}$. At $\qty{30}{Hz}$, $y/(y - g) = 37.3/27.5 = 1.36$, so the error is $3.4 \times 2 = 7$ percent. At $\qty{8}{Hz}$ in clean water, $y = \qty{12.43}{m/s^2}$ and $y/(y - g) = 12.43/2.62 = 4.7$, so the error is $6.7 \times 2 = 13$ percent. At low frequencies gravity sets most of the speed, and the small part that comes from surface tension is hard to measure.
:::
