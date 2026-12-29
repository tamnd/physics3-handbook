---
title: Reading an old table
---

An old table is written in the notation of its time. Before you can use its numbers, you must know what each column means, in which units it counts, and for which date it holds. This section reads three rows of Ptolemy's catalogue, and then follows Ptolemy as he measured one of its stars.

## The columns of the catalogue

Ptolemy describes his table himself. In Halma's edition the passage reads, in our translation: "a table in four columns: for each of the constellations we have put in the first column their figures; in the second, the places in longitude within the twelfths, reduced from the observations to the beginning of the reign of Antoninus, the zodiac being divided into four equal parts which begin at the solstitial and equinoctial points; the third column holds the latitudes of the stars, north and south; and the fourth, the orders of size of each star" [@ptolemy1816, p. 30]. The figures are the descriptions of each star by its place in the picture of the constellation. The order of size is the brightness class, the magnitude, from 1 for the brightest stars to 6 for the faintest.

| Baily | Star | Sign | Degrees | Minutes | Latitude | Magnitude |
| --- | --- | --- | --- | --- | --- | --- |
| 469 | Regulus | Leo | 2 | 30 | 0°10′ north | 1 |
| 510 | Spica | Virgo | 26 | 40 | 2°0′ south | 1 |
| 553 | Antares | Scorpius | 12 | 40 | 4°0′ south | 2 |

