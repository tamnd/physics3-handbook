---
title: Solutions
---

## Check yourself

::: answer chk:kep-ready
1. The angle is $\qty{90}{°}$: the line that touches the circle is at right angles to the radius at the point of contact. The radius, the line and the line to the centre make a right triangle with the hypotenuse $\qty{5.0}{cm}$, so the line is $\sqrt{5.0^2 - 3.0^2}\ \mathrm{cm} = \qty{4.0}{cm}$ long.
2. $\cos\theta = 0.50$ gives $\theta = \qty{60}{°}$, and $\sin\theta = 0.72$ gives $\theta = \qty{46}{°}$.
3. The ecliptic is the path of the Sun among the stars in a year, the plane of the orbit of the Earth seen on the sky. The Sun moves along it by about $\qty{1}{°}$ a day, $\qty{360}{°}$ in 365 days.
4. $1/T_\mathrm{syn} = 1/T_\mathrm{sid} - 1/T_\mathrm{yr}$. The Sun moves east among the stars while the Moon goes around, so the Moon needs about two more days to catch up with it.
5. $T^2 = a^3$ in years and astronomical units, so $T = 4^{3/2} = 8$ years.
6. A straight line of slope $3/2$, because $\log y = \tfrac{3}{2}\log x$.
:::

::: answer chk:kep-wanderers
1. An outer planet at or near opposition: the Earth is between it and the Sun. An inner planet is never far from the Sun, so it is never high at midnight.
2. It is east of the Sun, so at sunset it stands high in the west, and it sets after the Sun, up to about three hours later.
3. By @eq:kep-synodic-outer, $1/T_\mathrm{syn} = 1/\qty{365.256}{d} - 1/(11.86 \times \qty{365.256}{d})$, so $T_\mathrm{syn} = \qty{399}{d}$.
4. Anticlockwise, the same way as always. Only the line of sight from the faster Earth turns backward.
:::

::: answer chk:kep-copernicus-scale
1. By @eq:kep-inner-radius, $a = \qty{1}{au} \times \sin\qty{30}{°} = \qty{0.50}{au}$.
2. Mars is an outer planet. Its orbit surrounds the Earth, so no line of sight from the Earth touches it, and the elongation of Mars takes every value up to $\qty{180}{°}$.
3. $\theta = \qty{360}{°} \times 90/400 = \qty{81}{°}$, and $a = \qty{1}{au}/\cos\qty{81}{°} = \qty{6.4}{au}$.
4. Each gives the distance of Mercury from the Sun on that day, $\sin\qty{18}{°} = 0.31$ and $\sin\qty{27}{°} = 0.45$ times the distance of the Earth. The two differ, so the distance of Mercury from the Sun changes: its orbit is not a circle about the Sun.
:::

::: answer chk:kep-kepler-laws
1. The second law. The Earth is nearest the Sun in early January, so it moves fastest along its orbit then, and the line from the Earth to the Sun turns fastest among the stars.
2. By @eq:kep-third-years, $a = 8^{2/3}\ \mathrm{au} = \qty{4}{au}$.
3. The least distance is $a(1 - e) = \qty{1.5}{au}$, at the perihelion, and the largest is $a(1 + e) = \qty{4.5}{au}$, at the aphelion.
4. The database computes the period of each small body from its semi-major axis with the third law itself, so the points lie on the line by construction. They check the units. The periods of the planets were timed, so their points test the law.
:::

::: answer chk:kep-au
1. Venus is nearer than the Sun, so its shift between two observers is larger, and it is measured against the face of the Sun, which the observers both see. Timing the transit turns the shift into minutes, and Kepler's ratio $a/a_\oplus$ turns the shift into the solar parallax.
2. $B/a_\oplus = \qty{8000}{km}/\qty{1.496e8}{km} = 5.35 \times 10^{-5}$ radians, or $\qty{11.04}{″}$. By @eq:kep-transit-shift, $\delta = 2.61 \times \qty{11.04}{″} = \qty{28.8}{″}$.
3. The pulse goes there and back, so the distance is the distance light covers in 5.00 minutes, $\qty{300}{s}$. Light crosses $\qty{1}{au}$ in $\qty{499.0}{s}$, so Venus is $300/499.0 = \qty{0.601}{au}$ away.
4. No. Since 2012 the astronomical unit is exactly $\qty{149597870700}{m}$ by definition. What is measured, more precisely each year, is the distance of each planet in metres.
:::

