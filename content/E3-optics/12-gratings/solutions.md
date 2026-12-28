---
title: Solutions
---

## Check yourself

::: answer chk:grt-ready
1. Zero. The four phasors form a closed square, so the head of the last one meets the tail of the first.
2. $\sin\theta = \lambda/a = 589/2000 = 0.2945$, so $\theta = 17.13^\circ$.
3. When the top of one peak falls on the first zero of the other, or further away.
4. The first zero lies $1/(Nd)$ from the order, which sits at $f_x = m/d$.
5. The two lines give the same peaks. The etalon cannot tell them apart.
:::

::: answer chk:grt-equation
1. Here $d = \qty{1000}{nm}$, so $\sin\theta_m = 0.45m$. The orders leave at $0^\circ$, $\pm 26.74^\circ$ and $\pm 64.16^\circ$. The third order would need $\sin\theta = 1.35$, so it does not exist.
2. Five zeros and four weak tops, since $N - 1 = 5$ and $N - 2 = 4$.
3. The order 0 has $\sin\theta_0 = \sin\theta_\mathrm{i}$. A transmission grating lets it go on at $20^\circ$, in the direction of the incoming beam. A reflection grating sends it into the mirror direction, $20^\circ$ on the other side of the normal.
4. By @eq:grt-order-share the share is zero where $m/3$ is a whole number. So the orders $\pm 3$, $\pm 6$, and so on, are missing.
:::

::: answer chk:grt-resolving
1. Here $d = \qty{833.3}{nm}$, $\sin\theta_1 = 0.600$ and $\cos\theta_1 = 0.800$. By @eq:grt-dispersion, $\mathrm{d}\theta/\mathrm{d}\lambda = 1/(833.3 \times 0.800)$ rad/nm $= \qty{1.50e-3}{rad/nm}$, or $0.0859^\circ$ per nanometre.
2. The beam lights $N = 5.0 \times 300 = 1500$ lines. By @eq:grt-resolving, $\mathcal{R} = 1500$ in the first order and 4500 in the third.
3. By @eq:grt-fsr, $\Delta\lambda_\mathrm{FSR} = \qty{600}{nm}/2 = \qty{300}{nm}$.
4. The product $2d\sin\theta_\mathrm{B} = \qty{1000}{nm}$ is fixed by the facets. By @eq:grt-blaze, the second order has $\lambda_\mathrm{B} = \qty{1000}{nm}/2 = \qty{500}{nm}$.
:::

::: answer chk:grt-cd-dvd
1. Here $\lambda/d = 532/1600 = 0.3325$. The orders leave at $0^\circ$, $\pm 19.42^\circ$, $\pm 41.68^\circ$ and $\pm 85.95^\circ$. The third order grazes the disc and is hard to see.
2. At the flat face of the plastic, Snell's law keeps $n\sin\theta$. So the angle in air is the one that the grating equation gives in air, whatever the plastic.
3. Here $\tan\theta_1 = \tan 61.30^\circ = 1.827$, so $X = \qty{80}{mm} \times 1.827 = \qty{146}{mm}$. The spots lie \qty{292}{mm} apart, still on the card but close to its ends.
4. $\sin\theta = 530/740 = 0.716$, so $\theta = 45.74^\circ$.
:::

## The grating equation

::: answer exr:grt-wall
(a) $d = \qty{2.00}{\micro m}$, 500 lines per millimetre. (b) The second spots give $d = \qty{2.00}{\micro m}$ too. (c) At $\pm\qty{1.99}{m}$, off the wall if it is narrower. There is no fourth order.
:::

::: solution exr:grt-wall
(a) The first spot gives $\tan\theta_1 = 414/1500 = 0.276$, so $\theta_1 = 15.43^\circ$ and $\sin\theta_1 = 0.2660$. By @eq:grt-equation with $\theta_\mathrm{i} = 0$, $d = \lambda/\sin\theta_1 = \qty{532}{nm}/0.2660 = \qty{2000}{nm}$. That is 500 lines per millimetre.

(b) The second spot gives $\tan\theta_2 = 943/1500 = 0.629$, so $\theta_2 = 32.16^\circ$ and $\sin\theta_2 = 0.532$. Then $d = 2\lambda/\sin\theta_2 = \qty{2000}{nm}$, the same within the reading of the spots.

