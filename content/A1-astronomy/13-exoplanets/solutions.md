---
title: Solutions
---

## Check yourself

::: answer chk:exo-ready
1. $P^2 = a^3/M = 1/2$, so $P = 0.707$ years.
2. $v = c\, \Delta\lambda/\lambda = \qty{2.998e8}{m/s} \times 0.0010/656.28 = \qty{457}{m/s}$, away from us.
3. The distances go inversely as the masses, so the heavier star lies $\qty{9}{au} \times 1/3 = \qty{3}{au}$ from the centre of mass.
4. $L/L_\odot = (0.5)^2 \times (4000/5772)^4 = 0.25 \times 0.231 = 0.0577$.
5. $\qty{1361}{W/m^2}/1.52^2 = \qty{589}{W/m^2}$.
:::

::: answer chk:exo-wobble
1. $K$ grows with the mass of the planet, so $10 \times \qty{0.089}{m/s} = \qty{0.89}{m/s}$.
2. $K$ goes as $P^{-1/3}$, so the planet of 4 days swings the star $100^{1/3} = 4.64$ times faster.
3. $m = 2\,M_\mathrm{J}/\sin \qty{30}{°} = 4\,M_\mathrm{J}$.
4. The line is not measured in one pixel. Its shape spreads over several pixels, so its centre can be found to a small part of a pixel. The shifts of thousands of lines are then averaged, and the spectrograph is held in a vacuum at a steady temperature so that it does not drift.
:::

::: answer chk:exo-transits
1. $\delta = (2 \times \qty{6.371e6}{m}/(0.5 \times \qty{6.957e8}{m}))^2 = 0.0366^2 = 0.00134$, or 0.13 percent.
2. $p = \qty{6.957e8}{m}/(0.09 \times \qty{1.496e11}{m}) = 0.052$, about 1 in 19. For a small planet, $T_{14} \approx P R_\star/(\pi a) = 240\,\mathrm{h} \times 0.052/\pi = 3.9$ hours.
3. The edge of the star is darker than its middle. The dip has a round floor, and in the middle it is deeper than $k^2$. A fit that ignores this finds too large a planet.
4. The depth gives $k = R_\mathrm{p}/R_\star = 0.10$, so you need the radius of the star, for example from its distance and luminosity. You also need the mass of the planet, from radial velocities.
:::

::: answer chk:exo-other-methods
1. On the near side of its circle the pulsar is closer to us than its mean place, so each pulse has a shorter path to travel.
2. A young giant is still hot from its formation and glows in the infrared. An old one has cooled, and it is far fainter beside its star.
3. The planet showed itself only while its star passed almost exactly in front of a far star. The two stars drift apart, and they will not line up again.
4. $\alpha = (1.898 \times 10^{27}/1.991 \times 10^{30}) \times 3/20 = 9.53 \times 10^{-4} \times \qty{0.15}{″} = \qty{1.4e-4}{″}$, or 0.14 milli-arcseconds.
:::

::: answer chk:exo-census
1. One telescope can watch tens of thousands of stars at once for transits. Radial velocities must be measured one star at a time.
2. $K$ goes as $P^{-1/3}$, so the ratio is $(11.86 \times 365.25/4)^{1/3} = 1083^{1/3} = 10.3$.
3. Below the valley lie super-Earths of rock and iron. Above it lie mini-Neptunes, with a core wrapped in hydrogen and helium.
4. A hot Jupiter gives a large swing, a high chance of a transit, a large dip and many transits in a short time. The wobble and the transits both find it easily, so its share of the archive is larger than its share of the planets that exist.
:::

