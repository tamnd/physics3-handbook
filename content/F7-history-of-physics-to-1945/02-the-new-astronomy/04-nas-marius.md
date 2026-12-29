---
title: Marius, the dispute and the names
---

Galileo was not the only one to watch the moons of Jupiter in the winter of 1609 to 1610. Simon Marius of Gunzenhausen printed his own account at Nuremberg in 1614, the *Mundus Iovialis*, "the world of Jupiter discovered in 1609" [@marius1614]. His book gives periods to the second and largest distances in whole minutes. It also gives the moons the names we use. Nine years later Galileo called him a thief in *Il Saggiatore* [@galilei1896, pp. 214 to 217]. This section reads Marius's numbers. It tests his periods and his distances against JPL Horizons, and it tests one of Galileo's charges with the same positions. The leaves of Marius's book have no page numbers, so we cite each leaf by its signature and by the page of the scan.

## Two calendars

Marius dates his first observation to 29 December 1609. That evening he saw three little stars west of Jupiter [@marius1614, leaves )(3r and B4r, scan pp. 22 and 44]. Galileo's first night was 7 January 1610 [@galilei1892, p. 80]. So Marius seems to come first. But the two men used different calendars. Pope Gregory XIII had moved the calendar forward by ten days in 1582, and the Catholic lands took the new calendar. Protestant Germany, where Marius lived, kept the old Julian one. Galileo made the point himself: "the 7th day of January 1610 of us Catholics is the same as the 28th day of December 1609 of those heretics" [@galilei1896, p. 217], our translation.

So Marius's 29 December was Galileo's 8 January, Galileo's second night. On that night Galileo too saw "three little stars, all to the west" [@galilei1892, p. 80], our translation. JPL Horizons gives the same picture. At 16 h UT on 8 January 1610, Io, Europa and Ganymede stood 2.1′, 3.0′ and 4.9′ west of Jupiter [@horizons2026]. Callisto was 10.0′ to the east, and neither man recorded it. The two first records agree with each other and with the sky. Neither proves who looked first, since people may look before they write.

## Marius's periods

Marius found the periods slowly. At first he could fix them only in whole days. In seven or eight months he had about 17 days for the fourth moon, and by the end of 1610 about 7 days for the third. In March 1611 he had 16 d 18 h and 7 d 3 h 53 min [@marius1614, leaves C1v and C2r, scan pp. 47 and 48]. The final values, "from the last correction made by me" [@marius1614, leaf E1v, scan p. 63], our translation, are in @tbl:nas-marius. Galileo printed his periods in 1612, in the *Discorso* on floating bodies. He says that he found them in Rome in April 1611 [@galilei1894, pp. 63 to 64].

| Moon | Marius, 1614 | Galileo, 1612 | Horizons, synodic | Marius − Horizons | Galileo − Horizons |
| --- | --- | --- | --- | --- | --- |
| I, Io | 1 d 18 h 28 min 30 s | 1 d 18½ h | $\qty{1.769860}{d}$ | $\qty{-0.1}{min}$ | $\qty{+1.4}{min}$ |
| II, Europa | 3 d 13 h 18 min 0 s | 3 d 13⅓ h | $\qty{3.554094}{d}$ | $\qty{+0.1}{min}$ | $\qty{+2.1}{min}$ |
| III, Ganymede | 7 d 3 h 56 min 34 s | 7 d 4 h | $\qty{7.166386}{d}$ | $\qty{-3.0}{min}$ | $\qty{+0.4}{min}$ |
| IV, Callisto | 16 d 18 h 9 min 15 s | 16 d 18 h | $\qty{16.753537}{d}$ | $\qty{+4.2}{min}$ | $\qty{-5.1}{min}$ |

