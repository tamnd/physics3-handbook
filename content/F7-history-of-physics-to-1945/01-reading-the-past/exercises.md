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
Ptolemy writes fractions of a degree, and modern editions write minutes. (a) Write Ptolemy's $92\tfrac{1}{8}$° and $57\tfrac{1}{6}$° in degrees and minutes. (b) Write Hipparchus's $29°50'$ and Ptolemy's $2°40'$ as fractions of a degree in lowest terms. (c) Ptolemy's longitudes are given to $10'$. What fraction of a degree is that?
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
\begin{aligned} L_0 &= 280.46646 + 36000.76983\,T + 0.0003032\,T^2,\\ M &= 357.52911 + 35999.05029\,T - 0.0001537\,T^2,\\ C &= (1.914602 - 0.004817\,T - 0.000014\,T^2)\sin M + (0.019993 - 0.000101\,T)\sin 2M + 0.000289\sin 3M. \end{aligned}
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
Suppose that Ptolemy's longitudes are those of Hipparchus with $2°40'$ added. The true precession from 128 BCE to AD 137.5 is $\qty{3.669}{°}$, and the mean error of the 15 longitudes at AD 137.5 is $\qty{-1.164}{°}$ with a standard error of $\qty{0.044}{°}$. (a) What mean error does the supposition predict if Hipparchus's longitudes were right in 128 BCE? (b) What common error in Hipparchus's longitudes would make the prediction agree with the data? (c) Hipparchus's Regulus was $\qty{119.83}{°}$ against the true $\qty{120.37}{°}$. Is that consistent with (b)? (d) In which year would Hipparchus have had to observe, with no common error, for the supposition to fit the data? Use $\qty{49.85}{″}$ a year.
:::

## Old units and the size of a digit

::: exercise exr:rdp-old-measures (Toises, feet, lines and grains) {level=1 kind=computation}
Use the factors of @tbl:rdp-units and the divisions of @fig:exr-rdp-toise. (a) Write 5 toises 2 feet 105.5 lines in lines and in metres. (b) Write $\qty{10}{m}$ in toises, feet and lines. (c) Write 3 marcs 5 gros 40 grains in grains and in grams.
:::

::: figure fig:exr-rdp-toise {fig=f7-01-exr-toise width=0.9 alt="Two horizontal bars. The upper bar is labelled one toise and is divided into six equal parts. The first part is shaded and labelled foot. Two thin lines run from its ends to the ends of a longer lower bar, labelled one foot, enlarged. The lower bar has a tick every 12 lines, with numbers 0, 36, 72, 108 and 144 under it and the word lines at its right end."}
The toise of the commission of the metre: six feet of 144 lines each [@delambre1810, pp. 433 and 445]. Not to scale: the lower bar is the first foot, enlarged.
:::

::: exercise exr:rdp-growing-metre (A metre that grows when it warms) {level=2 kind=computation}
Borda and Brisson give the provisional metre at two temperatures, as in @fig:exr-rdp-thermometers. It has 3 feet 11.46 lines at 10 degrees of Réaumur, and 3 feet 11 lines ½ at 13.8 degrees [@delambre1810, p. 685]. Take the toise that measures it to stay at its own temperature. (a) By how many lines, and by how many millimetres, does the metre grow for one degree centigrade? (b) What fraction of its length is that? (c) Suppose that the "½" was rounded to the nearest half line. What range of growth for one degree centigrade do the two readings then allow?
:::

::: figure fig:exr-rdp-thermometers {fig=f7-01-exr-thermometers width=0.7 alt="Two vertical thermometer scales side by side. The left one is labelled Réaumur and runs from 0 to 16, the right one is labelled centigrade and runs from 0 to 20, with equal temperatures at equal heights. Two dashed lines join 10 on the left to 12.5 on the right, and 13.8 on the left to 17.25 on the right, each with an accent dot at both ends. Beside them the length of the provisional metre is written: 3 feet 11.46 lines at the lower line and 3 feet 11 lines and a half at the upper one."}
The two readings of Borda and Brisson for the provisional metre, on the scales of Réaumur and of the centigrade thermometer [@delambre1810, p. 685]. The scales are drawn with @eq:rdp-reaumur, so that equal temperatures stand at equal heights.
:::

::: exercise exr:rdp-cubic-foot (A small error in a foot) {level=2 kind=derivation}
The commission found that a cubic foot of water weighs 645 343 grains [@delambre1810, p. 579]. @fig:exr-rdp-cube draws the cubic foot beside the cubic decimetre. (a) Show that a small relative error $\varepsilon$ in the foot gives a relative error close to $3\varepsilon$ in the volume of the cube. (b) By how many grains does the weight of the cubic foot change if the foot is $\qty{0.01}{mm}$ longer? (c) The weight is written to one grain. If the kilogram is exact, how finely does that digit fix the foot?
:::

::: figure fig:exr-rdp-cube {fig=f7-01-exr-cube width=0.7 alt="Two cubes in an oblique view, drawn to the same scale. The large cube at the left has its edge marked one foot. The small cube at the right, with edges a little under a third as long, has its edge marked one decimetre, and its faces are shaded."}
A cubic foot, of edge 144 lines, and a cubic decimetre, drawn to the same scale. The kilogram of the commission is the weight of a cubic decimetre of water [@delambre1810, p. 579].
:::

::: exercise exr:rdp-floreal (Two dates of the year 7) {level=2 kind=context}
In the calendar of the French Republic, floréal, prairial and messidor follow each other, and each has 30 days, as in @fig:exr-rdp-calendar. The report on the metre is signed on 11 floréal of the year 7 [@delambre1810, p. 433]. The book writes 4 messidor of the year 7 as 22 June 1799 [@delambre1810, p. 693]. (a) How many days lie between the two dates? (b) On which day of the Gregorian calendar was the report signed? (c) A page gives the metre as 443.296 lines, and a later hand has dated it 1798. Can that date be right?
:::