::: answer chk:exo-habitable
1. $T_\mathrm{eq}$ goes as $a^{-1/2}$, so $\qty{255}{K}/\sqrt{4} = \qty{128}{K}$.
2. The greenhouse effect. The air lets most sunlight through, but it absorbs much of the infrared from the ground, and warms the surface by about $\qty{33}{K}$.
3. $\sqrt{4} = 2$, so the zone runs from $\qty{1.98}{au}$ to $\qty{3.40}{au}$.
4. The scale height goes as $1/\mu$. Hydrogen and helium, with $\mu = 2.3$, give an air $44/2.3 = 19$ times taller than carbon dioxide, with $\mu = 44$. The ring of air that the light crosses is wider by the same factor.
:::

## Problems

::: answer exr:exo-read-curve
(a) $P = \qty{12.6}{d}$, $K = \qty{38}{m/s}$. (b) $134\,M_\oplus$, or $0.42\,M_\mathrm{J}$. (c) $\qty{0.104}{au}$.
:::

::: solution exr:exo-read-curve
(a) The curve repeats after 12.6 days and swings $\qty{38}{m/s}$ to each side. (b) $M = 0.95 \times \qty{1.989e30}{kg} = \qty{1.89e30}{kg}$ and $P = \qty{1.089e6}{s}$. By @eq:exo-min-mass, $m \sin i = \qty{38}{m/s} \times (\qty{1.089e6}{s}/(2\pi \times \qty{6.674e-11}{N.m^2/kg^2}))^{1/3} \times (\qty{1.89e30}{kg})^{2/3} = \qty{7.98e26}{kg}$. That is $134\,M_\oplus$, or $0.42\,M_\mathrm{J}$. (c) $P = \qty{0.0345}{yr}$, so $a^3 = 0.95 \times 0.0345^2$ and $a = \qty{0.104}{au}$.
:::

::: answer exr:exo-saturn
(a) $\qty{2.75}{m/s}$. (b) About $\qty{15.2}{m/s}$. (c) 19.85 years. (d) At least one orbit of Saturn, about 30 years, and better 60.
:::

::: solution exr:exo-saturn
(a) By @eq:exo-barycentre, $a_\star = (5.683 \times 10^{26}/1.990 \times 10^{30}) \times 9.537 \times \qty{1.496e11}{m} = \qty{4.07e8}{m}$. With $P = 29.46 \times \qty{3.156e7}{s} = \qty{9.30e8}{s}$, $K = 2\pi a_\star/P = \qty{2.75}{m/s}$. (b) When both pull the Sun the same way, $12.5 + 2.75 = \qty{15.2}{m/s}$. (c) $1/P_\mathrm{syn} = 1/11.86 - 1/29.46$, so $P_\mathrm{syn} = 19.85$ years. (d) To find Saturn one must see at least one of its orbits, about 30 years. Two orbits show that the pattern repeats.
:::

::: answer exr:exo-proxima
(a) $1.07\,M_\oplus$. (b) $\qty{0.0486}{au}$. (c) 0.66 of the Earth's. (d) $\qty{229}{K}$; the zone runs from 0.039 to $\qty{0.067}{au}$, so yes.
:::

::: solution exr:exo-proxima
(a) $M = \qty{2.43e29}{kg}$ and $P = \qty{9.67e5}{s}$. By @eq:exo-min-mass, $m \sin i = \qty{1.24}{m/s} \times (\qty{9.67e5}{s}/(2\pi G))^{1/3} \times (\qty{2.43e29}{kg})^{2/3} = \qty{6.37e24}{kg} = 1.07\,M_\oplus$. (b) $P = \qty{0.03064}{yr}$, so $a^3 = 0.122 \times 0.03064^2$ and $a = \qty{0.0486}{au}$. (c) $F/F_\oplus = 0.00155/0.0486^2 = 0.66$. Its true mass is not known, since $\sin i$ is not. (d) By @eq:exo-teq, $T_\mathrm{eq}$ goes as $F^{1/4}$, so $T_\mathrm{eq} = \qty{255}{K} \times 0.656^{1/4} = \qty{229}{K}$. By @eq:exo-hz, with $\sqrt{0.00155} = 0.0394$, the zone runs from $0.99 \times \qty{0.0394}{au} = \qty{0.039}{au}$ to $1.70 \times \qty{0.0394}{au} = \qty{0.067}{au}$. The orbit at $\qty{0.0486}{au}$ lies inside it.
:::