(c) The third order has $\sin\theta_3 = 3 \times 532/2000 = 0.798$, so $\theta_3 = 52.94^\circ$. Its spots land at $1.50\,\mathrm{m} \times \tan 52.94^\circ = \qty{1.99}{m}$ from the straight beam. The fourth order would need $\sin\theta_4 = 1.064$, so it does not exist.
:::

::: answer exr:grt-oblique
(a) The order 0 at $40^\circ$, the order $-1$ at $0.25^\circ$ and the order $-2$ at $-39.35^\circ$. (b) $39.67^\circ$. (c) $18.61^\circ$.
:::

::: solution exr:grt-oblique
(a) Here $d = \qty{833.3}{nm}$ and $\lambda/d = 0.6384$. By @eq:grt-equation, $\sin\theta_m = \sin 40^\circ + 0.6384m = 0.6428 + 0.6384m$. The order 0 has $\sin\theta_0 = 0.6428$ and leaves at $40^\circ$. The order $-1$ has $\sin\theta_{-1} = 0.0044$ and leaves at $0.25^\circ$. The order $-2$ has $\sin\theta_{-2} = -0.634$ and leaves at $-39.35^\circ$. The order 1 would need $\sin\theta = 1.281$ and the order $-3$ would need $-1.272$, so neither exists.

(b) The order $-1$ leaves along the normal when $\sin\theta_{-1} = 0$. Then $\sin\theta_\mathrm{i} = \lambda/d = 0.6384$, so $\theta_\mathrm{i} = 39.67^\circ$.

(c) By @eq:grt-littrow with $|m| = 1$, $\sin\theta_\mathrm{L} = \lambda/(2d) = 0.3192$, so $\theta_\mathrm{L} = 18.61^\circ$. As a check, $\sin\theta_{-1} = 0.3192 - 0.6384 = -0.3192$, so the order $-1$ leaves at $-18.61^\circ$, straight back.
:::

::: answer exr:grt-missing
(a) The orders $\pm 3$, $\pm 6$, and so on. (b) 0.684 and 0.171. (c) Five zeros and four weak tops. (d) Five orders: 0, $\pm 1$ and $\pm 2$.
:::

::: solution exr:grt-missing
(a) By @eq:grt-order-share with $a/d = 1/3$, the share is $[\sin(\pi m/3)/(\pi m/3)]^2$. It is zero where $m/3$ is a whole number, other than 0. So the orders $\pm 3$, $\pm 6$, and so on, are missing.

(b) For $m = 1$ the share is $(0.8660/1.0472)^2 = 0.684$. For $m = 2$ it is $(0.8660/2.0944)^2 = 0.171$.

(c) Six slits give $N - 1 = 5$ zeros and $N - 2 = 4$ weak tops between two principal maxima.

(d) Here $\lambda/d = 532/1500 = 0.355$. The order 2 has $\sin\theta = 0.709$ and exists. The order 3 would need $\sin\theta = 1.064$, and it is missing anyway. So five orders leave the grating: 0, $\pm 1$ and $\pm 2$.
:::

::: answer exr:grt-peak-shape
(b) $\psi = 5.57/N$ from one half to the other, and $0.886\lambda/(Nd)$ in $\sin\theta$. (c) The full width at half height is 0.886 times the half width to the first zero.
:::

::: solution exr:grt-peak-shape
(a) With $\phi = 2\pi m + \psi$, the numerator is $\sin(N\pi m + N\psi/2) = \pm\sin(N\psi/2)$. The denominator is $N\sin(\pi m + \psi/2) = \pm N\sin(\psi/2)$. For small $\psi$, $\sin(\psi/2) \approx \psi/2$. So the factor becomes $[\sin(N\psi/2)/(N\psi/2)]^2$. This is the pattern of one slit, with $N\psi/2$ in the place of $\beta$.

(b) The factor falls to one half at $N\psi/2 = \pm 1.392$, so at $\psi = \pm 2.783/N$. The full width is $5.57/N$ in $\psi$. By @eq:grt-phase-step, $\psi = 2\pi d\,\delta(\sin\theta)/\lambda$. So the full width in $\sin\theta$ is $5.57\lambda/(2\pi Nd) = 0.886\lambda/(Nd)$.

