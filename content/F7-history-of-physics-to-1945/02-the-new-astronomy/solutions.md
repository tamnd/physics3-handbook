---
title: Solutions
---

## Check yourself

::: answer chk:nas-before-1600
1. The evenness of a circular motion should take place about the centre of its own circle, not about another point such as the equant [@brahe1922, p. 156].
2. The Moon and the Sun go round the Earth, and the sphere of the stars turns about it. Mercury, Venus, Mars, Jupiter and Saturn go round the Sun.
3. The parallax is $(R/d)\sin z$, so it depends on the zenith angle as well as on the distance. Only at the same $z$ does the ratio of two parallaxes give the ratio of the distances.
:::

::: answer chk:nas-mars
1. At opposition the Sun, the Earth and Mars lie on one line. So Mars is seen from the Earth in the same direction as from the Sun. The condition is that the moment is the moment of opposition, and that the small tilt of the orbit of Mars is ignored.
2. Its distances from the Sun were wrong. The latitudes gave an eccentricity of the Sun between 8 000 and 9 943 parts, not 11 332 [@kepler1860, p. 258]. Kepler had called the circle only a stand-in that matched the observations it was fitted to.
3. The error grows as $e^2$, so a third of the eccentricity gives a ninth of the error, about 0.9′.
:::

::: answer chk:nas-moons
1. Galileo's largest distance is 14′, and in every observation the second star from Jupiter is at 8′ or less. So a star at 9′ or more can only be the outer moon. The condition is that each moon keeps a fixed largest distance, so that the inner moons stay within 8′.
2. The amplitude, $A$, $B$ and the scatter would all be 1.34 times too large. The period, and its uncertainty, would not change.
3. The elongations are measured from the line from the Earth to Jupiter, and that line turns as the Earth and Jupiter move. The period of the orbit is measured against fixed directions.
:::

::: answer chk:nas-marius
1. Galileo's. Marius's 29 December 1609 was in the Julian calendar, which ran ten days behind, so it was 8 January 1610 in Galileo's calendar, the night after Galileo's first.
2. They counted the returns of each moon over months and years to the line from the Earth through Jupiter. Over years that line follows the line from the Sun to Jupiter, which turns once in Jupiter's period. Returns to a turning line come once in the synodic period.
3. Rounding to a whole minute gives the same error, with a standard deviation of 0.29, at every distance. The relative error $0.29/a$ is about 10 percent at 3 and 2 percent at 13, so the inner moon's distance is the least certain on the logarithmic scale.
:::

::: answer chk:nas-reception
1. His book's statement that he saw four spots by Jupiter. Horizons puts four moons from 1.1′ to 5.7′ from Jupiter that evening, one east and three west, all clear of the disk. Following the spots for several nights would have settled it: moons go with Jupiter and change sides, and reflections do not.
2. So that neither could be led by what the other drew or said. When two drawings made apart agree, they count as two witnesses and not one.
3. In Tycho's system the planets go round the Sun and the Sun goes round a resting Earth, so moons round Jupiter and the phases of Venus happen there too. The two systems give the same directions from the Earth (@sec:nas-before-1600).
:::

## Problems

::: answer exr:nas-equant
(a) $(0.1, 0.99499)$. (b) $84.26°$ from $C$, $78.63°$ from the Earth. (c) Behind, by $11.37°$.
:::

::: solution exr:nas-equant
(a) The line from $Q$ at $90°$ is the vertical line $x = 0.1$. It meets the circle $x^2 + y^2 = 1$ at $y = \sqrt{1 - 0.01} = 0.99499$. (b) From $C$ the angle is $\arctan(0.99499/0.1) = 84.26°$. From the Earth at $(-0.1, 0)$ it is $\arctan(0.99499/0.2) = 78.63°$. (c) A uniform motion about $C$ would be at $90°$. Seen from the Earth the planet is at $78.63°$, so it is $11.37°$ behind. On this side of the circle, the side of the equant, the planet is far from the Earth and moves slowly.
:::

