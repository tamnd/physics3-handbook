---
title: Exercises
---

## A first estimate and its factors

::: exercise exr:fer-predict-check {level=1 kind=estimation}
Look at the three numbers that you wrote for @fig:fer-predict. (a) Is the estimate of @ex:fer-tuners, 157, between your bounds? Is the count of the BLS, 150? (b) By what factor was your best guess off from 150? (c) Was your best guess nearer the middle of your bounds on the log line, or nearer the middle as numbers?
:::

::: exercise exr:fer-hair-growth {level=1 kind=estimation}
A hair on the head grows 0.3 to 0.4 mm in a day. Use the estimate of @ex:fer-hairs to find the total length of hair that a head grows in a day, in metres. Give the factor of uncertainty, with the spread of the growth and the spread of $N$ from the example.
:::

::: exercise exr:fer-crowd {level=1 kind=estimation}
A square of \qty{100}{m} by \qty{80}{m} is full of people at a concert. @fig:fer-exr-crowd shows a view from above of a sample of \qty{5}{m} by \qty{5}{m}. (a) Count the people in the sample and find the number in each square metre. (b) Estimate the people in the square. (c) The sample may not be typical: near the stage the crowd is denser, at the back it is thinner. Give the answer with the bounds of 1 and 4 people on each square metre, and its factor of uncertainty.
:::

::: figure fig:fer-exr-crowd {fig=f1-01-exr-crowd width=0.8}
(a) The square of @exr:fer-crowd, \qty{100}{m} by \qty{80}{m}, with the stage at the top and the sample square. (b) The sample of \qty{5}{m} by \qty{5}{m} seen from above, each dot a head. The positions are simulated.
:::

::: exercise exr:fer-bad-tree {level=2 kind=derivation}
A student estimates the number of teachers in a city of $10^{6}$ people with the tree of @fig:fer-exr-bad-tree. (a) Check the units of each box, and find the box whose unit is wrong. (b) Draw the tree again with the mistake fixed. (c) With the bounds in the figure, find the number of teachers and its factor of uncertainty.
:::

::: figure fig:fer-exr-bad-tree {fig=f1-01-exr-bad-tree width=1}
The tree of a student for the teachers of a city of one million people, for @exr:fer-bad-tree. Each box gives the bounds of a factor and its unit. One box is joined to the root in the wrong way.
:::

::: exercise exr:fer-fuel {level=2 kind=estimation}
Estimate the petrol that the cars of a country of $10^{8}$ people use in a year, with the tree of @fig:fer-exr-fuel-tree. Use these bounds: 0.3 to 0.7 cars for each person, 8000 to 20 000 km for each car in a year, and 5 to 10 litres for each 100 km. (a) Fill in the value and the unit of each box. (b) Find the answer and its factor of uncertainty. (c) Which leaf would you improve first?
:::

::: figure fig:fer-exr-fuel-tree {fig=f1-01-exr-fuel-tree width=0.8}
An empty tree for the petrol of the cars of a country, for @exr:fer-fuel. The root is the petrol in a year. The three leaves are the cars for each person, the distance of a car in a year and the petrol for each 100 km. The boxes for the values and the units are empty.
:::

::: exercise exr:fer-sea-drops {level=2 kind=estimation}
Fermi asked how many drops of water are in the sea. (a) The sea covers about 70 % of the surface of the Earth, $\qty{5.1e14}{m^2}$. Guess its mean depth from two bounds. (b) Guess the volume of a drop from a dropper from two bounds. (c) Find the number of drops, and its factor of uncertainty.
:::

## Bounds and spreads

::: exercise exr:fer-log-axis {level=1 kind=computation}
@fig:fer-exr-log-axis shows a log axis with four points. (a) Read the value of each point. (b) Find the point halfway between A and B on the axis, and the point halfway between C and D. Read their values. (c) Compare them with the geometric means of the values, and with the arithmetic means.
:::

::: figure fig:fer-exr-log-axis {fig=f1-01-exr-log-axis width=1}
A log axis from 1 to 100 000, for @exr:fer-log-axis, with the points A, B, C and D. Each power of ten has the same length.
:::

