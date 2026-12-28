---
title: Misconceptions
---

A histogram looks simple, and that is how six wrong ideas about distributions get into lab reports. Each is set out below with the evidence against it.

::: misconception mis:dis-all-gaussian (All errors are Gaussian)
A rounding error is rectangular, a count is Poisson, and a blunder belongs to no tidy law (@sec:dis-uniform, @sec:dis-poisson). The Gaussian arises when many small independent errors add, none dominating (@sec:dis-clt). The counts of a background of 0.5 per second, in @fig:dis-opening (b), are not a bell at all. Look at the shape before you use the Gaussian fractions.
:::

::: misconception mis:dis-two-sigma-wrong (A reading outside two standard deviations is wrong)
For Gaussian errors, one reading in 22 lies beyond $\pm 2\sigma$ (@sec:dis-gaussian). In 20 good readings, at least one lies that far out with probability 0.61 (@ex:dis-two-sigma). A far reading is a reason to look for a cause, not a reason to drop it. Beyond $\pm 4\sigma$ the Gaussian gives one in 16 000, and there a reading is worth a hard look.
:::

::: misconception mis:dis-histogram-is-distribution (A histogram is the distribution)
A histogram is an estimate of the density, with a scatter of about $\sqrt{n_j}$ in each bin and a shape that depends on the bin width (@sec:dis-histograms, @fig:dis-bin-widths). Ten thousand readings in narrow bins still show jumps that the density does not have. The bumps of a histogram of fifty readings are mostly noise.
:::

::: misconception mis:dis-sqrt-n-always (The uncertainty of a count is always its square root)
The rule $u(N) = \sqrt{N}$ holds for a count of independent events at a steady rate, counted directly (@eq:dis-sqrt-n). It fails for a scaled number, such as a display that shows ten times the clicks, and for events that come in groups, such as cars in a queue. It fails for a counter that misses events at high rates. It also fails for a number that is not a count of random events at all, such as the hot pixels of a camera, which appear in every frame. The test is the ratio of variance to mean in repeated counts (@sec:dis-poisson, @lab:dis-counting).
:::

::: misconception mis:dis-average-gaussian (Averaging always gives a Gaussian)
The central limit theorem needs independent errors with finite variances, none dominating (@sec:dis-clt). One large rounding error keeps a flat top in the sum, and a heavy-tailed error such as a Cauchy error does not average down at all (@fig:dis-no-bell). Correlated readings, as in Chapter 3, break the first condition.
:::

::: misconception mis:dis-wider-worse (A wider histogram means a worse instrument)
The width of a histogram is the spread of single readings, set by the noise and by the conditions. A sensor sampled faster passes more noise: the BMI160 has 0.5 mg of noise at 12.5 Hz and 1.3 mg at 100 Hz [@bosch2020bmi160]. Yet the mean of one second of readings has about the same uncertainty, 0.14 mg and 0.13 mg, if the readings are independent. And a wide histogram from a varying quantity, such as a swinging phone, shows the quantity, not the instrument. Compare instruments by the uncertainty of the result, under stated conditions (@sec:dis-histograms).
:::
