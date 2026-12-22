---
title: Solutions
---

## Check yourself

::: answer chk:dst-ready
1. $\qty{1}{°} = \qty{60}{′} = \qty{3600}{″}$, and $\qty{1}{″} = \pi/648000 = \qty{4.848e-6}{rad}$.
2. $\tan \qty{1}{°} = 0.017455$ and $\qty{1}{°} = \qty{0.017453}{rad}$. They differ by a part in ten thousand, $1.0 \times 10^{-4}$.
3. $\qty{2.3}{cm} / \qty{2.5}{m} = \qty{0.0092}{rad} = \qty{0.527}{°} = \qty{31.6}{′}$, about the size of the full Moon.
4. In one year of $\qty{365.26}{d}$ the Earth covers $2\pi \times \qty{1}{au}$, so its speed is $\qty{29.8}{km/s}$.
5. $\const[4]{au} / \const[4]{c} = \qty{499.0}{s}$, a little over 8 minutes.
6. About 21 June for $\qty{90}{°}$, the June solstice, and about 21 December for $\qty{270}{°}$, the December solstice.
:::

::: answer chk:dst-parallax
1. $\qty{6.4}{cm} / \qty{30}{cm} = \qty{0.213}{rad} = \qty{12.2}{°}$. The exact $2\arctan(3.2/30)$ is $\qty{12.18}{°}$.
2. $\varpi = \qty{0.10}{″} = \qty{4.85e-7}{rad}$, so $d = \qty{1}{au}/\varpi = \qty{2.1e6}{au}$.
3. The star on the ecliptic moves back and forth along a short line, $2\varpi$ long, along the ecliptic. The star at the pole moves around a circle of radius $\varpi$.
4. The aberration depends only on the speed of the Earth and the speed of light. Every star in a given direction shows the same $\kappa = \qty{20.49}{″}$, near or far.
5. Over a small angle the bending of light in the air, the aberration and many errors of the instrument are nearly the same for 61 Cygni and its comparison stars. They cancel in the small angles between them, and the heliometer measures small angles best.
:::

::: answer chk:dst-parsec
1. $d = 1/0.050 = \qty{20}{pc}$, and $20 \times \qty{3.2616}{ly} = \qty{65}{ly}$.
2. A parallax of 2.5 mas is $\qty{0.0025}{″}$, so $d = 1/0.0025 = \qty{400}{pc}$.
3. In 2015 the IAU defined the parsec as the distance at which $\qty{1}{au}$ covers exactly $\qty{1}{″}$ by the small-angle rule. One arcsecond is $\pi/648000$ radian, so $\qty{1}{pc} = 648000/\pi \,\unit{au} = \qty{206264.806}{au}$, which is not a whole number.
4. $2.64 \times \qty{3.2616}{ly} = \qty{8.61}{ly}$, so its light takes 8.61 years.
:::

::: answer chk:dst-gaia
1. $d = 1/(4.0\ \mathrm{mas}) = \qty{250}{pc}$, and the relative error of 10 percent gives $\qty{250}{pc} \pm \qty{25}{pc}$. The parallaxes 4.4 mas and 3.6 mas give $\qty{227}{pc}$ and $\qty{278}{pc}$, a little lopsided. At 10 percent the bias of $1/\varpi$ is about 1 percent, so $1/\varpi$ is safe.
2. No. A quasar is so far away that its true parallax is zero. The measured value scatters about zero by the random error, and is shifted by the zero point of about $-17$ µas. A negative parallax is a fair measurement, but it gives no distance.
3. The random errors of the stars are independent, and their part of the uncertainty does fall 100 times. The stars of one cluster lie in one small patch of the sky, and there the errors of Gaia are correlated. The part they share does not average out, and it sets a floor.
:::

::: answer chk:dst-motions
1. By @eq:dst-tangential, $v_\mathrm{t} = 4.74\,\mu d$. With the same $\mu$, the star twice as far has twice the tangential velocity.
2. Not always. A star with $v_\mathrm{r} = 0$ moves neither towards the Sun nor away from it, but it can still move across the line of sight. Only if its proper motion is zero as well does it stay at rest relative to the Sun.
3. The Doppler shift turns a change of wavelength straight into a speed in kilometres per second, whatever the distance. The proper motion is an angle per year, and an angle becomes a length only when the distance is known.
:::

