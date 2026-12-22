---
title: Time from a phone
---

A phone does not watch its accelerometer all the time. It reads it at a fixed **sampling rate** $f_\mathrm{s}$, counted in samples a second, so the samples are a **sampling interval** $\Delta t = 1/f_\mathrm{s}$ apart. Each sample carries a timestamp from the quartz clock of the phone. The accelerometers of phones offer rates from about 12 Hz to over 1 kHz [@bosch2020bmi160; @st2024lsm6dso]. Two things limit the time of an event in such a record: the gaps between the samples, and the clock.

## A peak between two samples

To time a swing, you find the time of each peak of the signal. The simplest rule takes the time of the largest sample. For a smooth peak and a small noise, the largest sample is the one nearest the true peak, so the error of the peak time lies between $-\Delta t/2$ and $+\Delta t/2$ (@fig:ins-sampled-peak). Where the peak falls between the samples is unknown, so the error is rectangular with $a = \Delta t/2$.

::: figure fig:ins-sampled-peak {fig=f2-02-sampled-peak width=1 interactive=peak-sampling}
A peak between two samples. (a) The top of a sine wave of period 0.81 s, 60 ms on each side of the peak, and its samples taken at 50 Hz. The largest sample, marked, lies 6 ms after the true peak. (b) The error of the peak time, the time of the largest sample minus the time of the true peak, against the phase of the samples: a sawtooth between $-\Delta t/2$ and $+\Delta t/2$. In the moving figure, sliders set the sampling rate and the phase, and the samples and the error follow.
:::

A period is the time between two peaks, the difference of two such times. If the two errors are independent, the error of their difference is triangular with $a_\mathrm{T} = \Delta t$ (@eq:ins-triangular). Timing $N$ periods at once, from the first peak to the peak $N$ periods later, divides the error by $N$:
$$ u(T) = \frac{\Delta t}{N\sqrt{6}} . $$ {#eq:ins-peak-time}
The conditions are three. The noise must be too small to move the largest sample: it must be small against the drop of the signal over one sampling interval from the peak. The period must not be a whole number of sampling intervals, which would lock the two errors together. And the fraction of a sampling interval in $NT$ must be unknown; it is, unless you know $T$ already to better than $\Delta t/N$.

::: example ex:ins-peak-100 (Peaks sampled at 100 Hz)
An accelerometer samples a swing at 100 Hz. Find the standard uncertainty of one period from the times of two peaks, and of the period from the time of 20 periods.

*Estimate.* The samples are 10 ms apart, so a peak time is off by up to 5 ms, and a period by a few milliseconds.

*One period.* $\Delta t = 10$ ms, so by @eq:ins-triangular the difference of two peak times has $u = 10/\sqrt{6} = 4.08$ ms.

*Twenty periods.* By @eq:ins-peak-time, $u(T) = 4.08/20 = 0.204$ ms.

*Check.* A period near 1 s is then known to 2 parts in $10^4$, under the three conditions.
:::

## When the noise decides

The first condition fails sooner than you might think. Near its peak a sine $A\cos\omega t$ drops by $A\omega^2 t^2/2$ in a time $t$ from the top, which is small, since it goes as $t^2$. The noise of the sensor grows with the rate. The data sheet of one phone accelerometer gives an RMS noise of 0.9 mg at 50 Hz and 1.8 mg at 200 Hz. Here mg, the unit of the data sheet, is a thousandth of the standard acceleration of free fall, 0.009 81 m/s², not a milligram. The noise grows as the square root of the bandwidth of its filter [@bosch2020bmi160]. When the drop over one sampling interval is less than a few times the noise, the largest sample is the one that the noise lifts highest. It may lie anywhere the signal is within about two noise widths $2\sigma$ of its top. As a judgement, take the half-width $\delta$ with
$$ \tfrac12 A \omega^2 \delta^2 = 2\sigma $$
in place of $\Delta t/2$. Then a faster rate gives a worse peak time, and @fig:ins-peak-error shows the best rate for a given signal.

::: figure fig:ins-peak-error {fig=f2-02-peak-error width=0.8}
The standard uncertainty of a period found from 20 periods, for a swing with $T = 0.81$ s and an acceleration amplitude of 3.0 m/s². It is drawn against the sampling rate from 10 Hz to 1000 Hz, on logarithmic axes. Below about 66 Hz it falls as $1/f_\mathrm{s}$ by @eq:ins-peak-time. Above, the noise of the data sheet decides, and it rises slowly. At about 66 Hz, where the half-width changes from $\Delta t/2$ to $\delta$, the curve jumps up by a factor of 2; the true change is smoother. The flat line near 0.02 ms is the clock. The two simulated runs of the lab, at 50 Hz and 200 Hz, are marked.
:::

## The clock

The timestamps come from a quartz oscillator, whose frequency is off by some parts per million (ppm). A clock that is 20 ppm fast reads every interval $2 \times 10^{-5}$ of itself too long.

::: example ex:ins-clock (A clock 20 ppm fast)
A phone clock runs 20 ppm fast. Find the error in a period of 2 s. Then find the standard uncertainty if you know only that the clock is within $\pm 20$ ppm.

*Estimate.* Twenty millionths of 2 s is tens of microseconds.

*Known offset.* The reading is $2\ \text{s} \times 2 \times 10^{-5} = 40$ μs too long, a known systematic error, so the correction is $-40$ μs.

*Known bound.* With only the bound, the error is rectangular with $a = 40$ μs, and $u = 40/\sqrt{3} = 23$ μs.

*Check.* Against the 0.2 ms of @ex:ins-peak-100 the clock adds almost nothing: a tenth of the largest term adds less than 1 percent in quadrature.
:::

The clock of the timestamps is good. The nominal sampling rate is not. One data sheet gives the accuracy of the rate as $\pm 1$ percent [@bosch2020bmi160]. Another provides a register that reports how far the actual rate is from the nominal one, in steps of 0.15 percent [@st2024lsm6dso]. If you compute times as the sample number divided by the nominal rate, a 2 s period carries a rectangle of $\pm 20$ ms, so $u = 11.5$ ms, a hundred times the sampling term. Use the timestamps.

::: check chk:ins-clock-sampling
1. Find $u(T)$ for 10 periods sampled at 50 Hz, under the conditions of @eq:ins-peak-time.
2. A swing of period 1.6 s is sampled at exactly 50 Hz. Is $T$ a whole number of sampling intervals? Which condition fails, and what does the record look like?
3. A clock is specified to $\pm 50$ ppm. Find the standard uncertainty that it gives on a period of 0.81 s.
:::
