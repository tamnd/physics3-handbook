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

::: answer chk:grt-spectrometer
1. By @eq:grt-slit-width with $\cos\theta_\mathrm{i} = 1$, $m = 1$ and $f_\mathrm{c} = \qty{200}{mm}$, the width is $\qty{740}{nm} \times 0.2/200 = \qty{0.74}{nm}$.
2. A change of the angle in turns into a change of the angle out, and the dispersion turns that back into nanometres. The factor $\cos\theta_m$ cancels from the two steps, so the width in nanometres does not depend on $\theta_m$. The pixels follow the angle out, which does depend on it.
3. The pupil has $D = \qty{4.0}{mm}/2.2 = \qty{1.82}{mm}$. It sees a strip $W = D/\cos 52.8^\circ = \qty{3.01}{mm}$ of the DVD, which holds $\qty{3.01}{mm}/\qty{740}{nm} = 4060$ lines.
4. @eq:grt-calibration has two unknown coefficients, $d\sin\theta_\mathrm{c}$ and $d\cos\theta_\mathrm{c}$, so it needs two equations at least. Five lines give three more equations than unknowns. They average the errors of the readings, and their residuals show how well the model holds.
:::

::: answer chk:grt-lines
1. Each line in the photo is the image of the slit, blurred by the pupil and cut into pixels. These widths, about \qty{0.24}{nm} together, are far larger than the true width of the line. So the photo shows the spectrometer, not the line.
2. The two lines lie $588.995 - 587.562 = \qty{1.43}{nm}$ apart. Lines \qty{1}{nm} wide show them as two when both are present, with a dip to about half between them. A single line, read to about \qty{0.4}{nm} as in A1, is still closer to one of the two values. Lines \qty{0.25}{nm} wide split them by six widths.
3. The pressure widens the D lines over many nanometres, so they merge into one band. The cooler sodium near the wall absorbs the middle of that band.
4. The area of the dip, its equivalent width. The spectrometer smooths the dip with a shape of area 1, which spreads the missing light but keeps its total.
:::

::: answer chk:grt-dvd-lab
1. With the light square on, the first order of the DVD leaves between $32.7^\circ$ and $71.1^\circ$. So the phone must turn to catch it. The steep order gives a large dispersion, $1/(d\cos\theta)$, and the D lines 4 pixels apart. A1 tilts the light to $45^\circ$ instead, so that the order leaves near the normal, where the dispersion is smaller.
2. Here $\tan\psi = (1564.9 - 2016)/3014$, so $\psi = -8.512^\circ$. Then $\lambda = 562.60\cos\psi + 474.77\sin\psi = \qty{486.13}{nm}$. It is H$\beta$, the line F of Fraunhofer, at \qty{486.135}{nm} [@kramida2026].
3. No. By @eq:grt-slit-width the lines become $\qty{740}{nm} \times 0.3/333 = \qty{0.67}{nm}$ wide, more than the \qty{0.597}{nm} between them. The two images overlap and merge into one line.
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

## The spectrometer

::: answer exr:grt-slit-choice
(a) \qty{12}{\micro m}. (b) \qty{0.078}{nm}. (c) 2.6 pixels, enough.
:::

::: solution exr:grt-slit-choice
(a) The grating has $d = \qty{1666.7}{nm}$, and with the light square on $\cos\theta_\mathrm{i} = 1$. The slit lies in the focal plane of the collimator, so seen from the grating it spans the angle $w/\qty{100}{mm}$. So @eq:grt-slit-width holds with $L = \qty{100}{mm}$, and $w = \Delta\lambda_\mathrm{s} L/d = \qty{0.20}{nm} \times \qty{100}{mm}/\qty{1666.7}{nm} = \qty{0.012}{mm}$, or \qty{12}{\micro m}.

(b) The order leaves at $20.71^\circ$, where $\cos\theta_1 = 0.9354$ (@ex:grt-dispersion-na). By @eq:grt-pixel, $\delta\lambda_\mathrm{px} = \qty{1666.7}{nm} \times 0.9354 \times \qty{5.0}{\micro m}/\qty{100}{mm} = \qty{0.078}{nm}$.

(c) The image covers $0.20/0.078 = 2.6$ pixels. The rule of sampling asks for at least two pixels across the finest detail, so the pixels do not spoil the line. The slit sets its width.
:::

::: answer exr:grt-pupil-limit
(a) $36.11^\circ$ and $\mathcal{R} = 2920$. (b) \qty{0.268}{nm} per pixel, and the D lines lie 2.2 pixels apart. (c) The pixels. (d) The DVD.
:::