::: answer chk:dst-luminosity
1. $m_V - M_V = 5.0$, so $\log_{10}(d/\qty{10}{pc}) = 1$ and $d = \qty{100}{pc}$.
2. The star at 5 pc looks brighter. Its modulus is $5 \log_{10} 0.5 = -1.5$ and that of the other is $5 \log_{10} 5 = 3.5$, so it is 5 magnitudes brighter, 100 times in flux. Ten times nearer always gives 5 magnitudes.
3. $10^{0.4 \times (4.81 + 0.2)} = 10^{2.00} = 100$ times as much, about.
4. Too large. The dust makes the star look fainter, so $m_V - M_V$ comes out 1 magnitude too large, and the distance $10^{1/5} = 1.58$ times too large.
:::

## Problems

::: answer exr:dst-thumb
(a) $\qty{0.0857}{rad} = \qty{4.91}{°}$. (b) $\qty{206}{m}$. (c) $\qty{19.7}{cm}$.
:::

::: solution exr:dst-thumb
(a) By @eq:dst-small-angle, $\theta = \qty{6.0}{cm} / \qty{70}{cm} = \qty{0.0857}{rad} = \qty{4.91}{°}$. (b) One arcminute is $\qty{2.909e-4}{rad}$, so $d = \qty{0.060}{m} / (2.909 \times 10^{-4}) = \qty{206}{m}$. (c) The lines from the two eyes cross at the thumb and spread out again behind it. At the wall, $\qty{3.0}{m} - \qty{0.70}{m} = \qty{2.3}{m}$ behind the thumb, they are apart by $\qty{6.0}{cm} \times 2.3/0.70 = \qty{19.7}{cm}$, by similar triangles.
:::

::: answer exr:dst-small-angle
(a) $1.0 \times 10^{-4}$, $0.0025$, $0.0103$ and $0.103$. (b) $1.0 \times 10^{-4}$, $0.0025$, $0.0102$ and $0.091$. (c) Near $\qty{9.9}{°}$. (d) $4.6 \times 10^{-12}$.
:::

::: solution exr:dst-small-angle
(a) For $\qty{1}{°}$, $\tan\varpi = 0.017455$ and $\varpi = \qty{0.017453}{rad}$, so the error is $1.0 \times 10^{-4}$. In the same way the error is $0.0025$ at $\qty{5}{°}$, $0.0103$ at $\qty{10}{°}$ and $0.103$ at $\qty{30}{°}$. (b) $\varpi^2/3$ gives $1.02 \times 10^{-4}$, $2.54 \times 10^{-3}$, $1.02 \times 10^{-2}$ and $0.091$. It matches (a) well up to $\qty{10}{°}$. At $\qty{30}{°}$ it falls short by a tenth, since the next term of the series, $2\varpi^4/15$, is no longer small. (c) $\varpi^2/3 = 0.01$ gives $\varpi = \qty{0.173}{rad} = \qty{9.9}{°}$; the calculator gives $\qty{9.86}{°}$. (d) $\qty{0.768}{″} = \qty{3.72e-6}{rad}$, and $\varpi^2/3 = 4.6 \times 10^{-12}$. For a star the small-angle rule is exact for every purpose.
:::

::: answer exr:dst-ellipse
(a) $\varpi = \qty{0.200}{″}$ and $d = \qty{5.00}{pc}$. (b) $\beta = \qty{30}{°}$ north or south; the shape does not tell which. (c) A circle at a pole of the ecliptic, a straight line on the ecliptic.
:::

::: solution exr:dst-ellipse
(a) Along the ecliptic the star moves $\varpi$ to each side, whatever its latitude, so $\varpi$ is the half-width of the ellipse, $\qty{0.200}{″}$. Then $d = 1/0.200 = \qty{5.00}{pc}$. (b) Across the ecliptic the half-height is $\varpi \sin\beta = \qty{0.100}{″}$, so $\sin\beta = 0.500$ and $\beta = \qty{30}{°}$. A star at $\beta = \qty{-30}{°}$ traces the same shape. It runs around the ellipse the other way, so the dates of the dots tell north from south, but the shape does not. (c) At a pole of the ecliptic, $\sin\beta = 1$ and the path is a circle of radius $\varpi$. On the ecliptic, $\sin\beta = 0$ and the path closes into a line $2\varpi$ long.
:::

