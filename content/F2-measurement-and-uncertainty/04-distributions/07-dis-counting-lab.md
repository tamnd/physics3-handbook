---
title: "Lab: counts and noise"
---

This lab makes both histograms of @fig:dis-opening from your own readings. The first part records the noise of the phone's accelerometer and asks whether it is Gaussian. The second part counts rare events and asks whether they follow the Poisson law, with its variance equal to its mean. The phone by itself can do both parts; a cheap Geiger counter adds a second route for the counts (@fig:dis-lab-setup).

::: figure fig:dis-lab-setup {fig=f2-04-lab-setup width=1}
The set-up of the lab. (a) A phone lies flat on a folded towel on a table, recording its accelerometer. (b) The second route of part two: a Geiger counter on a closed jar of salt substitute, and the same counter at the far side of the room for the background.
:::

::: lab lab:dis-counting (Counts and noise) {kind=home kit=phone}
*Goal.* Record 10 000 readings of the phone's accelerometer at rest and compare their histogram with a Gaussian. Then count rare events in many equal intervals, and test whether their variance equals their mean.

*Kit.* A phone with an app that records the accelerometer with timestamps, such as phyphox [@staacks2018]. A folded towel. A computer with a spreadsheet or a short program. For the second route of part two: a Geiger counter kit that clicks or logs counts, and a closed jar of salt substitute, which is mostly potassium chloride.

*Steps.*

1. Lay the phone flat on the towel, away from doors and machines. Record the acceleration at 100 Hz for at least 110 s, and do not touch the table.
2. Drop the first and the last 5 s of the record, and keep 10 000 readings of the vertical axis.
3. Find the mean and $s$. Plot the readings in order, then as a histogram in bins of $s/5$, as a density by @eq:dis-density-estimate, with the Gaussian of the same mean and $s$.
4. Count the readings beyond $\pm s$, $\pm 2s$ and $\pm 3s$ and compare with @eq:dis-gaussian-fractions.
5. Part two, phone route: split the 10 000 readings into 100 blocks of 100. In each block, count the readings more than $2s$ above the mean. These counts are your rare events.
6. Part two, counter route: count the clicks in 60 intervals of 10 s with the counter far from the jar, then in 60 intervals of 10 s with the counter on the jar.
7. For each set of counts, find the mean, the experimental variance and their ratio. Draw the histogram with the Poisson probabilities of the same mean. For the counter, find the net rate from the salt by @eq:dis-net-rate.

::: safety
A Geiger counter kit has a high voltage in its tube circuit: keep its case closed and run it on batteries. Salt substitute is a food product, and its radioactivity is low; keep the jar closed and away from small children.
:::
:::

## The analysis

*Simulated readings.* The readings of this section are simulated readings, not a measurement. The accelerometer readings are the 10 000 readings of @fig:dis-opening: a centre of 9.806 m/s² with normal noise of 0.0127 m/s². That noise is the 1.3 mg at 100 Hz of the data sheet of the BMI160 sensor [@bosch2020bmi160]. The counts of the counter were drawn from Poisson distributions with means of 5.0 per interval away from the jar and 18.0 on it.

The 10 000 readings have the mean 9.80582 m/s² and $s = 0.01275$ m/s². The fractions within $\pm s$, $\pm 2s$ and $\pm 3s$ are 68.2, 95.6 and 99.68 percent, against 68.3, 95.4 and 99.73 for a Gaussian (@sec:dis-gaussian). The histogram follows the bell in @fig:dis-lab-results (a). For a real phone, look for what the simulation leaves out: a slow drift of the mean as the sensor warms, or steps of the converter, which @exr:dis-steps takes up.

The counts give the table. In each block of 100 readings, a reading lies more than $2s$ above the mean with probability 0.023 for a Gaussian. These rare events are close to Poisson, with a variance slightly below the mean: $1 - 0.023 = 0.977$ times it, since each block has only 100 chances.

| Counts | Intervals | Mean | Variance | Variance/mean | $u$ of the ratio |
| --- | --- | --- | --- | --- | --- |
| Readings beyond $+2s$, blocks of 100 | 100 | 2.10 | 1.83 | 0.87 | 0.14 |
| Clicks in 10 s, away from the jar | 60 | 4.32 | 4.32 | 1.00 | 0.18 |
| Clicks in 10 s, on the jar | 60 | 17.68 | 22.59 | 1.28 | 0.18 |

The $u$ of the ratio is $\sqrt{2/(N - 1)}$ for $N$ intervals, the scatter that a Poisson count would give. All three ratios lie within 1.6 such uncertainties of 1, so the three sets of counts agree with the Poisson law. The histograms in @fig:dis-lab-results (b) and (c) show the shapes: near a mean of 2 the counts lean to the right, and near 18 they are a bell.

::: figure fig:dis-lab-results {fig=f2-04-lab-results width=1}
The simulated readings of the lab. (a) The histogram of the 10 000 accelerometer readings as a density, in bins 0.0025 m/s² wide, with the Gaussian of the same mean and $s$. (b) The counts of readings beyond $+2s$ in 100 blocks of 100, as the fraction of blocks with each count, with the Poisson probabilities of the mean 2.10 as dots. (c) The counts of clicks in 60 intervals of 10 s on the jar, as fractions, with the Poisson probabilities of the mean 17.68 as dots.
:::

The net rate from the salt is
$$ R = \frac{1061 - 259}{\qty{600}{s}} = \qty{1.337}{s^{-1}} , \qquad u(R) = \frac{\sqrt{1061 + 259}}{\qty{600}{s}} = \qty{0.061}{s^{-1}} , $$
by @eq:dis-net-rate with equal times, so $R = \qty{1.34(6)}{s^{-1}}$. The background, 0.43 counts per second or 26 per minute, is the usual background of a small counter, and close to the rate at which Rutherford and Geiger counted their flashes (@sec:dis-rutherford).
