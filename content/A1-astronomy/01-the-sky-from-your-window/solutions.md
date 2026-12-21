---
title: Solutions
---

## Check yourself

::: answer chk:sky-ready
1. $\qty{1}{°} = \pi/180\ \mathrm{rad} = \qty{0.01745}{rad}$, and $\qty{1}{rad} = 180°/\pi = \qty{57.30}{°}$.
2. The opposite side is $\sin\qty{30}{°} = 0.5$, and the side next to the angle is $\cos\qty{30}{°} = \sqrt3/2 = 0.866$.
3. $\cos\qty{60}{°} = 0.5$. The dot product of $(1, 0, 0)$ and $(\cos\theta, \sin\theta, 0)$ is $\cos\theta$: the dot product of two unit vectors is the cosine of the angle between them.
4. $\qty{360}{°}/\qty{24}{h} = \qty{15}{°/h}$, and $2\pi/\qty{86400}{s} = \qty{7.27e-5}{rad/s}$.
5. $R\theta$, with $\theta$ in radians.
:::

::: answer chk:sky-sphere
1. At $\qty{45}{°}$, the latitude. At the equator it is on the horizon, at $\qty{0}{°}$.
2. The stars with $\delta > \qty{45}{°}$ never set, and those with $\delta < -\qty{45}{°}$ never rise.
3. On the celestial equator, $\delta = 0$. Only the points of the celestial equator rise due east, at every latitude.
:::

::: answer chk:sky-coordinates
1. $h = \qty{45}{°}$ and $A = \qty{270}{°}$.
2. In Hanoi, $h = \qty{90}{°} - \qty{21.03}{°} = \qty{68.97}{°}$ in the south. In Sydney it crosses in the north, at $\qty{90}{°} - \qty{33.87}{°} = \qty{56.13}{°}$.
3. $\qty{90}{°} - \qty{21.03}{°} + \qty{38.8}{°} = \qty{107.8}{°}$ is more than $\qty{90}{°}$, so Vega crosses north of the zenith, at the altitude $\qty{180}{°} - \qty{107.8}{°} = \qty{72.2}{°}$ above the north point.
:::

::: answer chk:sky-time
1. It rises 3 min 56 s earlier each day, so about 118 min earlier in 30 days: at about 19:02.
2. Sirius, at $\alpha$ = 6 h 45 min.
3. A sundial is furthest ahead when the equation of time is largest: on 3 November, by 16.4 min.
:::

::: answer chk:sky-sun-year
1. Zero at the equinoxes, and $+\qty{23.44}{°}$ at the June solstice.
2. At the zenith, $\qty{90}{°}$. At the North Pole the altitude of the Sun is its declination, $\qty{23.44}{°}$, all day.
3. At the December solstice, about 22 December, when it is at $\qty{79.57}{°}$. The sunlight of a day depends most on the height of the Sun and on the length of the day, and both peak at the solstice. The distance changes the sunlight by only 7 percent over half a year, and by much less over the 12 days from the solstice to the perihelion of early January. It moves the peak of Sydney only a little toward January.
:::

::: answer chk:sky-moving-axis
1. Polaris. The pole is still moving toward it, and passes nearest, $\qty{0.46}{°}$, about 2100.
2. The equinox moves $\qty{50.29}{″}$ a year along the ecliptic, which is $\qty{50.29}{″} \times \cos\varepsilon = \qty{46.1}{″}$ a year along the equator. The right ascension of the star grows by $\qty{1.28}{°}$ in a century, or 5.1 min of time.
3. In 13 000 years the solstices move by $\qty{360}{°} \times 13000/25772 = \qty{182}{°}$, about half a turn. The Sun of the June solstice will then be near the opposite side of the ecliptic, in Sagittarius.
:::

## Problems