::: answer exr:nas-frames
(a) Both give $\mathbf{r}_\mathrm{P} - \mathbf{r}_\mathrm{E}$. (b) 0.52 au and 2.52 au. (c) The centres are 1 au apart and $1.52 - 1 < 1 < 1.52 + 1$.
:::

::: solution exr:nas-frames
(a) With the Sun at the origin, the Earth is at $\mathbf{r}_\mathrm{E}$ and Mars at $\mathbf{r}_\mathrm{P}$, so Mars seen from the Earth is at $\mathbf{r}_\mathrm{P} - \mathbf{r}_\mathrm{E}$. With the Earth at the origin, the Sun is at $-\mathbf{r}_\mathrm{E}$ and Mars at $-\mathbf{r}_\mathrm{E} + \mathbf{r}_\mathrm{P}$, the same vector. (b) The distance $|\mathbf{r}_\mathrm{P} - \mathbf{r}_\mathrm{E}|$ is least when the two vectors point the same way, at opposition: $1.52 - 1 = \qty{0.52}{au}$. It is greatest when they point opposite ways, at conjunction: $1.52 + 1 = \qty{2.52}{au}$. (c) The circle of the Sun has its centre at the Earth and radius 1 au. The circle of Mars has its centre at the Sun, 1 au from the Earth, and radius 1.52 au. Two circles with radii $r_1$ and $r_2$ and centres a distance $c$ apart cross when $|r_2 - r_1| < c < r_1 + r_2$. Here $0.52 < 1 < 2.52$, so they cross. Since $1.52 > 1$, the circle of Mars also encloses the Earth, as in Tycho's drawing [@brahe1922, p. 158].
:::

::: answer exr:nas-moon-parallax
(a) 66.1′. (b) 11.46′. (c) $60.60°$ and $60.77°$, the same within $0.2°$.
:::

::: solution exr:nas-moon-parallax
(a) $\sin\pi = 1/52$, so $\pi = 1.1019° = 66.1'$. (b) $\sin\pi = 1/300$, so $\pi = 0.19099° = 11.46'$. (c) From @eq:nas-daily-parallax, $\sin z = (d/R)\sin\pi$. At 52 radii, $\sin z = 52 \sin 0.96° = 0.8712$, so $z = 60.60°$. At 300 radii, $\sin z = 300 \sin(10/60)° = 0.8727$, so $z = 60.77°$. The two angles agree within $0.2°$. So Tycho's two parallaxes follow the rule that parallax falls as $1/d$ at a fixed zenith angle.
:::

::: answer exr:nas-upper-air
(a) About 78′, or $1.3°$. (b) About 24 times the observed hold-back. (c) $5.739°$ and $5.730°$: the condition changes the result by 0.17 percent.
:::

::: solution exr:nas-upper-air
(a) The hold-back goes as $1/d$, so at 10 radii it is $15' \times 52/10 = 78'$, or $1.3°$. (b) $78/3.2 = 24$. So a comet in the upper air would have been held back by more than a degree, far more than Tycho saw. (c) With $d = 10\,R$ and $z = 90°$, $\sin\pi = 0.1$ gives $\pi = 5.739°$. The small-angle form gives $0.1$ rad $= 5.730°$. They differ by 0.17 percent, so the condition $d \gg R$ does not change the conclusion here.
:::

::: answer exr:nas-signs-mars
(a) I: $66.4764°$; V: $214.3833°$. (b) I: $55.8253°$; V: $224.3072°$. (c) I: $+10.6511°$, ahead; V: $-9.9239°$, behind.
:::

