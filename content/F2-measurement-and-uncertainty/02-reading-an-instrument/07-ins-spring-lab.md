---
title: "Lab: the period of a spring"
---

A phone hung on a spring bobs up and down with a period that its accelerometer can time. This lab times the period from the peaks of the acceleration at two sampling rates, and builds the Type B budget of each result from the sampling, the noise and the clock (@fig:ins-spring-lab-setup). Chapter 3 repeats it with many runs.

::: figure fig:ins-spring-lab-setup {fig=f2-02-lab-setup width=0.9}
The set-up of the lab. A phone in a zip bag hangs from a spring, or a strong rubber band, tied to a firm support such as the handle of a cupboard, above a soft cushion. An arrow shows the up-and-down motion, and an inset shows the screen of the app with the vertical acceleration against time.
:::

::: lab lab:ins-spring-period (Time the period of a spring) {kind=home kit=phone}
*Goal.* Find the period of a phone bobbing on a spring from the times of the peaks of its acceleration, at two sampling rates, with the Type B standard uncertainty of each.

*Kit.* A phone with an app that records the accelerometer with timestamps and exports the data, such as phyphox [@staacks2018]. A zip bag. A soft spring or a strong rubber band that stretches 10 cm to 20 cm under the phone. A firm support, and a cushion under the phone.

*Steps.*

1. Put the phone in the bag, close it, and hang it from the spring.
2. In the app, find the sampling rate. Set it near 50 Hz if the app allows it; otherwise note the rate it uses.
3. Pull the phone down 4 cm to 6 cm, let it go, and step back. Start the recording after the first few swings, when the motion is a clean up and down, and record for 20 s.
4. Repeat at the highest rate that the app offers.
5. Export each record. Plot the vertical acceleration against the timestamps, and find the time $t_0$ of the largest sample near one peak and the time $t_{20}$ of the largest sample near the peak 20 periods later.
6. Find $T = (t_{20} - t_0)/20$. Also find the 20 single periods, the times between neighbouring peaks.
7. For each record, find the sampling interval from the timestamps, the amplitude $A$ of the acceleration from the plot, and the noise $\sigma$ from a few seconds of the record with the phone at rest. Check the first condition of @eq:ins-peak-time, and build the budget as below.

::: safety
Tie the spring to something that cannot fall, and keep your face away from the line of a stretched rubber band, which can snap back. A phone that drops a metre onto a hard floor can break; keep the cushion under it.
:::
:::

## The analysis

*Simulated readings.* The readings of this section are simulated readings, not a measurement. They were computed for a mass of 0.200 kg on a spring of 12.0 N/m, whose period is 0.8112 s, with an acceleration amplitude of 3.0 m/s². The noise of each sample was taken from the data sheet of one phone accelerometer [@bosch2020bmi160]: 0.9 mg at 50 Hz and 1.8 mg at 200 Hz.

| Rate | $\Delta t$ | Noise $\sigma$ | Drop over $\Delta t$ | Peak set by | $u$, one period | Scatter of 20 periods | $T$ from 20 periods | $u(T)$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 50 Hz | 20 ms | 0.0088 m/s² | 0.036 m/s² | sampling | 8.2 ms | 10.2 ms | 0.8110 s | 0.41 ms |
| 200 Hz | 5 ms | 0.0177 m/s² | 0.0023 m/s² | noise | 16.2 ms | 13.0 ms | 0.8115 s | 0.81 ms |

At 50 Hz the drop of the signal over one sampling interval from the peak, $\tfrac12 A\omega^2 \Delta t^2$ with $\omega = 2\pi/T$, is 4.1 times the noise. The first condition holds, the half-width of a peak time is $\Delta t/2 = 10$ ms, and @eq:ins-peak-time gives $u(T) = 20/(20\sqrt{6}) = 0.41$ ms. The 20 single periods take only two values, 800 ms and 820 ms, since each is a whole number of samples (@fig:ins-spring-lab-record). At 200 Hz the drop is 0.13 times the noise, and the noise decides. The judgement of @sec:ins-clock-sampling gives $\delta = 19.8$ ms, so one period has $u = 2\delta/\sqrt{6} = 16.2$ ms and 20 periods have 0.81 ms. Sampling four times as fast made the result worse by a factor of 2.

::: figure fig:ins-spring-lab-record {fig=f2-02-lab-record width=1}
Simulated readings of the lab. (a) The first 2.5 s of the vertical acceleration at 50 Hz, as dots joined by a line, with the largest sample of each peak marked. (b) The same at 200 Hz. Insets magnify 60 ms around the second peak; at 200 Hz the noise shows there. (c) The 20 single periods of each record, as points, with the period from 20 periods drawn as a line for each rate. At 50 Hz the points take only the values 800 ms and 820 ms.
:::

The scatter of the 20 single periods is a first Type A check of the Type B values. It is 10.2 ms at 50 Hz, against 8.2 ms, and 13.0 ms at 200 Hz, against 16.2 ms. The rough judgement of the noise half-width shows, but it stays within the factor that a judgement is worth (@sec:ins-type-b).

The clock adds little. With no data sheet for the clock, take $\pm 50$ ppm, a common tolerance of quartz crystals. A rectangle gives $u = 0.8112\ \text{s} \times 5 \times 10^{-5}/\sqrt{3} = 23$ μs on the period, a twentieth of the sampling term. So the results are $T$ = 0.8110(4) s at 50 Hz and $T$ = 0.8115(8) s at 200 Hz. They differ by 0.5 ms, with a standard uncertainty of the difference of 0.91 ms: they are compatible. The true period of the simulation, 0.8112 s, lies within one standard uncertainty of each.