::: answer exr:sky-pole-cities
Đà Nẵng: (a) $\qty{16.05}{°}$; (b) $\delta > \qty{73.95}{°}$; (c) $\delta < -\qty{73.95}{°}$. Singapore: $\qty{1.35}{°}$; $\delta > \qty{88.65}{°}$; $\delta < -\qty{88.65}{°}$. Tokyo: $\qty{35.68}{°}$; $\delta > \qty{54.32}{°}$; $\delta < -\qty{54.32}{°}$.
:::

::: solution exr:sky-pole-cities
(a) By @eq:sky-pole-altitude the pole stands at the latitude. (b) A star never sets if its lowest point, $\qty{90}{°}$ below the pole crossing, stays above the horizon: $\delta > \qty{90}{°} - \phi$ (@eq:sky-circumpolar). For Đà Nẵng this is $\qty{90}{°} - \qty{16.05}{°} = \qty{73.95}{°}$. (c) By @eq:sky-never-rises a star never rises if $\delta < \phi - \qty{90}{°}$, here $-\qty{73.95}{°}$. The two other cities follow in the same way. In Singapore almost the whole sky rises and sets; in Tokyo the caps are $\qty{35.68}{°}$ wide.
:::

::: answer exr:sky-canopus
(a) $\qty{26.48}{°}$ in Ho Chi Minh City and $\qty{16.27}{°}$ in Hanoi. (b) $\qty{37.30}{°}$ N. (c) About $\qty{37.87}{°}$ N.
:::

::: solution exr:sky-canopus
(a) Canopus is south of the zenith, so @eq:sky-meridian-altitude gives $h = \qty{90}{°} - \phi + \delta$. In Ho Chi Minh City, $h = \qty{90}{°} - \qty{10.82}{°} - \qty{52.70}{°} = \qty{26.48}{°}$. In Hanoi, $h = \qty{90}{°} - \qty{21.03}{°} - \qty{52.70}{°} = \qty{16.27}{°}$. (b) The star rises at all if its highest point is above the horizon, $\qty{90}{°} - \phi + \delta > 0$, so $\phi < \qty{90}{°} + \delta = \qty{37.30}{°}$. (c) Refraction lets you see it when its true altitude is above $-\qty{0.57}{°}$, so $\phi < \qty{37.87}{°}$. Canopus can be seen low on the south horizon from the south of Greece and of Japan.
:::

::: answer exr:sky-rotation-check
(a) The columns are unit vectors at right angles, and $\det\mathsf{R} = \sin^2\phi + \cos^2\phi = 1$. (b) The pole is at $(-\cos\phi, 0, \sin\phi)$ in the frame $(\hat{\mathbf{s}}, \hat{\mathbf{e}}, \hat{\mathbf{z}})$: $h = \phi$ and $A = \qty{0}{°}$. (c) The point is $-\hat{\mathbf{e}}$, the west point of the horizon.
:::

::: solution exr:sky-rotation-check
(a) The columns of $\mathsf{R}$ are $(\sin\phi, 0, \cos\phi)$, $(0, 1, 0)$ and $(-\cos\phi, 0, \sin\phi)$. Each has the length 1, since $\sin^2\phi + \cos^2\phi = 1$. The dot product of the first and the third is $-\sin\phi\cos\phi + \cos\phi\sin\phi = 0$, and the second is at right angles to both. The entries of $\mathsf{R}^\mathsf{T}\mathsf{R}$ are the dot products of the columns, so it is the unit matrix. Expand the determinant along the middle row: $\det\mathsf{R} = 1 \times (\sin\phi\sin\phi + \cos\phi\cos\phi) = 1$. (b) The pole is $\hat{\mathbf{p}}$, with the components $(0, 0, 1)$ in the equator frame. Its image is the third column, $-\cos\phi\,\hat{\mathbf{s}} + \sin\phi\,\hat{\mathbf{z}}$. The $\hat{\mathbf{z}}$ component is $\sin h = \sin\phi$, so $h = \phi$. The horizontal part points along $-\hat{\mathbf{s}}$, to the north, so $A = \qty{0}{°}$. (c) With $\delta = 0$ and $H = \qty{90}{°}$, @eq:sky-two-frames gives $\hat{\mathbf{u}} = -\hat{\mathbf{e}}$. This is the west point of the horizon, $h = 0$ and $A = \qty{270}{°}$, at every latitude.
:::

