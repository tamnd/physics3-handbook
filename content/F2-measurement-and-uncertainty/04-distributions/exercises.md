---
title: Exercises
---

## Densities and the Gaussian

::: exercise exr:dis-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) How many of 20 Gaussian readings do you expect beyond two standard deviations, and how likely is at least one? (b) What is the standard uncertainty of 400 counts, and under which conditions? (c) What shape does the sum of ten small rectangular errors have? (d) Is every histogram of many readings a bell? Give one counter-example from the chapter.
:::

::: exercise exr:dis-bins {level=1 kind=computation}
A student times one swing of a pendulum 100 times; these are simulated readings. @fig:dis-exr-bins shows their histogram in bins of 0.04 s from 1.60 s to 2.00 s, with the counts 1, 0, 8, 22, 25, 14, 16, 10, 3 and 1. (a) Find the density estimate of each bin, and check that the areas add to 1. (b) Find the mean of the histogram from the bin centres, and compare it with the mean of the readings, 1.7983 s. Why do the two differ? (c) A bin holds 16 readings. By about how much would that count scatter if the student repeated the 100 timings?
:::

::: figure fig:dis-exr-bins {fig=f2-04-exr-bins width=0.8}
A histogram of 100 simulated timings of one swing of a pendulum, in ten bins of 0.04 s from 1.60 s to 2.00 s. The counts 1, 0, 8, 22, 25, 14, 16, 10, 3 and 1 are written above the bars.
:::

::: exercise exr:dis-fractions {level=1 kind=computation}
A thermometer in a bath at a steady temperature gives readings with Gaussian errors, of mean 20.00 °C and standard deviation 0.20 °C. (a) What fraction of readings lie above 20.50 °C? (b) What fraction lie between 19.80 °C and 20.40 °C? (c) In 500 readings, how many do you expect above 20.50 °C? Is a count of 6 a surprise? Use @eq:dis-sqrt-n.
:::

::: exercise exr:dis-fwhm {level=2 kind=derivation}
(a) From @eq:dis-gaussian, show that the full width at half the peak height is $2\sqrt{2\ln 2}\,\sigma = 2.355\sigma$. (b) Show that the curve changes from concave to convex at $\mu \pm \sigma$. (c) @fig:dis-exr-line shows a peak in the energy spectrum of a gamma-ray detector, computed as a Gaussian. Read its full width at half height from the figure, and find $\sigma$. (d) Why is the half width easier to read from a noisy spectrum than the points where the curve changes its bending?
:::

::: figure fig:dis-exr-line {fig=f2-04-exr-line width=0.8}
A Gaussian peak of counts against energy, from 500 keV to 800 keV, centred at 662 keV. A horizontal line marks half the peak height, and the two points where it meets the curve are at 637 keV and 687 keV.
:::

::: exercise exr:dis-shapes {level=2 kind=context}
@fig:dis-exr-qq shows normal probability plots of two sets of 40 simulated readings. (a) For each, say how the shape differs from a Gaussian: skewed, short-tailed, heavy-tailed, or made of two groups. (b) Suggest a cause in a real measurement for each: one is a set of reaction times, the other a set of lengths read by two students. (c) Would the mean and $s$ of each set mislead you, and how?
:::

::: figure fig:dis-exr-qq {fig=f2-04-exr-qq width=1}
Normal probability plots of two sets of 40 simulated readings, the reading against the Gaussian quantile, each with a straight line through the middle half of the points. (a) The points curve upward at the right end and lie flat at the left end. (b) The points form two separate straight runs, one above the other, joined by a step near the middle.
:::

::: exercise exr:dis-steps {level=2 kind=context}
A phone accelerometer in the range $\pm 8g$ turns acceleration into whole numbers, 4096 steps to $g = \qty{9.80665}{m/s^2}$. @fig:dis-exr-steps shows a histogram of 10 000 simulated readings with the noise of the lab, rounded to these steps, in bins of 0.0010 m/s². (a) Find the size of one step. (b) Explain the comb of tall and empty bins. Which bin widths avoid it? (c) The rounding adds a rectangular error to each reading. By @eq:dis-rectangular-variance, by what fraction does it raise the variance of noise of standard deviation 0.0127 m/s²? (d) What would you see in a real phone whose noise was smaller than one step?
:::

::: figure fig:dis-exr-steps {fig=f2-04-exr-steps width=0.8}
A histogram of 10 000 simulated accelerometer readings rounded to steps of 0.0024 m/s², in bins of 0.0010 m/s² from 9.76 m/s² to 9.85 m/s². Tall bars and empty bars alternate in an irregular pattern across the whole range, and the tops of the tall bars follow a bell.
:::

::: exercise exr:dis-two-uniforms {level=2 kind=derivation}
Two independent rounding errors each have a rectangular distribution of half-width $a$. (a) Show that their sum has a triangular density on $-2a < x < 2a$, of height $1/(2a)$ at zero. (b) Show that its standard deviation is $a\sqrt{2/3}$, both from the triangle and from the rule that the variances add. (c) Find the fractions within $\pm\sigma$ and $\pm 2\sigma$, and compare them with the rectangle and the Gaussian.
:::

