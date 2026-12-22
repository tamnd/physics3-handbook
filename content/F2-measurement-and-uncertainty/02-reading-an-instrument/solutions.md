---
title: Solutions
---

## Check yourself

::: answer chk:ins-ready
1. 23.25(3) mm, or $(23.25 \pm 0.03)$ mm, where 0.03 mm is the standard uncertainty.
2. Both have $\sqrt{0.3^2 + 0.4^2} = 0.5$ mm, since the variances of independent errors add.
3. $\int_{-a}^{a} x^2 \, dx = 2a^3/3$.
4. A flat top of height $1/(2a)$ from $-a$ to $a$, and zero elsewhere. The area is $2a \times 1/(2a) = 1$.
5. A day is 86 400 s, so 1 s a day is $1/86\,400 = 1.16 \times 10^{-5}$, or 11.6 ppm.
:::

::: answer chk:ins-resolution
1. The reading means a mass between 252.5 g and 253.5 g; the half-width is 0.5 g.
2. A truncating display shows 21.4 °C for every value from 21.40 °C up to 21.50 °C. The corrected value is 21.45 °C, and the half-width is 0.05 °C.
3. $3\ \text{mm} \times \tan 10° = 0.53$ mm.
:::

::: answer chk:ins-rectangular
1. $a = 0.005$ mm, so $u = 0.005/\sqrt{3} = 0.0029$ mm.
2. $1.5u = 1.5a/\sqrt{3} = 0.866a$, so the fraction is 0.866, or 86.6 percent.
3. The right value is $0.1/\sqrt{12} = 0.029$ °C, so 0.1 °C is too large by $\sqrt{12} = 3.5$.
:::

::: answer chk:ins-shapes
1. Each reading has $a = 0.05$ °C. The difference, 0.2 °C, has a triangular error with $a_\mathrm{T} = 0.1$ °C, so $u = 0.1/\sqrt{6} = 0.041$ °C.
2. U-shaped with $a = 0.5$ V, so $0.5/\sqrt{2} = 0.35$ V, the RMS value of the sine.
3. $u = 0.6/2 = 0.3$ g. With a bare $\pm 0.6$ g, take a rectangle: $u = 0.6/\sqrt{3} = 0.35$ g.
:::

::: answer chk:ins-calibration
1. The correction is $C = +0.012$ g, so the corrected mass is $199.993 + 0.012 = 200.005$ g, and $u(C) = 0.004/2 = 0.002$ g.
2. It bounds every instrument of the class; the error of yours may have either sign, so nothing is known to remove.
3. $L = 5$ m, so the maximum permissible error is $\pm(0.3 + 0.2 \times 5) = \pm 1.3$ mm, and $u = 1.3/\sqrt{3} = 0.75$ mm.
:::

::: answer chk:ins-clock-sampling
1. $u(T) = 20\ \text{ms}/(10\sqrt{6}) = 0.82$ ms.
2. Yes: $1.6\ \text{s} \times 50\ \text{Hz} = 80$, so $T = 80\,\Delta t$. The second condition fails. Every peak falls at the same place between the samples, so the errors of all the peak times are equal and the triangle does not apply.
3. $0.81\ \text{s} \times 5 \times 10^{-5}/\sqrt{3} = 23$ μs.
:::

## Resolution

::: answer exr:ins-predict-check
(a) 0.29 mm, 0.029 °C, 0.0029 s. (b) A correction of $+0.005$ s. (c) No: the reaction time, near 0.1 s.
:::

::: solution exr:ins-predict-check
(a) Ruler: $\delta x = 1$ mm, $a = 0.5$ mm, $u = 0.29$ mm. Thermometer: $\delta x = 0.1$ °C, $a = 0.05$ °C, $u = 0.029$ °C. Stopwatch: $\delta x = 0.01$ s, $a = 0.005$ s, $u = 0.0029$ s. (b) The half-width and $u$ stay the same, and the reading gets the correction $+0.005$ s, to 9.875 s (@ex:ins-stopwatch). (c) No. The reaction time of the hand that starts and stops the watch, near 0.1 s, is about 35 times the standard uncertainty from the resolution.
:::

