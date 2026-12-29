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
t = 2000 - \frac{27.075° \times 3600''/°}{\qty{50.08}{″}\ \text{a year}} = 2000 - 1946 = 54,
$$
and the standard error in years is $0.046 × 3600/50.08 = 3.3$ years. The numbers of the catalogue are right, on average, for AD $54 ± 3$.

*Check.* Solving the modern formula of precession for the exact year, without a mean rate, gives AD 53.5, the same to half a year. All 21 stars of the data set give AD $57 ± 5$.
:::

The year of the numbers, AD 54, is 84 years before the epoch that Ptolemy claims. Peters and Knobel found the same kind of result with the zodiacal stars of their edition: "a mean error of +34′.9, equivalent to 42 years, making the true epoch of Ptolemy's Catalogue A. D. 58" [@peters1915, p. 15]. They add that this year is close to A.D. 63, the year that Bode had adopted [@peters1915, p. 15]. Their year and ours differ by 4 years, a little more than one standard error.

## Why stars near the ecliptic

@eq:rdp-years assumes that precession changes every longitude by the same amount. That holds near the ecliptic. The ecliptic itself turns slowly, by about $\qty{47}{″}$ a century, and far from it this turn changes the longitudes by different amounts. For the 15 stars the precession from AD 137.5 to 2000 lies between $\qty{25.87}{°}$ and $\qty{25.97}{°}$, within $0.05°$ of its value on the ecliptic, $\qty{25.91}{°}$. For Vega, at a latitude of $62°$, it is $\qty{25.79}{°}$, and for Deneb, at $60°$, $\qty{25.52}{°}$. A star like Deneb would move the year by about 28 years for this reason, even with a perfect longitude. So the high stars are left out of the mean. Arcturus is left out too. Its proper motion of more than 2″ a year moves it by about a degree in 1860 years, and a small error in that motion would move its year.

## How certain is the year

The scatter of the shifts tells how good each longitude is. Ptolemy's longitudes are given to $10'$, so the rounding by itself spreads them evenly over $10'$. An even spread of width $w$ has a standard deviation $w/\sqrt{12}$, here $10'/\sqrt{12} = 2.9' = 0.048°$. The shifts scatter by $0.179°$, almost four times more. Most of the scatter comes from the measurement or the copying of the longitudes, not from the rounding.

The standard error of 3 years measures only the part of the error that changes from star to star. An error that is the same for every star does not show in the scatter, and it does not shrink with $\sqrt{15}$. It moves the year, and nothing in the 15 numbers can show it. This is a systematic error, in the words of F2 (@sec:sys-what). A common error of $1.1°$ in the longitudes would move the year by $1.1 × 3600/50.08 = 79$ years. To read the result, you must ask where a common error could come from.

## Two readings