: The periods of the four moons of Jupiter by Marius [@marius1614, leaf E1v, scan p. 63] and by Galileo [@galilei1894, pp. 63 to 64], against the synodic periods from JPL Horizons for 1609 to 1618 [@horizons2026]. The differences are in minutes of time. Data set `marius-1614`. {#tbl:nas-marius}

The modern periods in the table are not the periods of the orbits. A moon goes round Jupiter in its sidereal period $T_\mathrm{sid}$, back to the same place among the stars. For Callisto that is 16.689 d. But an observer on the Earth counts the returns of a moon to a line through Jupiter that turns. The line from the Earth to Jupiter swings to and fro about the line from the Sun to Jupiter, by about 11° either way, once a year. Over several years the swings cancel. What is left is the slow turn of the line from the Sun to Jupiter, once in Jupiter's period of $T_\mathrm{J} = \qty{4332.589}{d}$ [@horizons2026]. So the returns counted over years come once in the synodic period $T_\mathrm{syn}$, with respect to the Sun (A1, @sec:kep-wanderers):
$$
\frac{1}{T_\mathrm{syn}} = \frac{1}{T_\mathrm{sid}} - \frac{1}{T_\mathrm{J}} .
$$ {#eq:nas-synodic-moon}
This is the rule of the synodic month (A1, @eq:ems-synodic), with Jupiter in place of the Earth. For Callisto it gives 16.754 d, 1.5 h more than the sidereal period. Marius's periods are within 4.2 minutes of the synodic periods, and Galileo's within 5.1. Both men measured the synodic period, as they had to.

A period good to a minute needs many turns. Suppose Io's period were wrong by one minute. After the 620 turns of three years, the error would add up to more than 10 hours. In that time Io moves through a quarter of its circle, which any observer could see. The fit of @sec:nas-moons used seven weeks, and its uncertainty for Callisto was 0.16 day, about 230 minutes. Marius's error for Callisto, 4.2 minutes, is about a fiftieth of that, because he kept watching for years.

The table also bears on a charge of Galileo's. In *Il Saggiatore* he wrote that Marius took the periods from Galileo's *Lettere solari* and *Discorso* [@galilei1896, p. 217]. Marius's periods of Io and Europa are within 0.1 minute of Horizons, while the printed hours of the *Discorso* are off by 1.4 and 2.1 minutes. Those two values cannot have been copied from the *Discorso*. We have not read the *Lettere solari*.

## A law for the four moons

Marius gives the largest distances of the moons from Jupiter as 3, 5, 8 and 13 minutes, at the mean distance of Jupiter from the Earth [@marius1614, leaves B4v and E2r, scan pp. 45 and 64]. He saw a pattern in them. The distance of the third moon, he wrote, is nearly the mean proportional between those of the fourth and the second, and that of the second between those of the third and the first [@marius1614, leaf E2r, scan p. 64]. Indeed $8^2 = 64$ is close to $13 \times 5 = 65$, and $5^2 = 25$ to $8 \times 3 = 24$. This is a rule about the distances alone.

Kepler joined the distances to the periods. In Book IV of his *Epitome astronomiae Copernicanae* (Linz, 1620) he wrote that the farther a moon can run from Jupiter, the more slowly it returns, "not in the same ratio but in a larger one, namely the sesquialterate of the ratio of the distances of each from Jupiter" [@kepler1866, p. 361], our translation. A sesquialterate ratio is a ratio taken one and a half times. He used the distances of Marius, "3, 5, 8, 13 (or 14 by Galileo)", and Marius's periods in hours. Each ratio of periods, he noted, is larger than the ratio of the distances and smaller than that of their squares, "9, 25, 64, 169 or 196" [@kepler1866, p. 361]. In modern terms the period $T$ and the largest distance $a$ follow
$$
T = C a^k
$$ {#eq:nas-third-law}
with $k = 3/2$. This is Kepler's third law (A1, @sec:kep-kepler-laws), which he had found for the planets.

How well do Marius's numbers fix $k$? Take logarithms: $\ln a = c + m \ln T$, with $m = 1/k$. The periods are known to a few minutes, so the errors lie in the distances. Marius gives them in whole minutes. Rounding to a whole number has a standard deviation of $1/\sqrt{12} = 0.29$, so the error of $\ln a$ is $0.29/a$. A weighted fit of a straight line (F2, @sec:lsq-least-squares) gives
$$
k = 1.615 \pm 0.074, \qquad \chi^2 = 1.68 \text{ for 2 degrees of freedom}.
$$
The value $3/2$ is 1.6 standard errors away, and the $\chi^2$ says that the scatter fits the rounding. A fit without the weights gives $k = 1.53 \pm 0.06$. The weights matter, because rounding 3 to a whole number is an error of up to 17 percent, and rounding 13 only of 4 percent. The modern mean distances and sidereal periods give $k = 1.5001$ [@horizons2026]. @fig:nas-third-law shows both sets of moons.

::: figure fig:nas-third-law {fig=f7-02-third-law width=0.7 alt="A graph with logarithmic axes: the period in days, from 1 to 30, against the largest distance from Jupiter in diameters of Jupiter, from 2 to 20. Four small filled marks, labelled Io, Europa, Ganymede and Callisto, rise from the lower left to the upper right. Around each of them, almost on top of it, is a larger hollow ring. A key at the top left says that the rings are Marius 1614 and the filled marks Horizons. A solid accent line through the filled marks is labelled T proportional to a to the three halves. A dashed line, labelled Marius fit, k equals 1.62, starts a little below it at the lower left, runs a little steeper and meets it near Callisto."}
The four moons of Jupiter on logarithmic axes. Rings: Marius's periods and largest distances [@marius1614, leaves B4v and E1v]. Filled marks: the sidereal periods and mean distances from JPL Horizons, 1609 to 1618 [@horizons2026]. Accent line: slope 3/2 through the modern points. Dashed line: the weighted fit to Marius's points, $k = 1.62$.
:::

The plot uses diameters of Jupiter, and so did Marius in effect. He took the diameter of Jupiter to be 1 minute [@marius1614, scan p. 31]. The modern mean distances are 2.95, 4.69, 7.49 and 13.17 diameters [@horizons2026], close to his 3, 5, 8 and 13. At the mean distance of Jupiter, about 5.2 au, Callisto's 1 882 800 km is only 8.3 true minutes. So Marius's "minutes" count diameters of Jupiter as he saw it. That is our reading, not his words. A distance in diameters does not change as Jupiter comes nearer or goes away, which is why the lab uses it (@sec:nas-moons-lab).

::: example ex:nas-two-moons (Kepler's ratio from two moons)
Use only Marius's innermost and outermost moons: $a = 3$ and 13, $T = \qty{1.769792}{d}$ and $\qty{16.756424}{d}$. Find $k$ in @eq:nas-third-law, and see how much it changes with Galileo's 14 for the outer distance.

*Estimate.* The distances grow by a factor of about 4 and the periods by about 9.5. Since $4^{1.5} = 8$ and $4^2 = 16$, $k$ lies a little above 1.5.

*Solution.* For two moons $C$ cancels: $k = \ln(T_4/T_1)/\ln(a_4/a_1) = \ln 9.468/\ln 4.333 = 2.248/1.466 = 1.533$. With 14 in place of 13, $k = 2.248/\ln 4.667 = 2.248/1.540 = 1.459$.

*Check.* One minute more in the outer distance moves $k$ by 0.07, as much as the uncertainty of the whole fit. If the inner distance lay anywhere from 2.5 to 3.5, $k$ would lie from 1.36 to 1.71. Two whole-minute distances cannot tell $3/2$ from $5/3$. That is why Kepler gave a ratio between two bounds, and why the fit weights each moon by its rounding.
:::

## Galileo's charge

Galileo answered Marius only in 1623. Marius, he wrote, "rashly affirmed" that he had seen the Medicean planets before Galileo [@galilei1896, p. 215], our translation. Galileo also claimed that Marius had not observed them reliably even two years after him [@galilei1896, p. 215]. His proof came from Marius's own book. Marius, as Galileo reports him, wrote that the moons lie on a straight line parallel to the ecliptic only at their greatest distances from Jupiter. Elsewhere they lean to the south in the upper halves of their circles and to the north in the lower halves [@galilei1896, p. 215]. Galileo held that the circles of the moons are parallel to the ecliptic. Then the lean depends on the side of the ecliptic where Jupiter stands. Marius's lean needs Jupiter north of the ecliptic. "When I made my first observations Jupiter was southern, and so it stayed for a long time", and it did not turn northern "until more than two years later" [@galilei1896, pp. 216 to 217], our translation. So Marius's observations must have been made at least two years after Galileo's.

Horizons lets us test both steps [@horizons2026]. Jupiter's latitude, seen from the Earth, was $-0.42°$ on 10 January 1610, south as Galileo says. But it turned north in the summer of 1610, and from February to June 1611 it was about $+0.5°$. The premise is also wrong. The orbits lie close to the plane of Jupiter's equator, not of the ecliptic. Seen from Jupiter, the Earth stood $2.0°$ north of the plane of Callisto's orbit in January 1610 and $2.7°$ south of it in February 1614, while Jupiter's latitude moved only between $-0.5°$ and $+1.6°$. The lean of the moons depends on the side of their plane from which we see them. Marius's lean needs the opposite side from January 1610. The Earth crossed the plane of Callisto's orbit in August 1611 and that of Ganymede in September 1611, and stayed on the far side through 1614. So Galileo's reason fails, but his conclusion survives in a weaker form. Marius's statement about the lean rests on observations made from the autumn of 1611 on, about twenty months after Galileo's first night. It says nothing about what Marius saw before.

## The names

Galileo had named the four moons as a group, the Medicean stars, after his patrons the Medici [@galilei1892, p. 53]. Marius gave each moon a name. He named them after the loves of Jupiter in the poets: "the first is called by me Io, the second Europa, the third, for the majesty of its light, Ganymede, the fourth Callisto" [@marius1614, leaf B2r, scan p. 40], our translation. Ganymede is indeed the brightest of the four. He says that Kepler gave him the idea when they met at Regensburg in October 1613 [@marius1614, leaf B2v, scan p. 41].

::: check chk:nas-marius
1. Marius's first night is dated 29 December 1609 and Galileo's first night 7 January 1610. Which came first, and why?
2. Why do Marius's periods agree with the synodic periods of @eq:nas-synodic-moon and not with the sidereal ones?
3. Marius's distances are whole numbers. Why does the inner moon decide the uncertainty of $k$ more than the outer one?
:::