::: answer exr:dst-bessel
(a) Bessel: $\qty{3.19}{pc} = \qty{10.4}{ly}$; Gaia: $\qty{3.497}{pc} = \qty{11.41}{ly}$. (b) $\qty{3.00}{pc}$ to $\qty{3.41}{pc}$; no. (c) 1.4. (d) 2.7.
:::

::: solution exr:dst-bessel
(a) $1/0.3136 = \qty{3.19}{pc}$ and $3.19 \times 3.2616 = \qty{10.4}{ly}$. Gaia gives $1/0.28599 = \qty{3.497}{pc}$ and $\qty{11.41}{ly}$. (b) The parallaxes $0.3136 + 0.0202 = \qty{0.3338}{″}$ and $0.3136 - 0.0202 = \qty{0.2934}{″}$ give $\qty{3.00}{pc}$ and $\qty{3.41}{pc}$. Gaia's $\qty{3.497}{pc}$ lies outside this range. (c) $(0.3136 - 0.28599)/0.0202 = 1.37$, so his value is 1.4 of his uncertainties from Gaia. A difference of 1 to 2 uncertainties happens often by chance, so his result agrees fairly with Gaia. (d) The difference is $0.3690 - 0.2605 = \qty{0.1085}{″}$. Its uncertainty is $\sqrt{0.0283^2 + 0.0278^2} = \qty{0.0397}{″}$. The two differ by 2.7 of these, more than chance often gives: some error that Bessel did not know about affected his measures.
:::

::: answer exr:dst-aberration
(a) $\qty{29.78}{km/s}$ and $\kappa = \qty{20.49}{″}$. (b) 26.7 times. (c) $\qty{0.048}{″}$, a sixth of the parallax. It is known and can be removed, and its yearly cycle is a quarter of a year out of step with that of the parallax.
:::

::: solution exr:dst-aberration
(a) $v = 2\pi \times \const[4]{au} / (365.26 \times \qty{86400}{s}) = \qty{29.78}{km/s}$. Then $\kappa = v/c = 9.935 \times 10^{-5}$ radian, or $\qty{20.49}{″}$. (b) $20.49/0.768 = 26.7$. (c) $\qty{8}{′}$ is $\qty{2.327e-3}{rad}$, so the bound is $\qty{20.49}{″} \times 2.327 \times 10^{-3} = \qty{0.048}{″}$. That is 16 percent of $\qty{0.29}{″}$, not small. But the difference of aberration follows from $\kappa$ and the positions of the two stars, so Bessel could compute it and take it out. And it follows the velocity of the Earth, so it peaks a quarter of a year from the parallax, as in @fig:dst-aberration. A year of measures tells the two apart.
:::

::: answer exr:dst-mars
(a) $\qty{1.1705}{″}$. (b) $\qty{1.524}{pc}$. (c) 1.524 times farther.
:::

::: solution exr:dst-mars
(a) The parallax is the baseline over the distance, so it grows with the baseline. From the Earth Proxima shows $1/1.302 = \qty{0.7680}{″}$, and from Mars $1.524/1.302 = \qty{1.1705}{″}$. (b) A baseline 1.524 times longer covers $\qty{1}{″}$ from 1.524 times farther away, so the parsec of Mars is $\qty{1.524}{pc}$. (c) The same relative uncertainty with the same uncertainty of angle needs the same parallax. From Mars a star 1.524 times farther shows the same parallax, so the telescope on Mars reaches 1.524 times farther.
:::

::: answer exr:dst-neighbourhood
(a) $\qty{0.090}{pc^{-3}}$. (b) $\qty{11}{pc^3}$, a cube $\qty{2.2}{pc}$ on a side. (c) 0.82. (d) 0.44; no.
:::

::: hint exr:dst-neighbourhood
(a) The sphere of radius $\qty{10}{pc}$ has the volume $\frac{4}{3}\pi \times 10^3 = \qty{4189}{pc^3}$. (c) Multiply the number in each cubic parsec by the volume of a sphere of radius $\qty{1.30}{pc}$. (d) If the chance that no star lies within $\qty{1.30}{pc}$ is near one half, then a neighbour as close as Proxima is a common case.
:::