::: answer exr:ins-voltmeter
(a) 0.058 V. (b) 0.012 V. (c) 0.087 V; combined 0.104 V and 0.087 V.
:::

::: solution exr:ins-voltmeter
(a) 6.4 V, with $a = 0.1$ V and $u = 0.058$ V. (b) 6.44 V, with $a = 0.02$ V and $u = 0.012$ V. (c) The bound is $0.015 \times 10\ \text{V} = 0.15$ V, so $u = 0.15/\sqrt{3} = 0.087$ V. Combined with (a), $\sqrt{0.087^2 + 0.058^2} = 0.104$ V; with (b), 0.087 V. The careful reading cut $u$ by 16 percent; the accuracy of the meter dominates.
:::

## Shapes of distributions

::: answer exr:ins-same-readings
(a) No. (c) 0.0029 mm, and the calibration of the caliper.
:::

::: solution exr:ins-same-readings
(a) No. The scatter is smaller than the step of the display, so every reading fell into one interval. (b) The resolution hides the scatter. (c) From the resolution, $u = 0.005/\sqrt{3} = 0.0029$ mm. The budget also needs the calibration of the caliper: its error of indication at 23 mm, from a certificate or a check against a gauge block.
:::

::: answer exr:ins-thermostat
(a) 1.15 K. (b) 1.41 K. (c) Close to 2 K.
:::

::: solution exr:ins-thermostat
The half-width is $a = 2$ K in each case. (a) Straight rises and falls spend equal times at each temperature, so the distribution is rectangular: $u = 2/\sqrt{3} = 1.15$ K. (b) A sine gives the U shape: $u = 2/\sqrt{2} = 1.41$ K. (c) Two spikes near the limits: $u$ approaches $a = 2$ K. A swing that spends more time near the limits puts more readings far from the centre.
:::

## Calibration

::: answer exr:ins-cert-95
19.95(6) °C.
:::

::: solution exr:ins-cert-95
The corrected temperature is $19.8 + 0.15 = 19.95$ °C. The certificate states a normal distribution and 95 percent, so $k = 1.96$ and $u(C) = 0.10/1.96 = 0.0510$ °C. The reading has $u(r) = 0.05/\sqrt{3} = 0.0289$ °C. By @eq:ins-corrected, $u = \sqrt{0.0510^2 + 0.0289^2} = 0.0586$ °C, so the result is 19.95(6) °C. The conditions: independent errors of reading and calibration, a correction found at 20 °C that holds at 19.8 °C, and no change since the calibration.
:::

::: answer exr:ins-tape
(a) $\pm 0.9$ mm. (b) 0.59 mm. (c) 0.37 mm.
:::

::: solution exr:ins-tape
(a) $L$ = 2.346 m is rounded up to 3 m, so the maximum permissible error is $\pm(0.3 + 0.2 \times 3) = \pm 0.9$ mm. (b) The class gives $u = 0.9/\sqrt{3} = 0.520$ mm, and the reading gives $0.5/\sqrt{3} = 0.289$ mm, so $u = \sqrt{0.520^2 + 0.289^2} = 0.59$ mm. (c) Class I: $\pm(0.1 + 0.1 \times 3) = \pm 0.4$ mm, $u = 0.231$ mm, and with the reading $u = 0.37$ mm. Now the reading is the larger term.
:::

::: answer exr:ins-multimeter
(a) 0.0257 V. (b) 0.0148 V. (c) Nothing that shows.
:::

