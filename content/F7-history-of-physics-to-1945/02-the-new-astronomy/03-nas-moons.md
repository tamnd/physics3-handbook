---
title: Galileo's notes on the moons of Jupiter
---

Galileo Galilei printed the *Sidereus nuncius* at Venice in 1610. The title page names him as the public mathematician of the university of Padua [@galilei1892, p. 53]. We read it in Favaro's national edition [@galilei1892]. A1 sets his first nights of January beside the places that JPL Horizons computes, and uses the moons to weigh Jupiter (@sec:kep-jupiter-lab). This section reads all his numbers, from 12 January to 2 March, as one data set. It asks what period the outer moon has in Galileo's own measurements.

## How Galileo measured

Galileo first tells an observer how to test a telescope. It must make things look at least twenty times nearer. To check this, cut two circles or squares of paper, one 400 times larger in area than the other, so 20 times wider. Fix both on a wall and look at them from far away. Look at the small one through the telescope with one eye, and at the large one with the other eye. If the two look the same size, the telescope magnifies as it should [@galilei1892, p. 61].

He then explains how to measure a small angle. Without the lenses the eye at E would see an object FG along straight lines. With the lenses the rays are bent and take in only a part HI. "From the ratio of the distance EH to the line HI", the angle at the eye "is found by a table of sines" [@galilei1892, p. 62], our translation. That angle holds only a few minutes. Plates with larger and smaller holes, laid over the front lens, set angles of more or fewer minutes. With them the gaps between stars a few minutes apart can be measured "without an error of one or two minutes" [@galilei1892, p. 62], our translation.

He measured the moons "by the method explained above" [@galilei1892, p. 81], our translation. He also wrote down the hours, since the moons move so fast "that the hourly differences too can mostly be taken" [@galilei1892, p. 81], our translation. The hours are counted from sunset, "hora ab occasu" [@galilei1892, p. 83].

## The data set

The data set `sidereus-1610` holds Galileo's distances, typed from Favaro's text night by night [@galilei1892, pp. 81 to 94]. It has 59 observations with 158 distances. For each little star Galileo gives its side, east or west, and its distance in minutes and seconds of arc. Sometimes the distance is from Jupiter, and sometimes from the next star. The program adds up each chain to give the distance from Jupiter. Four nights of January have no distances and are left out. @fig:nas-nights redraws his observations from 15 January to 4 February in the layout of his book, with east on the left.

::: figure fig:nas-nights {fig=f7-02-nights width=0.8 alt="Nineteen horizontal rows, one for each night from 15 January to 4 February 1610, labelled on the left with the date and the hour after sunset. In each row a filled circle in the middle stands for Jupiter, and hollow marks on the row stand for the little stars at their distances, on an axis from 14 minutes east on the left to 14 minutes west on the right. The words east and west are written at the top left and top right. Stars at 9 minutes or more from Jupiter are drawn in the accent colour. They lie on the right from 15 to 19 January, on the left from 23 to 26 January, and on the right from 31 January to 4 February."}
Galileo's observations of 15 January to 4 February 1610, one row a night, redrawn from the distances that he prints [@galilei1892, pp. 82 to 88]. East is on the left, as in his drawings. Accent: the stars at 9′ or more from Jupiter, taken as the outer moon. Where Galileo gives two observations in a night, the first with an hour is drawn.
:::

The times need a modern step. The hour after sunset becomes a time in UT with the sunset at Padua, computed with the methods of Meeus [@meeus1998, ch. 15, 25 and 28]. On 12 January 1610 the Sun set there at 15.876 h UT. So Galileo's "first hour of the night" that evening was 16.876 h UT.

One star is easy to follow. Galileo's largest distance in the whole set is 14′, and in every observation the second star from Jupiter is at 8′ or less. So a star at 9′ or more is the outer moon, if the moons keep to fixed largest distances. On these terms 27 distances qualify, at the hours that Galileo gives. We check the choice against JPL Horizons [@horizons2026]. In all 27 cases Callisto, the outer moon, was on the same side of Jupiter and more than 4′ from it.

## A period from his numbers

