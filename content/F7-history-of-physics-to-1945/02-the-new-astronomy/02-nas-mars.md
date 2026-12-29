---
title: Kepler and the eight minutes
---

Johannes Kepler printed his work on Mars in 1609 as the *Astronomia nova* [@kepler1609]. We read it in Frisch's edition of 1860, which prints Kepler's tables of numbers in full [@kepler1860]. This section follows one thread through those tables. Kepler built a circle for Mars that matched twelve oppositions to about two minutes of arc. He then set it aside, because a related circle missed other observations by eight minutes. The ellipse came out of that decision.

## Why oppositions

A planet is at opposition when it stands opposite the Sun in the sky (A1, @sec:kep-wanderers). At that moment the Sun, the Earth and the planet lie on one line, if we ignore the small tilt of the planet's orbit. The direction of the planet from the Earth is then also its direction from the Sun. So an opposition gives the longitude of the planet as seen from the Sun. The size and shape of the Earth's orbit drop out, and only the direction of the Sun is needed.

Kepler's chapter 15 lists twelve oppositions of Mars from 1580 to 1604, with the dates in the old Julian style ("Stylo veteri") [@kepler1860, p. 241]. For each one it gives the time, the longitude of Mars in the zodiac, its latitude and its mean longitude. The mean longitude is where Mars would stand if it went round the Sun at a steady rate. @tbl:nas-oppositions copies the dates and the two longitudes. It adds the test that Kepler made in chapter 18, which we come to below.

| No. | Date (Julian) | Time (h m) | Longitude | Mean longitude | Computed minus observed |
| --- | --- | --- | --- | --- | --- |
| I | 1580 Nov 18 | 1 31 | Gemini 6°28′35″ | 1s 25°49′31″ | +9″ |
| II | 1582 Dec 28 | 3 58 | Cancer 16°55′30″ | 3s 9°24′55″ | +1′34″ |
| III | 1585 Jan 30 | 19 14 | Leo 21°36′10″ | 4s 20°8′19″ | +1′36″ |
| IV | 1587 Mar 6 | 7 23 | Virgo 25°43′0″ | 6s 0°47′40″ | +16″ |
| V | 1589 Apr 14 | 6 23 | Scorpio 4°23′0″ | 7s 14°18′26″ | +2′12″ |
| VI | 1591 Jun 8 | 7 43 | Sagittarius 26°43′0″ | 9s 5°43′55″ | +51″ |
| VII | 1593 Aug 25 | 17 27 | Pisces 12°16′0″ | 11s 9°55′4″ | +42″ |
| VIII | 1595 Oct 31 | 0 39 | Taurus 17°31′40″ | 1s 7°14′9″ | +14″ |
| IX | 1597 Dec 13 | 15 44 | Cancer 2°28′0″ | 2s 23°11′56″ | +3″ |
| X | 1600 Jan 18 | 14 2 | Leo 8°38′0″ | 4s 4°35′50″ | +18″ |
| XI | 1602 Feb 20 | 14 13 | Virgo 12°27′0″ | 5s 14°59′37″ | −1′47″ |
| XII | 1604 Mar 28 | 16 23 | Libra 18°37′10″ | 6s 27°0′12″ | −27″ |

: The twelve oppositions of Mars in Kepler's chapter 15, and the test of chapter 18. A mean longitude of 1s 25°49′31″ means one whole sign of 30° and then 25°49′31″, so 55°49′31″ from Aries 0°. The last column is the longitude from the vicarious hypothesis minus the observed longitude. Kepler prints it without a sign; the sign is ours. For that test Kepler adds 3′55″ to each mean longitude of the table (see below) [@kepler1860, pp. 241, 249 and 253 to 255] {#tbl:nas-oppositions}

@fig:nas-oppositions places the twelve directions round the Sun. Mars was found on every side of the zodiac. Its observed place runs up to about 10° ahead of its mean place on one side, and up to about 10° behind on the other. That swing is the inequality that every model of Mars had to reproduce. The dashed line points to the aphelion, the point of the orbit farthest from the Sun.

