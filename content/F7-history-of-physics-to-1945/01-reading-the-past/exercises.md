---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. Take the mean rate of precession as $\bar p = \qty{50.08}{″}$ a year between Ptolemy's time and 2000, unless an exercise says otherwise. The solutions are at the end of the chapter.

## Sources and their copies

::: exercise exr:rdp-numerals (One wrong letter) {level=1 kind=computation}
A scribe copies the longitude ΙΔ degrees of a star as ΙΑ degrees, where iota (Ι) stands for 10. (a) By how many degrees does the star move, and in which direction? (b) How many years of precession is that? (c) If this star were one of the 15 stars of @tbl:rdp-stars, by how many years would it move the mean year?
:::

## Reading an old table

::: exercise exr:rdp-sexagesimal (Fractions of a degree) {level=1 kind=computation}
Ptolemy writes fractions of a degree, and modern editions write minutes. (a) Write Ptolemy's $92\tfrac{1}{8}$° and $57\tfrac{1}{6}$° in degrees and minutes. (b) Write Hipparchus's $29°50′$ and Ptolemy's $2°40′$ as fractions of a degree in lowest terms. (c) Ptolemy's longitudes are given to $10′$. What fraction of a degree is that?
:::

::: exercise exr:rdp-signs (Signs and longitudes) {level=1 kind=computation}
(a) Find the longitudes of Sirius, at Gemini 17°40′, and Fomalhaut, at Aquarius 7°0′. (b) Deneb Algedi has the longitude $\qty{296.333}{°}$. Write it as a sign with degrees and minutes. (c) In which sign does a star at $\qty{359.5}{°}$ stand, and in which one at $\qty{0.5}{°}$?
:::

::: exercise exr:rdp-rate (A rule for a thousand years) {level=2 kind=computation}
Ptolemy moves his longitudes by one degree in a hundred years. (a) How many years does the true mean rate of $\qty{49.85}{″}$ a year need for one degree? (b) An astronomer in AD 1000 uses Ptolemy's rule to find the longitude of Regulus from the catalogue. What value does the astronomer get? (c) The true precession from AD 137.5 to AD 1000 is $\qty{11.97}{°}$, and the true longitude of Regulus at AD 137.5 was $\qty{124.04}{°}$. How far behind its true place is this Regulus? How much of that comes from the rule, and how much from the catalogue?
:::

::: exercise exr:rdp-calendar (The day of the Regulus measurement) {level=2 kind=computation}
The Egyptian year has 12 months of 30 days and then 5 more days. Its months begin with Thoth, and Pharmouthi is the eighth. The first day of Thoth of the second year of Antoninus was 20 July 138 in the Julian calendar. (a) Which day of the Egyptian year is 9 Pharmouthi? (b) Find its date in the Julian calendar. (c) The Moon moves about $13°$ a day among the stars. Ptolemy's Moon, $\qty{65.17}{°}$, is within about $1°$ of the true Moon on the date of (b). What does this say about the date? (d) When did the first year of Antoninus begin?
:::

::: exercise exr:rdp-sun (Ptolemy's Sun and the true Sun) {level=2 kind=computation}
For the evening of 23 February 139 at Alexandria, $5\tfrac{1}{2}$ hours after noon, the time in Julian centuries from J2000 is $T = -18.6081791$. Meeus gives the mean longitude $L_0$, the mean anomaly $M$ and the equation of centre $C$ of the Sun, in degrees [@meeus1998, ch. 25]:
$$
\begin{aligned}
L_0 &= 280.46646 + 36000.76983\,T + 0.0003032\,T^2,\\
M &= 357.52911 + 35999.05029\,T - 0.0001537\,T^2,\\
C &= (1.914602 - 0.004817\,T - 0.000014\,T^2)\sin M + (0.019993 - 0.000101\,T)\sin 2M + 0.000289\sin 3M.
\end{aligned}
$$
(a) Find $L_0$ and $M$, each reduced to between $0°$ and $360°$. Keep all the digits of $T$. (b) Find $C$ and the true longitude $L_0 + C$. (c) Small corrections for aberration and nutation take $0.010°$ off. Compare the result with Ptolemy's Sun at Pisces $3\tfrac{1}{20}$°.
:::

## Dating a table by its numbers

::: exercise exr:rdp-one-star (One star by itself) {level=2 kind=data}
(a) Find the year that Spica gives by itself, from @tbl:rdp-stars. (b) The shifts of the 15 stars scatter with a standard deviation of $\qty{0.179}{°}$. What uncertainty in years does one star have? Is Spica's year consistent with AD 54? (c) How many stars of the same quality would give a standard error of one year?
:::

::: exercise exr:rdp-high-lat (Two stars far from the ecliptic) {level=2 kind=data}
Vega has $D = \qty{27.723}{°}$ and Deneb $D = \qty{26.158}{°}$. (a) Find the year that each one gives. (b) From AD 137.5 to 2000 the precession at the place of Vega is $\qty{25.786}{°}$, and at the place of Deneb $\qty{25.521}{°}$, against $\qty{25.911}{°}$ on the ecliptic. How many years of each star's departure from AD 54 does this effect explain? (c) What is left over, and what could cause it?
:::

::: exercise exr:rdp-hipparchus-test (Testing the catalogue of Hipparchus) {level=3 kind=data}
Suppose that Ptolemy's longitudes are those of Hipparchus with $2°40′$ added. The true precession from 128 BCE to AD 137.5 is $\qty{3.669}{°}$, and the mean error of the 15 longitudes at AD 137.5 is $\qty{-1.164}{°}$ with a standard error of $\qty{0.044}{°}$. (a) What mean error does the supposition predict if Hipparchus's longitudes were right in 128 BCE? (b) What common error in Hipparchus's longitudes would make the prediction agree with the data? (c) Hipparchus's Regulus was $\qty{119.83}{°}$ against the true $\qty{120.37}{°}$. Is that consistent with (b)? (d) In which year would Hipparchus have had to observe, with no common error, for the supposition to fit the data? Use $\qty{49.85}{″}$ a year.
:::