::: figure fig:exr-rdp-calendar {fig=f7-01-exr-calendar width=0.9 alt="A horizontal strip divided into three months of 30 days, labelled floréal, prairial and messidor, with a thin tick every ten days. A mark on day 11 of floréal is labelled report on the metre, and a question mark stands under it. A mark on day 4 of messidor is labelled metre to the Archives, 22 June 1799."}
Three months of the year 7 of the French Republic. The report on the metre is dated 11 floréal [@delambre1810, p. 433]. The first platinum metre went to the Archives on 4 messidor, 22 June 1799 [@delambre1810, p. 693].
:::

## People and their reasons

::: exercise exr:rdp-thrown-stone (How far west would the stone fall?) {level=2 kind=estimation}
Ptolemy argued that a body in the air would fall back to the west if the Earth turned [@ptolemy1813, p. 20]. Put a number to his argument, with @fig:exr-rdp-stone. Take the radius of the Earth as $\qty{6371}{km}$, the latitude of Alexandria as $\qty{31.2}{°}$, one turn as $\qty{86164}{s}$ and $g = \qty{9.81}{m/s^2}$. (a) How fast does the ground at Alexandria move east? (b) A stone is thrown straight up at $\qty{10}{m/s}$. How long is it in the air? (c) If the stone kept none of the motion of the ground, how far west of the hand would it land? (d) The stone lands at the hand. Which premise of Ptolemy does that test?
:::

::: figure fig:exr-rdp-stone {fig=f7-01-exr-stone width=0.8 alt="A level ground line with east at the right and west at the left. A hand point on the ground at the right has an accent arrow pointing right along the ground, labelled v. A short upward arrow from the hand point is labelled v zero. A solid vertical line goes up from the hand point. A dashed curve starts at the hand point, rises and comes down to a hollow ball on the ground to the left. A dimension line between the hollow ball and the hand point is labelled d."}
A stone thrown straight up at $v_0$ from ground that moves east at $v$. Solid line: the path that is seen. Dashed line: the path seen from the ground if the stone kept none of its motion, as Ptolemy's premise says [@ptolemy1813, p. 20]. Not to scale.
:::

::: exercise exr:rdp-two-translations (Two versions of one sentence) {level=1 kind=context}
Ptolemy writes, in our translation of Halma's French: "as for the stars themselves, and considering only the appearances, nothing perhaps prevents it from being so, for more simplicity" [@ptolemy1813, p. 19]. A student writes instead: "Ptolemy admits that a turning Earth is simpler." (a) Which word of Halma's does the student leave out? (b) Which rule of @sec:rdp-people does that break? (c) Which condition of the sentence does the student also leave out?
:::

::: exercise exr:rdp-whig (Four sentences about the past) {level=1 kind=context}
Say whether each sentence is Whig history, an anachronism or a fair statement, and give the reason. (a) "Ptolemy's fixed stars are stars that do not move." (b) "By refusing the turning Earth, Ptolemy held astronomy back for fourteen centuries." (c) "Measured against the metre of the year 7, Borda's provisional metre was 0.33 mm too long." (d) "Ptolemy's rule of one degree in a hundred years is slower than the modern mean rate by about $\qty{14}{″}$ a year."
:::

## Lab: measuring the sky with a ruler

::: exercise exr:rdp-card-tilt (A turned card and a turned stick) {level=2 kind=derivation}
@sec:rdp-cross-staff-lab says that a card turned by $\qty{2}{°}$ changes $\theta$ by less than a thousandth of itself. Let $d = x + x_0$ be the distance from the hole to the card, much larger than $w$. (a) The card is turned by a small angle $\alpha$ about its middle, as in @fig:exr-rdp-tilt. Show that, seen from the hole, it fills an angle close to $w\cos\alpha/d$. (b) Find the relative change of $\theta$ for $\alpha = \qty{2}{°}$. (c) Now the card is square to the stick. The line from the hole to the middle of the gap makes a small angle $\gamma$ with the stick. Show that the card fills an angle close to $(w/d)\cos^2\gamma$. (d) Find the relative change of $\theta$ for $\gamma = \qty{2}{°}$.
:::

::: figure fig:exr-rdp-tilt {fig=f7-01-exr-tilt width=0.8 alt="A view from above. A hole at the left. A straight line from the hole runs to the right along the stick, to a point at distance d. There a short accent segment for the card crosses the line, turned from the upright by an angle alpha. Two thin lines join the hole to the ends of the card. A dashed upright segment shows the card square to the stick. Its full width is marked w, and the upright width that the turned card fills is marked w cos alpha."}
The card of the cross-staff seen from above, turned by $\alpha$ about its middle at the distance $d$ from the hole. Dashed: the card square to the stick. Not to scale: $\alpha$ is drawn larger.
:::

::: exercise exr:rdp-longer-staff (A better cross-staff) {level=3 kind=estimation}
In the simulated record of @sec:rdp-cross-staff-lab, the angle between Castor and Pollux is uncertain by $\qty{0.116}{°}$. Most of it comes from the effective width of the card. The stick is 1 m long. Choose a card and a distance $x + x_0$ that make this uncertainty as small as you can, and estimate the new uncertainty. Keep the rule for "going out", with the same overshoots of the edges, 1.18 mm and 1.26 mm and an uncertainty of $\qty{0.7}{mm}$ in the effective width. Keep $\qty{1}{mm}$ for $x_0$ and ten settings, each with a scatter of $\qty{0.067}{°}$ in the angle.
:::