::: figure fig:nas-oppositions {fig=f7-02-oppositions width=0.7 alt="A circle with a point marked Sun at its centre. Twelve hollow marks on the circle, each labelled with a year from 1580 to 1604, stand at the observed longitudes of the oppositions. Beside each hollow mark a small filled tick on the circle marks the mean longitude, joined to the hollow mark by a short arc. A thin line from the Sun is labelled Aries 0 degrees, and a small curved arrow shows longitude increasing counterclockwise. A dashed line from the Sun is labelled aphelion."}
The twelve oppositions of @tbl:nas-oppositions as directions from the Sun, drawn on a circle because the distances are not given. Hollow marks: the observed longitudes. Ticks: the mean longitudes. The dashed line points to the aphelion, at 148°44′ of longitude, Kepler's value for 1582 in chapter 18 [@kepler1860, pp. 241 and 253].
:::

## A circle that fitted

Kepler started from a circle with an equant, as in @sec:nas-before-1600, and freed one assumption. Ptolemy had put the equant and the Earth at equal distances from the centre of the circle. Kepler put the Sun in place of the Earth and let the two distances differ. With the radius of the circle as 100 000 parts, the Sun stood 18 564 parts from the equant. The centre of the circle lay 11 332 parts from the Sun and 7 232 from the equant [@kepler1860, p. 250].

He fitted these numbers to four of the oppositions. In chapter 18 he computed all twelve and set each result beside the observed longitude. The hypothesis, he wrote, not only gives back its four foundations, "but also holds all the other observations within two minutes" [@kepler1860, p. 254], our translation. The largest difference is 2′12″, in 1589. For that row chapter 18 has the observed place Scorpio 4°24′. Chapter 15 has 4°23′ [@kepler1860, pp. 241 and 254]. @fig:nas-residuals plots the twelve differences.

::: figure fig:nas-residuals {fig=f7-02-residuals width=0.8 alt="A graph of computed minus observed longitude in minutes of arc, from minus 3 to plus 3, against the year from 1578 to 1606. Twelve hollow marks lie between minus 2 and plus 2.2 minutes; the highest, at 1589, is labelled 2 minutes 12 seconds. A shaded band runs from minus 2 to plus 2 minutes and is labelled Tycho's sextants, about 2 minutes."}
Kepler's test of the vicarious hypothesis on the twelve oppositions, from his chapter 18 [@kepler1860, pp. 253 to 255]. The shaded band is the uncertainty of about 2′ that Kepler gives for the observations [@kepler1860, p. 254].
:::

Kepler judged the fit against the instruments. "I declare therefore that the places at opposition are given by this calculation as certain as the observations can be." He means the observations "by Tycho's sextants". They are uncertain "because of the rather large diameter of the body of Mars". They are uncertain also "because of refractions and parallaxes not yet known with full certainty". The amount is "certainly 2′" [@kepler1860, p. 254], our translation.

He did not take the circle for the true path of Mars. Later he wrote: "I said that that hypothesis is only vicarious, not natural." Its credit was "only as great as the observations force". It "may stray somewhat at places between the observations" [@kepler1860, p. 288], our translation. We call it the **vicarious hypothesis**, after his word for a stand-in. It is Kepler's circle for Mars with the Sun and the equant at unequal distances from the centre. The distances are 11 332 and 7 232 parts of a radius of 100 000.

## Eight minutes

Chapter 19 opens: "Who would think it could happen? This hypothesis, agreeing so closely with the observations at opposition, is nevertheless false" [@kepler1860, p. 255], our translation. The trouble lay in the distances from the Sun. Kepler's study of the latitudes of Mars gave a second measure of the eccentricity of the Sun. It came out between 8 000 and 9 943 parts, not 11 332 [@kepler1860, p. 258].

Ptolemy had taught a rule for that case. It puts the centre of the circle halfway between the Sun and the equant. We call this a **bisected eccentricity**: the two distances from the centre are equal, each half of the distance from the Sun to the equant. For Mars that is half of 18 564, or 9 282 parts, inside the range from the latitudes [@kepler1860, p. 258].