::: solution exr:dst-neighbourhood
(a) $375/\qty{4189}{pc^3} = \qty{0.0895}{pc^{-3}}$. (b) Each star has $1/0.0895 = \qty{11.2}{pc^3}$, a cube of side $11.2^{1/3} = \qty{2.24}{pc}$. (c) The sphere of radius $\qty{1.30}{pc}$ has the volume $\qty{9.20}{pc^3}$, so $N = 0.0895 \times 9.20 = 0.82$. (d) $e^{-0.82} = 0.44$. In 44 cases of 100 the nearest star to a point lies beyond $\qty{1.30}{pc}$, and in 56 it lies closer. The Sun's nearest neighbour is at a common distance, neither close nor far. The estimate treats the stars as single, scattered at random; many of them sit in pairs and groups, which makes the space between the systems a little larger.
:::

::: answer exr:dst-relative-error
(a) $\qty{400}{pc} \pm \qty{8}{pc}$. (b) 2 percent and 30 percent. (c) $\qty{1.92}{kpc}$ and $\qty{3.57}{kpc}$, against $1/\varpi_2 = \qty{2.50}{kpc}$.
:::

::: solution exr:dst-relative-error
(a) $d = 1/(2.50\ \mathrm{mas}) = \qty{400}{pc}$. The relative error of the distance equals that of the parallax, $0.05/2.50 = 0.02$, so $\delta d = \qty{8}{pc}$. (b) $0.05/2.50 = 2$ percent and $0.12/0.40 = 30$ percent. (c) $1/(0.52\ \mathrm{mas}) = \qty{1.92}{kpc}$ and $1/(0.28\ \mathrm{mas}) = \qty{3.57}{kpc}$. The range runs $\qty{0.58}{kpc}$ below $\qty{2.50}{kpc}$ and $\qty{1.07}{kpc}$ above it, so no single "plus or minus" fits it. At 30 percent the curve $1/\varpi$ bends strongly across the error bar, so $1/\varpi$ is biased upwards. A parallax 3.3 error bars below the true one would be zero, with no distance at all.
:::

::: answer exr:dst-dr4
(a) $0.022\ \mathrm{mas}$. (b) $\qty{4.5}{kpc}$, against $\qty{3.2}{kpc}$ in DR3. (c) 2.7 times. (d) No.
:::

::: solution exr:dst-dr4
(a) $0.031\ \mathrm{mas} \times \sqrt{34/66} = 0.031\ \mathrm{mas} \times 0.718 = 0.0223\ \mathrm{mas}$. (b) A parallax of ten times the error, $0.223\ \mathrm{mas}$, belongs to $d = \qty{4.49}{kpc}$. In @ex:dst-gaia-g15 the limit is $\qty{3.2}{kpc}$, so it moves out by $\sqrt{66/34} = 1.39$ times. (c) $1.393^3 = 2.7$. (d) The zero point is a systematic error of the instrument, not noise, so it does not fall as one over the square root of the time. A star at $\qty{5}{kpc}$ has $\varpi = 0.2\ \mathrm{mas}$. Its random error in DR4 is $0.022/0.2 = 11$ percent, and a zero point of $-17$ µas left uncorrected would add a bias of 8.5 percent. Far away, the correction of the zero point matters as much as the extra months.
:::

::: answer exr:dst-hyades-data
(a) $\bar\varpi = 20.78\ \mathrm{mas}$, $s = 1.30\ \mathrm{mas}$, uncertainty $0.37\ \mathrm{mas}$. (b) $\qty{48.1}{pc} \pm \qty{0.9}{pc}$. (c) $\qty{48.3}{pc}$. (d) They agree to 1.1 combined standard deviations. (e) The spread is the depth of the cluster.
:::