::: answer chk:kep-weighing
1. By @eq:kep-mass-ratio in astronomical units and years, $M/M_\odot = 0.02^3/0.05^2 = 3.2 \times 10^{-3}$.
2. The orbit of the Earth gives the sum $M_\odot + M_\oplus$, and the Earth is 3 millionths of the sum, much less than the errors. To weigh the Earth you need a body that goes around the Earth, such as the Moon or a satellite.
3. For the Earth the ratio $a/a_\mathrm{p}$ is the distance of the Moon in astronomical units, $60.3\,\pi_\odot$, so the mass of the Earth goes as $\pi_\odot^3$, and $1.19^3 = 1.7$. For Jupiter the ratio is an angle seen from the Earth, corrected with distances in astronomical units: no length in metres enters, and the parallax does not either.
4. An orbit measured in metres and seconds gives the product $GM_\odot$, and the tracking of spacecraft measures it to about one part in $10^{10}$. The mass itself needs $G$, which comes from the laboratory with an error of 2 parts in $10^5$.
:::

## Problems

::: answer exr:kep-venus-period
(a) $\qty{224.7}{d}$. (b) Venus 2.60 times, the Earth 1.60 times. (c) Venus repeats its places in the sky every eight years, 2.5 days early.
:::

::: solution exr:kep-venus-period
(a) $1/T_\mathrm{sid} = 1/\qty{583.9}{d} + 1/\qty{365.256}{d}$, so $T_\mathrm{sid} = \qty{224.7}{d}$. (b) Venus goes around $583.9/224.7 = 2.60$ times, the Earth $583.9/365.256 = 1.60$ times: Venus gains exactly one turn. (c) Five synodic periods are $\qty{2919.5}{d}$, and eight years are $\qty{2922.0}{d}$. After eight years Venus is back at nearly the same place relative to the Sun and the stars on the same date, only 2.5 days early. Its pattern of evening and morning appearances repeats every eight years, as the Maya and the Babylonians knew.
:::

::: answer exr:kep-ceres
(a) $\qty{467}{d}$. (b) $\qty{100}{°}$. (c) About three constellations further east.
:::

::: solution exr:kep-ceres
(a) $1/T_\mathrm{syn} = 1/\qty{1}{yr} - 1/\qty{4.60}{yr}$ gives $T_\mathrm{syn} = \qty{1.278}{yr} = \qty{467}{d}$. (b) Ceres moves $\qty{360}{°} \times 1.278/4.60 = \qty{100}{°}$. (c) The opposition moves $\qty{100}{°}$ east along the ecliptic, about three constellations of the zodiac further on.
:::

::: answer exr:kep-jupiter-gaps
(a) $\qty{4310}{d}$ and $\qty{4333}{d}$. (b) 118 for Jupiter and 0.78 for Mars. (c) Time its return to the same star over 12 or 83 years.
:::

::: solution exr:kep-jupiter-gaps
(a) $1/T_\mathrm{sid} = 1/\qty{365.256}{d} - 1/\qty{399.08}{d}$ gives $\qty{4310}{d}$, and 398.88 days give $\qty{4333}{d}$, or 11.86 years. (b) Differentiate $1/T_\mathrm{sid} = 1/T_\mathrm{yr} - 1/T_\mathrm{syn}$: $\delta T_\mathrm{sid}/T_\mathrm{sid}^2 = \delta T_\mathrm{syn}/T_\mathrm{syn}^2$. The factor $(T_\mathrm{sid}/T_\mathrm{syn})^2$ is $(4333/398.9)^2 = 118$ for Jupiter and $(687/780)^2 = 0.78$ for Mars. A shift of 0.2 days in the mean gap moves the period of Jupiter by 23 days. (c) Watch Jupiter against the stars for 12 years, or better for 83 years, which are seven orbits of Jupiter almost exactly. The time to come back to the same star, on the same side of the Sun, gives the sidereal period directly.
:::

::: answer exr:kep-retrograde-rate
(a) $\qty{5.7}{km/s}$, backward. (b) $\qty{0.36}{°}$ a day, to the west. (c) The real speeds differ more. (d) $\qty{0.13}{°}$ a day.
:::

::: solution exr:kep-retrograde-rate
(a) Mars moves $\qty{29.8}{km/s} - \qty{24.1}{km/s} = \qty{5.7}{km/s}$ slower than the Earth, so relative to the Earth it moves backward, against the motion of both. (b) The distance is $\qty{0.524}{au} = \qty{7.84e7}{km}$. The angle per second is $\qty{5.7}{km/s}/\qty{7.84e7}{km} = \qty{7.3e-8}{rad/s}$, or $\qty{0.36}{°}$ a day, to the west. (c) In January 2025 the Earth was near its perihelion and moved at $\qty{30.3}{km/s}$, and Mars, three months before its aphelion and $\qty{1.63}{au}$ from the Sun, at $\qty{22.6}{km/s}$. The difference, $\qty{7.7}{km/s}$, is a third larger than in (a), and it outweighs the larger distance. (d) The distance is $\qty{4.20}{au} = \qty{6.28e8}{km}$, and $(\qty{29.8}{km/s} - \qty{13.1}{km/s})/\qty{6.28e8}{km} = \qty{2.66e-8}{rad/s}$, or $\qty{0.13}{°}$ a day. Horizons gives $\qty{0.14}{°}$ a day at the opposition of 8 December 2024.
:::