::: solution exr:nas-signs-mars
(a) Gemini is the third sign, so I is at $60° + 6° + 28/60° + 35/3600° = 66.4764°$. Scorpio is the eighth, so V is at $210° + 4° + 23/60° = 214.3833°$. (b) The mean longitudes count whole signs of $30°$: $30° + 25° + 49/60° + 31/3600° = 55.8253°$, and $210° + 14° + 18/60° + 26/3600° = 224.3072°$. (c) For I, $66.4764° - 55.8253° = +10.6511°$, so Mars stands ahead of its mean place. For V, $214.3833° - 224.3072° = -9.9239°$, so it stands behind.
:::

::: answer exr:nas-mean-motion
(a) 8 531 days. (b) 12 turns and $151.1781°$, so $4471.1781°$. (c) $\qty{686.879}{d}$. (d) $\qty{686.929}{d}$.
:::

::: solution exr:nas-mean-motion
(a) From 18 November 1580 to 18 November 1604 are 24 Julian years, $24 \times 365.25 = 8766$ days. From 28 March to 18 November 1604 are $3 + 30 + 31 + 30 + 31 + 31 + 30 + 31 + 18 = 235$ days. So the gap is $8766 - 235 = 8531$ days. (b) With a period near 687 days, $8531/687 \approx 12.4$, so Mars made 12 whole turns and a part. The mean longitudes give the part: $207.0033° - 55.8253° = 151.1781°$. The whole angle is $12 \times 360° + 151.1781° = 4471.1781°$. (c) $T = 8531 \times 360/4471.1781 = \qty{686.879}{d}$. (d) Opposition I fell at 1 h 31 min and opposition XII at 16 h 23 min, so the gap is longer by 14 h 52 min, or $\qty{0.6194}{d}$. With $\qty{8531.6194}{d}$, $T = 8531.6194 \times 360/4471.1781 = \qty{686.929}{d}$. The modern mean motion gives $\qty{686.980}{d}$ [@standish2026], so the hours bring the period from 0.101 d to 0.051 d of it.
:::

::: answer exr:nas-inequality
(a) About $10.4°$, so $e \approx 0.091$. (b) Perihelion near $329°$, aphelion near $149°$, within a degree of Kepler's $148.74°$. (c) About 2 percent smaller than Kepler's.
:::

::: solution exr:nas-inequality
(a) The fitted amplitude is $10.40° = 0.1816$ rad. So $2e = 0.1816$ and $e = 0.0908$. (b) The curve crosses zero going up at $L = 329.0°$, the perihelion. The aphelion is opposite, at $149.0°$. Kepler's aphelion for 1582, 148°44′, is $148.74°$, a quarter of a degree away. (c) $0.0908$ is 2 percent below $0.09264$. The formula keeps only the terms of first order in $e$. The next term, $\tfrac{5}{4}e^2 \sin 2(L - L_\mathrm{p})$, reaches about $0.6°$, and the points scatter about the sine by $0.43°$. We fitted the same sine to the exact motion on Kepler's ellipse, at the same twelve mean longitudes. It also gives an amplitude of $10.40°$. So the shortfall comes from the terms left out of the formula and from the spacing of the twelve points, not from the observations.
:::

::: answer exr:nas-lunula-modern
(a) 437 parts. (b) 9 340 parts. (c) About 21 times; the offset moves directions at first order in $e$, the lunula only at second order.
:::

::: solution exr:nas-lunula-modern
(a) $b/a = \sqrt{1 - 0.0934^2} = 0.995629$, so $1 - b/a = 0.004371$, or 437 parts of 100 000. (b) $ae = 0.0934$, or 9 340 parts. (c) $9340/437.1 = 21.4$. The offset of the Sun makes Mars run up to about $2e$ radians, some $10°$, ahead of or behind its mean place, as in @tbl:nas-oppositions. The lunula changes the width of the orbit by a term in $e^2$. It changes the directions by a few minutes of arc only, as in @fig:nas-eight-minutes.
:::