::: solution exr:grt-pupil-limit
(a) With $d = \qty{1000}{nm}$, $\sin\theta_1 = 0.58929$, so $\theta_1 = 36.11^\circ$ and $\cos\theta_1 = 0.8079$. The pupil has $D = \qty{4.25}{mm}/1.8 = \qty{2.36}{mm}$. By @eq:grt-pupil-r, $\mathcal{R} = \qty{2.36}{mm}/(\qty{1000}{nm} \times 0.8079) = 2920$, so $\delta\lambda = \qty{0.202}{nm}$.

(b) By @eq:grt-pixel, $\delta\lambda_\mathrm{px} = \qty{1000}{nm} \times 0.8079/3014 = \qty{0.268}{nm}$. The D lines lie $0.597/0.268 = 2.2$ pixels apart.

(c) The slit gives $\qty{1000}{nm} \times 0.1/333 = \qty{0.30}{nm}$ by @eq:grt-slit-width, which is 1.1 pixels. The pupil gives \qty{0.20}{nm}, under one pixel. The worst limit is the pixels: two lines 2.2 pixels apart, each at least two pixels wide, barely show a dip.

(d) The DVD. Its finer tracks send the D lines to $52.8^\circ$, where they lie 4.0 pixels apart (@ex:grt-phone-dispersion). The coarser grating spreads the colours less.
:::

::: answer exr:grt-two-lines
(a) \qty{562.62}{nm} and \qty{474.75}{nm}, so $d = \qty{736.2}{nm}$ and $\theta_\mathrm{c} = 49.84^\circ$. (b) \qty{589.04}{nm} and \qty{589.66}{nm}. (c) \qty{404.70}{nm}, \qty{0.05}{nm} high, and \qty{579.08}{nm}, \qty{0.01}{nm} high.
:::

::: solution exr:grt-two-lines
(a) From $\tan\psi = (x - 2016)/3014$ the blue line has $\psi_1 = -13.540^\circ$, with $\cos\psi_1 = 0.972208$ and $\sin\psi_1 = -0.234117$. The green line has $\psi_2 = -1.957^\circ$, with $\cos\psi_2 = 0.999417$ and $\sin\psi_2 = -0.034154$. Write $a = d\sin\theta_\mathrm{c}$ and $b = d\cos\theta_\mathrm{c}$. @eq:grt-calibration gives two equations:
$$ 0.972208\,a - 0.234117\,b = \qty{435.8335}{nm} , \qquad 0.999417\,a - 0.034154\,b = \qty{546.0750}{nm} . $$
Solving them gives $a = \qty{562.62}{nm}$ and $b = \qty{474.75}{nm}$. Then $d = \sqrt{a^2 + b^2} = \qty{736.2}{nm}$ and $\tan\theta_\mathrm{c} = a/b$, so $\theta_\mathrm{c} = 49.84^\circ$.

(b) The same steps for the pixels 2190.0 and 2194.2 give \qty{589.04}{nm} and \qty{589.66}{nm}.

(c) The violet line reads \qty{404.70}{nm}, \qty{0.05}{nm} above \qty{404.66}{nm}. The yellow line reads \qty{579.08}{nm}, \qty{0.01}{nm} above \qty{579.07}{nm}. Two lines fix the two coefficients exactly, so they leave no residuals and no test of the fit. Five lines give three more equations than unknowns. Their residuals measure how well the model and the readings hold, which is $s$, and they average the errors of the readings.
:::

::: answer exr:grt-step-pixel
(b) \qty{0.188}{nm}, \qty{0.158}{nm}, \qty{0.146}{nm} and \qty{0.104}{nm} per pixel. (c) The step changes by a factor 1.8 across the spectrum.
:::

::: solution exr:grt-step-pixel
(a) With $\theta_\mathrm{c}$ fixed, @eq:grt-calibration is $\lambda = d\sin(\theta_\mathrm{c} + \psi)$, so $\mathrm{d}\lambda/\mathrm{d}\psi = d\cos(\theta_\mathrm{c} + \psi)$. From $\tan\psi = (x - x_0)/f$, $\mathrm{d}\psi/\mathrm{d}x = \cos^2\psi/f$. The product of the two is the step per pixel, $(d/f)\cos(\theta_\mathrm{c} + \psi)\cos^2\psi$.

(b) Here $d/f = \qty{0.2455}{nm}$. At $\psi = -16.5^\circ$, near the violet line, the step is $0.2455 \times \cos 33.5^\circ \times \cos^2 16.5^\circ = \qty{0.188}{nm}$. At $\psi = 0$ it is $0.2455 \times \cos 50^\circ = \qty{0.158}{nm}$. At $3.3^\circ$, near the D lines, it is \qty{0.146}{nm}. At $13.3^\circ$, near H$\alpha$, it is \qty{0.104}{nm}.

