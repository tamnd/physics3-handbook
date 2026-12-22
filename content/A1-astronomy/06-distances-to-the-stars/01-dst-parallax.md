---
title: Parallax
---

Hold up a thumb at arm's length and look at it first with one eye, then with the other. The thumb jumps against the wall behind it. This jump, seen from the two ends of a baseline, measures a distance without a trip to the far end. This section turns the same idea on the stars. There the baseline is the orbit of the Earth and the angles are less than an arcsecond, and the first measurement took two thousand years of trying.

## Your thumb against the wall

Stretch out an arm, raise a thumb, and line it up with a mark on a far wall. Close the right eye: the left eye sees the thumb on one side of the mark. Now open the right eye and close the left one: the thumb jumps to the other side. Each eye looks along its own line through the thumb, and the two lines reach the wall at two places, @fig:dst-thumb.

::: figure fig:dst-thumb {fig=a1-06-thumb width=0.8}
The thumb at arm's length against a far wall, seen from above. Each eye sees the thumb along its own line, and the two lines meet the wall at two places, so the thumb jumps when you change eyes. The lines cross at the thumb at the angle $\theta$. The baseline $b$ is the distance between the eyes, and $d$ the distance from the eyes to the thumb. Not to scale: the eyes are drawn farther apart than they are.
:::

The two lines cross at the thumb at an angle $\theta$. Bring the thumb closer and the jump grows; move it away and the jump shrinks. The change in the direction of an object, seen from the two ends of a baseline, is its **parallax**. The angle $\theta$ is the parallax of the thumb for the baseline $b$ between the two eyes.