::: answer exr:exo-read-transit
(a) 0.5 percent and 5.4 days. (b) $6.2\,R_\oplus$. (c) $\qty{0.0571}{au}$. (d) 2.9 hours.
:::

::: solution exr:exo-read-transit
(a) The flux falls to 0.995, and the dips come 5.4 days apart. (b) $k = \sqrt{0.005} = 0.07071$, so $R_\mathrm{p} = 0.07071 \times 0.80 \times \qty{6.957e8}{m} = \qty{3.94e7}{m} = 6.2\,R_\oplus$. (c) $P = \qty{0.01478}{yr}$, so $a^3 = 0.85 \times 0.01478^2$ and $a = \qty{0.0571}{au} = \qty{8.54e9}{m}$. (d) For $b = 0$, $T_{14} = P R_\star (1 + k)/(\pi a) = 129.6\,\mathrm{h} \times \qty{5.57e8}{m} \times 1.0707/(\pi \times \qty{8.54e9}{m}) = 2.9$ hours, close to the width of the dips.
:::

::: answer exr:exo-red-dwarf
(a) $8.4 \times 10^{-5}$ for the Sun and 0.59 percent for TRAPPIST-1. (b) 0.018, four times the Earth's 0.0047. (c) The dip is 70 times deeper, and the chance of a transit is higher, with many transits a year.
:::

::: solution exr:exo-red-dwarf
(a) $(R_\oplus/R_\odot)^2 = (6.371/695.7)^2 = 8.4 \times 10^{-5}$. For TRAPPIST-1, divide by $0.119^2$ to get $0.0059$. (b) $p = 0.119 \times \qty{6.957e8}{m}/(0.03 \times \qty{1.496e11}{m}) = 0.018$, against $R_\odot/\qty{1}{au} = 0.0047$ for the Earth, about four times larger. (c) The dip is $1/0.119^2 = 70$ times deeper, so it stands far above the noise. The planet transits more often, every few days rather than once a year, and with a higher chance. The small mass of the star also makes its swing larger, for checks by radial velocity.
:::

::: answer exr:exo-kepler-count
(a) About 140. (b) About 210. (c) Four. (d) Hardly: one transit stands about 4 times above the noise.
:::

::: solution exr:exo-kepler-count
(a) $p = \qty{6.957e8}{m}/(0.05 \times \qty{1.496e11}{m}) = 0.093$, so $150\,000 \times 0.01 \times 0.093 = 140$. (b) $p = 0.0047$, so $150\,000 \times 0.30 \times 0.0047 = 210$. (c) The planet transits once a year, so four times, or three if the first falls shortly before the start. (d) The depth is $84$ parts in a million, for 13 hours. Over 13 hours the scatter falls to $30/\sqrt{13/6} = 20$ parts in a million, so one transit stands about 4 times above the noise. That is too weak to trust. Kepler asked for three transits, which together stand about 7 times above it.
:::

::: answer exr:exo-star-density
(a) $a/R_\star = 10.1$. (b) $\qty{2150}{kg/m^3}$, 1.5 times the Sun's. (c) A dwarf of class K.
:::

::: solution exr:exo-star-density
(a) For $b = 0$, @eq:exo-duration gives $a/R_\star = P (1 + k)/(\pi T_{14}) = 72\,\mathrm{h} \times 1.10/(\pi \times 2.5\,\mathrm{h}) = 10.1$. (b) $P = \qty{2.592e5}{s}$, so $\rho_\star = 3\pi \times 10.08^3/(\qty{6.674e-11}{N.m^2/kg^2} \times (\qty{2.592e5}{s})^2) = \qty{2150}{kg/m^3}$, or 1.5 times the Sun's. (c) Dwarfs smaller than the Sun are denser than it, while a giant has a density thousands of times lower. The star is a dwarf of class K.
:::