::: answer exr:sky-arcturus
(a) $h = \qty{61.81}{°}$. (b) $A = \qty{271.6}{°}$, a little north of west. (c) $h = \qty{61.81}{°}$ and $A = \qty{88.4}{°}$, a little north of east.
:::

::: solution exr:sky-arcturus
(a) With $\sin\phi = 0.35884$, $\cos\phi = 0.93339$, $\sin\delta = 0.32855$, $\cos\delta = 0.94449$ and $\cos H = 0.86603$,
$$ \sin h = 0.35884 \times 0.32855 + 0.93339 \times 0.94449 \times 0.86603 = 0.11790 + 0.76348 = 0.88138 , $$
so $h = \qty{61.81}{°}$. (b) @eq:sky-azimuth gives $\cos h\sin A = -\cos\delta\sin H = -0.94449 \times 0.5 = -0.47224$ and $\cos h\cos A = \cos\phi\sin\delta - \sin\phi\cos\delta\cos H = 0.30667 - 0.29352 = 0.01315$. The sine is negative and the cosine is small and positive, so $A$ is a little more than $\qty{270}{°}$: $A = \qty{271.6}{°}$. Arcturus is high in the west, a little north of west. (c) A change of sign of $H$ changes the sign of $\sin A$ only. So $h$ stays $\qty{61.81}{°}$ and $A = \qty{360}{°} - \qty{271.6}{°} = \qty{88.4}{°}$.
:::

::: answer exr:sky-rise-azimuth
(b) $\qty{64.8}{°}$ in Hanoi, $\qty{66.1}{°}$ in Ho Chi Minh City and $\qty{37.3}{°}$ at $\qty{60}{°}$ N. (c) At $\qty{55.8}{°}$ N.
:::

::: solution exr:sky-rise-azimuth
(a) At $h = 0$, $\cos h = 1$ and $\cos A = \cos\phi\sin\delta - \sin\phi\cos\delta\cos H_0$. Put in $\cos H_0 = -\tan\phi\tan\delta$:
$$ \cos A = \cos\phi\sin\delta + \frac{\sin^2\phi\sin\delta}{\cos\phi} = \frac{\sin\delta(\cos^2\phi + \sin^2\phi)}{\cos\phi} = \frac{\sin\delta}{\cos\phi} . $$
(b) $\sin\qty{23.44}{°} = 0.39778$. In Hanoi, $\cos A = 0.39778/0.93339 = 0.42617$ and $A = \qty{64.8}{°}$. In Ho Chi Minh City, $\cos A = 0.39778/0.98222 = 0.40498$ and $A = \qty{66.1}{°}$. At $\qty{60}{°}$ N, $\cos A = 0.79556$ and $A = \qty{37.3}{°}$. (c) $\cos\phi = 0.39778/\cos\qty{45}{°} = 0.56255$, so $\phi = \qty{55.8}{°}$ N, about the latitude of Moscow.
:::

::: answer exr:sky-star-earlier
(a) 3 min 56 s. (b) About 31 days. (c) 366.0.
:::

::: solution exr:sky-star-earlier
(a) A star rises again after one sidereal day, $\qty{86164.09}{s}$, which is $\qty{235.91}{s}$ = 3 min 56 s less than a solar day. (b) Two hours are $\qty{7200}{s}$, and $7200/235.91 = 30.5$, so after about 31 days. (c) $365 \times \qty{86400}{s}/\qty{86164.09}{s} = 366.0$. In 365 solar days the Earth turns 366 times relative to the stars.
:::

::: answer exr:sky-mars-sol
(a) 24 h 39 min 35 s. (b) $\qty{116.75}{d}$. The Sun rises in the west.
:::

