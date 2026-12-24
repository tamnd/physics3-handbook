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
(a) $1.07\,M_\oplus$. (b) $\qty{0.0486}{au}$. (c) 0.66 of the Earth's.
:::

::: solution exr:exo-proxima
(a) $M = \qty{2.43e29}{kg}$ and $P = \qty{9.67e5}{s}$. By @eq:exo-min-mass, $m \sin i = \qty{1.24}{m/s} \times (\qty{9.67e5}{s}/(2\pi G))^{1/3} \times (\qty{2.43e29}{kg})^{2/3} = \qty{6.37e24}{kg} = 1.07\,M_\oplus$. (b) $P = \qty{0.03064}{yr}$, so $a^3 = 0.122 \times 0.03064^2$ and $a = \qty{0.0486}{au}$. (c) $F/F_\oplus = 0.00155/0.0486^2 = 0.66$. Its true mass is not known, since $\sin i$ is not.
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

::: answer exr:exo-program
(a) 0.0100. (b) 0.0125, 1.25 times $k^2$. (c) 2.252 hours, against 2.246 hours from @eq:exo-duration.
:::

::: hint exr:exo-program
Put the planet at the distance $z$ from the centre of the star, in units of $R_\star$. A square at $(x, y)$ on the planet lies at $r^2 = (z + x)^2 + y^2$ from the centre, with $\cos\theta = \sqrt{1 - r^2}$. For (c), take $z = (a/R_\star) \sqrt{\sin^2\phi + \cos^2 i\, \cos^2\phi}$ with $\phi = 2\pi t/P$ and $\cos i = b R_\star/a$.
:::

::: solution exr:exo-program
(a) With 400 squares across the planet and $u = 0$, the program gives a depth of 0.0100 at $z = 0.5$, equal to $k^2$. (b) For $u = 0.6$ the mean brightness of the star is $1 - 0.6/3 = 0.8$, and the middle has the brightness 1. The program gives 0.01248, close to $k^2/0.8 = 0.0125$. It is a little less, since the planet also covers points away from the exact middle. (c) Step $t$ until $z = 1 + k = 1.1$. The program finds $T_{14} = \qty{2.252}{h}$. The formula gives $(\qty{72}{h}/(10\pi)) \times \sqrt{1.1^2 - 0.5^2} = \qty{2.246}{h}$. It treats the path as straight, and the true path curves a little, so the formula falls short by 0.3 percent.
:::