::: solution exr:dst-hyades-data
(a) The 12 parallaxes add to 249.34 mas, so $\bar\varpi = 20.778\ \mathrm{mas}$. Their standard deviation is $s = 1.297\ \mathrm{mas}$, and the uncertainty of the mean is $s/\sqrt{12} = 0.374\ \mathrm{mas}$. (b) $d = 1/(20.778\ \mathrm{mas}) = \qty{48.13}{pc}$. The relative error is $0.374/20.778 = 1.8$ percent, so $\delta d = \qty{0.87}{pc}$. (c) The mean of the 12 values of $1/\varpi_i$ is $\qty{48.31}{pc}$, 0.4 percent larger. The curve $1/\varpi$ bends upwards, so a star with a small parallax adds more distance than a star with a large one takes away, @fig:dst-inverse-bias. (d) $(48.13 - 47.15)/\sqrt{0.87^2 + 0.24^2} = 0.98/0.90 = 1.1$, so they agree. (e) The median error bar is $0.09\ \mathrm{mas}$, but the parallaxes spread by $1.30\ \mathrm{mas}$. The spread comes from the depth of the cluster: its stars lie a few parsecs nearer or farther than its centre. The uncertainty of the mean comes from that spread, not from the error bars.
:::

::: answer exr:dst-61cyg
(a) $\qty{3.497}{pc}$. (b) $\qty{87.6}{km/s}$. (c) $\qty{109.6}{km/s}$ at $\qty{53.0}{°}$. (d) 682 years.
:::

::: solution exr:dst-61cyg
(a) $d = 1/(286.0\ \mathrm{mas}) = \qty{3.497}{pc}$. (b) By @eq:dst-tangential, $v_\mathrm{t} = 4.74 \times 5.282 \times 3.497 = \qty{87.55}{km/s}$. (c) By @eq:dst-space-velocity,
$$ v = \sqrt{(\qty{65.97}{km/s})^2 + (\qty{87.55}{km/s})^2} = \qty{109.6}{km/s} , $$
and $\tan\theta = 87.55/65.97$ gives $\theta = \qty{53.0}{°}$. The star comes towards us at this angle from the line of sight. (d) One degree is $\qty{3600}{″}$, and $3600/5.282 = 682$ years.
:::

::: answer exr:dst-barnard-close
(a) $\qty{142.6}{km/s}$. (b) $\qty{1.16}{pc}$. (c) About 9700 years. (d) $\qty{26.0}{″}$ a year. (e) The pull of the Galaxy and of nearby stars.
:::

::: solution exr:dst-barnard-close
(a) $v = \sqrt{110.47^2 + 90.1^2}\ \mathrm{km/s} = \qty{142.6}{km/s}$. (b) The Sun, the star now and the closest point make a right triangle, with the right angle at the closest point, @fig:dst-exr-barnard-path. Its long side is $d$, and the angle at the star between the path and the line to the Sun is the angle $\theta$ between $v$ and $v_\mathrm{r}$. So $d_\mathrm{min} = d \sin\theta = d\,v_\mathrm{t}/v = \qty{1.828}{pc} \times 90.1/142.6 = \qty{1.155}{pc}$. (c) The star still has to cover the third side, $d \cos\theta = d\,|v_\mathrm{r}|/v = \qty{1.417}{pc} = \qty{4.37e13}{km}$. At $\qty{142.6}{km/s}$ this takes $\qty{3.07e11}{s}$, about 9700 years. (d) At the closest point the whole velocity is across the line of sight, so $\mu = v/(4.74\,d_\mathrm{min}) = 142.6/(4.74 \times 1.155) = \qty{26.0}{″}$ a year, 2.5 times today's value. (e) The model takes the path as straight. Over 9700 years the pull of the Galaxy bends it a little, and the velocities themselves have errors, so the closest distance is good to a few percent at best.
:::

::: answer exr:dst-moving-cluster
(a) See the hint. (b) $\qty{46.2}{pc}$. (c) $\qty{45.7}{pc}$, 1 percent less. (d) About $\qty{1.7}{pc}$.
:::

::: hint exr:dst-moving-cluster
(a) Lines that are parallel in space meet at one point of the sky, in the way that rails seem to meet at the horizon. So the velocity of the star points to the convergent point, and the angle between the velocity and the line of sight is the angle on the sky between the star and that point. Then split $v$ along the line of sight and across it. (d) Find how $\tan\theta$ changes when $\theta$ changes by a small $\delta\theta$, in radians.
:::