::: answer exr:kep-mercury-ellipse
(a) $\qty{0.307}{au}$ and $\qty{0.467}{au}$. (b) $a = \qty{0.387}{au}$, $e = 0.207$. (c) The orbits are not circles.
:::

::: solution exr:kep-mercury-ellipse
(a) $\sin\qty{17.86}{°} = 0.307$ and $\sin\qty{27.83}{°} = 0.467$: from $\qty{0.307}{au}$ to $\qty{0.467}{au}$. (b) $a$ is half the sum, $\qty{0.387}{au}$, and $e = (0.467 - 0.307)/(0.467 + 0.307) = 0.207$. Both agree with the values of today. (c) The derivation takes both orbits as circles. On an ellipse the line of sight that touches the orbit is in general not at right angles to the line from the Sun. The orbit of Mercury is still nearly a circle near each point, so the error is small; the orbit of the Earth changes the distance of the Earth by up to 1.7 percent, which adds a little scatter.
:::

::: answer exr:kep-saturn-quadrature
(a) $\qty{9.75}{au}$ and $\qty{10.49}{au}$. (b) 2 and 10 percent high. (c) 17 percent, about $\qty{1.6}{au}$, for one day. (d) For Mars $\tan\theta$ is small.
:::

::: solution exr:kep-saturn-quadrature
(a) Eastern: $\theta = \qty{360}{°} \times 88.34/378.09 = \qty{84.113}{°}$, $a = \qty{1}{au}/\cos\qty{84.113}{°} = \qty{9.75}{au}$. Western: $\theta = \qty{84.532}{°}$, $a = \qty{10.49}{au}$. (b) The first is 2 percent high and the second 10 percent high, though the two times differ by less than half a day. (c) $a = a_\oplus/\cos\theta$ gives $\delta a/a = \tan\theta\,\delta\theta$, with $\delta\theta = \qty{360}{°} \times \delta t/T_\mathrm{syn}$. One day gives $\delta\theta = \qty{0.952}{°} = \qty{0.0166}{rad}$, and $\tan\qty{84.3}{°} = 10.0$: the error is 17 percent, about $\qty{1.6}{au}$. (d) For Mars $\theta = \qty{49}{°}$, $\tan\theta = 1.15$, and one day of error moves $a$ by only 0.9 percent. Its quadratures are also far from the Sun on the sky and easy to time.
:::

::: answer exr:kep-earth-from-mars
(a) An inner planet. (b) $\qty{41.0}{°}$. (c) 780 days. (d) At opposition.
:::

::: solution exr:kep-earth-from-mars
(a) An inner planet: its orbit is inside the orbit of Mars. (b) $\sin\varepsilon_\mathrm{max} = \qty{1}{au}/\qty{1.524}{au} = 0.656$, so $\varepsilon_\mathrm{max} = \qty{41.0}{°}$. (c) 780 days, the same as Mars seen from the Earth: the time for the same three bodies to come back into the same line. (d) The Earth is between Mars and the Sun, so Mars, seen from the Earth, is at opposition.
:::

::: answer exr:kep-seasons
(a) The strip between the line and the minor axis has the area $2b \times ae$, to first order in $e$. (b) $4eT/\pi$. (c) 7.8 days, against 7.6 days in 2025.
:::

::: solution exr:kep-seasons
(a) The minor axis cuts the ellipse into two halves of area $\pi ab/2$ each. The line through the focus is parallel to it, a distance $ae$ away. Between the two lines lies a strip of width $ae$; for small $e$ its height is nearly the full $2b$, so its area is $2abe$ to first order in $e$. The strip moves from the far half to the near half, so the parts are $\pi ab/2 - 2abe$ and $\pi ab/2 + 2abe$. They differ by $4abe$. (b) By the second law the time to sweep an area is the area divided by $\pi ab$, times $T$. The two times are $T(1/2 \mp 2e/\pi)$, and they differ by $4eT/\pi$. (c) $4 \times 0.0167 \times \qty{365.26}{d}/\pi = \qty{7.8}{d}$. The measured 7.6 days is a little less, because the line of the equinoxes is $\qty{13}{°}$ off the line at right angles to the major axis. The longer half is the one that holds the aphelion, the northern summer.
:::

::: answer exr:kep-sedna
(a) 12 700 years. (b) $e = 0.860$, $Q = \qty{1012}{au}$. (c) 13.3. (d) 5.8 days.
:::