::: answer exr:exo-pulsar-mass
(a) $\qty{3.93e5}{m}$. (b) $\qty{0.360}{au}$. (c) $3.40\,M_\oplus$. (d) $4.26\,M_\oplus$.
:::

::: solution exr:exo-pulsar-mass
(a) The pulses run early by the time light takes to cross $a_\star \sin i$, so $a_\star \sin i = c \times \qty{1.31}{ms} = \qty{2.998e8}{m/s} \times \qty{1.31e-3}{s} = \qty{3.93e5}{m}$. (b) $P = \qty{0.1822}{yr}$, so $a^3 = 1.4 \times 0.1822^2$ and $a = \qty{0.360}{au} = \qty{5.38e10}{m}$. (c) By @eq:exo-barycentre, $m \sin i = M\, a_\star \sin i/a = 1.4 \times \qty{1.989e30}{kg} \times \qty{3.93e5}{m}/\qty{5.38e10}{m} = \qty{2.03e25}{kg} = 3.40\,M_\oplus$. (d) $m = 3.40\,M_\oplus/\sin \qty{53}{°} = 4.26\,M_\oplus$.
:::

::: answer exr:exo-contrast
(a) $4.2 \times 10^{-9}$ for Jupiter and $6.7 \times 10^{-10}$ for the Earth. (b) $\qty{0.52}{″}$ and $\qty{0.10}{″}$. (c) $2.3 \times 10^{-6}$. (d) A young planet glows in the infrared, where the star is fainter.
:::

::: solution exr:exo-contrast
(a) For Jupiter, $0.5 \times (\qty{7.149e7}{m}/(5.204 \times \qty{1.496e11}{m}))^2 = 4.2 \times 10^{-9}$. For the Earth, $0.37 \times (\qty{6.371e6}{m}/\qty{1.496e11}{m})^2 = 6.7 \times 10^{-10}$. (b) An orbit of $a$ au seen from $d$ pc spans $a/d$ arcseconds, so $5.204/10 = \qty{0.52}{″}$ and $1/10 = \qty{0.10}{″}$. (c) $L_\mathrm{p}/L_\star = (1.2 \times 7.149 \times 10^{7}/(1.5 \times 6.957 \times 10^{8}))^2 \times (1000/7400)^4 = 0.00676 \times 3.33 \times 10^{-4} = 2.25 \times 10^{-6}$. (d) A planet at $\qty{1000}{K}$ glows most near $\qty{2.9}{\micro m}$, and the star gives out less there. The ratio in the infrared is far better than in visible light, and adaptive optics also works best at long wavelengths.
:::

::: answer exr:exo-archive
(a) About 57 percent, in the copy of 23 December 2026. (b) 0.094 at 4 days and 0.0044 at 400 days. (c) Periods up to 13.5 days. (d) Short periods transit more often and show more transits.
:::

::: solution exr:exo-archive
(a) Of the 4803 planets found by transits, 2745 have $P < \qty{10}{d}$, about 57 percent. Of the 1207 found by radial velocities, only 16 percent do. (b) At 4 days, $a = (4/365.25)^{2/3} = \qty{0.0493}{au}$ and $p = \qty{6.957e8}{m}/\qty{7.38e9}{m} = 0.094$. At 400 days, $a = \qty{1.063}{au}$ and $p = 0.0044$, 21 times smaller. (c) Two transits are sure to fall within 27 days only if $P \le \qty{13.5}{d}$. (d) A survey finds short periods far more easily: they transit more often, and many of their transits fit into one stretch of watching. TESS watches most stars for only 27 days. Even in the four years of Kepler, a planet at 400 days transits only three or four times, and a planet at 4 days more than 300 times.
:::

::: answer exr:exo-hot-jupiters
(a) 4.08 days and 11.9 years. (b) 10.2. (c) 104. (d) They give large swings and frequent, likely transits.
:::