::: solution exr:sky-mars-sol
(a) With $T_\mathrm{sid} = \qty{24.6229}{h} = \qty{1.025954}{d}$, $1/T_\mathrm{syn} = 1/\qty{1.025954}{d} - 1/\qty{686.98}{d} = \qty{0.974702}{d^{-1}} - \qty{0.001456}{d^{-1}} = \qty{0.973246}{d^{-1}}$. So $T_\mathrm{syn} = \qty{1.027489}{d} = \qty{24.6597}{h}$, or 24 h 39 min 35 s. The sol is 2.2 min longer than the sidereal day of Mars, less than the 3.9 min of the Earth, because Mars goes around the Sun more slowly. (b) $1/T_\mathrm{syn} = -1/\qty{243.025}{d} - 1/\qty{224.701}{d} = -\qty{0.0041148}{d^{-1}} - \qty{0.0044504}{d^{-1}} = -\qty{0.0085652}{d^{-1}}$, so $|T_\mathrm{syn}| = \qty{116.75}{d}$. The sign is negative: the Sun goes around the sky of Venus in the sense opposite to the sky of the Earth. It rises in the west and sets in the east.
:::

::: answer exr:sky-sirius-hcmc
(a) 2.8437 h, or 2 h 50 min 37 s. (b) At 23:55:06. (c) At $\qty{62.43}{°}$, in the south.
:::

::: solution exr:sky-sirius-hcmc
(a) $\Lambda = \qty{106.70}{°}/(\qty{15}{°/h}) = \qty{7.1133}{h}$, and $\theta_\mathrm{L} = \qty{19.7304}{h} + \qty{7.1133}{h} = \qty{26.8437}{h}$, or $\qty{2.8437}{h}$ after we take away 24 h. (b) Sirius crosses when $\theta_\mathrm{L} = \alpha = \qty{6.7727}{h}$. The sidereal time must grow by $\qty{6.7727}{h} - \qty{2.8437}{h} = \qty{3.9290}{h}$, which takes $\qty{3.9290}{h}/1.002738 = \qty{3.9183}{h}$ of solar time, or 3 h 55 min 06 s. Sirius crosses at 23:55:06, 3 min 22 s before it crosses at Hanoi, which is $\qty{0.85}{°}$ further west. (c) $h = \qty{90}{°} - \qty{10.82}{°} - \qty{16.75}{°} = \qty{62.43}{°}$, ten degrees higher than in Hanoi.
:::

::: answer exr:sky-sundial
(a) At 12:07.4 on 11 February and at 11:36.8 on 3 November. (b) About 9 January and 23 March.
:::

::: solution exr:sky-sundial
(a) The equation of time is the apparent solar time minus the mean solar time, so the real Sun crosses the meridian at the mean noon minus $E_t$. On 11 February this is $\text{11:53.2} + \qty{14.2}{min} = \text{12:07.4}$. On 3 November it is $\text{11:53.2} - \qty{16.4}{min} = \text{11:36.8}$. The two noons of the sundial are half an hour apart over the year. (b) The sundial shows noon at 12:00 when $\text{11:53.2} - E_t = \text{12:00}$, so when $E_t = -\qty{6.8}{min}$. The curve of @fig:sky-eqtime crosses this value about 9 January and 23 March. Its dip in late July reaches only $-\qty{6.6}{min}$, so there is no third day.
:::

::: answer exr:sky-noon-shadow
On 22 December, $\qty{0.98}{m}$ toward the north. On 21 June, $\qty{0.04}{m}$ toward the south.
:::

::: solution exr:sky-noon-shadow
The shadow of a stick of height $\ell$ is $\ell/\tan h$ long and points away from the Sun. On 22 December, $\qty{1.00}{m}/\tan\qty{45.54}{°} = \qty{0.98}{m}$, toward the north. On 21 June, $\qty{1.00}{m}/\tan\qty{87.59}{°} = \qty{0.042}{m}$, toward the south, because the Sun is north of the zenith.
:::