: Three rows of Ptolemy's catalogue in the edition of Peters and Knobel, with Baily's numbers and the modern names [@peters1915, pp. 37 to 39]. Ptolemy names each star by its place in the figure: Regulus is the star on the heart of the Lion. {#tbl:rdp-rows}

@tbl:rdp-rows gives three rows. The longitude is written as a sign of the zodiac and a count of degrees and minutes within it. The minutes are written in Halma's Greek as fractions of a degree, and Peters and Knobel turn them into minutes, sixtieths of a degree.

## Signs and sixtieths

The twelve signs divide the circle of the ecliptic into twelfths of $\qty{30}{°}$ each, counted east from the point where the Sun crosses the equator in spring. In order they are Aries, Taurus, Gemini, Cancer, Leo, Virgo, Libra, Scorpius, Sagittarius, Capricornus, Aquarius and Pisces, @fig:rdp-signs. Ptolemy divides the zodiac of his table into four equal parts that begin at the solstices and the equinoxes, so the signs are measured from the equinox [@ptolemy1816, p. 30]. They are not the constellations that gave them their names: a sign is a fixed span of $\qty{30}{°}$, and a constellation is a group of stars of any size.

::: figure fig:rdp-signs {fig=f7-01-signs width=0.62 alt="A circle divided into twelve equal sectors, labelled with the names of the signs from Aries to Pisces, counted anticlockwise from a point marked spring equinox at 0 degrees. Ticks mark 90, 180 and 270 degrees. A dot in the sector of Leo, a little past its start, is labelled Regulus, 122.5 degrees."}
The twelve signs of the zodiac as sectors of $\qty{30}{°}$ of ecliptic longitude, counted east from the spring equinox. Regulus, at Leo 2°30′, has the longitude $\qty{122.5}{°}$.
:::

A sign with its degrees and minutes gives the longitude in degrees from the equinox. If the sign is the $n$th in the list, with $d$ degrees and $m$ minutes,
$$
\lambda = 30°\,(n - 1) + d + \frac{m}{60}.
$$ {#eq:rdp-longitude}
Leo is the fifth sign, so Regulus has $\lambda = 120° + 2° + 30/60 = \qty{122.5}{°}$. Spica, at Virgo 26°40', has $\lambda = 150° + 26° + 40/60 = 176.667°$. Ptolemy wrote fractions of a degree, and a minute of a modern edition is $1/60$ of a degree. For the arithmetic, write each value in decimal degrees and round only at the end.

## Longitude, latitude and the epoch

The angles of the table are measured from the ecliptic, the circle along which the Sun moves among the stars in a year (@sec:sky-sun-year). The **ecliptic longitude** of a star is the angle along the ecliptic from the spring equinox, measured east, to the great circle through the star and the poles of the ecliptic. The ecliptic latitude is the angle of the star from the ecliptic along that great circle, north or south. @fig:rdp-sphere shows the two angles.

::: figure fig:rdp-sphere {fig=f7-01-sphere width=0.66 alt="A sphere drawn as a circle with two tilted ellipses across it, the celestial equator and the ecliptic, which cross at a point marked spring equinox. A point on the sphere above the ecliptic is marked star. A great circle from the pole of the ecliptic at the top passes through the star and meets the ecliptic. An arc along the ecliptic from the equinox to that meeting point is marked lambda, and an arc from the meeting point up to the star is marked beta."}
The ecliptic longitude $\lambda$ and latitude $\beta$ of a star. The longitude is counted along the ecliptic from the spring equinox, the latitude toward the pole of the ecliptic, P.
:::

A **star catalogue** is a list of stars with their positions at one date, and usually with their brightness. The date for which the positions hold is the **catalogue epoch**. Ptolemy needed an epoch because the longitudes change. In his words, in our translation: "the latitudes stay always the same, but the places in longitude can easily be found for other times, at the rate of one degree in 100 years" [@ptolemy1816, p. 30]. He tells the user of the table to subtract the right number of degrees for an earlier time, and to add it for a later one.

The longitudes grow because the equinox slides west along the ecliptic, the precession of the equinoxes of A1 (@sec:sky-moving-axis). The stars stay nearly fixed among themselves, and the point from which their longitudes are counted moves. With a rate $p$, the longitude of a star at the year $t$ is
$$
\lambda(t) = \lambda(t_\mathrm{e}) + p\,(t - t_\mathrm{e}),
$$ {#eq:rdp-shift}
where $t_\mathrm{e}$ is the epoch of the catalogue. Ptolemy's rule is @eq:rdp-shift with $p = 1°$ in 100 years. The modern rate is $\qty{50.29}{″}$ a year at J2000 [@capitaine2003]. The rate changes slowly with time, and its mean over the 265 years before Ptolemy's epoch was $\qty{49.85}{″}$ a year. The rule holds for stars near the ecliptic. Far from it a small turn of the ecliptic itself also changes the longitudes, and @sec:rdp-dating comes back to this.

## Ptolemy measures Regulus

How did Ptolemy measure a longitude? Stars are not seen with the Sun, so he could not measure a star from the Sun directly. He measured the Moon from the Sun in daylight or at dusk, and then the star from the Moon after sunset. In his words, "we take in this way the place of each bright star by its distance from the Moon" [@ptolemy1816, p. 12], our translation. His instrument was an astrolabe, a set of rings that could be turned to the ecliptic, with one ring set on the Moon and another on the star [@ptolemy1816, p. 12].

He gives one observation in full, @fig:rdp-regulus-chain. The day was the 9th of the Egyptian month Pharmouthi, in the second year of Antoninus, and the place Alexandria. He measured the distance from the Sun to the Moon at $5\tfrac{1}{2}$ equinoctial hours after noon, as the Sun was setting. Half an hour later, the Sun having set, he measured the distance from the Moon to Regulus [@ptolemy1816, p. 12]. The day was 23 February 139 in our calendar, as an exercise at the end of the chapter shows.

::: figure fig:rdp-regulus-chain {fig=f7-01-regulus-chain width=1 interactive=rdp-chain alt="A horizontal line of ecliptic longitude, which grows to the right, with ticks at 0, 30, 60 and 90 degrees. A hollow mark on the left is labelled Sun, 333.05 degrees. A curved arrow from the Sun to a hollow mark labelled Moon, 65.17 degrees, is labelled 92 and one eighth degrees at 5 and a half hours. Under the Moon a note reads then 65.33 degrees, plus one quarter degree, minus one twelfth degree. A curved arrow from the Moon to a hollow mark labelled Regulus, 122.5 degrees, is labelled 57 and one sixth degrees at 6 hours."}
Ptolemy's chain from the Sun to Regulus on 9 Pharmouthi of the second year of Antoninus [@ptolemy1816, p. 12]. Each arc is a measured or computed difference of longitude. The step at the Moon is its motion in half an hour and the change of its parallax.
:::

::: example ex:rdp-regulus (Ptolemy's Regulus)
Ptolemy gives these numbers [@ptolemy1816, p. 12]. The Sun was at Pisces $3\tfrac{1}{20}$°. At $5\tfrac{1}{2}$ hours after noon the Moon was $92\tfrac{1}{8}$° east of the Sun. In the next half hour the Moon moved east by about $\tfrac{1}{4}$°. Its parallax moved it about $\tfrac{1}{12}$° to the west. The parallax is the shift of its seen place, because the observer stands on the surface of the Earth and not at its centre. Regulus was then $57\tfrac{1}{6}$° east of the Moon. Find the longitude of Regulus, and give it as a sign and degrees.

*Estimate.* The Sun is near $\qty{333}{°}$. Adding about $92° + 57° = 149°$ brings the star near $\qty{122}{°}$, early in Leo.

*Solution.* Pisces is the twelfth sign, so @eq:rdp-longitude gives the Sun at $330° + 3.05° = \qty{333.05}{°}$. The Moon at $5\tfrac{1}{2}$ hours was at
$$
333.05° + 92.125° - 360° = \qty{65.175}{°}.
$$
Ptolemy gives Gemini $5\tfrac{1}{6}$°, or $\qty{65.167}{°}$, which agrees to half a minute. Half an hour later the Moon was at $65.167° + 0.250° - 0.083° = \qty{65.333}{°}$, Gemini $5\tfrac{1}{3}$°. Regulus was at
$$
65.333° + 57.167° = \qty{122.500}{°}.
$$
That is $2.5°$ past the start of Leo at $\qty{120}{°}$, so Leo 2°30′, the value of @tbl:rdp-rows.

*Check.* Ptolemy writes that the star was "at 2°30′ of the Lion, and 32°30′ from the summer tropic point" [@ptolemy1816, p. 12], our translation. The summer solstice is at $\qty{90}{°}$, and $122.5° - 90° = 32.5°$.
:::

Every step of the chain carries the step before it. If the place of the Sun is wrong by some amount, the Moon and then Regulus are wrong by the same amount. Ptolemy used the same method for each bright star, so an error in the Sun would pass into all of them. @sec:rdp-dating tests this.

## Ptolemy's rate of precession

Ptolemy then compares his Regulus with that of Hipparchus. In the fiftieth year of the third period of Callippus, Hipparchus had found the star $29\tfrac{5}{6}$° from the summer solstice [@ptolemy1816, p. 12], that is at $\qty{119.83}{°}$. Ptolemy found $32\tfrac{1}{2}$°. He goes on, in our translation, that the star "had therefore moved eastward by $2\tfrac{2}{3}$°", and that it did so "in the years from the observation of Hipparchus to the beginning of the reign of Antoninus, the time at which we observed most of the motions of the stars, about 265 years after Hipparchus. We judged from this that the stars move eastward by about one degree in a hundred years, as Hipparchus seems to have suspected" [@ptolemy1816, p. 13].

He then quotes Hipparchus's book on the length of the year, in our translation: "for if by this cause the tropic points and the equinoxes have moved westward by not less than one hundredth of a degree in a year, they must have moved in 300 years by 3 degrees" [@ptolemy1816, p. 13]. In this sentence the hundredth of a degree is a lower bound. Ptolemy found that his own Regulus agreed with it, and he used the round value of one degree in a century as the rate for his whole table.

Ptolemy's rate in modern units is
$$
p_\mathrm{P} = \frac{2\tfrac{2}{3}° \times 3600''/°}{265\ \text{years}} = \qty{36.2}{″}\ \text{a year},
$$ {#eq:rdp-ptolemy-rate}
against the true mean rate of $\qty{49.85}{″}$ a year over the same years. His rate is 0.73 of the true one. @fig:rdp-regulus-time shows the two rates on the longitude of Regulus. From modern positions, the true longitude of Regulus was $\qty{120.37}{°}$ in 128 BCE and $\qty{124.04}{°}$ at Ptolemy's epoch, AD 137.5. Hipparchus's value is $0.54°$ too small, and Ptolemy's $1.5°$ too small. The difference between them, $2.67°$, is smaller than the true change, $3.67°$.

::: figure fig:rdp-regulus-time {fig=f7-01-regulus-time width=0.86 interactive=rdp-precession alt="A graph of the longitude of Regulus in degrees, from 118 to 126, against the year from 200 BCE to AD 200. A solid straight line rises from about 119.4 to about 124.9, labelled true. A hollow mark at 128 BCE and 119.83 degrees is labelled Hipparchus, and a hollow mark at AD 139 and 122.5 degrees is labelled Ptolemy. A dashed line through the two hollow marks rises less steeply and is labelled 1 degree in 100 years."}
The longitude of Regulus against time. The solid line is the true longitude, from the Bright Star Catalogue [@hoffleit1991] and the precession of Capitaine and co-workers [@capitaine2003]. The hollow marks are the values of Hipparchus and Ptolemy [@ptolemy1816, p. 12]. The dashed line through them is Ptolemy's rate of one degree in a hundred years.
:::

::: check chk:rdp-old-table
1. Antares is at Scorpius 12°40'. Find its longitude in decimal degrees.
2. By Ptolemy's rule, what longitude would Regulus have in AD 2000? Its true longitude for the equinox of J2000 is about $\qty{149.8}{°}$. How large is the difference?
3. Why does an error in the place of the Sun on 23 February 139 pass into the longitude of Regulus?
:::
