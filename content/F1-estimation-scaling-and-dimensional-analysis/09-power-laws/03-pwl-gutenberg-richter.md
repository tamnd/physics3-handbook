---
title: The Gutenberg-Richter law
---

Small earthquakes are common and large ones are rare. Seismologists need to know how rare, because the rate of large earthquakes sets the danger to a city. The counts of @fig:pwl-opening follow a power law, and this section fits it to five years of the world's earthquakes.

## The magnitude is a logarithm

The size of an earthquake is given by its magnitude $M$. A step of one unit of magnitude means about ten times the amplitude of the waves, and about 32 times the energy [@usgs2017comcat]. So the magnitude is a logarithm of the energy $E$ of the earthquake:
$$ \log_{10} E = 1.5 \, M + \text{const} , $$ {#eq:pwl-energy}
because $10^{1.5} = 31.6$. There are several types of magnitude, each found from different waves of the earthquake. They agree within a few tenths for earthquakes of middle size. For the smallest and the largest ones they can differ by more than a unit [@usgs2017comcat]. For large earthquakes the catalogue prefers the moment magnitude $M_\text{w}$. It comes from the area of the fault that slipped and the mean distance of the slip [@usgs2017comcat].

The data set `usgs-comcat` holds five years of ComCat, the catalogue of the earthquakes of the world of the U.S. Geological Survey [@usgs2017comcat]. It has 76 783 earthquakes of magnitude 4.0 or more from 2019 to 2023, and 8840 of magnitude 5.0 or more. @fig:pwl-map shows where the largest of them happened.

::: figure fig:pwl-map {fig=f1-09-map width=1}
The 697 earthquakes of magnitude 6.0 or more of 2019 to 2023 from `usgs-comcat`, at their longitude and latitude. The dots in the accent are those of magnitude 7.0 or more. No coastlines are drawn.
:::

The earthquakes are not spread over the Earth. They lie along narrow belts, the largest of which runs round the Pacific Ocean. Gutenberg and Richter mapped the same belts in 1949 [@gutenberg1949].

## The law

How do you test such a law? You need many earthquakes, and so a catalogue of the whole world over many years.

::: experiment xp:pwl-gutenberg-richter (The count of Gutenberg and Richter)
In 1949 Gutenberg and Richter counted the large earthquakes of the world from 1904 on. They fitted the yearly number in each tenth of magnitude by least squares to a law of the form $\log_{10} N = a - b M$. For the shallow earthquakes they found $b = 0.90 \pm 0.02$ [@gutenberg1949]. In southern California and in New Zealand, the law held down to magnitude 4 at least.
:::

The law that they found is now called the **Gutenberg-Richter law**.

::: law law:pwl-gutenberg-richter (Gutenberg-Richter law) {evidence=xp:pwl-gutenberg-richter lean="none: an empirical law fitted to data"}
In a region and a time, the number of earthquakes of magnitude $M$ or more falls by a constant factor $10^{b}$ for each unit of $M$. The $b$-value is near 1. The law holds above the magnitude below which the catalogue misses earthquakes.
:::

For the yearly number $N$ of earthquakes of magnitude $M$ or more, the law is
$$ \log_{10} N = a - b M . $$ {#eq:pwl-gr}
The constant $a$ depends on the size of the region and on its activity. The $b$-value describes how the earthquakes share out between small and large.

Why is this a power law? With @eq:pwl-energy, $M = (\log_{10} E)/1.5 + \text{const}$. Put this into @eq:pwl-gr: the number of earthquakes with an energy of $E$ or more is $N \propto E^{-b/1.5}$. For $b = 1$ the exponent is $-2/3$. A law that is exponential in the magnitude is a power law in the energy.

## The b-value of five years

@fig:pwl-gr-cumulative plots the yearly number of earthquakes of magnitude $M$ or more, from the counts of `usgs-comcat`. On a log axis the dots lie on a straight line from 5.5 up. Below 5.3 they lie above the dashed part of the line, by up to a factor of 1.6. Below 4.5 they also flatten, because the catalogue misses many small earthquakes, as in @fig:pwl-opening.

::: figure fig:pwl-gr-cumulative {fig=f1-09-gr-cumulative width=0.8}
The number of earthquakes of magnitude $M$ or more in one year, the mean of 2019 to 2023 from `usgs-comcat`. The line in the accent is the fit of @eq:pwl-gr to the black dots, from 5.5 to 7.5. It is dashed outside that range.
:::

Where should the fit start? Not at 4.5, where the counts still bend. The dots above the dashed line give a second reason to start higher. From 4.4 to 5.2, each tenth of magnitude in @fig:pwl-opening holds 1.2 to 2 times more earthquakes than the law fitted from 5.5 up. The data set gives the type of each magnitude only from 5.0 up. From magnitude 5.0 to 5.4 only 52 % of the earthquakes have a moment magnitude. Most of the others have a magnitude of the type mb, from the body waves. From 5.5 up, 94 % have a moment magnitude. Two types of magnitude in one fit give a slope that belongs to neither. The data do not show that the mb magnitudes cause the excess. They show only that the counts below 5.3 do not follow the law of the range from 5.5 up. So the fit starts at 5.5, where nearly all magnitudes are of one type. It ends at 7.5, where only 21 earthquakes of magnitude 7.5 or more remain.

::: example ex:pwl-b-value (The b-value of the world and the earthquakes of magnitude 8)
Fit @eq:pwl-gr to the yearly numbers of earthquakes of magnitude $M$ or more of `usgs-comcat`, at the 21 magnitudes 5.5, 5.6, and so on to 7.5. Then predict the yearly number of earthquakes of magnitude 8 or more.

*The data.* The yearly numbers run from 475.4 at magnitude 5.5 through 139.4 at 6.0 and 13.6 at 7.0 to 4.2 at 7.5.

*The fit.* Least squares on $\log_{10} N$ against $M$, as in @sec:pwl-least-squares, gives $b = 1.030 \pm 0.007$ and $a = 8.324$.

*The prediction.* $N(8) = 10^{8.324 - 1.030 \times 8} = 10^{0.084} = 1.2$ a year.

*The check.* The catalogue has 4 earthquakes of magnitude 8.0 or more in the five years: 0.8 a year.

*Meaning.* The law fitted below 7.5 predicts about 6 earthquakes of magnitude 8 or more in five years, and 4 happened. A count of about 6 scatters by about $\sqrt{6} = 2.4$, so the two agree. A $b$-value of 1 means ten times fewer earthquakes for each step of one unit of magnitude.
:::

The $b$-value of the world is near 1, a little above the 0.90 of Gutenberg and Richter. Their magnitudes of shallow earthquakes were of an older type, found from the surface waves [@gutenberg1949].

## The uncertainty is too small

The fit gave $b = 1.030 \pm 0.007$. Is the uncertainty right? Look at the points of the fit. Each point counts all the earthquakes of magnitude $M$ or more. So the point at 6.0 holds every earthquake of the point at 6.1, and 31 more. The points share their data, and their scatter is not independent. This breaks condition 2 of @sec:pwl-least-squares.

The data show the effect. Fit each year of the catalogue by itself, from 5.5 to 7.0. The five years give $b$-values from 0.94 to 1.13, and least squares gives each of them an uncertainty of only 0.01 to 0.03. The five values have a standard deviation of 0.08, about five times the typical uncertainty of one of them. Clauset, Shalizi and Newman warn that the uncertainty of a least-squares fit to a cumulative count is often far too small [@clauset2009]. A later section of this chapter gives a better method, the method of maximum likelihood, with an honest uncertainty.

## The return time

The yearly number of @eq:pwl-gr gives the mean time between two earthquakes of magnitude $M$ or more, the *return time* $T = 1/N$. The fit gives 13.1 earthquakes of magnitude 7 or more each year, so their return time is about 4 weeks. For magnitude 8 or more it is about 10 months, and the five years of the catalogue gave 15 months.

A return time is a mean over many earthquakes. It does not say when the next one comes. The law counts earthquakes; it does not predict them.

How do the earthquakes share the energy? Each step of one unit of magnitude divides the number by about 10 and multiplies the energy of each earthquake by about 32. So the earthquakes of each unit of magnitude, all together, release about three times more energy than those of the unit below. The few largest earthquakes release most of the energy of all earthquakes.

::: check chk:pwl-gutenberg-richter
1. In a region, $b = 1$ and 200 earthquakes of magnitude 3 or more happen each year. How many of magnitude 5 or more happen each year?
2. By what factor does the energy of an earthquake grow from magnitude 6 to magnitude 8?
3. Why does a fit of the Gutenberg-Richter law start above the smallest magnitude of the catalogue?
:::