::: solution exr:exo-hot-jupiters
(a) $P = a^{3/2}$ years for a star like the Sun, so $0.05^{3/2} = \qty{0.01118}{yr} = \qty{4.08}{d}$, and $5.204^{3/2} = \qty{11.9}{yr}$. (b) By @eq:exo-k, $K$ goes as $P^{-1/3}$ for the same masses, so $(11.9 \times 365.25/4.08)^{1/3} = 10.2$. (c) $p$ goes as $1/a$, so $5.204/0.05 = 104$. (d) The hot Jupiter swings its star at about $\qty{127}{m/s}$, which spectrographs of the 1990s could see, and its swing repeats in days. Jupiter's own swing of $\qty{12.5}{m/s}$ takes 12 years to repeat. Hot Jupiters orbit only about 1 percent of stars, but they were the easiest to find.
:::

::: answer exr:exo-teq-giants
(a) About $\qty{1270}{K}$. (b) $\qty{1455}{K}$.
:::

::: solution exr:exo-teq-giants
(a) By @eq:exo-teq, $T_\mathrm{eq} = (0.90 \times 1.37 \times \qty{3.828e26}{W}/(16\pi \times \qty{5.670e-8}{W/(m^2 K^4)} \times (\qty{7.93e9}{m})^2))^{1/4} = \qty{1270}{K}$. (b) $T_\mathrm{eq} = \qty{6091}{K}/\sqrt{2 \times 8.76} = \qty{6091}{K}/4.186 = \qty{1455}{K}$.
:::

::: answer exr:exo-zones
(a) 0.443 to $\qty{0.760}{au}$, 0.99 to $\qty{1.70}{au}$, and 4.95 to $\qty{8.5}{au}$. (b) About 204 days. (c) Life on the Earth took billions of years to grow complex.
:::

::: solution exr:exo-zones
(a) $\sqrt{0.20} = 0.447$, so $0.99 \times 0.447 = \qty{0.443}{au}$ and $1.70 \times 0.447 = \qty{0.760}{au}$. For $1.0\,L_\odot$ the edges are 0.99 and $\qty{1.70}{au}$. $\sqrt{25} = 5$, so 4.95 and $\qty{8.5}{au}$. (b) The middle lies at $(0.443 + 0.760)/2 = \qty{0.6015}{au}$, so $P^2 = 0.6015^3/0.70$ and $P = \qty{0.558}{yr} = \qty{204}{d}$. (c) Life on the Earth stayed single cells for about 3 billion years. A billion years may be too short for complex life, and when the star swells the zone moves out past the planets.
:::

::: answer exr:exo-scale-height
(a) $\qty{4.29}{m/s^2}$ and about $\qty{930}{km}$. (b) About 400 parts in a million. (c) $\qty{8.03}{m/s^2}$, $\qty{9.2}{km}$ and 16 parts in a million. (d) The air of WASP-39 b, 25 times easier.
:::

::: solution exr:exo-scale-height
(a) $g = G M/R^2 = \qty{6.674e-11}{N.m^2/kg^2} \times 89.3 \times \qty{5.972e24}{kg}/(14.3 \times \qty{6.371e6}{m})^2 = \qty{4.29}{m/s^2}$. Then $H = \qty{1.381e-23}{J/K} \times \qty{1100}{K}/(2.3 \times \qty{1.661e-27}{kg} \times \qty{4.29}{m/s^2}) = \qty{9.3e5}{m}$, about $\qty{930}{km}$. (b) $2 \times \qty{9.11e7}{m} \times \qty{9.27e5}{m}/(\qty{6.53e8}{m})^2 = 4.0 \times 10^{-4}$, about 400 parts in a million. (c) $g = \qty{8.03}{m/s^2}$ and $H = \qty{1.381e-23}{J/K} \times \qty{250}{K}/(28 \times \qty{1.661e-27}{kg} \times \qty{8.03}{m/s^2}) = \qty{9.2}{km}$. The change of depth is $2 \times \qty{5.86e6}{m} \times \qty{9.25e3}{m}/(\qty{8.28e7}{m})^2 = 1.6 \times 10^{-5}$. (d) WASP-39 b, by a factor of 25: its air is hot, light and puffed up by weak gravity. The air of a rocky planet is a hundred times thinner, and only the small star of TRAPPIST-1 gives it a chance.
:::