::: answer exr:nas-other-planets
Jupiter about 2.1′, Saturn about 2.7′, Venus about 0.04′. Jupiter and Saturn lie at the limit of Tycho's 2′; Venus lies far below it.
:::

::: hint exr:nas-other-planets
@sec:nas-mars states that the largest error of the bisected circle grows as $e^2$, for a small $e$. Scale the 8′ of Mars by the square of the ratio of the eccentricities.
:::

::: solution exr:nas-other-planets
With the error $\propto e^2$ and 8′ for Mars: Jupiter $8' \times (0.0484/0.0934)^2 = 2.1'$, Saturn $8' \times (0.0539/0.0934)^2 = 2.7'$, Venus $8' \times (0.0068/0.0934)^2 = 0.04'$. The leading term of the difference is $(e^2/4)\sin 2M$ in radians, which gives 7.5′ for Mars, 2.0′ for Jupiter and 2.5′ for Saturn. A full computation like that of @fig:nas-eight-minutes, with $e$ for both the circle and the ellipse, gives 2.2′ for Jupiter and 2.8′ for Saturn. These sit at the edge of Tycho's 2′. To show them, an observer would need many observations near the octants. For Jupiter and Saturn those come slowly, since their periods are 12 and 29 years. For Venus the error is fifty times smaller than the observations could show. So Kepler's "smaller therefore in the others" holds for these planets, and Mars was the planet that could decide.
:::

::: answer exr:nas-quote
(a) The circle with the bisected eccentricity. (b) On page 400, from the argument that the true path lies between a circle and an oval that err by equal amounts. (c) For example: "Eight minutes of arc ruled out the bisected circle for Mars. In Kepler's words, they led the way to the reform of astronomy."
:::

::: solution exr:nas-quote
(a) On page 258 Kepler says that he would have corrected the hypothesis of chapter 16 "by bisecting the eccentricity" if 8′ could be neglected [@kepler1860, p. 258]. The 8′ rule out that circle. The vicarious circle had already failed in its distances. (b) The ellipse comes much later. On page 400 the circle of chapter 43 errs by excess and the oval of chapter 45 by defect, in equal amounts. Between them lies only another ellipse, with half the lunula, 429 parts [@kepler1860, p. 400]. (c) The student's "showed that the orbit is an ellipse" claims more than page 258. The 8′ showed that a circle would not do. Kepler says only that they "led the way to the reform of the whole of astronomy".
:::

::: answer exr:nas-sunset
(a) 16.876 h UT. (b) 17.668 h, about 17 h 40 min local mean time. (c) 1.141 h later; Callisto moves at most 0.17′.
:::

::: solution exr:nas-sunset
(a) $15.876 + 1 = \qty{16.876}{h}$ UT. (b) $11.877° \times \qty{4}{min} = \qty{47.5}{min} = \qty{0.792}{h}$, so the local mean time is $16.876 + 0.792 = \qty{17.668}{h}$, about 17 h 40 min. (c) $17.017 - 15.876 = \qty{1.141}{h}$. The fastest motion of Callisto, at the middle of its swing, is $2\pi \times 9.31'/\qty{16.68}{d} = 3.51'$ a day, or $0.146'$ an hour. In 1.141 h that is $0.167'$, far below the one or two minutes of Galileo's measurement.
:::

::: answer exr:nas-two-maxima
About 16 days from the first pair and about 15 days from the second.
:::

::: solution exr:nas-two-maxima
From 25 January to 2 February is 8 days, so the period is about 16 days. From 10 February to 17 or 18 February is 7 or 8 days, so the period is about 14 to 16 days. A greatest distance falls somewhere between Galileo's observations, so each half period is uncertain by about a day. The fit of @sec:nas-moons uses all 27 distances and gives $\qty{16.613}{d} \pm \qty{0.159}{d}$.
:::

::: answer exr:nas-scale
(a) Every term gains a factor $k^2$. (b) The best $T$ and its uncertainty stay; the amplitude and $s$ become $k$ times larger. (c) 8.92′, 4 percent below 9.31′.
:::