::: exercise exr:fer-class-guesses {level=2 kind=data}
Before they read @sec:fer-first-estimate, 30 students guess the number of piano tuners in the Chicago area. @fig:fer-exr-class-guesses shows the guesses on a log axis; they are simulated. The 15 lowest guesses are 5, 10, 10, 20, 20, 30, 50, 50, 50, 80, 100, 100, 100, 100 and 150. The 15 highest are 200, 200, 200, 300, 300, 500, 500, 1000, 1000, 1000, 2000, 5000, 10 000, 20 000 and 50 000. (a) Find the arithmetic mean, the median and the geometric mean of the guesses. (b) Which of the three is the best summary of the class, and why? (c) How many guesses lie in the range 59 to 414 of @ex:fer-tuner-spread?
:::

::: figure fig:fer-exr-class-guesses {fig=f1-01-exr-class-guesses width=0.8}
The guesses of 30 students for the number of piano tuners in the Chicago area, for @exr:fer-class-guesses, as a histogram on a log axis with one bin for each half of a power of ten. The line marks the count of the BLS, 150. The guesses are simulated.
:::

::: exercise exr:fer-air-spread {level=1 kind=computation}
Find the factor of uncertainty of the mass of the air in @ex:fer-air, from the bounds of the three lengths. Which length adds most to it?
:::

::: exercise exr:fer-square-floor {level=2 kind=derivation}
A student guesses that the side of a square room is 4 to 6 m, and finds the area of the floor as $L \times L$. (a) Find the factor of uncertainty of the area, with the guess of $L$ used twice. (b) The student treats the two factors $L$ as independent. What factor of uncertainty does that give, and why is it too small? (c) Use @eq:fer-spread-cov to show that, for one guess used $p$ times, the spread is $p\,s$.
:::

::: exercise exr:fer-monte-carlo {level=3 kind=computation}
Write a short program that draws five factors, each with the logarithm normal around zero with the spread $s = \ln 3$, and multiplies them. (a) Make 10 000 products. Find the fraction that lies within a factor of $3^{\sqrt 5}$ of 1. (b) Do it again with the first two factors equal in each draw, so that they share their error. Find the factor that holds two thirds of the products, and compare it with @eq:fer-spread-cov. (c) Do it again with the first factor in the numerator and the same draw in the denominator. What happens?
:::

## Checking

::: exercise exr:fer-tuner-ratios {level=2 kind=data}
Use the data set `bls-oews-tuners`. (a) For each of the 11 metro areas, find the ratio of the estimate, one tuner for each 60 000 people, to the count. (b) Find the geometric mean of the ratios and the standard deviation of their logarithms. (c) The relative standard errors of the counts are 19 % to 40 %. Can the data show that the cities differ in their tuners for each person?
:::

::: exercise exr:fer-nyc-water {level=2 kind=data}
Use the data set `city-water`. (a) Find the year in which the use for each person was lowest, and the use in litres. (b) By what factor did the use for each person fall from 1979 to 2024, and by what factor did the total use fall? (c) The population grew in that time. Which change in the tree of @ex:fer-city-water could explain a fall of the total use with more people?
:::

## The lab

::: exercise exr:fer-meter-feet {level=1 kind=computation}
A meter in the United States counts cubic feet. In a home of three people it reads 2304.5 at 07:00 and 2318.9 at 07:00 the next day. One cubic foot is \qty{28.3}{L}. Find the water of the home in the day, in litres, and the water of each person. Is the value for each person inside the bounds 100 to 300 litres of the leaf $u$ of @ex:fer-city-water?
:::

::: exercise exr:fer-shower-jug {level=1 kind=computation}
A home has no meter that you can read. You hold a jug under the shower for \qty{10}{s}. The jug with the water has a mass of \qty{1.45}{kg} on the kitchen scale, and the empty jug \qty{0.25}{kg}. Each of the three people of the home takes one shower of 6 minutes a day. (a) Find the flow of the shower in litres a second. (b) Find the water of the showers of the home in a day. (c) Each person flushes 5 times a day, and a flush takes \qty{6}{L}. Which uses more water in this home, the showers or the toilet?
:::

::: exercise exr:fer-water-week {level=2 kind=data}
The home of @lab:fer-water-day reads its meter at 07:00 on seven more mornings. The readings, in cubic metres, are 1308.276, 1308.902, 1309.581, 1310.150, 1310.874, 1311.462, 1312.303 and 1312.905. The readings are simulated. (a) Find the water of each of the seven days. (b) Find the geometric mean of the days, the water of each person in a mean day, and the standard deviation of the logarithms of the days. (c) The lab gave the leaf "one home on one day" a factor of uncertainty of 1.5. Is that factor large enough for the days of this home? What part of that leaf can a week of one home not test?
:::
