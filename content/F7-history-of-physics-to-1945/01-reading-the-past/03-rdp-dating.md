---
title: Dating a table by its numbers
---

Ptolemy gives his longitudes for the beginning of the reign of Antoninus. He counts the years of a reign in the Egyptian calendar, whose years of 365 days begin on the first day of the month Thoth. The second year of Antoninus began on 20 July 138, as an exercise at the end of the chapter shows, so the first began on 20 July 137. The claimed epoch is AD 137.5. The longitudes themselves also carry a date, because they grow by about one degree in 72 years. This section reads that date from 15 stars and asks what it means.

## The idea

Take a star of the catalogue and find the same star in a modern catalogue. The modern catalogue gives its position at J2000, the start of the year 2000, and its proper motion, the slow motion of the star across the sky. Move the star back by its proper motion to the time of Ptolemy, and write its longitude for the equinox of J2000 as $\lambda_{2000}$. The shift
$$
D = \lambda_{2000} - \lambda_\mathrm{P}
$$ {#eq:rdp-shift-d}
from Ptolemy's longitude $\lambda_\mathrm{P}$ is the precession between the year for which his longitude is right and the year 2000. If $\bar p$ is the mean rate of precession over that time, the year is
$$
t = 2000 - \frac{D}{\bar p}.
$$ {#eq:rdp-years}
Reading the year of a table from its longitudes in this way is **dating by precession**. From the precession of Capitaine and co-workers, the mean rate between AD 137.5 and 2000 is $\bar p = \qty{50.08}{″}$ a year [@capitaine2003]. The mean rate depends a little on the year, so for an exact answer the year and the rate are found together: try a year, find its rate and repeat.

One star gives one year, and its errors of measurement and of copying pass straight into that year. An error of $10'$ in a longitude is an error of $10 × 60/50.08 = 12$ years. So the method needs many stars and a mean.

## Fifteen stars

@tbl:rdp-stars holds the 15 brightest stars of the catalogue that lie within $\qty{15}{°}$ of the ecliptic and whose names are certain. The rows of Ptolemy are from the edition of Peters and Knobel [@peters1915, pp. 35 to 41], the modern places from the Bright Star Catalogue [@hoffleit1991]. The data set `data/F7/almagest-stars` holds these rows and six more stars, with the program that computes the last two columns.

| Star | Baily | Catalogue | $\lambda_\mathrm{P}$ (°) | $\lambda_{2000}$ (°) | $D$ (°) |
| --- | --- | --- | --- | --- | --- |
| Hamal | 375 | Aries 10°40′ | 10.667 | 37.595 | 26.928 |
| Aldebaran | 393 | Taurus 12°40′ | 42.667 | 69.771 | 27.104 |
| Elnath | 400 | Taurus 25°40′ | 55.667 | 82.569 | 26.902 |
| Castor | 424 | Gemini 23°20′ | 83.333 | 110.321 | 26.988 |
| Pollux | 425 | Gemini 26°40′ | 86.667 | 113.533 | 26.866 |
| Regulus | 469 | Leo 2°30′ | 122.500 | 149.950 | 27.450 |
| Denebola | 488 | Leo 24°30′ | 144.500 | 171.834 | 27.334 |
| Spica | 510 | Virgo 26°40′ | 176.667 | 203.856 | 27.189 |
| Zubenelgenubi | 529 | Libra 18°0′ | 198.000 | 225.125 | 27.125 |
| Zubeneschamali | 531 | Libra 22°10′ | 202.167 | 229.418 | 27.251 |
| Acrab | 546 | Scorpius 6°20′ | 216.333 | 243.191 | 26.858 |
| Antares | 553 | Scorpius 12°40′ | 222.667 | 249.766 | 27.099 |
| Deneb Algedi | 624 | Capricornus 26°20′ | 296.333 | 323.465 | 27.132 |
| Sadalmelik | 630 | Aquarius 6°20′ | 306.333 | 333.344 | 27.011 |
| Sadalsuud | 632 | Capricornus 26°30′ | 296.500 | 323.386 | 26.886 |

: The 15 stars within $\qty{15}{°}$ of the ecliptic. Catalogue: Ptolemy's longitude [@peters1915, pp. 35 to 41]. $\lambda_{2000}$: the modern longitude for the equinox of J2000, with the star moved back by its proper motion to AD 137.5 [@hoffleit1991]. $D$: the shift of @eq:rdp-shift-d. {#tbl:rdp-stars}

::: example ex:rdp-dating (The year of the catalogue)
Find the mean shift $\bar D$ of the 15 stars of @tbl:rdp-stars, its standard error, and the year that it gives with $\bar p = \qty{50.08}{″}$ a year.

*Estimate.* The shifts are all near $27°$. That is $27 × 3600/50 ≈ 1940$ years, so the year is near AD 60.

*Solution.* The sum of the 15 shifts is $\qty{406.12}{°}$, so $\bar D = 406.12°/15 = \qty{27.075}{°}$. The standard deviation of the shifts is $s = \qty{0.179}{°}$ (@sec:rep-standard-deviation), and the standard error of the mean is $s/\sqrt{15} = \qty{0.046}{°}$ (@sec:rep-standard-error). With @eq:rdp-years,
$$
t = 2000 - \frac{27.075° × 3600''/°}{\qty{50.08}{″}\ \text{a year}} = 2000 - 1946 = 54,
$$
and the standard error in years is $0.046 × 3600/50.08 = 3.3$ years. The numbers of the catalogue are right, on average, for AD $54 ± 3$.

*Check.* Solving the modern formula of precession for the exact year, without a mean rate, gives AD 53.5, the same to half a year. All 21 stars of the data set give AD $57 ± 5$.
:::

The year of the numbers, AD 54, is 84 years before the epoch that Ptolemy claims. Peters and Knobel found the same kind of result with the zodiacal stars of their edition: "a mean error of +34′.9, equivalent to 42 years, making the true epoch of Ptolemy's Catalogue A. D. 58" [@peters1915, p. 15]. They add that this year is close to A.D. 63, the year that Bode had adopted [@peters1915, p. 15]. Their year and ours differ by 4 years, a little more than one standard error.

## Why stars near the ecliptic

@eq:rdp-years assumes that precession changes every longitude by the same amount. That holds near the ecliptic. The ecliptic itself turns slowly, by about $\qty{47}{″}$ a century, and far from it this turn changes the longitudes by different amounts. For the 15 stars the precession from AD 137.5 to 2000 lies between $\qty{25.87}{°}$ and $\qty{25.97}{°}$, within $0.05°$ of its value on the ecliptic, $\qty{25.91}{°}$. For Vega, at a latitude of $62°$, it is $\qty{25.79}{°}$, and for Deneb, at $60°$, $\qty{25.52}{°}$. A star like Deneb would move the year by about 28 years for this reason, even with a perfect longitude. So the high stars are left out of the mean. Arcturus is left out too. Its proper motion of more than 2″ a year moves it by about a degree in 1860 years, and a small error in that motion would move its year.

## How certain is the year

The scatter of the shifts tells how good each longitude is. Ptolemy's longitudes are given to $10'$, so the rounding by itself spreads them evenly over $10'$. An even spread of width $w$ has a standard deviation $w/\sqrt{12}$, here $10'/\sqrt{12} = 2.9' = 0.048°$. The shifts scatter by $0.179°$, almost four times more. Most of the scatter comes from the measurement or the copying of the longitudes, not from the rounding.

The standard error of 3 years measures only the part of the error that changes from star to star. An error that is the same for every star does not show in the scatter, and it does not shrink with $\sqrt{15}$. It moves the year, and nothing in the 15 numbers can show it. This is a systematic error, in the words of F2 (@sec:sys-what). A common error of $0.72°$ in the longitudes would move the year by $0.72 × 3600/49.85 = 52$ years. To read the result, you must ask where a common error could come from.

## Two readings

Compare the catalogue with the true longitudes for its own epoch, AD 137.5. The true precession from AD 137.5 to 2000 is $\qty{25.91}{°}$, so the mean error of the 15 longitudes is
$$
\overline{\Delta\lambda} = 25.911° - 27.075° = \qty{-1.164}{°},
$$ {#eq:rdp-mean-error}
with a standard error of $0.04°$. All 15 stars are behind their true places: the errors run from $-0.94°$ for Pollux to $-1.54°$ for Regulus. @fig:rdp-stars shows the error of each star against its longitude.

::: figure fig:rdp-stars {fig=f7-01-stars width=1 alt="A graph of the error of longitude in degrees, from minus 2.2 to 0, against Ptolemy's longitude from 0 to 360 degrees. Fifteen filled dots lie between minus 0.9 and minus 1.6. Six hollow dots for stars more than 15 degrees from the ecliptic lie between minus 0.6 and minus 2.0, with Vega lowest and Deneb highest. A solid horizontal line at minus 1.16 is labelled mean of 15. A dashed line at minus 1.00 is labelled Hipparchus plus 2 degrees 40 minutes. A dotted line at minus 0.72 is labelled Ptolemy's Sun. A line at 0 is labelled true at AD 137.5."}
The error of each longitude of the catalogue at its epoch, AD 137.5, against the longitude. Filled dots: the 15 stars of @tbl:rdp-stars. Hollow dots: six bright stars more than $\qty{15}{°}$ from the ecliptic, not used. Lines: the mean of the 15, and the errors that the two readings predict. Data: [@peters1915] and [@hoffleit1991].
:::

**Reading (a): the catalogue of Hipparchus.** Delambre, Peters and Knobel held that the catalogue is that of Hipparchus with $2°40'$ added to every longitude. Knobel wrote that it is "in all probability that of Hipparchus reduced by the addition of a constant to the longitudes, and retaining his original latitudes" [@peters1915, p. 15]. Suppose that Hipparchus's longitudes were right in 128 BCE, the year of his Regulus. The true precession from 128 BCE to AD 137.5 is $\qty{3.669}{°}$. Adding Ptolemy's $2.667°$ leaves every longitude behind by
$$
2.667° - 3.669° = \qty{-1.003}{°}.
$$
The longitudes would then be right for the year in which the true precession since 128 BCE reached $2.667°$, which is AD 65.

**Reading (b): an error of Ptolemy's Sun.** Ptolemy measured the bright stars from the Moon, and the Moon from the Sun. He then measured "the stars that are nearest to them, and then the other stars" [@ptolemy1816, p. 13], our translation. So an error in his Sun would pass into all the longitudes. In the example of @sec:rdp-old-table, his Sun was at $\qty{333.05}{°}$. The true Sun at $5\tfrac{1}{2}$ hours after noon on 23 February 139 at Alexandria was at $\qty{333.77}{°}$, from the formulas of Meeus [@meeus1998, ch. 25]. Ptolemy's Sun was $0.72°$ behind. His Moon, $\qty{65.17}{°}$, was about $1.0°$ behind the true Moon of that evening, from the lunar theory in Meeus [@meeus1998, ch. 47]. A Sun or a Moon too far west by $0.7°$ to $1.0°$ puts every star too far west by the same amount. @fig:rdp-readings sets the two readings beside the data.

::: figure fig:rdp-readings {fig=f7-01-readings width=0.8 alt="A horizontal bar chart of the mean error of longitude in degrees, from minus 1.4 to 0. The top bar, labelled found, 15 stars, ends at minus 1.16 with a short error bar. The next bar, labelled reading a, Hipparchus plus 2 degrees 40 minutes, ends at minus 1.00. The next, labelled reading b, Ptolemy's Sun, ends at minus 0.72. The last, labelled reading b, Ptolemy's Moon, ends at minus 1.02."}
The mean error of the 15 longitudes beside the errors that the two readings predict. Reading (b) uses one evening, 23 February 139: the errors of Ptolemy's Sun and Moon then.
:::

::: experiment xp:rdp-catalogues (Two catalogues, 1860 years apart)
Peters began to compare Ptolemy's catalogue with modern positions in 1876 or early 1877, to learn "in how far a position of Ptolemy could be in all probability faulty" [@peters1915, p. 7]. He computed the places of all of Ptolemy's stars from the modern catalogue of Piazzi [@peters1915, p. 8]. He did it for an epoch of AD 100 that he assumed, rather than the AD 138 that Ptolemy gives. The data set of this book repeats the comparison for 21 bright stars with the Bright Star Catalogue [@hoffleit1991] and the precession of Capitaine and co-workers [@capitaine2003]. The program and the table are in `data/F7/almagest-stars`.
:::

What do the two readings explain? Reading (a) predicts $-1.00°$, and the data give $-1.16° ± 0.04°$. The remaining $0.16°$ is four standard errors, but the standard error does not include a common error of Hipparchus. His own Regulus, $\qty{119.83}{°}$, was $0.54°$ behind its true place in 128 BCE, so his longitudes could carry a common error of a few tenths of a degree. Reading (b) explains $0.72°$ with the Sun of one evening, or $1.02°$ with the Moon. One evening is not the whole catalogue, and the errors of other evenings are not known from this one. Drayson pointed out a further cause: refraction near the horizon can move a measured place by up to a degree [@peters1915, p. 14].

The two readings predict an error of the same sign and nearly the same size, so this test by itself cannot choose between them. Both may hold in part. Ptolemy himself wrote that he found the distances between the stars nearly as Hipparchus had seen them, and their distances from the solstices and equinoxes larger by about $2\tfrac{2}{3}$° [@ptolemy1816, p. 13]. Peters and Knobel concluded that "his correction to Hipparchus could not represent observed positions in A. D. 138" [@peters1915, p. 15]. The numbers here support the first half of that sentence: the positions are not right for AD 138. Who made them, and how, is a question that the longitudes cannot settle by themselves.

What the numbers do settle is useful for any reader of the catalogue. Its longitudes are about $1.2°$ behind for its stated epoch, with a scatter of about $0.17°$ from star to star. Anyone who uses the table to check an old observation should know this. Dating by precession turns a list of numbers into evidence about the people who made it.

::: check chk:rdp-dating
1. The mean shift of 15 stars is $\qty{27.075}{°}$. What would it be if the longitudes were right for AD 137.5?
2. Why does the standard error of 3 years not cover an error of Ptolemy's Sun?
3. What mean error does each reading predict, and how far is each prediction from the data?
:::