The bisected circle got the distances nearly right, and the longitudes wrong. Kepler computed the opposition of 1582, about 45° from the aphelion. "With bisection Mars falls at Cancer 17°4¾′, and this calculation differs here from ours by 7⅔′, from the observation by 9′" [@kepler1860, p. 258], our translation. Then he drew the conclusion. "You see that the greatest error of all against the observations comes to 8′." It comes "in Mars, whose eccentricity is greatest; smaller therefore in the others" [@kepler1860, p. 258], our translation.

He set that against the older standard. Ptolemy professed not to go below 10′, a sixth of a degree [@kepler1860, p. 258]. Kepler had Tycho's observations: "since the divine kindness has granted us Tycho Brahe, a most careful observer". From them "the error of 8′ of this Ptolemaic calculation in Mars is shown" [@kepler1860, p. 258], our translation. The paragraph ends:

> "For if I had thought that 8′ of longitude could be neglected, I would already have corrected the hypothesis of chapter 16 enough." He would have done it "by bisecting the eccentricity". "Now, because they could not be neglected, these 8′ by themselves led the way to the reform of the whole of astronomy." And "they have been made the matter of a great part of this work" [@kepler1860, p. 258], our translation.

We can redo the comparison with Kepler's own numbers and the ellipse that he found later. @fig:nas-eight-minutes compares both circles with that ellipse. The radius of the circle is the unit of distance. The vicarious circle stays within 1.2′ of the ellipse in longitude, but its distance from the Sun is wrong by up to 0.021. The bisected circle gets the distance within 0.0043, but misses the longitude by up to 7.8′. Each circle passes one test and fails the other.

::: figure fig:nas-eight-minutes {fig=f7-02-eight-minutes width=1 alt="Two graphs side by side, both against the mean anomaly from 0 to 360 degrees. The left graph shows the longitude of a circle model minus the longitude of the ellipse, in minutes of arc from minus 10 to plus 10. A solid accent curve for the bisected circle swings between about minus 8 and plus 8, with extremes near 45, 135, 225 and 315 degrees. A dashed accent curve for the vicarious circle stays within about 1 minute of zero. Dotted horizontal lines at plus and minus 8 minutes are labelled 8 minutes. The right graph shows the distance from the Sun of each circle model minus that of the ellipse, from minus 0.025 to plus 0.025. The dashed vicarious curve swings between about minus 0.021 and plus 0.021, and the solid bisected curve stays within about 0.004 of zero. The curves are labelled bisected and vicarious."}
Two circles against Kepler's ellipse, computed by us from Kepler's numbers. Vicarious circle: the Sun 0.11332 and the equant 0.07232 from the centre [@kepler1860, p. 250]. Bisected circle: both 0.09282 [@kepler1860, p. 258]. Ellipse: eccentricity 0.09264 [@kepler1860, p. 328]. (a) Longitude seen from the Sun. (b) Distance from the Sun, in units of the radius of the circle. Both are plotted against the mean anomaly $M$, the angle about the equant, counted from the aphelion.
:::

The curves match Kepler's numbers where we can check them. Kepler does not compute from the mean longitudes of @tbl:nas-oppositions as they are printed. In chapter 16 he finds that Tycho's mean longitudes are too small: "the whole addition to Tycho's longitude is therefore 3′55″" [@kepler1860, p. 249], our translation. Each row of his test in chapter 18 adds these 3′55″ to the mean longitude, and takes the aphelion of its own year, 148°44′27″ for 1582 [@kepler1860, pp. 253 to 255]. We do the same. For 1593 he found the bisected place 3′ short of the vicarious one [@kepler1860, p. 258], and our recomputation gives 3.0′. For 1582 our vicarious place is Cancer 16°57.1′, against Kepler's 16°57′4″ [@kepler1860, p. 253]. Our bisected place is Cancer 17°3.2′, about 1.6′ from Kepler's 17°4¾′. Without the 3′55″ both places come out 3.4′ smaller, at 16°53.7′ and 16°59.7′. We have not found the source of the remaining 1.6′, so we quote his values and not ours.