::: solution exr:nas-scale
(a) For the new data $x_i' = k x_i$, so $x_i' - kA\sin(2\pi t_i/T) - kB\cos(2\pi t_i/T) = k\bigl(x_i - A\sin(2\pi t_i/T) - B\cos(2\pi t_i/T)\bigr)$. Each square gains $k^2$, and so does the sum. (b) For each $T$, the least $S$ of the new data is $k^2$ times the least $S$ of the old data, at $kA$ and $kB$. So the $T$ with the least $S$ is the same, and the amplitude $\sqrt{A^2 + B^2}$ becomes $k$ times larger. The scatter $s = \sqrt{S/(n - 3)}$ also becomes $k$ times larger. The uncertainty of $T$ is unchanged. The factor $s^2$ grows by $k^2$. So does the square of the slope of the model in $T$, which is proportional to $A$ and $B$. (c) $11.97'/1.342 = 8.92'$, 4 percent below the 9.31′ of Horizons. The mean of the 27 ratios is not the same as the ratio of the two amplitudes. The 27 points lie near the greatest distances, and the distance of Jupiter changed during the weeks.
:::

::: answer exr:nas-callisto-radius
(a) 9.48′. (b) 13.2 diameters. (c) About $\qty{2.38e6}{km}$. (d) By 15.0 percent.
:::

::: solution exr:nas-callisto-radius
(a) $1\,882\,700/(4.5641213 \times 149\,597\,870.7) = 0.0027574$ rad, which is $0.0027574 \times 3437.75' = 9.479'$. (b) $9.479 \times 60/43.195 = 13.17$ diameters. (c) The angle scales with the radius, so $1\,882\,700 \times 11.971/9.479 = \qty{2.378e6}{km}$. That is the radius of the orbit that Galileo's minutes would imply if they had no scale error. (d) The swing goes as $1/\Delta$, so it shrank by the factor $4.275/5.030 = 0.850$, or by 15.0 percent.
:::

::: answer exr:nas-calendars
(a) 8 January 1610. (b) 28 December 1609. (c) 20 August 1610.
:::

::: solution exr:nas-calendars
The Gregorian date is the Julian date plus ten days in 1610. (a) 29 December plus ten days runs past the 31st by eight days, so 8 January 1610. (b) 7 January minus ten days is 28 December 1609. (c) 30 August minus ten days is 20 August 1610. A date in a letter of the time is not fixed until we know which calendar its writer used, which is why Kepler wrote "new style".
:::

::: answer exr:nas-synodic-io
(a) $\qty{1.76986}{d}$ and $\qty{16.75354}{d}$. (b) 1.0 min and 93 min. (c) His period of Io matches the synodic one to 0.1 min, ten times closer than the gap between the two periods; for Callisto the gap is 22 times his error.
:::

::: solution exr:nas-synodic-io
(a) For Io, $1/T_\mathrm{syn} = 1/1.769138 - 1/4332.589 = 0.565247 - 0.000231 = 0.565016$, so $T_\mathrm{syn} = \qty{1.76986}{d}$. For Callisto, $1/16.689003 - 1/4332.589 = 0.0596891$, so $T_\mathrm{syn} = \qty{16.75354}{d}$. (b) The differences are $0.000723 \times 1440 = 1.0$ minutes for Io and $0.06453 \times 1440 = 93$ minutes for Callisto. The difference grows about as $T_\mathrm{sid}^2/T_\mathrm{J}$, so the slow moon shows it most. (c) Marius had no word for the two periods, but his numbers decide which one he measured. His Io differs from the synodic period by 0.1 minute and from the sidereal one by 1.1 minutes. His Callisto differs from the synodic period by 4.2 minutes and from the sidereal one by 97 minutes.
:::