(c) The first zero lies at $N\psi/2 = \pi$, which is $\lambda/(Nd)$ from the top in $\sin\theta$. The full width at half height is 0.886 times this. So the two measures of width differ by about a tenth, and either one gives the resolving power of @eq:grt-resolving to that accuracy.
:::

::: hint exr:grt-peak-shape
In (a), use $\sin(x + \pi k) = \pm\sin x$ for a whole number $k$, in the numerator and in the denominator.
:::

## Dispersion and resolving power

::: answer exr:grt-dispersion-camera
(a) \qty{1.50e-3}{rad/nm}, or $0.0859^\circ$ per nanometre. (b) \qty{75}{\micro m} per nanometre. (c) \qty{0.067}{nm}.
:::

::: solution exr:grt-dispersion-camera
(a) Here $d = \qty{833.3}{nm}$, $\sin\theta_1 = 500/833.3 = 0.600$ and $\cos\theta_1 = 0.800$. By @eq:grt-dispersion, $\mathrm{d}\theta/\mathrm{d}\lambda = 1/(833.3 \times 0.800)$ rad/nm $= \qty{1.50e-3}{rad/nm}$. That is $0.0859^\circ$ per nanometre.

(b) A lens of focal length $f$ puts the direction $\theta$ at the distance $f\theta$ from its axis, for small changes. So one nanometre covers $\qty{50}{mm} \times 1.50 \times 10^{-3} = \qty{0.075}{mm}$, or \qty{75}{\micro m}.

(c) One pixel covers $\qty{5.0}{\micro m}/(\qty{75}{\micro m/nm}) = \qty{0.067}{nm}$.
:::

::: answer exr:grt-deuterium
(a) About 3670. (b) Only the first order exists, and \qty{3.1}{mm} must be lit. (c) The third order exists, and \qty{4.1}{mm} must be lit.
:::

::: solution exr:grt-deuterium
(a) By @eq:grt-resolving, $\mathcal{R} = \lambda/\delta\lambda = 656.28/0.179 = 3666$.

(b) Here $d = \qty{833.3}{nm}$ and $\lambda/d = 0.7875$. The first order has $\sin\theta_1 = 0.7875$ and exists. The second would need $\sin\theta_2 = 1.575$. In the first order, $N \ge 3666$ lines must be lit, which is $3666 \times \qty{833.3}{nm} = \qty{3.05}{mm}$.

(c) Here $d = \qty{3333}{nm}$, and the third order has $\sin\theta_3 = 3 \times 656.28/3333 = 0.591$, so it exists. In it, $N \ge 3666/3 = 1222$ lines, which is $1222 \times \qty{3.333}{\micro m} = \qty{4.07}{mm}$. The coarse grating needs fewer lines but a wider beam. With the light square on, $W = Nd = \mathcal{R}\lambda/\sin\theta_m$, so the order that leaves at the larger angle needs the narrower beam.
:::

::: answer exr:grt-echelle
(a) The order 38, with $\lambda_\mathrm{B} = \qty{595.7}{nm}$. (b) \qty{15.7}{nm}. (c) $\mathcal{R} = 150\,100$, and the smallest step is about \qty{0.004}{nm}.
:::

::: solution exr:grt-echelle
(a) Here $d = \qty{1}{mm}/79 = \qty{12.66}{\micro m}$. By @eq:grt-blaze, $m\lambda_\mathrm{B} = 2d\sin\theta_\mathrm{B} = 2 \times \qty{12658}{nm} \times 0.8942 = \qty{22638}{nm}$. Then $m = 22\,638/589 = 38.4$, so the nearest order is 38. Its blaze wavelength is $22\,638/38 = \qty{595.7}{nm}$.

(b) By @eq:grt-fsr, $\Delta\lambda_\mathrm{FSR} = \qty{595.7}{nm}/38 = \qty{15.7}{nm}$.

(c) The light falls on $N = 50 \times 79 = 3950$ lines. By @eq:grt-resolving, $\mathcal{R} = 38 \times 3950 = 150\,100$. Near \qty{589}{nm} the smallest step is $589/150\,100 = \qty{0.0039}{nm}$.

(d) The free spectral range is only \qty{15.7}{nm}. So the orders 37, 38, 39 and their neighbours all send light into the same directions. A second grating or a prism spreads the light at right angles to the first. It moves each order sideways by a different amount, and the orders lie one above the other on the sensor.
:::