A rule hides inside the curves. For a small eccentricity $e$, the bisected circle and the ellipse agree in the terms of first order in $e$. They differ first in the terms in $e^2$. So the largest error grows as $e^2$, and it falls at the octants, 45° from the apsides, the points of the orbit nearest to and farthest from the Sun. Mars has $e \approx 0.09$, and the error is 8′. A planet with half that eccentricity would show about 2′, inside the uncertainty of Tycho's sextants. This is why Kepler could add "smaller therefore in the others".

## The ellipse

Later in the book Kepler gives the eccentricity of Mars as 9 264 parts. He gives the mean distance of Mars as 152 640 parts, where the Earth's is 100 000 [@kepler1860, p. 328]. The path took longer. An oval of chapter 45 cut off a crescent, a "lunula", 858 parts wide from the circle [@kepler1860, p. 347]. Kepler then compared it with a circle of chapter 43:

> "The circle of chapter 43 errs by excess, the ellipse of chapter 45 errs by defect. And that excess and this defect are equal. But between the circle and the ellipse nothing lies in the middle, except another ellipse. Therefore the ellipse is the path of the planet." And "the lunula cut off from the semicircle has half the width of the former one, namely 429" [@kepler1860, p. 400], our translation.

So the semi-minor axis is 99 571 parts [@kepler1860, p. 353]. @fig:nas-lunula draws the lunula with its width made 25 times larger than it is. Drawn to scale, it would be about as thin as the line of the circle. The geometry of the ellipse, its foci and its eccentricity, is set out in M1 (@sec:keplers-laws).

::: figure fig:nas-lunula {fig=f7-02-lunula width=0.6 alt="A circle and an ellipse inside it that touches it at the left and right ends of a horizontal diameter. The crescent between them at the top and bottom is shaded and labelled lunula, 429 parts. A filled point on the horizontal axis inside the ellipse, off the centre, is labelled Sun. A note says the width of the lunula is drawn 25 times too large."}
The lunula of Kepler's page 400: the crescent between the circle and the ellipse of Mars. At its widest it is 429 parts of a radius of 100 000 [@kepler1860, pp. 353 and 400]. The width is drawn 25 times too large, and the Sun is placed at the focus of the drawn ellipse.
:::

::: example ex:nas-lunula (The eccentricity from the lunula)
Kepler's ellipse for Mars has the semi-major axis 100 000 parts and the semi-minor axis 99 571 parts [@kepler1860, p. 353]. Find the eccentricity $e$ and compare it with his 9 264 parts [@kepler1860, p. 328].

*Estimate.* For a small $e$ the width of the lunula is about $e^2/2$ of the radius. So $e \approx \sqrt{2 \times 0.00429} \approx 0.093$.

*Solution.* For an ellipse with semi-axes $a$ and $b$,
$$
e = \sqrt{1 - \frac{b^2}{a^2}},
$$ {#eq:nas-ecc}
with the condition $b \le a$. With $b/a = 0.99571$, $b^2/a^2 = 0.991438$, so $e = \sqrt{0.008562} = 0.0925$.

*Check.* Kepler's eccentricity is 9 264 parts, or 0.09264, and $0.09264^2/2 = 0.004291$, which rounds to his 429. The modern value for Mars is 0.0934 (M1, @sec:keplers-laws), which gives a lunula of $1 - \sqrt{1 - 0.0934^2} = 0.00437$. Kepler's lunula is within 8 parts in 100 000 of the modern one.
:::

The eight minutes did not show that the orbit is an ellipse. They showed that no circle with an equant could meet both the longitudes and the distances within the errors of Tycho's observations. Kepler's laws, in their final form, are in A1 (@sec:kep-kepler-laws) and M1 (@sec:keplers-laws).

::: check chk:nas-mars
1. Why does an opposition give the longitude of Mars as seen from the Sun? State the condition.
2. The vicarious hypothesis fitted the twelve oppositions within about 2′. Why did Kepler call it false?
3. The bisected circle errs by 8′ for Mars. About how large would the error be for a planet with a third of Mars's eccentricity?
:::