::: answer exr:exo-lab-times
(a) $\qty{3.52474}{d}$. (b) $P = \qty{3.524734}{d}$, $T_0 = \qty{2826.78099}{d}$. (c) The residuals lie within 0.14 minutes. (d) The errors of single times average out over all eight.
:::

::: solution exr:exo-lab-times
(a) $(2851.45407 - 2826.78091)/7 = \qty{3.52474}{d}$. (b) A least squares line gives $P = \qty{3.524734}{d}$ and $T_0 = \qty{2826.78099}{d}$, with $P$ uncertain by about $\qty{0.00001}{d}$. (c) The residuals are $-0.12$, $0.14$, $-0.03$, $0.03$, $-0.08$, $0.10$, $0.04$ and $-0.08$ minutes, with a scatter of 0.10 minutes. (d) Each time is uncertain by about 0.09 minutes. Only the first and the last give $P$ to $\sqrt{2} \times 0.09/7 = 0.018$ minutes, or $\qty{0.000013}{d}$. The fit uses all eight times, so the errors partly cancel. The middle times weigh least, so the gain is only a factor of 1.3.
:::

::: answer exr:exo-lab-limb
(a) 0.936. (b) 1.088. (c) 1.62 percent, close to the 1.61 percent measured. (d) The planet covers the bright middle of the disk.
:::

::: solution exr:exo-lab-limb
(a) $\cos\theta = \sqrt{1 - 0.53^2} = 0.848$, so the brightness is $1 - 0.42 \times 0.152 = 0.936$. (b) The mean is $1 - 0.42/3 = 0.860$, so the ratio is $0.936/0.860 = 1.088$. (c) $0.1219^2 \times 1.088 = 0.01617$, or 1.62 percent, close to the 1.61 percent of the light curve. (d) Step 4 took the depth to be $k^2$, as for a disk of even brightness. At the middle of the transit the planet hides a part brighter than the mean, so the dip is 9 percent deeper than $k^2$. The square root of the depth then gives $k$ too large, 0.127 for 0.122.
:::

::: answer exr:exo-program
(a) 0.0100. (b) 0.0125, 1.25 times $k^2$. (c) 2.252 hours, against 2.246 hours from @eq:exo-duration.
:::

::: hint exr:exo-program
Put the planet at the distance $z$ from the centre of the star, in units of $R_\star$. A square at $(x, y)$ on the planet lies at $r^2 = (z + x)^2 + y^2$ from the centre, with $\cos\theta = \sqrt{1 - r^2}$. For (c), take $z = (a/R_\star) \sqrt{\sin^2\phi + \cos^2 i\, \cos^2\phi}$ with $\phi = 2\pi t/P$ and $\cos i = b R_\star/a$.
:::

::: solution exr:exo-program
(a) With 400 squares across the planet and $u = 0$, the program gives a depth of 0.0100 at $z = 0.5$, equal to $k^2$. (b) For $u = 0.6$ the mean brightness of the star is $1 - 0.6/3 = 0.8$, and the middle has the brightness 1. The program gives 0.01248, close to $k^2/0.8 = 0.0125$. It is a little less, since the planet also covers points away from the exact middle. (c) Step $t$ until $z = 1 + k = 1.1$. The program finds $T_{14} = \qty{2.252}{h}$. The formula gives $(\qty{72}{h}/(10\pi)) \times \sqrt{1.1^2 - 0.5^2} = \qty{2.246}{h}$. It treats the path as straight, and the true path curves a little, so the formula falls short by 0.3 percent.
:::