::: answer exr:grt-etalon-grating
(b) $\mathcal{R} \ge 16\,970$, about the order of the etalon, $16\,978$. (c) \qty{14.1}{mm}.
:::

::: solution exr:grt-etalon-grating
(a) The etalon shows the same peaks for two lines one free spectral range apart. So a line could belong to any one of its orders. The grating must split lines \qty{0.0347}{nm} apart to tell which order is meant.

(b) By @eq:grt-resolving, $\mathcal{R} \ge 589/0.0347 = 16\,970$. The free spectral range of the etalon is $\lambda/m$, with $m = 16\,978$ its order, as for a grating in @eq:grt-fsr. So the grating must have a resolving power at least as large as the order of the etalon.

(c) In the first order $N \ge 16\,978$ lines, which is $16\,978 \times \qty{833.3}{nm} = \qty{14.1}{mm}$.
:::

::: hint exr:grt-etalon-grating
In (b), use @eq:fpi-fsr to write the free spectral range of the etalon as $\lambda$ divided by its order.
:::

::: answer exr:grt-blaze-range
(c) $\lambda = 0.693\lambda_\mathrm{B}$ and $\lambda = 1.795\lambda_\mathrm{B}$.
:::

::: solution exr:grt-blaze-range
(a) The field repeats with the period $d$, so it is a sum of the orders $e^{i2\pi mx/d}$. The amplitude of the order $m$ is the average of the field times $e^{-i2\pi mx/d}$ over one period:
$$ c_m = \frac{1}{d}\int_0^d e^{i2\pi(\alpha - m)x/d}\,\mathrm{d}x = e^{i\pi(\alpha - m)}\,\frac{\sin(\pi(\alpha - m))}{\pi(\alpha - m)} . $$
The share of the light is $\eta_m = |c_m|^2$, which is the formula given. The shares of all the orders add up to 1.

(b) At $\lambda = \lambda_\mathrm{B}$, $\alpha = 1$. Then $\eta_1 = 1$, since $\sin u/u$ goes to 1 as $u$ goes to 0. For every other order $\pi(m - 1)$ is a nonzero multiple of $\pi$, so $\eta_m = 0$.

(c) The share $\eta_1 = 1/2$ where $\sin u/u = 1/\sqrt{2}$, with $u = \pi(1 - \alpha)$. That happens at $u = \pm 1.392$, so $1 - \alpha = \pm 0.443$ and $\alpha = 0.557$ or $1.443$. Since $\lambda = \lambda_\mathrm{B}/\alpha$, the two wavelengths are $1.795\lambda_\mathrm{B}$ and $0.693\lambda_\mathrm{B}$.
:::

::: hint exr:grt-blaze-range
In (a), find the amplitude of each order as the average over one period of the field times $e^{-i2\pi mx/d}$. In (c), use the value $u = 1.392$ from @exr:grt-peak-shape.
:::

## Tracks as gratings

::: answer exr:grt-cd-spots
(a) \qty{66.7}{mm} and \qty{209}{mm}. (b) Yes. (c) Only the first spots, \qty{133}{mm} apart.
:::

::: solution exr:grt-cd-spots
(a) Here $\lambda/d = 650/1600 = 0.406$. The first order has $\theta_1 = 23.97^\circ$ and $\tan\theta_1 = 0.4446$. So $X = \qty{75}{mm} \times 0.4446 = \qty{33.3}{mm}$, and the first spots lie \qty{66.7}{mm} apart. The second order has $\sin\theta_2 = 0.8125$, $\theta_2 = 54.34^\circ$ and $\tan\theta_2 = 1.394$. So $X = \qty{104.5}{mm}$, and the second spots lie \qty{209}{mm} apart.

(b) The hole is in the middle, so each spot must lie within \qty{148.5}{mm} of it. All four spots fit.

(c) At \qty{150}{mm} every distance doubles. The first spots lie \qty{133}{mm} apart and fit. The second spots would lie \qty{418}{mm} apart, beyond the ends of the card.
:::

::: answer exr:grt-bluray
(b) $\theta_\mathrm{i} \ge 15.4^\circ$. (c) \qty{640}{nm}.
:::

::: solution exr:grt-bluray
(a) With the light square on, $\sin\theta_{\pm 1} = \pm\lambda/d = \pm 405/320 = \pm 1.266$. No angle has a sine above 1, so no first order leaves.