The baseline and the line to the thumb make the same figure as the diameter of the Moon and the line to the Moon in Chapter 2. So the small-angle rule @eq:ems-small-angle holds with the baseline in place of the diameter:
$$ \theta = \frac{b}{d} , $$ {#eq:dst-small-angle}
with $\theta$ in radians. The exact angle is $2\arctan(b/2d)$, and @eq:dst-small-angle overestimates it by the fraction $\theta^2/12$. A baseline twice as long gives twice the angle, and a distance twice as large gives half the angle. So a measured angle and a known baseline give the distance, $d = b/\theta$.

::: example ex:dst-thumb (The parallax of a thumb)
The pupils of your eyes are $b = \qty{6.4}{cm}$ apart, and your thumb is $d = \qty{60}{cm}$ from your eyes. Find the parallax of the thumb. At what distance would an object shift by only one arcminute?

By @eq:dst-small-angle,
$$ \theta = \frac{b}{d} = \frac{\qty{6.4}{cm}}{\qty{60}{cm}} = \qty{0.107}{rad} = \qty{6.11}{°} . $$
The exact angle is $2\arctan(b/2d) = \qty{6.106}{°}$, smaller by about $\theta^2/12$, or 0.1 percent. Even at $\qty{6}{°}$ the small-angle rule is good to a part in a thousand.

An arcminute is $\pi/10\,800$ of a radian, $\theta_1 = \qty{2.909e-4}{rad}$. The object that shifts by this much is at
$$ d_1 = \frac{b}{\theta_1} = \frac{\qty{0.064}{m}}{\qty{2.909e-4}{rad}} = \qty{220}{m} . $$
Beyond a few hundred metres the two eyes see the same direction, and the brain judges the distance by other clues.
:::

A longer baseline reaches farther. Surveyors find the distance of a far peak from two points a kilometre apart. Chapter 2 found the distance of the Moon with a baseline as long as the radius of the Earth (@sec:ems-moon-and-sun-distance). For the stars even the Earth is too small. The baseline must be the orbit of the Earth.

## The parallax of a star

In six months the Earth moves to the other side of the Sun, $\qty{2}{au}$ away. A near star then sits at a different place among the far stars behind it, @fig:dst-parallax-triangle. Astronomers measure the parallax of a star on the baseline from the Sun to the Earth, $b = \qty{1}{au}$, taken square to the line from the Sun to the star. The angle that this baseline covers, seen from the star, is the parallax $\varpi$ of the star. In the right triangle of the Sun, the Earth and the star,
$$ \tan\varpi = \frac{b}{d} , $$ {#eq:dst-tan}
where $d$ is the distance of the star from the Sun. Seen from the two ends of a diameter of the orbit, six months apart, the star shifts by $2\varpi$ against the far stars.

::: figure fig:dst-parallax-triangle {fig=a1-06-parallax-triangle width=1}
The parallax of a star. The baseline $b = \qty{1}{au}$ runs from the Sun to the Earth, square to the line from the Sun to the star at the distance $d$. Seen from the star, the baseline covers the angle $\varpi$, the parallax. Seen from the Earth at the top and at the bottom of its orbit, six months apart, the near star sits at two places among the far stars, $2\varpi$ apart. Not to scale: the drawing makes $\varpi$ about $\qty{7}{°}$, and the largest parallax of any star is less than $\qty{1}{″}$.
:::

The letter $\varpi$ is a form of the Greek $\pi$. Older books write $\pi$ for a parallax, as Chapter 2 does for the Moon. This book keeps $\pi$ for the number 3.14159 and writes $\varpi$ for the parallax of a star.

The far stars have parallaxes too, but much smaller ones. A shift measured against them is the difference of two parallaxes, a relative parallax. For the first measurements the difference was small. Gaia measures the parallax itself (@sec:dst-gaia).

All parallaxes of stars are small angles, so @eq:dst-tan becomes $\varpi = b/d$, with $\varpi$ in radians. The small angle makes the tangent a little too small, by the fraction $\varpi^2/3$. The error reaches 1 percent only at $\qty{9.9}{°}$. For a parallax of $\qty{1}{″}$, which is $\qty{4.848e-6}{rad}$, it is $8 \times 10^{-12}$, far below any measurement. For every star, then, the distance is
$$ d = \frac{\qty{1}{au}}{\varpi} , $$ {#eq:dst-au}
with $\varpi$ in radians. @sec:dst-parsec turns this into the unit that astronomers use.

## A year on the sky

Between two photos six months apart the star moves by $2\varpi$. Over the whole year it moves on a closed path, and it comes back to its start each year. The parallax pushes the star a little towards the Sun on the sky. So the path copies the orbit of the Earth, as the star would see it.

The shape of the path depends on where the star lies. Give the place of a star by its ecliptic longitude, along the ecliptic as for the Sun in Chapter 1 (@sec:sky-sun-year), and its ecliptic latitude $\beta$, its angle from the ecliptic. A star at the pole of the ecliptic, $\beta = \qty{90}{°}$, looks down on the orbit from above. It sees the orbit as a circle, and it traces a circle of radius $\varpi$. A star on the ecliptic sees the orbit edge on, and it moves back and forth on a line of half-length $\varpi$. In between, the path is an ellipse, @fig:dst-parallax-ellipse. Its semi-axis along the ecliptic is $\varpi$, and its semi-axis across the ecliptic is $\varpi \sin\beta$.

::: figure fig:dst-parallax-ellipse {fig=a1-06-parallax-ellipse width=1 interactive=dst-parallax}
The path of a near star against the far stars over a year, in units of its parallax $\varpi$, for three ecliptic latitudes $\beta$. East is on the left and the north pole of the ecliptic up. The star lies at the ecliptic longitude that the Sun passes about 21 December, and the dots are its places on the 21st day of each month. At the pole of the ecliptic the path is a circle of radius $\varpi$. At $\beta = \qty{30}{°}$ it is an ellipse half as tall as it is wide, and on the ecliptic it is a line.
:::

The long axis of the ellipse gives the parallax, whatever the latitude of the star. The short axis gives no new distance, but it is a check: its ratio to the long axis must be $\sin\beta$.

Now look back at the Predict. In the two photos one star moved and the other forty did not. It is the nearest star in the field. Between January and July the Earth crossed its orbit, and the near star shifted by up to $2\varpi$ against the far stars. Next January it is back in its first place. The far stars shift too, by amounts too small for the photos.

One more effect can move a star: its own motion through space, which @sec:dst-motions measures. This proper motion carries a star on in the same direction year after year, while the parallax brings it back each year. Three photos, in January, in July and in the next January, tell the two apart.

## Why the Greeks saw no parallax

The Greeks knew the argument. About 280 BCE Aristarchus of Samos put the Sun at the centre and let the Earth go around it. Archimedes reports that Aristarchus took the stars to be so far away that the orbit of the Earth was as a point beside their distance [@heath1913]. If the Earth moves, the stars must shift over the year. No one saw a shift. There were two ways out: the Earth stands still, or the stars are too far for the shift to be seen. Aristarchus took the second way; Ptolemy and most astronomers after him took the first.

How far must the stars be to hide their parallax? Hipparchus and Ptolemy measured the places of stars to about $\qty{1}{°}$ [@hog2011]. By @eq:dst-tan, no parallax as large as $\qty{1}{°}$ means that the stars are more than $\qty{57}{au}$ away. Tycho Brahe, around 1590, measured to about $\qty{1}{′}$ without a telescope [@hog2011]. He saw no parallax either, so the stars are beyond $\qty{3400}{au}$. Tycho took the lack of a parallax as one of his reasons to keep the Earth at rest [@hirshfeld2001].

The nearest star is about $\qty{270000}{au}$ away, and its parallax is $\qty{0.77}{″}$. That is about 4700 times smaller than the $\qty{1}{°}$ of Ptolemy, and 78 times smaller than the $\qty{1}{′}$ of Tycho. No eye could see it. The Greeks were right that they could not see a parallax. They did not know how far beyond their reach the stars are.

## Bradley finds the aberration of light

The telescope raised the accuracy of the places of stars. In 1725 James Bradley set out to find the parallax of $\gamma$ Draconis, a star that passes almost overhead in London. A telescope fixed to point near the zenith suffers least from the bending of light in the air. Over a year the star moved north and south by about $\qty{40}{″}$, a large shift. But the timing was wrong for a parallax. The star was farthest south in March and farthest north in September, a quarter of a year away from the extremes of a parallax [@bradley1729].

Bradley found the cause in 1728. Light comes from the star at the speed $c$, and the telescope moves across its path with the Earth at the speed $v$. Rain falls straight down, but a walker must tilt the umbrella forward. In the same way the telescope must tilt forward, towards the motion of the Earth, by the angle $v/c$ in radians. This shift is the aberration of light. With the speed of the Earth on its orbit from Chapter 1 (@ex:sky-orbit-speed), the largest shift is
$$ \kappa = \frac{v}{c} = \frac{\qty{29.78}{km/s}}{\const[4]{c}} = \qty{9.934e-5}{rad} = \qty{20.49}{″} , $$ {#eq:dst-aberration}
the constant of aberration. Across the year the star moves on an ellipse of semi-axis $\kappa$, of the same shape as its ellipse of parallax, @fig:dst-aberration.

::: figure fig:dst-aberration {fig=a1-06-aberration width=0.8}
The shift across the ecliptic over a year of a star near the pole of the ecliptic, at the ecliptic latitude $\qty{75}{°}$ and near the longitude of $\gamma$ Draconis. (a) The aberration of light, with the constant of aberration $\kappa = \qty{20.49}{″}$: the star is farthest south about 20 March and farthest north about 22 September. (b) The parallax, drawn for $\varpi = \qty{0.768}{″}$, the largest of any star: its extremes fall about 21 June and 21 December. The dashed lines mark the extremes; the two curves are a quarter of a year apart, and the scales differ by 27 times.
:::

The two effects differ in three ways. The aberration pushes the star towards the point to which the Earth moves, $\qty{90}{°}$ from the Sun. The parallax pushes it towards the Sun. So the extremes of the two fall a quarter of a year apart. The aberration of every star has the same size $\kappa$, whatever its distance, so it tells nothing about the distance. And it is large: 27 times the largest parallax of any star.

Bradley measured to about $\qty{1}{″}$ [@hog2011], and once he had taken out the aberration he found no parallax left. By @eq:dst-au this puts $\gamma$ Draconis beyond about $\qty{200000}{au}$. The search for a parallax had found something else: the first direct proof that the Earth moves around the Sun.

## Bessel and 61 Cygni

Two ideas brought the parallax within reach. The first is to measure a near star against faint stars close to it on the sky. The aberration, the bending of light in the air and the slow turn of the axis of the Earth move them all alike. The angles between them then change only by the difference of their parallaxes. The second is to choose a star that is likely to be near. A near star moves across the sky faster than a far one with the same speed through space. So astronomers looked for parallaxes in stars of large proper motion [@hog2011].

Friedrich Wilhelm Bessel chose 61 Cygni, a faint star in the Swan with a large proper motion [@hirshfeld2001]. At Königsberg he had a heliometer from the workshop of Fraunhofer. Its lens is cut in two halves that slide past each other, and the slide measures the angle between two stars. From August 1837 to October 1838 Bessel measured the angles from 61 Cygni to two faint stars, a, $\qty{8}{′}$ away, and b, $\qty{12}{′}$ away [@bessel1838].

From star a he found a parallax of $\qty{0.3690}{″}$, and from star b $\qty{0.2605}{″}$. Each has a mean error of about $\qty{0.028}{″}$, the standard uncertainty in the words of today. Together they give $\varpi = \qty{0.3136}{″}$ with the mean error $\qty{0.0202}{″}$ [@bessel1838; @hog2011]. @fig:dst-bessel sets these values against Gaia.

::: example ex:dst-bessel-distance (The distance of 61 Cygni in 1838)
Bessel found $\varpi = \qty{0.3136}{″}$ for 61 Cygni. Find the distance in astronomical units, and the time that light takes to cover it.

The parallax $\varpi = \qty{0.3136}{″}$ is $0.3136/206\,265 = 1.5204 \times 10^{-6}$ of a radian. By @eq:dst-au,
$$ d = \frac{\qty{1}{au}}{\varpi} = \frac{\qty{1}{au}}{1.5204 \times 10^{-6}} = \qty{6.577e5}{au} . $$
Bessel gave 657 700 au [@bessel1838]. Light covers $\qty{1}{au}$ in $\qty{499.0}{s}$, so it covers this distance in $6.577 \times 10^5 \times \qty{499.0}{s} = \qty{3.282e8}{s}$, or 10.4 years. The light that Bessel saw left 61 Cygni about ten years before.
:::

::: figure fig:dst-bessel {fig=a1-06-bessel-61cyg width=0.8}
The parallax of 61 Cygni in arcseconds, with bars of one standard uncertainty. Bessel's values of 1838 from each comparison star and from the two together [@bessel1838], and his value of 1840 [@hog2011], in the accent colour. Below them, the parallaxes of the two stars of 61 Cygni, A and B, in Gaia DR3 [@vallenari2023]; their bars are far smaller than the dots. The dashed line marks the mean of the two Gaia values.
:::

Gaia DR3 gives $\qty{0.28599}{″}$ for 61 Cygni A and $\qty{0.28601}{″}$ for its companion B [@vallenari2023]. Bessel's value is $\qty{0.028}{″}$ too large, 1.4 times his uncertainty. By the rules of today that is a fair agreement. His two comparison stars disagreed with each other by more than their uncertainties allow, a sign of errors that he did not know about. Two years later Bessel gave $\qty{0.3483}{″} \pm \qty{0.0141}{″}$, and that value is 4.4 times its uncertainty from Gaia [@hog2011]. More data with a hidden error can lead away from the truth.

Within two years of Bessel, Thomas Henderson gave the parallax of $\alpha$ Centauri and Friedrich Georg Wilhelm Struve that of Vega [@hog2011]. After two thousand years of looking, three parallaxes came almost at once. They put the nearest stars hundreds of thousands of astronomical units away.

::: check chk:dst-parallax
1. You hold a pencil $\qty{30}{cm}$ from your eyes, which are $\qty{6.4}{cm}$ apart. Find its parallax in degrees.
2. A star has the parallax $\qty{0.10}{″}$. How far is it, in astronomical units?
3. Two stars have the same parallax. One lies on the ecliptic and the other at the pole of the ecliptic. Describe the path of each over a year.
4. Why does the aberration of light not tell the distance of a star?
5. Bessel measured 61 Cygni against stars $\qty{8}{′}$ and $\qty{12}{′}$ away, not against stars $\qty{10}{°}$ away. Why?
:::