::: solution exr:dst-moving-cluster
(a) The velocity $v$ of the star is parallel to the line from the Sun to the convergent point, @fig:dst-exr-convergent. The line of sight to the star makes the angle $\theta$ with that line, so it makes the same angle with $v$. Then $v_\mathrm{r} = v \cos\theta$, $v_\mathrm{t} = v \sin\theta$, and
$$ v_\mathrm{t} = v_\mathrm{r} \tan\theta . $$
(b) $v_\mathrm{t} = \qty{39.83}{km/s} \times \tan(\qty{30.28}{°}) = \qty{23.26}{km/s}$. By @eq:dst-tangential, $d = v_\mathrm{t}/(4.74\,\mu) = 23.26/(4.74 \times 0.1063) = \qty{46.2}{pc}$. (c) $1/(21.87\ \mathrm{mas}) = \qty{45.7}{pc}$. The two methods agree to 1 percent. (d) $\delta\theta = \qty{0.9}{°} = 0.0157$ radians, and $\delta(\tan\theta)/\tan\theta = \delta\theta/(\sin\theta \cos\theta) = 0.0157/(0.504 \times 0.864) = 0.036$. The distance has the same relative error, $0.036 \times \qty{46.2}{pc} = \qty{1.7}{pc}$, and the parallax distance lies well inside it.
:::

::: answer exr:dst-vega
(a) $\qty{7.679}{pc}$, or $\qty{25.04}{ly}$. (b) $m_V - M_V = -0.574$ and $M_V = 0.604$. (c) About 48 times.
:::

::: solution exr:dst-vega
(a) $d = 1/0.13023 = \qty{7.679}{pc}$, and $7.6787 \times 3.2616 = \qty{25.04}{ly}$. (b) By @eq:dst-distance-modulus, $m_V - M_V = 5 \log_{10} 0.7679 = -0.574$, so $M_V = 0.03 + 0.574 = 0.604$. The error of the parallax gives $2.17 \times 0.00036/0.13023 = 0.006$ magnitude. (c) By @eq:dst-absolute-luminosity, $L_V/L_{V,\odot} = 10^{-0.4 \times (0.604 - 4.81)} = 10^{1.683} = 48$. Vega sends out about 48 times as much light in $V$ as the Sun.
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

## Lab: parallax with a phone

::: answer exr:dst-lab-calib
(a) $\qty{3.175e-4}{rad}$, $\qty{0.01819}{°}$ a pixel. (b) 3151 pixels a radian, so $\theta_\mathrm{px} = \qty{3.173e-4}{rad}$, 0.05 percent below (a). (c) $\qty{240}{m} \pm \qty{5}{m}$; the correction is 1 percent. (d) $\qty{476}{m}$; the scale at 1× gives half of it.
:::

::: solution exr:dst-lab-calib
(a) By @eq:dst-lab-scale
$$ \theta_\mathrm{px} = \frac{\qty{7.32}{m}}{\qty{22.0}{m} \times 1048} = \qty{3.175e-4}{rad} = \qty{0.01819}{°} . $$
(b) The points lie on a line through the origin, $n_\mathrm{c} = (\ell/d_\mathrm{c})/\theta_\mathrm{px}$, so the slope is $1/\theta_\mathrm{px}$, the focal length of the camera in pixels. The fit through the origin gives the slope $\sum x n / \sum x^2 = 2314.9/0.73462 = 3151.2$ pixels a radian, with $x = \ell/d_\mathrm{c}$. So $\theta_\mathrm{px} = 1/3151.2 = \qty{3.173e-4}{rad}$, 0.05 percent below (a). The fit uses all six photos, and a wrong distance in one of them shows as a point off the line. (c) By @eq:dst-lab-pixels
$$ d_0 = \frac{\qty{4.00}{m}}{\qty{3.173e-4}{rad} \times 52.0} = \qty{242.4}{m} , $$
with the uncertainty $1.0/52.0 = 1.9$ percent, $\qty{4.7}{m}$, from the shift. By @eq:dst-lab-hill, $1/d = 1/\qty{242.4}{m} + 1/\qty{25000}{m}$ gives $d = \qty{240.1}{m}$. The correction, 1 percent, is half the uncertainty. It costs nothing, so apply it, but an error in the distance of the mountain hardly matters. (d) At 2× each pixel covers half the angle, so $d_0 = 2 \times \qty{242.4}{m} = \qty{484.8}{m}$ and $d = \qty{475.6}{m}$, about $\qty{476}{m}$. The scale at 1× takes each pixel as twice its true angle and gives half the distance.
:::