(c) A straight line assumes one step for the whole photo. Here the step shrinks by a factor $0.188/0.104 = 1.8$ from the violet to the red, mostly through $\cos(\theta_\mathrm{c} + \psi)$. The camera of A1 looks along the normal, and its lines leave between $-9.2^\circ$ and $13.8^\circ$ (@sec:spc-dvd-lab). There the step goes as $\cos^3\theta$ and changes by less than 9 percent.
:::

::: hint exr:grt-step-pixel
In (a), differentiate $\lambda = d\sin(\theta_\mathrm{c} + \psi)$ with respect to $\psi$, and $\tan\psi = (x - x_0)/f$ with respect to $x$. Then multiply the two.
:::

## Reading lines

::: answer exr:grt-doppler-hg
(a) \qty{113}{m/s}. (b) \qty{2.1e-4}{nm}. (c) About 1100 times.
:::

::: solution exr:grt-doppler-hg
(a) The mass is $200.59 \times \qty{1.6605e-27}{kg} = \qty{3.331e-25}{kg}$. So $\sqrt{k_\mathrm{B}T/m} = \sqrt{\qty{1.3806e-23}{J/K} \times \qty{310}{K}/\qty{3.331e-25}{kg}} = \qty{113}{m/s}$.

(b) The shift is the fraction $v/c = 113/(3.00 \times 10^8) = 3.8 \times 10^{-7}$ of the wavelength, $\qty{546.075}{nm} \times 3.8 \times 10^{-7} = \qty{2.1e-4}{nm}$.

(c) $\qty{0.24}{nm}/\qty{2.1e-4}{nm} = 1100$, to two figures. So the line in the photo shows only the spectrometer, as @sec:grt-lines says.
:::

::: answer exr:grt-unknown-lamp
(a) \qty{447.11}{nm}, \qty{501.60}{nm}, \qty{587.56}{nm} and \qty{668.00}{nm}. (b) Helium. (c) The red line, which lies beyond the last line of mercury.
:::

::: solution exr:grt-unknown-lamp
(a) For pixel 1351.1, $\tan\psi = (1351.1 - 2016)/3014$, so $\psi = -12.440^\circ$. @eq:grt-calibration gives $\lambda = 562.60 \cos\psi + 474.77 \sin\psi = \qty{447.11}{nm}$. The same steps give \qty{501.60}{nm}, \qty{587.56}{nm} and \qty{668.00}{nm} for the other three pixels.

(b) NIST lists helium lines at \qty{447.148}{nm}, \qty{501.568}{nm}, \qty{587.562}{nm} and \qty{667.815}{nm} [@kramida2026]. All four match. The yellow line is not D2 of sodium: it lies \qty{1.43}{nm} below it, about ten pixels away.

(c) The red line reads \qty{0.19}{nm} high. It lies far beyond the last line of mercury at \qty{579.07}{nm}, so the fit is an extrapolation there. The sample record holds a small tilt of the light and a shift of the axis. The fit takes them up only near its own lines (@sec:grt-spectrometer).
:::

::: answer exr:grt-equivalent-width
(a) \qty{0.076}{nm}. (b) A trapezoid, flat over \qty{0.22}{nm} in the middle, with the flux 0.747 there. (c) The area is $0.253 \times \qty{0.30}{nm} = \qty{0.076}{nm}$.
:::

::: solution exr:grt-equivalent-width
(a) The line takes out $1 - 0.05 = 0.95$ of the continuum over \qty{0.08}{nm}. The equivalent width is $0.95 \times \qty{0.08}{nm} = \qty{0.076}{nm}$.

(b) The recorded flux at each wavelength is the mean of the true flux over a window \qty{0.30}{nm} wide. While the window holds the whole line, the mean drop is $0.076/0.30 = 0.253$, so the flux is 0.747. This holds while the line lies inside the window, over $0.30 - 0.08 = \qty{0.22}{nm}$. On each side the drop falls in a straight line to zero over \qty{0.08}{nm}, as the line slides out of the window. The dip is a trapezoid \qty{0.38}{nm} wide at its base.

(c) The trapezoid has the depth 0.253, a flat top \qty{0.22}{nm} wide and two ramps \qty{0.08}{nm} wide. Its area is $0.253 \times (0.22 + 0.08)\ \mathrm{nm} = \qty{0.076}{nm}$, the equivalent width. In general, each wavelength of the true dip is spread over the window with the total weight 1. So no light is lost or gained.
:::