Compare the catalogue with the true longitudes for its own epoch, AD 137.5. The true precession from AD 137.5 to 2000 is $\qty{25.91}{°}$, so the mean error of the 15 longitudes is
$$
\overline{\Delta\lambda} = 25.911° - 27.075° = \qty{-1.164}{°},
$$ {#eq:rdp-mean-error}
with a standard error of $0.04°$. All 15 stars are behind their true places: the errors run from $-0.94°$ for Pollux to $-1.54°$ for Regulus. @fig:rdp-stars shows the error of each star against its longitude.

::: figure fig:rdp-stars {fig=f7-01-stars width=1 interactive=rdp-dating alt="A graph of the error of longitude in degrees, from minus 2.2 to 0, against Ptolemy's longitude from 0 to 360 degrees. Fifteen filled dots lie between minus 0.9 and minus 1.6. Six hollow dots for stars more than 15 degrees from the ecliptic lie between minus 0.6 and minus 2.0, with Vega lowest and Deneb highest. A solid horizontal line at minus 1.16 is labelled mean of 15. A dashed line at minus 1.00 is labelled Hipparchus plus 2 degrees 40 minutes. A line at 0 is labelled true at AD 137.5."}
The error of each longitude of the catalogue at its epoch, AD 137.5, against the longitude. Filled dots: the 15 stars of @tbl:rdp-stars. Hollow dots: six bright stars more than $\qty{15}{°}$ from the ecliptic, not used. Lines: the mean of the 15, the error that reading (a) predicts, and zero. Data: [@peters1915] and [@hoffleit1991].
:::

**Reading (a): the catalogue of Hipparchus.** Delambre, Peters and Knobel held that the catalogue is that of Hipparchus with $2°40'$ added to every longitude. Knobel wrote that it is "in all probability that of Hipparchus reduced by the addition of a constant to the longitudes, and retaining his original latitudes" [@peters1915, p. 15]. Suppose that Hipparchus's longitudes were right in 128 BCE, the year of his Regulus. The true precession from 128 BCE to AD 137.5 is $\qty{3.669}{°}$. Adding Ptolemy's $2.667°$ leaves every longitude behind by
$$
2.667° - 3.669° = \qty{-1.003}{°}.
$$
The longitudes would then be right for the year in which the true precession since 128 BCE reached $2.667°$, which is AD 65.

**Reading (b): an error of Ptolemy's Sun.** Ptolemy measured the bright stars from the Moon, and the Moon from the Sun. He then measured "the stars that are nearest to them, and then the other stars" [@ptolemy1816, p. 13], our translation. So an error in his Sun would pass into all the longitudes. In the example of @sec:rdp-old-table, his Sun was at $\qty{333.05}{°}$. The true Sun at $5\tfrac{1}{2}$ hours after noon on 23 February 139 at Alexandria was at $\qty{333.77}{°}$, from the formulas of Meeus [@meeus1998, ch. 25]. Ptolemy's Sun was $0.72°$ behind. His Moon, $\qty{65.17}{°}$, is the Moon as seen from Alexandria. It is his Sun plus a measured distance. Ptolemy adds that his calculation of the motion and the parallax gives the same place [@ptolemy1816, p. 12]. The seen Moon of that evening was at $\qty{66.28}{°}$, from the lunar theory in Meeus with the parallax for Alexandria [@meeus1998, ch. 47]. This uses $\Delta T = \qty{9000}{s}$ for the lag of the turning Earth behind uniform time. The formula of Espenak and Meeus gives $\qty{9220}{s}$ for AD 139 [@espenak2006], and the difference moves the Moon by $0.03°$. So his Moon was $1.11°$ behind the seen Moon.

Why is his Moon $0.39°$ further behind than his Sun? The Sun was setting: at $5\tfrac{1}{2}$ hours it stood $1.0°$ above the horizon. The air bends light and lifts a body near the horizon, by $34'$ on average at the horizon itself [@usno2026rst]. At $1.0°$ the lift is about $22'$, from the formula of Saemundsson [@meeus1998, ch. 16]. That evening the ecliptic stood steep over the western horizon. So the lift moved the seen Sun east along the ecliptic by $0.36°$, toward the Moon. The Moon, $75°$ high, was lifted by less than $1'$. So the measured distance from the Sun to the Moon was $0.36°$ too short, and the Moon was put $0.36°$ too far west. The distance between the seen Sun and the seen Moon comes out as $92.15°$, and Ptolemy measured $92\tfrac{1}{8}° = 92.125°$. The $1.11°$ is then $0.72°$ from his Sun, $0.36°$ from refraction and $0.03°$ from the reading of his instrument. The share of refraction changes fast with the time: six minutes earlier or later it would be $0.26°$ or $0.51°$.

## One wrong number behind both

One evening cannot give the mean error of the whole catalogue, but the length of the year can. Ptolemy took his year from Hipparchus. Hipparchus wrote that the solar year "contains three hundred sixty-five days and a quarter, less about the three-hundredth part of a day and a night" [@ptolemy1813, p. 164], our translation. That is
$$
365 + \tfrac{1}{4} - \tfrac{1}{300} = \qty{365.24667}{d}.
$$ {#eq:rdp-year}
Ptolemy divides $360°$ by this year to get the mean motion of his Sun, $0;59,8,17,13,12,31$ degrees a day [@ptolemy1813, pp. 165 to 166].

The true year of that time follows from the mean longitude of the Sun in Meeus [@meeus1998, ch. 25]. In AD 139 the mean Sun gained $\qty{36000.759}{°}$ in a century of 36 525 days, so the tropical year was
$$
\frac{360° \times 36\,525\ \text{d}}{36\,000.759°} = \qty{365.24230}{d}.
$$ {#eq:rdp-true-year}
The year of Hipparchus is too long by $\qty{0.00436}{d}$. In that time the Sun moves $0.00436 × 0.98565° = 0.00430°$, or $\qty{15.5}{″}$. A Sun computed with this year falls behind the true Sun by $\qty{15.5}{″}$ every year.

Hipparchus fixed his Sun by his own equinoxes. Ptolemy compares his equinoxes of AD 139 and 140 with those of Hipparchus "in 285 Egyptian years" [@ptolemy1813, pp. 161 to 162], our translation. Over 285 years the slip adds up to $285 × 15.5'' = 1.23°$. Ptolemy's own tables give the same without a choice of start. His mean Sun stood at $330°45'$ at noon on the first day of Thoth of the first year of Nabonassar [@ptolemy1813, p. 205]. Counting back 885 Egyptian years of 365 days from 20 July 138 puts that day at 26 February 747 BCE. Against the mean Sun of Meeus, his mean Sun is $0.11°$ ahead in 146 BCE, at the equinoxes of Hipparchus. At AD 137.5 it is $1.10°$ behind, and the catalogue is behind by $1.16° ± 0.04°$. The program of the data set `data/F7/almagest-stars` does this sum.

Why was his Sun only $0.72°$ behind on 23 February? His mean Sun was $1.11°$ behind that day, but his correction for the uneven motion of the Sun was $0.41°$ too large. He put the apogee, where the Sun moves slowest, at Gemini $5\tfrac{1}{2}$° [@ptolemy1813, p. 205], $5.6°$ west of its true place. His eccentricity of $\tfrac{1}{24}$ [@ptolemy1813, p. 184] gives a largest correction of $2.39°$ instead of the true $2.00°$. Over a year these errors average out, and the mean error is that of the mean Sun. The same wrong year also explains Ptolemy's slow precession.

::: example ex:rdp-year (Precession from a Sun that slips)
Ptolemy compared his longitudes with those of Hipparchus 265 years earlier (@sec:rdp-old-table). Suppose that both measured the stars from their Suns, and that the Sun of Hipparchus was right in his time. What shift and what rate would Ptolemy find?

*Estimate.* The true rate is about $50''$ a year, and the Sun slips back by about $15''$ a year. The stars seem to move by the difference, about $35''$ a year.

*Solution.* Reading (a) gave the true precession over the 265 years, $\qty{3.669}{°}$. In that time Ptolemy's Sun falls behind by $265 × 15.48'' = 1.139°$. His stars fall behind by as much, so the shift that he finds is
$$
3.669° - 1.139° = \qty{2.53}{°},
$$ {#eq:rdp-slip-shift}
or $2.53 × 3600/265 = \qty{34.4}{″}$ a year. Ptolemy found $2\tfrac{2}{3}° = 2.667°$, or $\qty{36.2}{″}$ a year (@eq:rdp-ptolemy-rate).

*Check.* The rates give the same: $49.84'' - 15.48'' = 34.36''$ a year. The remaining $0.14°$ is less than the scatter of single stars, $0.18°$, and Ptolemy compared single stars.
:::

The argument is old. Halma's edition of 1813 quotes it from Laplace. Hipparchus "having supposed the year too long, and so the motion of the Sun smaller than the true one, it is clear that this error has diminished the longitudes of the Sun and of the Moon which Ptolemy used" [@ptolemy1813, p. xxv], our translation. Laplace put the true year at the time of Hipparchus at 365.24234 days, close to @eq:rdp-true-year. He concluded that Ptolemy should be believed when he says that he observed his stars, "even those of the sixth magnitude" [@ptolemy1813, pp. xxv to xxvi], our translation.

::: figure fig:rdp-readings {fig=f7-01-readings width=0.84 alt="A horizontal bar chart of the mean error of longitude in degrees, from minus 1.4 to 0. The top bar, labelled found, 15 stars, ends at minus 1.16 with a short error bar. The next bar, labelled reading a, Hipparchus plus 2 degrees 40 minutes, ends at minus 1.00. The next, labelled reading b, year of Hipparchus, ends at minus 1.10. The last, labelled reading b, Sun of 23 February, ends at minus 0.72."}
The mean error of the 15 longitudes beside the errors that the two readings predict. Reading (b): the error of Ptolemy's mean Sun at AD 137.5, which comes from the year of Hipparchus. Below it, the error of his Sun on the evening of 23 February 139.
:::

::: experiment xp:rdp-catalogues (Two catalogues, 1860 years apart)
Peters began to compare Ptolemy's catalogue with modern positions in 1876 or early 1877, to learn "in how far a position of Ptolemy could be in all probability faulty" [@peters1915, p. 7]. He computed the places of all of Ptolemy's stars from the modern catalogue of Piazzi [@peters1915, p. 8]. He did it for an epoch of AD 100 that he assumed, rather than the AD 138 that Ptolemy gives. The data set of this book repeats the comparison for 21 bright stars with the Bright Star Catalogue [@hoffleit1991] and the precession of Capitaine and co-workers [@capitaine2003]. The program and the table are in `data/F7/almagest-stars`.
:::

## What the numbers settle

What do the two readings explain? Reading (a) predicts $-1.00°$, and the data give $-1.16° ± 0.04°$. The remaining $0.16°$ is four standard errors, but the standard error does not include a common error of Hipparchus. His own Regulus, $\qty{119.83}{°}$, was $0.54°$ behind its true place in 128 BCE, so his longitudes could carry a common error of a few tenths of a degree. Reading (b) predicts $-1.10°$ from Ptolemy's solar tables, $0.06°$ from the data. Drayson showed how the neglect of refraction could put errors "of as much as 1°" into the longitudes [@peters1915, p. 14]. The evening of 23 February shows such an error, $0.36°$, in one measurement.

So the size of the common error no longer needs the catalogue of Hipparchus: one wrong year explains it, and Ptolemy's slow precession too. But the size by itself does not show that Ptolemy observed all the stars. Adding $2°40'$ to the places of Hipparchus gives $-1.00°$, nearly the same, because that $2°40'$ came from the same slipping Sun. Ptolemy himself wrote that he found the distances between the stars nearly as Hipparchus had seen them, and their distances from the solstices and equinoxes larger by about $2\tfrac{2}{3}$° [@ptolemy1816, p. 13]. Peters and Knobel concluded that "his correction to Hipparchus could not represent observed positions in A. D. 138" [@peters1915, p. 15]. The numbers here support the first half of that sentence: the positions are not right for AD 138. Who made them, and how, is a question that the mean error cannot settle by itself.

What the numbers do settle is useful for any reader of the catalogue. Its longitudes are about $1.2°$ behind for its stated epoch, with a scatter of about $0.18°$ from star to star. Anyone who uses the table to check an old observation should know this. Dating by precession turns a list of numbers into evidence about the people who made it.

::: check chk:rdp-dating
1. The mean shift of 15 stars is $\qty{27.075}{°}$. What would it be if the longitudes were right for AD 137.5?
2. Why does the standard error of 3 years not cover an error of Ptolemy's Sun?
3. What mean error does each reading predict, and how far is each prediction from the data?
:::