## Counting

::: exercise exr:dis-geiger {level=1 kind=computation}
A Geiger counter far from any source counts 30 per minute on average. You count in intervals of 10 s. (a) What is the mean count per interval? (b) Find the probabilities of 0 and of 5 counts. (c) In 60 intervals, how many do you expect with no count? (d) All 60 intervals together hold 300 counts. Give the rate per minute with its standard uncertainty.
:::

::: exercise exr:dis-cars {level=2 kind=computation}
A student counts the cars passing a point in 20 intervals of one minute, near a traffic light. The simulated counts are 2, 11, 3, 0, 12, 9, 1, 4, 13, 2, 8, 10, 3, 1, 14, 6, 2, 9, 0 and 10, shown in @fig:dis-exr-cars. (a) Find the mean, $s^2$ and their ratio. (b) Compare the ratio with 1, using the standard deviation $\sqrt{2/N}$ of @sec:dis-rutherford. (c) Why do the cars not follow the Poisson law? (d) The total is 120 cars. Compare $\sqrt{120}$ with an uncertainty of the total from the scatter of the counts. Which would you report?
:::

::: figure fig:dis-exr-cars {fig=f2-04-exr-cars width=0.8}
Bars of the simulated number of cars counted in each of 20 intervals of one minute, from 0 to 14, against the number of the interval. High and low counts alternate in runs.
:::

::: exercise exr:dis-split {level=2 kind=derivation}
You have a total time $T$ to share between a count with a source, $t_\mathrm{s}$, and a count of the background, $t_\mathrm{b} = T - t_\mathrm{s}$. The rate with the source is $R_\mathrm{s}$ and the background rate is $R_\mathrm{b}$. (a) Use @eq:dis-net-rate, with $N_\mathrm{s} \approx R_\mathrm{s} t_\mathrm{s}$ and $N_\mathrm{b} \approx R_\mathrm{b} t_\mathrm{b}$, to show that $u(R)$ is smallest when $t_\mathrm{s}/t_\mathrm{b} = \sqrt{R_\mathrm{s}/R_\mathrm{b}}$. (b) For $R_\mathrm{s} = \qty{2.0}{s^{-1}}$, $R_\mathrm{b} = \qty{0.5}{s^{-1}}$ and $T = \qty{1000}{s}$, find the best split and $u(R)$, and compare with equal times.
:::

::: exercise exr:dis-dead-time {level=3 kind=computation}
After each count a Geiger counter is dead for $\tau = \qty{100}{\micro s}$ and misses any event in that time (@fig:dis-exr-dead-time). The events arrive at random at the true rate $n = \qty{1000}{s^{-1}}$. (a) Show that the counted rate is $m = n/(1 + n\tau)$, and evaluate it. (b) The time from one count to the next is $\tau$ plus a random wait with mean $1/n$ and standard deviation $1/n$. For counts in long intervals, the ratio of variance to mean equals the square of the ratio of the standard deviation to the mean of this time. Find that ratio. (c) Is $\sqrt{N}$ then too large or too small as the uncertainty of a count, and by what factor?
:::

::: figure fig:dis-exr-dead-time {fig=f2-04-exr-dead-time width=1}
A time line of random events, as ticks, over 5 ms. Each counted event starts a shaded dead period of 0.1 ms; events that fall inside a shaded period are drawn as hollow ticks and are not counted.
:::

## Sums and the 1910 counts

::: exercise exr:dis-two-dice {level=1 kind=computation}
(a) Find the probability that two fair dice add to 7. (b) Find the mean and the standard deviation of the sum. (c) Estimate the same probability from the Gaussian of the central limit theorem, with the half-step of @ex:dis-twenty-dice, and compare.
:::

::: exercise exr:dis-skew {level=3 kind=computation}
Reaction times and waiting times are skewed. Write a short program that adds $n$ independent errors, each with the exponential density $e^{-x}$ for $x > 0$, and repeats this 100 000 times. (a) For $n = 1$, 4, 10, 25 and 100, find the skewness of the sums, the mean of $(x - \mu)^3/\sigma^3$. (b) Compare with the exact value $2/\sqrt{n}$. (c) How many terms bring the skewness down to 0.2? Compare with the three or four terms that rounding errors need (@sec:dis-clt).
:::

::: exercise exr:dis-rutherford-classes {level=1 kind=computation}
Use the mean 3.8715 of the 1910 counts. (a) Find the predicted numbers of intervals with 1, 2, 4 and 10 particles, out of 2608. (b) The paper counted 203, 383, 532 and 10. Find each difference in units of the root of the prediction. (c) The paper counted 16 intervals with 10 or more particles. Compare with the Poisson prediction.
:::