::: answer exr:nas-modern-law
(a) $k = 1.5001$. (b) $\qty{16.6861}{d}$, 4.1 minutes short. (c) The modern distances are known to better than a part in a thousand, Marius's only to the nearest whole diameter.
:::

::: solution exr:nas-modern-law
(a) $k = \ln(16.689003/1.769138)/\ln(1\,882\,799/421\,769) = \ln 9.43342/\ln 4.46405 = 2.24426/1.49606 = 1.5001$. (b) $T = 1.769138 \times 4.46405^{1.5} = 1.769138 \times 9.43180 = \qty{16.6861}{d}$. That is $\qty{0.0029}{d}$, or 4.1 minutes, shorter than the true period, 2 parts in 10 000. (c) In @ex:nas-two-moons a shift of the inner distance by half a minute moved $k$ from 1.36 to 1.71. Here the distances are known so well that $k$ is fixed to the fourth decimal. The law did not change; the measurements of distance did.
:::

::: answer exr:nas-lean
(a) Callisto 0.457 diameters in 1610, Ganymede 0.352, Callisto 0.614 on the other side in 1614. (b) 19.7″. (c) The Earth crossed the planes of the orbits in August and September 1611.
:::

::: solution exr:nas-lean
(a) Seen from a height $\beta$ above the plane of a circle of radius $a$, the circle looks like an ellipse with semi-minor axis $a\sin\beta$. A moon in front of or behind Jupiter stands that far from the line. For Callisto in 1610, $13.17 \sin 1.99° = 0.457$ diameters. For Ganymede, $7.49 \sin 2.69° = 0.352$. For Callisto in 1614, $13.17 \sin 2.67° = 0.614$, on the other side. (b) $0.457 \times 43.2'' = 19.7''$, less than half the disk, but easy to see beside a straight line through the moons. (c) The side of the lean depends on whether the Earth is north or south of the plane of the orbits, and the Earth crossed that plane in August 1611 for Callisto and in September 1611 for Ganymede (@sec:nas-marius). Galileo took the orbits to be parallel to the ecliptic, so he read the lean from Jupiter's latitude instead. That gave the wrong dates for the change.
:::

::: answer exr:nas-thirty-times
(a) $3^2 = 9$ and $30^2 = 900$. (b) About 8 times. (c) About 22′, two thirds of the Moon.
:::

::: solution exr:nas-thirty-times
(a) "Nearer" is a ratio of lengths and "larger" a ratio of areas, and an area grows as the square of a length. So three times nearer is nine times larger, and thirty times nearer is 900 times larger, "nearly a thousand". (b) $\sqrt{60} = 7.7$, so "more than sixty times larger" is about eight times nearer. (c) $43.2'' \times 30 = 1296'' = 21.6'$. In the telescope Jupiter looked about two thirds as wide as the Moon looks to the eye, a small disk and not a point, with the moons up to about 14 diameters away.
:::

::: answer exr:nas-horky-night
(a) 2.49 and 9.81 diameters. (b) About 8.7″ an hour, towards Jupiter, from the east. (c) $\varphi = 32.5°$, and 24 h later Io would be 56″ west, 1.65 diameters.
:::

::: solution exr:nas-horky-night
(a) $84/33.9 = 2.49$ and $332/33.9 = 9.81$ diameters. (b) It fell by $91 - 65 = 26''$ in 3 h, so about $8.7''$ an hour. Hour by hour the falls were 6.9″, 8.7″ and 10.4″: Io was speeding up as it came in towards the disk, as a point going round a circle does when it leaves its largest distance. (c) $\cos\varphi = 84/100$, so $\varphi = 32.5°$. A day later $\varphi = 32.5° + 203.4° = 235.9°$, and the distance east is $100'' \cos 235.9° = -56''$: 56″ west, or 1.65 diameters. A moon changes sides, and the pattern of four spots changes from night to night while it stays with Jupiter. Reflections in the glass would keep the same pattern about the bright disk every night. The next evening would have told Horky which he had seen.
:::