::: answer exr:sky-day-hcmc
(a) 12.76 h in June and 11.49 h in December. (b) 12.63 h and 11.37 h; the two effects add 7.4 min. (c) At $\qty{49.1}{°}$ N.
:::

::: solution exr:sky-day-hcmc
(a) At the June solstice, @eq:sky-sin-h with $h = -\qty{0.833}{°}$ gives $\cos H_0 = (\sin(-\qty{0.833}{°}) - \sin\phi\sin\delta)/(\cos\phi\cos\delta) = (-0.01454 - 0.07466)/0.90118 = -0.09898$, so $H_0 = \qty{95.68}{°}$ and the day lasts $2H_0/(\qty{15}{°/h}) = \qty{12.76}{h}$. At the December solstice the second term changes sign: $\cos H_0 = 0.06671$, $H_0 = \qty{86.17}{°}$ and the day lasts $\qty{11.49}{h}$. (b) With $h = 0$, $\cos H_0 = \mp\tan\phi\tan\delta = \mp 0.08284$, so $H_0 = \qty{94.75}{°}$ or $\qty{85.25}{°}$, and the days last $\qty{12.63}{h}$ and $\qty{11.37}{h}$. The refraction and the size of the Sun add $\qty{0.124}{h}$ = 7.4 min to each. (c) The day lasts 8 h when $H_0 = \qty{60}{°}$, so $\cos H_0 = 0.5 = \tan\phi\tan\qty{23.44}{°}$, and $\tan\phi = 0.5/0.43356 = 1.1533$, $\phi = \qty{49.1}{°}$ N.
:::

::: answer exr:sky-sunlight-60
7.03, five times the ratio of Hanoi.
:::

::: solution exr:sky-sunlight-60
At $\qty{60}{°}$ N the noon Sun is at $\qty{90}{°} - \qty{60}{°} + \qty{23.44}{°} = \qty{53.44}{°}$ in June and at $\qty{6.56}{°}$ in December. The ratio is $\sin\qty{53.44}{°}/\sin\qty{6.56}{°} = 0.8032/0.1142 = 7.03$. Two more effects make the winter darker. The day lasts 18.5 h in June and only 5.5 h in December. And at $\qty{6.56}{°}$ the light crosses about eight times as much air as from the zenith, which scatters and absorbs a large part of it.
:::

::: answer exr:sky-midnight-sun
(b) At $\qty{65.73}{°}$ N, $\qty{0.83}{°}$ south of the Arctic circle.
:::

::: solution exr:sky-midnight-sun
(a) Below the pole the hour angle is $H = \qty{180}{°}$, and @eq:sky-sin-h gives $\sin h = \sin\phi\sin\delta - \cos\phi\cos\delta = -\cos(\phi + \delta) = \sin(\phi + \delta - \qty{90}{°})$. So $h = \phi + \delta - \qty{90}{°}$. (b) The Sun stays up at midnight if $\phi + \qty{23.44}{°} - \qty{90}{°} > -\qty{0.833}{°}$, so $\phi > \qty{65.73}{°}$. This is $\qty{0.83}{°}$, about 92 km, south of the Arctic circle at $\qty{66.56}{°}$: the refraction and the size of the Sun move the midnight Sun south.
:::

::: answer exr:sky-sirius-date
$-\qty{16.754}{°}$, which rounds to the $-\qty{16.75}{°}$ of `skychart`.
:::

::: solution exr:sky-sirius-date
The precession gives $\qty{20.04}{″} \times \cos\qty{101.287}{°} = -\qty{3.92}{″}$ a year, and $-\qty{106}{″} = -\qty{0.0294}{°}$ in 27 years. The proper motion gives $27 \times (-\qty{1.205}{″}) = -\qty{32.5}{″} = -\qty{0.0090}{°}$. So $\delta = -\qty{16.716}{°} - \qty{0.029}{°} - \qty{0.009}{°} = -\qty{16.754}{°}$. Sirius is one of the nearest stars, and its proper motion is about a quarter of the change.
:::