(b) By @eq:grt-equation, $\sin\theta_{-1} = \sin\theta_\mathrm{i} - 1.266$. This must be at least $-1$, so $\sin\theta_\mathrm{i} \ge 0.266$ and $\theta_\mathrm{i} \ge 15.4^\circ$.

(c) Both sines lie between $-1$ and 1, so $|\sin\theta_m - \sin\theta_\mathrm{i}| \le 2$. A first order needs $\lambda/d \le 2$, which gives $\lambda \le 2 \times \qty{320}{nm} = \qty{640}{nm}$.

(d) A first order exists only when $\sin\theta_\mathrm{i}$ and $\sin\theta_{-1}$ have opposite signs and add up to more than $\lambda/d$ in size, which is 1.266 for \qty{405}{nm}. So the light must come in at a slant and leave at a slant on the side of the lamp. The eye must then look from near the direction of the lamp. In the Littrow arrangement, for example, \qty{450}{nm} goes straight back at $44.7^\circ$.
:::

::: answer exr:grt-disc-colour
(a) At $25^\circ$, \qty{676}{nm}. At $40^\circ$, \qty{514}{nm}. At $60^\circ$, \qty{693}{nm} and \qty{462}{nm}. (b) Red, green and purple. (c) Blue, \qty{476}{nm}.
:::

::: solution exr:grt-disc-colour
(a) With the lamp above, $\lambda = d\sin\theta/m$ with $d = \qty{1600}{nm}$. At $25^\circ$, $d\sin\theta = \qty{676}{nm}$. The first order gives \qty{676}{nm}, and the second gives \qty{338}{nm}, in the ultraviolet. At $40^\circ$, $d\sin\theta = \qty{1028}{nm}$. The first order is in the infrared, the second gives \qty{514}{nm}, and the third gives \qty{343}{nm}. At $60^\circ$, $d\sin\theta = \qty{1386}{nm}$. The second order gives \qty{693}{nm} and the third gives \qty{462}{nm}.

(b) The eye sees red at $25^\circ$ and green at $40^\circ$. At $60^\circ$ it sees red and blue together, which looks purple.

(c) The DVD has $d = \qty{740}{nm}$, so the first order gives $740 \times \sin 40^\circ = \qty{476}{nm}$. The eye sees blue.
:::

::: answer exr:grt-green-pitch
(a) The spots lie \qty{155}{mm} apart, and $d = \qty{741}{nm} \pm \qty{7}{nm}$. (b) \qty{141}{mm}. (c) $\pm\qty{4}{nm}$. The distance $L$ is now the largest source, with $X$ close behind.
:::

::: solution exr:grt-green-pitch
(a) Here $\sin\theta_1 = 532/741 = 0.718$, so $\theta_1 = 45.89^\circ$, $\tan\theta_1 = 1.031$ and $\cos^2\theta_1 = 0.485$. At $L = \qty{75}{mm}$, $X = \qty{77.4}{mm}$, and the spots lie \qty{155}{mm} apart. By @eq:grt-pitch-error the three sources give
$$ \frac{1}{532} = 0.19\,\% , \qquad 0.485 \times \frac{1}{75} = 0.65\,\% , \qquad 0.485 \times \frac{1}{77.4} = 0.63\,\% . $$
In quadrature they add to 0.92 percent, so $d = \qty{741}{nm} \pm \qty{7}{nm}$.

(b) Each spot must lie within $148.5 - 3 = \qty{145.5}{mm}$ of the hole. So $L \le \qty{145.5}{mm}/1.031 = \qty{141}{mm}$.

(c) At $L = \qty{141}{mm}$, $X = \qty{145.4}{mm}$. The sources give 0.19 percent, $0.485/141 = 0.34$ percent and $0.485/145.4 = 0.33$ percent. In quadrature they add to 0.51 percent, so the uncertainty is \qty{3.8}{nm}, about \qty{4}{nm}. The distance $L$ is now the largest source, and $X$ is close behind it. The wavelength counts least, since the green pointer is known to \qty{1}{nm}. A longer card, or a ruler read to \qty{0.5}{mm}, would help more than a better laser.
:::

::: hint exr:grt-green-pitch
In (b), the hole lies in the middle of the card, so each spot can be at most $297/2 - 3$ millimetres from it.
:::