::: answer exr:nas-chalk
(a) One observer being led by the other. (b) A fault of the telescope, which both share, such as stars shown as squares. (c) The comparison with Galileo's records of the same days, made with another instrument.
:::

::: solution exr:nas-chalk
(a) If one observer speaks first, the other may see what they are told to see. Drawings made apart keep the two judgements independent, so their agreement means more. (b) Both men looked through the same tube. The Elector complained that it showed stars as squares, and Kepler saw Jupiter, Mars, Mercury and Sirius square too [@kepler1859, pp. 510 to 511]. A fault of the instrument appears in both drawings, and agreement cannot reveal it. (c) Kepler asks the reader to compare his observations with Galileo's of the same days, and he stresses that he had sent his own to no one and seen none of Galileo's [@kepler1859, p. 510]. Another instrument and another observer at another place share neither the fault of the tube nor the expectations of the room.
:::

::: answer exr:nas-lab-cut
(a) 6.8 and 12.1 diameters; yes. (b) No: Ganymede would reach 9.9; a cut from about 10.5 to 14 would be safe. (c) 0.64 and 0.67.
:::

::: solution exr:nas-lab-cut
(a) $7.4 \times 0.913 = 6.8$ and $13.2 \times 0.913 = 12.1$ diameters. The cut at 8 lies above Ganymede's reach, with a margin of 1.2 diameters for the scatter of 0.26, and well below Callisto's. (b) $7.4 \times 1.342 = 9.9$ and $13.2 \times 1.342 = 17.7$. A reading of Ganymede near its largest distance would now pass the cut at 8, and the fit would mix two moons. The cut must lie above 9.9 by a few times the scatter and well below 17.7, so that enough points of Callisto pass: about 10.5 to 14. A cut set in diameters is safe only for a known scale, and the scale is what we did not know in advance. (c) $9/14 = 0.64$ and $8/12.03 = 0.67$. Both cuts keep the outer third of the swing, which is why Galileo's rule and the lab's choose the same kind of points.
:::

::: hint exr:nas-lab-line
Solve the relation for $\omega = 360°(1/T - 1/T_\mathrm{orb})$. Only $T$ is uncertain here, and a small error $\sigma_T$ changes $1/T$ by $\sigma_T/T^2$.
:::

::: answer exr:nas-lab-line
(a) $\omega = 0.125 \pm \qty{0.060}{°/d}$, 2.1 standard errors from zero. (b) $0.100 \pm \qty{0.207}{°/d}$, half a standard error. (c) $\qty{0.120}{°/d}$. (d) Only if your uncertainty of $T$ is well under 0.06 d.
:::

::: solution exr:nas-lab-line
(a) $\omega = 360(1/16.594 - 1/16.690) = 360 \times 0.000347 = \qty{0.125}{°/d}$. Its uncertainty is $360\,\sigma_T/T^2 = 360 \times 0.046/16.594^2 = \qty{0.060}{°/d}$. So $\omega$ lies $0.125/0.060 = 2.1$ standard errors from zero: a hint of the turning line, not a firm measurement. (b) $360(1/16.613 - 1/16.690) = \qty{0.100}{°/d}$, with $360 \times 0.159/16.613^2 = \qty{0.207}{°/d}$. Galileo's numbers are consistent with no turn at all. (c) $360(1/16.598 - 1/16.690) = \qty{0.120}{°/d}$. The simulated value agrees with it within a tenth of its uncertainty. (d) The uncertainty of $T$ grows with the scatter divided by the amplitude. If your scatter is near the model's 0.26 diameters, you reach about two standard errors. If it is five times larger, about 1′ as Galileo's was, $\sigma_T$ is near 0.23 d and the turn is hidden, as it was in 1610. A longer run helps more than more points, since $\sigma_T$ falls roughly as the length of the run to the power 3/2.
:::