::: answer exr:dst-lab-baseline
(a) $\qty{30.7}{m}$. (b) $\qty{13.8}{m}$. (c) 30 pairs. (d) No: the scale by itself is 0.509 percent.
:::

::: solution exr:dst-lab-baseline
(a) The shift must be $2.30/0.03 = 76.67$ pixels, the angle $76.67 \times \qty{3.342e-4}{rad} = \qty{0.02562}{rad}$. By @eq:dst-lab-distance, $b = \qty{1200}{m} \times \qty{0.02562}{rad} = \qty{30.7}{m}$. (b) The mean of five pairs scatters by $2.30/\sqrt{5} = 1.029$ pixels, so the shift must be $1.029/0.03 = 34.3$ pixels and $b = \qty{1200}{m} \times 34.3 \times \qty{3.342e-4}{rad} = \qty{13.8}{m}$. (c) The shift is $\qty{20}{m}/(\qty{1200}{m} \times \qty{3.342e-4}{rad}) = 49.9$ pixels. The scale and the baseline, 0.509 and 0.10 percent, are common to all pairs and give $\sqrt{0.509^2 + 0.10^2} = 0.519$ percent, whatever the number of pairs. The mean shift may then add $\sqrt{1 - 0.519^2} = 0.855$ percent, 0.426 pixel. The scatter of 2.30 pixels falls to 0.426 pixel with $(2.30/0.426)^2 = 29.1$ pairs, so 30 pairs. (d) No. The common part of 0.519 percent stays, however many pairs you take. Only a better calibration lowers it.
:::

::: answer exr:dst-lab-two-towers
(a) $d_1 = \qty{301}{m} \pm \qty{10}{m}$ and $d_2 = \qty{752}{m} \pm \qty{29}{m}$. (b) $2.500 \pm 0.067$. (c) $\qty{451}{m} \pm \qty{23}{m}$; as independent, $\pm \qty{31}{m}$.
:::

::: hint exr:dst-lab-two-towers
Split each relative uncertainty into the part of the scale and the baseline, the same for both towers, and the part of the shift, which is not. A common relative error moves both distances, and their difference, by the same fraction.
:::

::: solution exr:dst-lab-two-towers
(a) By @eq:dst-lab-pixels
$$ d_1 = \frac{\qty{6.00}{m}}{\qty{3.325e-4}{rad} \times 60.0} = \qty{300.8}{m} , \qquad d_2 = \frac{\qty{6.00}{m}}{\qty{3.325e-4}{rad} \times 24.0} = \qty{751.9}{m} . $$
The baseline adds 0.33 percent and the scale 3 percent to both. The shifts add $0.6/60.0 = 1.0$ percent and $0.6/24.0 = 2.5$ percent. In quadrature, $d_1$ has 3.18 percent, $\qty{9.6}{m}$, and $d_2$ has 3.92 percent, $\qty{29.5}{m}$. (b) $d_2/d_1 = \Delta n_1/\Delta n_2 = 2.500$: the scale and the baseline cancel, and with them their errors. Only the shifts remain, $\sqrt{1.0^2 + 2.5^2} = 2.69$ percent, so the ratio is $2.500 \pm 0.067$. (c) The difference is $\qty{451.1}{m}$. The common part, $\sqrt{0.33^2 + 3^2} = 3.02$ percent, moves both distances by the same fraction, so it moves the difference by 3.02 percent of itself, $\qty{13.6}{m}$. The shifts are independent and add $\sqrt{(\qty{3.0}{m})^2 + (\qty{18.8}{m})^2} = \qty{19.0}{m}$. Together, $\sqrt{13.6^2 + 19.0^2} = 23.4$, so $d_2 - d_1 = \qty{451}{m} \pm \qty{23}{m}$. Taken as independent, $\sqrt{9.6^2 + 29.5^2} = 31.0$ gives $\pm\qty{31}{m}$, too large: it lets the common error of the scale push $d_1$ and $d_2$ in opposite ways, which it cannot do.
:::