::: answer exr:sky-thuban
(a) $\qty{0.20}{°}$ from Thuban and $\qty{4.83}{°}$ from Vega. (b) $\qty{0.36}{°}$ from Thuban. The pole of the ecliptic moves too, by about $\qty{0.6}{°}$ in 5000 years, so the model gives these distances only to a few tenths of a degree.
:::

::: hint exr:sky-thuban
The pole is nearest to a star when the star, the pole of the ecliptic and the pole of the sky lie on one great circle, on the same side. Then the distance is the difference of the two distances from the pole of the ecliptic. For (b), the tilt changes the radius of the circle. Think also about whether the plane of the orbit, and so the pole of the ecliptic, stays fixed over 5000 years.
:::

::: answer exr:sky-lab-hcmc
(a) The mean is $\qty{11.61}{°}$, $s = \qty{0.28}{°}$ and the uncertainty of the mean is $\qty{0.09}{°}$. (b) $\phi = \qty{10.99(9)}{°}$. (c) The difference of $\qty{0.17}{°}$ is a little less than two uncertainties.
:::

::: solution exr:sky-lab-hcmc
(a) The sum of the readings is $\qty{116.1}{°}$, so the mean is $\qty{11.61}{°}$. The standard deviation is $s = \qty{0.28}{°}$, and the uncertainty of the mean is $\qty{0.28}{°}/\sqrt{10} = \qty{0.09}{°}$. (b) The hour angle of Polaris is $H = (\qty{6.15}{h} - \qty{3.146}{h}) \times \qty{15}{°/h} = \qty{45.1}{°}$, so the correction of @eq:sky-polaris-correction is $\qty{0.62}{°} \times \cos\qty{45.1}{°} = \qty{0.44}{°}$. Then $\phi = \qty{11.61}{°} - \qty{0.10}{°} - \qty{0.08}{°} - \qty{0.44}{°} = \qty{10.99}{°}$, with the uncertainty $\qty{0.09}{°}$ of the mean. (c) The difference from $\qty{10.82}{°}$ is $\qty{0.17}{°}$, about twice the uncertainty. A small error of the offset or of the line of the tube could explain it; the reader should turn the phone end for end on the tube and repeat.
:::

::: answer exr:sky-crux-pole
(a) $\qty{6.02}{°}$. (b) About $\qty{2.7}{°}$. (c) About $\qty{3}{°}$.
:::

::: hint exr:sky-crux-pole
Write each star as the unit vector $(\cos\delta\cos\alpha, \cos\delta\sin\alpha, \sin\delta)$. The great circle from $\mathbf{G}$ through $\mathbf{A}$ is $\mathbf{G}\cos s + \mathbf{t}\sin s$, where $\mathbf{t}$ is the unit vector at right angles to $\mathbf{G}$ in the plane of $\mathbf{G}$ and $\mathbf{A}$. Take $s$ equal to 5.5 lengths, and find the angle to $(0, 0, -1)$. The error of the altitude depends on where the offset points, so take the offset as the size of the uncertainty.
:::

::: answer exr:sky-sun-program
`skychart` gives the sunrise at 05:15.9 and the sunset at 18:40.7, with the noon at 11:58.3. A program with $h = 0$ and no equation of time gives about 05:18 and 18:35, with the noon at 11:56.6.
:::

::: hint exr:sky-sun-program
Step the clock time by one minute. The hour angle of the Sun is $\qty{15}{°}$ for each hour after the mean noon of your longitude. Your noon is 1.7 min early because the equation of time on 21 June is $-\qty{1.77}{min}$. Your day is 8 min short because you set the Sun when its centre reaches the horizon, without the refraction and the radius of the Sun.
:::
