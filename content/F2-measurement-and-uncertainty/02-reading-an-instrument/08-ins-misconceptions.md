---
title: Misconceptions
---

Six wrong ideas about reading an instrument keep coming back in lab reports. Here is each one, set against what this chapter showed.

::: misconception mis:ins-smallest-division (The uncertainty of a reading is the smallest division)
The smallest division is the resolution $\delta x$, the width of the interval that the reading leaves open. It is not a standard uncertainty. The reading leaves a half-width $a = \delta x/2$, and when nothing favours one place in the interval, the standard uncertainty is $a/\sqrt{3} = \delta x/\sqrt{12}$, about 0.29 of a division (@sec:ins-rectangular). Quoting a whole division overstates it by a factor of 3.5. On the other side, the resolution is often not the largest term. The calibration of the instrument (@sec:ins-calibration), the setting of its zero, or the noise of the signal may be larger, and then the division is not the uncertainty at all.
:::

::: misconception mis:ins-half-division (The uncertainty of a reading is half a division)
Half a division is the half-width $a$ of the interval, which is a bound on the error, not a standard uncertainty. A standard uncertainty is the standard deviation of the distribution you believe, and for a rectangle of half-width $a$ it is $a/\sqrt{3}$, which is 0.58 of the half-width (@eq:ins-rectangular). The difference matters when terms are combined: a bound added to standard uncertainties gives a total that means nothing. Half a division is also too small when the reading itself is a judgement between marks, or when a second reading sets the zero (@sec:ins-other-shapes).
:::

::: misconception mis:ins-digital-exact (A digital display has no uncertainty beyond its last digit)
The last digit sets the resolution of the display, and nothing else. The digits come from a sensor and a converter that have their own errors, which the data sheet or the certificate states. For a cheap meter they are often several times the last digit (@sec:ins-calibration). A display may also truncate rather than round, which moves the whole interval by half a digit and calls for a correction (@ex:ins-stopwatch). And the person who starts and stops a stopwatch adds a reaction time of about 0.1 s, which no display shows.
:::

::: misconception mis:ins-type-b-guess (A Type B uncertainty is a guess, so it is worse than a Type A uncertainty)
Both kinds are standard deviations of distributions, and they combine in the same way; the letters say only how each was found (@sec:ins-type-b). A Type B value from a certificate rests on many measurements made by a laboratory with better instruments than yours. A Type A value from five readings rests on five numbers, and it is itself uncertain by about 35 percent. Some terms can only be found by Type B: a constant offset of an instrument does not show in any number of repeated readings with that instrument, and only a calibration finds it.
:::

::: misconception mis:ins-always-normal (Every distribution is normal)
The normal distribution is common for good reasons, which Chapter 4 gives, but the distribution of the error of one reading is often not normal. The rounding of a display gives a rectangle, the difference of two such readings gives a triangle, and a quantity that swings between two limits gives a U shape (@sec:ins-other-shapes, @fig:ins-shapes). The shape sets the factor between the half-width and the standard uncertainty: $1/\sqrt{3}$, $1/\sqrt{6}$ or $1/\sqrt{2}$. Read as a normal distribution with $a$ as two standard deviations, a rectangle gives $a/2$, which is 13 percent too small.
:::

::: misconception mis:ins-faster-better (A faster sampling rate always gives a better result)
A faster rate gives a smaller sampling interval, and while the sampling decides, the uncertainty of a timing falls as $1/f_\mathrm{s}$ (@eq:ins-peak-time). But the noise of a sensor grows with its rate, and once the noise is larger than the drop of the signal over one sampling interval, the noise decides (@fig:ins-peak-error). In the simulated runs of @lab:ins-spring-period, 200 Hz gave a period with twice the standard uncertainty of 50 Hz. Past that point, a better rule for the peak helps, such as a fit of a parabola to the samples near the top.
:::