::: solution exr:ins-multimeter
(a) $0.005 \times 4.732 + 2 \times 0.001 = 0.0257$ V. (b) The specification is a bare bound for every meter of the model, so take a rectangle: $u = 0.0257/\sqrt{3} = 0.0148$ V, and the result is 4.732(15) V. (c) The resolution gives $0.0005/\sqrt{3} = 0.000\,29$ V, and $\sqrt{0.014\,81^2 + 0.000\,29^2}$ differs from 0.014 81 V by 0.02 percent: nothing.
:::

::: answer exr:ins-ruler-correction
(a) 4.1. (b) 200.77(28) mm. (c) It lies outside the checked range.
:::

::: solution exr:ins-ruler-correction
(a) $3.818/0.939 = 4.1$ standard uncertainties, so the slope is not zero within its uncertainty. (b) $\ell = 200.0/(1 - 0.003\,818) = 200.77$ mm. The correction has $u = 200.0 \times 0.000\,939 = 0.188$ mm. The reading is a difference of two readings with $a = 0.25$ mm, so $u = 0.5/\sqrt{6} = 0.204$ mm. Together, $u(\ell) = \sqrt{0.188^2 + 0.204^2} = 0.28$ mm, and $\ell$ = 200.77(28) mm. (c) The check ran from 23 mm to 149 mm, and 200 mm lies outside. The data do not show that the proportion holds beyond the last check point.
:::

## Time from a phone

::: answer exr:ins-pendulum-timing
(a) 0.408 ms and 0.058 ms. (b) 0.412 ms, $2.1 \times 10^{-4}$. (c) Yes: $4.1 \times 10^{-4}$ on $g$.
:::

::: solution exr:ins-pendulum-timing
(a) Sampling: $u = 20\ \text{ms}/(20\sqrt{6}) = 0.408$ ms. Clock: $2.006\ \text{s} \times 5 \times 10^{-5}/\sqrt{3} = 0.058$ ms. (b) $u(T) = \sqrt{0.408^2 + 0.058^2} = 0.412$ ms, and $u(T)/T = 2.1 \times 10^{-4}$. (c) The timing gives $2 \times 2.1 \times 10^{-4} = 4.1 \times 10^{-4}$ on $g$, less than half the target of $1 \times 10^{-3}$. It is good enough, if the length is measured as well (Chapter 5).
:::

::: answer exr:ins-noise-data
(a) About 0.20 mg/√Hz from 50 Hz up. (b) The rows at 12.5 Hz and 25 Hz. (c) 1.23.
:::

::: solution exr:ins-noise-data
(a) From 12.5 Hz up: 0.222, 0.189, 0.200, 0.204, 0.201, 0.196, 0.200 and 0.199 mg/√Hz, for the cutoffs of the $x$ and $y$ axes. From 50 Hz up the values lie within 2 percent of 0.200 mg/√Hz, so the noise does grow as the square root of the cutoff. (b) A value printed to 0.1 mg may be off by up to 0.05 mg. On 0.5 mg and 0.6 mg, at 12.5 Hz and 25 Hz, that is up to 10 percent and 8 percent, which explains why those two rows stray most. (c) $(0.200/0.18)^2 = 1.23$. Real filters pass some noise above their cutoff, so a noise bandwidth 1.23 times the cutoff is plausible.
:::

::: answer exr:ins-lab-compare
(a) 0.8155(41) s. (b) Yes: the ratio is 1.1. (c) About 200 periods.
:::

::: solution exr:ins-lab-compare
With the simulated result: (a) $T = 16.31/20 = 0.8155$ s. The difference of the two press errors is triangular with $a_\mathrm{T} = 0.2$ s, so the 20-period time has $u = 0.2/\sqrt{6} = 0.0816$ s, and $u(T) = 4.08$ ms: $T$ = 0.8155(41) s. (b) The difference is 4.5 ms, with $u = \sqrt{4.08^2 + 0.41^2} = 4.10$ ms. The ratio is 1.1, below 2, so the results are compatible. (c) The stopwatch gives $u(T) = 81.6\ \text{ms}/N$, which equals 0.41 ms at $N = 200$ periods, nearly three minutes of swinging.
:::
