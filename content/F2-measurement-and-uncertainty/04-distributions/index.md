---
title: Distributions
---

::: figure fig:dis-opening {fig=f2-04-opening width=1}
Two histograms of repeated readings, both simulated. (a) 10 000 readings of the vertical acceleration of a phone lying at rest, taken at 100 Hz, with the noise of its data sheet: a bell centred near 9.806 m/s². (b) The counts of a Geiger counter far from any source, in 600 intervals of 1 s: most intervals have no count, some have one or two, and the histogram is not a bell.
:::

Lay a phone flat on a table and record its accelerometer for 100 s at 100 readings a second. The readings of the vertical axis are not all 9.806 m/s². They scatter by about 0.013 m/s², the noise that the data sheet of the sensor gives (@sec:ins-clock-sampling). Plot the 10 000 readings as a histogram, and you see a bell (@fig:dis-opening, panel (a)).

Now take a Geiger counter far from any source and count its clicks in each second for ten minutes. The counts are whole numbers, mostly 0 or 1, now and then 2 or 3. Their histogram in panel (b) is not a bell at all: it is tallest at zero and falls away to one side.

Chapter 3 described a set of readings by two numbers, the mean and the experimental standard deviation. This chapter looks at the whole shape. A shape is a distribution, and a histogram is our estimate of it. Three distributions do most of the work in measurement: the Gaussian, or normal, distribution of the bell; the rectangular distribution of a rounded reading, which Chapter 2 met; and the Poisson distribution of counts. The central limit theorem explains why so many errors give a bell, and when they do not. The chapter ends with the alpha particles that Rutherford and Geiger counted in 1910, and a lab with both histograms of @fig:dis-opening.

## Goals

After this chapter you can:

- read a histogram as an estimate of a probability density, and find probabilities as areas under the density;
- use the Gaussian distribution, with the fractions 68.3, 95.4 and 99.7 percent within $\pm\sigma$, $\pm 2\sigma$ and $\pm 3\sigma$, and judge a reading in the tails;
- use the rectangular distribution as a density, and find the variance of a sum of rectangular errors;
- use the Poisson distribution for counts, whose variance equals its mean, and give the standard uncertainty of a count and of a count rate less its background, with the conditions of each;
- state the central limit theorem with its conditions, see it at work in simulations, and see it fail when one error dominates or the tails are heavy;
- test the Poisson law on the counts of Rutherford, Geiger and Bateman and on counts of your own.

## Are you ready?

This chapter uses Chapter 2, the rectangular distribution of a rounded reading (@sec:ins-rectangular), and Chapter 3, the mean, the experimental standard deviation and the standard deviation of the mean (@sec:rep-standard-error). It also uses the exponential function, factorials, and the area under a curve as an integral (math3:P1, Chapters 5 and 6). Try the questions.

::: check chk:dis-ready
1. A balance shows whole grams and rounds. What is the half-width of the rectangular distribution of a reading, and its standard uncertainty? (@sec:ins-rectangular)
2. Ten readings have $s = 0.012$. What is the standard deviation of their mean? (@sec:rep-standard-error)
3. Two independent errors have standard deviations 3 and 4. What is the standard deviation of their sum? (@sec:rep-standard-error)
4. Find $e^{-2}$, $4!$ and $2^4 e^{-2}/4!$. (math3:P1, Chapter 5)
5. Find the area under $f(x) = 2x$ from $x = 0$ to $x = 1$, and from $x = 0$ to $x = 1/2$. (math3:P1, Chapter 6)
:::

## Predict

Before you read on, write down your answers. (1) In 20 readings with Gaussian errors, how many do you expect more than two standard deviations from the mean? (2) A counter gives 400 counts in 100 s. What is the standard uncertainty of the count, without repeating the measurement? (3) You add up ten small independent errors, each from a rectangular distribution. Is the histogram of the sum flat, a triangle or a bell? (4) Is every histogram of many readings a bell, if you take enough readings? @sec:dis-gaussian, @sec:dis-poisson and @sec:dis-clt give the answers, and @exr:dis-predict-check asks you to check yours.