A moon on a circle seen edge-on swings from side to side like a sine (A1, @sec:kep-jupiter-lab). Let $x$ be its distance east of Jupiter in minutes of arc, $t$ the time in days, and $T$ the period. Then
$$
x = A\sin\frac{2\pi t}{T} + B\cos\frac{2\pi t}{T},
$$ {#eq:nas-elongation}
where $A$ and $B$ set the size and the phase of the swing. The amplitude is $\sqrt{A^2 + B^2}$. The model holds if the orbit is a circle seen edge-on and the distance of Jupiter from the Earth stays the same.

For a fixed $T$ the model is linear in $A$ and $B$, so least squares finds them directly (F2, @sec:lsq-least-squares). The program tries values of $T$ from 12 to 22 days in steps of 0.001 day. It keeps the one with the least sum of squares. In $T$ the model is not linear, so its uncertainty comes from the covariance matrix of all three parameters (F6, @sec:nlf-models and @sec:nlf-covariance). The three are fitted together and their errors are correlated, so the uncertainty of $T$ must include that covariance.

The fit to Galileo's 27 distances gives $T = \qty{16.613}{d} \pm \qty{0.159}{d}$ and an amplitude of $11.97' \pm 0.30'$. The points scatter about the curve by $s = 1.35'$. @fig:nas-outer-moon shows the points, the fitted sine and the places of Callisto from Horizons. The same fit to Horizons, for Callisto at 16 h UT on each night from 7 January to 2 March, gives $T = \qty{16.677}{d} \pm \qty{0.021}{d}$ [@horizons2026]. The two periods differ by 0.06 day, less than half the uncertainty of Galileo's. The condition of a fixed distance holds only roughly. Jupiter was 4.275 au from the Earth on 7 January and 5.030 au on 2 March [@horizons2026]. So Callisto's swing shrank by about 15 percent, and the fit gives a mean amplitude.

::: figure fig:nas-outer-moon {fig=f7-02-outer-moon width=1 alt="A graph of the distance east of Jupiter in minutes of arc, from minus 15 to plus 15, against the date from 10 January to 4 March 1610. Twenty-seven hollow marks lie at distances of 9 to 14 minutes, alternately east and west. A solid accent sine curve with a period of about 16.6 days passes through them. A dashed curve of smaller swing, labelled Callisto, runs in step with it. The scatter is labelled s equals 1.35 minutes."}
The outer moon in Galileo's numbers. Hollow marks: his 27 distances of 9′ or more [@galilei1892, pp. 82 to 93]. Accent curve: the sine of @eq:nas-elongation fitted to them, with $T = \qty{16.613}{d}$. Dashed curve: Callisto from JPL Horizons at 16 h UT [@horizons2026].
:::

Seen from the Earth, a moon reaches its greatest distance on one side of its planet again and again. We call the time between two such moments the **elongation period**. It is what Galileo's numbers and our fit measure. The period of Callisto's orbit about Jupiter is 16.690 440 d [@jplsatelem2026]. The two periods are equal only if the line from the Earth to Jupiter keeps a fixed direction. That line turns slowly as the Earth and Jupiter move, so the elongation period differs a little from the period of the orbit. Over these weeks the difference is smaller than the uncertainty of the fit to Galileo's numbers.

Galileo gave no period in numbers. He wrote that he had not found the periods "for lack of time" [@galilei1892, p. 80], our translation. Near the end of the book he says it "is not yet given to gather their periods in numbers" [@galilei1892, p. 94], our translation. He gives one estimate in words. "The planet that runs through the largest orbit, to one who weighs carefully the returns noted before, seems to have half-monthly restitutions" [@galilei1892, p. 95], our translation. Half a month is about 15 days.

::: example ex:nas-half-month (Half a month?)
Use the outer-moon rows of the data set. Callisto was far west on 17 January and on 2 February. It was far east on 25 January and on 10 February [@galilei1892, pp. 83 to 89]. Estimate the elongation period, and compare it with Galileo's "half-monthly" and with the fit.

*Estimate.* From 17 January to 2 February is 16 days, and from 25 January to 10 February is also 16 days. Each gap is one full swing, so $T \approx \qty{16}{d}$.

*Solution.* The gaps between two greatest distances on the same side give the period directly. They have an uncertainty of about a day, since Galileo did not look every night and a greatest distance lies somewhere between his observations. The fit uses all 27 distances at once, with their hours, and gives $T = \qty{16.613}{d} \pm \qty{0.159}{d}$.

*Check.* Half a month is about 15.2 days, 1.4 days shorter than the fit. That is about nine times the uncertainty of the fit. So Galileo's own numbers, read with least squares, give a longer period than his estimate in words. Horizons gives $T = \qty{16.677}{d}$ [@horizons2026], within the uncertainty of the fit.
:::

## Minutes that are too small

Galileo's amplitude, 11.97′, is larger than Callisto's 9.31′ from Horizons. For the 27 chosen distances, Galileo's minutes divided by the minutes of Horizons give a mean ratio of 1.342. The single ratios range from 1.11 to 1.67. So Galileo's readings are too large, and the same angle held more of his minutes than true minutes. His minute was too small, like a ruler whose marks stand too close together. @fig:nas-scale plots each distance of Galileo against the distance of Callisto at the same hour.

::: figure fig:nas-scale {fig=f7-02-scale width=0.7 alt="A graph of Galileo's distance in minutes of arc, from 0 to 15, against the distance of Callisto from Horizons in minutes of arc, from 0 to 12, both taken without sign. Twenty-seven hollow marks lie between about 5.5 and 10 minutes on the horizontal axis and between 9 and 14 on the vertical axis. A dashed line through the origin with slope 1 is labelled equal. A solid accent line through the origin with slope 1.342 is labelled mean ratio 1.342. The marks lie around the accent line and above the dashed line."}
Galileo's distances of the outer moon against Callisto's distances from JPL Horizons at the same hours, without sign [@galilei1892, pp. 82 to 93; @horizons2026]. The accent line has the mean ratio, 1.342. Every mark lies above the dashed line of equal distances.
:::

A common factor like this is a systematic error. It does not show in the scatter about the fit, and it does not change the period. Suppose every distance is multiplied by the same factor $k$. Then the fitted $A$ and $B$ are multiplied by $k$, the sum of squares by $k^2$, and the best $T$ stays where it was. The condition is that the factor is the same on every night. An error in the angle of one of Galileo's hole plates would act in this way. But his text does not let us say which plates he used. F2 treats such errors in general (@sec:sys-what).

What remains after the fit is the scatter of 1.35′. Galileo claimed an error of "one or two minutes" for his method [@galilei1892, p. 62]. The scatter includes his reading errors, his hours and the change in the distance of Jupiter over the weeks. Even so, it agrees with his claim.

::: check chk:nas-moons
1. Why can a star 9′ or more from Jupiter be taken as the outer moon in Galileo's set? State the condition.
2. If all of Galileo's distances were 34 percent too large, which result of the fit would change, and which would not?
3. Why does the elongation period of a moon of Jupiter differ a little from the period of its orbit?
:::