::: answer exr:grt-d-vacuum
(a) \qty{589.1582}{nm} and \qty{589.7558}{nm}. (b) \qty{17.198}{cm^{-1}} and \qty{2.13e-3}{eV}. (c) About 0.03 percent.
:::

::: solution exr:grt-d-vacuum
(a) Near \qty{589}{nm}, @eq:bhr-edlen gives $n_\mathrm{air} - 1 = 2.7714 \times 10^{-4}$. So D2 is at $\qty{588.9950}{nm} \times 1.00027714 = \qty{589.1582}{nm}$ in vacuum. D1 is at $\qty{589.5924}{nm} \times 1.00027713 = \qty{589.7558}{nm}$.

(b) The difference of $1/\lambda$ is $1/\qty{589.1582}{nm} - 1/\qty{589.7558}{nm} = \qty{1.7198e-6}{nm^{-1}}$, or \qty{17.198}{cm^{-1}}. Times $hc = \qty{1239.84}{eV nm}$ it gives \qty{2.13e-3}{eV}.

(c) With the wavelengths in air the difference is \qty{17.203}{cm^{-1}}. Both wavelengths are shorter in air by nearly the same factor $n_\mathrm{air}$. So the difference of $1/\lambda$ grows by that factor, 0.03 percent.
:::

## A DVD spectrometer

::: answer exr:grt-wedge
(a) \qty{0.18}{nm}, 1.2 pixels, at the top. \qty{0.31}{nm}, 2.1 pixels, at the bottom. (b) \qty{0.27}{mm}. (c) At the top.
:::

::: solution exr:grt-wedge
(a) By @eq:grt-slit-width with $\cos\theta_\mathrm{i} = 1$, the top gives $\qty{740}{nm} \times 0.08/333 = \qty{0.178}{nm}$, or $0.178/0.146 = 1.2$ pixels. The bottom gives \qty{0.311}{nm}, or 2.1 pixels.

(b) The image is \qty{0.597}{nm} wide when $w = \qty{0.597}{nm} \times \qty{333}{mm}/\qty{740}{nm} = \qty{0.27}{mm}$.

(c) At the top, where the slit is narrowest and the lines are narrowest, so the dip between the D lines is deepest. A wedge also tilts each line a little, if one edge of the slit is square to the rows and the other is slanted. So the centre of a line moves from row to row. A calibration read on one row holds only on that row.
:::

::: answer exr:grt-dvd-littrow
(b) $52.78^\circ$. (c) \qty{4.47e-3}{rad/nm}, \qty{0.074}{nm} per pixel, 8.0 pixels. (d) \qty{0.075}{nm}. (e) \qty{1179}{nm}, which the phone does not record.
:::

::: solution exr:grt-dvd-littrow
(a) Square on, the second order needs $\sin\theta = 2 \times 589.29/740 = 1.59$, which no angle has.

(b) By @eq:grt-littrow, $\sin\theta_\mathrm{L} = 2 \times \qty{589.29}{nm}/(2 \times \qty{740}{nm}) = 0.79634$, so $\theta_\mathrm{L} = 52.78^\circ$.

(c) By @eq:grt-dispersion, $\mathrm{d}\theta/\mathrm{d}\lambda = 2/(\qty{740}{nm} \times 0.6048) = \qty{4.47e-3}{rad/nm}$, twice the value of the first order lit square on. One pixel spans $1/3014$ rad, so it covers $1/(3014 \times \qty{4.47e-3}{rad/nm}) = \qty{0.074}{nm}$. The D lines lie $0.597/0.074 = 8.0$ pixels apart.

(d) Here $\theta_\mathrm{i} = \theta_\mathrm{L}$, and the D lines leave at the same angle. So $\cos\theta_m = \cos\theta_\mathrm{i}$, and by @eq:grt-virtual-source they seem to come from the slit itself, $L_\mathrm{a} = L$. A camera focused on the slit draws them sharp without a collimator. With $m = 2$ and $L$ in place of $f_\mathrm{c}$, @eq:grt-slit-width gives $\qty{740}{nm} \times 0.6048 \times 0.1/(2 \times 297) = \qty{0.075}{nm}$, a third of the width for the light square on in the first order. The slant and the order both help.

(e) The angles depend on $m\lambda$ only, so the first order of $2 \times \qty{589.29}{nm} = \qty{1179}{nm}$ comes back at the same angle. That light is infrared. A phone camera records little light beyond about \qty{700}{nm}, so it does not spoil the photo (@sec:grt-resolving).
:::

::: hint exr:grt-dvd-littrow
In (d), the light comes in and goes out at the same angle from the normal. So put $\theta_m = \theta_\mathrm{i}$ in @eq:grt-virtual-source.
:::