::: solution exr:kep-sedna
(a) By @eq:kep-third-years, $T = 544^{3/2}\ \mathrm{yr} = 12\,700\ \mathrm{yr}$. (b) $q = a(1 - e)$ gives $e = 1 - 76.2/544 = 0.860$. Then $Q = a(1 + e) = 2a - q = \qty{1012}{au}$. (c) At each end of the major axis the area swept in a short time $\mathrm{d}t$ is $\tfrac12 rv\,\mathrm{d}t$, and the second law makes it the same at both ends. So $v_q/v_Q = Q/q = 1012/76.2 = 13.3$. (d) Light takes $\qty{499.0}{s}$ for each astronomical unit, so $1012 \times \qty{499.0}{s} = \qty{5.05e5}{s}$, 5.8 days.
:::

::: answer exr:kep-mars-parallax
(a) $\qty{5.78e7}{km}$. (b) $\qty{1.52e8}{km}$ and $\qty{8.65}{″}$. (c) 8 percent.
:::

::: solution exr:kep-mars-parallax
(a) The shift in radians is $25/206\,265 = 1.212 \times 10^{-4}$, and the distance is $\qty{7000}{km}/(1.212 \times 10^{-4}) = \qty{5.78e7}{km}$. (b) This is 0.38 au, so $\qty{1}{au} = \qty{5.78e7}{km}/0.38 = \qty{1.52e8}{km}$. The solar parallax is $\qty{6378}{km}/\qty{1.52e8}{km} = 4.196 \times 10^{-5}$ in radians, which is $\qty{8.65}{″}$. (c) The distance goes as the inverse of the shift, so an error of 2 parts in 25 is an error of 8 percent: anything from 141 to 165 million km. Cassini and Richer's $\qty{9.5}{″}$ is 8 percent above the true value, an error of this size.
:::

::: answer exr:kep-radar-power
(a) About 1700 times. (b) The echo is strongest there, and at superior conjunction Venus is also behind the Sun. (c) $\qty{499.005}{s}$.
:::

::: solution exr:kep-radar-power
(a) $(1.73/0.27)^4 = 6.41^4 = 1700$. (b) The echo of 1961 was barely above the noise at the least distance. Near superior conjunction it would be 1700 times weaker still, and the beam would have to pass next to the Sun, which is a strong source of radio noise. (c) $\qty{149597870700}{m}/\qty{299792458}{m/s} = \qty{499.005}{s}$, a number with no error, since both numbers are fixed by definition.
:::

::: answer exr:kep-mars-mass
(a) $\qty{6.43e23}{kg}$. (b) $3.23 \times 10^{-7}$, one part in 3.1 million. (c) 0.108 of the mass of the Earth.
:::

::: solution exr:kep-mars-mass
(a) $T = 0.3187 \times \qty{86400}{s} = \qty{2.754e4}{s}$. By @eq:kep-mass,
$$ M = \frac{4\pi^2 \times (\qty{9.375e6}{m})^3}{\qty{6.674e-11}{N.m^2/kg^2} \times (\qty{2.754e4}{s})^2} = \qty{6.43e23}{kg} . $$
The mass of Phobos is negligible. (b) $a = 9375/(1.496 \times 10^8) = \qty{6.267e-5}{au}$ and $T = 0.3187/365.256 = \qty{8.725e-4}{yr}$. Then $M/M_\odot = (6.267 \times 10^{-5})^3/(8.725 \times 10^{-4})^2 = 3.23 \times 10^{-7}$. (c) $6.43 \times 10^{23}/5.972 \times 10^{24} = 0.108$. Mars has about a tenth of the mass of the Earth.
:::

::: answer exr:kep-newton-earth
(a) $3.03 \times 10^{-6}$, about $1/330\,000$. (b) $5.16 \times 10^{-6}$, about $1/194\,000$. (c) 1.70. (d) No: it explains most of the error, but not all.
:::

::: solution exr:kep-newton-earth
(a) The ratio of the radius of the orbit of the Moon to the astronomical unit is $60.27\,\pi_\odot = 60.27 \times 8.794/206\,265 = 0.002\,570$. The period is $27.32/365.26 = \qty{0.07480}{yr}$. Then $M/M_\odot = 0.002\,570^3/0.074\,80^2 = 3.03 \times 10^{-6}$. (b) With $\qty{10.5}{″}$ the ratio is $0.003\,068$, and $M/M_\odot = 0.003\,068^3/0.074\,80^2 = 5.16 \times 10^{-6}$. (c) $5.16/3.03 = 1.70$, and $(10.5/8.794)^3 = 1.70$. Only the radius depends on the parallax, and it enters cubed. (d) The parallax makes the Earth 1.7 times too heavy, and Newton's $1/169\,282$ is 1.97 times the true value. The rest of his error came from his other inputs, and the parallax by itself gives $1/194\,000$, not his value.
:::
