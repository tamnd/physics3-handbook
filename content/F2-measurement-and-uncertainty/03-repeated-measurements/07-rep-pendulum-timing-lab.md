---
title: "Lab: timing a pendulum"
---

This lab tests the claims of this chapter on your own thumb. You time one swing of a pendulum twenty times and ten swings twenty times, find a Type A uncertainty for each method, and check both against the period that the phone itself records (@fig:rep-lab-setup). The phone pendulum comes back in Chapters 5 and 13.

::: figure fig:rep-lab-setup {fig=f2-03-lab-setup width=0.9}
The set-up of the lab. A phone in a zip bag hangs from a hook on a thread about 0.8 m long and swings in a plane. A strip of tape on the floor below the hook marks the lowest point of the swing. The reader holds a stopwatch, and an inset shows the screen of the app with the angular velocity of the phone against time.
:::

::: lab lab:rep-pendulum-timing (Time a pendulum by hand) {kind=home kit=phone}
*Goal.* Find the period of a pendulum by timing one swing and by timing ten swings, each twenty times, with the Type A standard uncertainty of each method. Then compare both with the period from the phone's gyroscope.

*Kit.* A phone with an app that records the gyroscope with timestamps, such as phyphox [@staacks2018]. A zip bag. Thin strong thread, about 1 m. A hook or a door handle well above the floor. A stopwatch, or a second phone or watch used as one. Tape.

*Steps.*

1. Put the phone in the bag and tie the bag to the thread, so that the centre of the phone hangs about 0.8 m below the hook. Put a strip of tape on the floor below the lowest point.
2. Start the gyroscope recording on the phone, close the app screen, and let the phone swing in a plane through an angle of less than 10° each side.
3. Time one swing, a full period from one pass over the tape in one direction to the next pass in the same direction. Write down the timing, reset, and repeat twenty times.
4. Time ten swings, from a pass to the tenth following pass in the same direction. Repeat twenty times.
5. Stop the recording. From the record, find the times of the peaks of the angular velocity, and the mean period over the same swings that you timed.
6. Plot each set of twenty timings in order and as a dot plot. Find the mean, $s$, $s(\bar{q})$ and $\nu$ for each, and divide the results for ten swings by 10.

::: safety
Hang the phone low over a soft surface, and keep the swing small, so that a slipping knot does not throw the phone across the room.
:::
:::

## The analysis

*Simulated readings.* The readings of this section are simulated readings, not a measurement. They were computed for a pendulum whose period, as the phone records it, is 1.7952 s. Each click of the thumb was given an independent normal error with a standard deviation of 0.05 s, and each timing was rounded to 0.01 s.

@fig:rep-lab-timings shows the two sets of twenty timings, with the timings of ten swings divided by 10 so that both are periods on one scale. The table gives the Type A analysis.

| Method | $n$ | Mean | $s(q_k)$ | $s(\bar{q})$ | $T$ | $u(T)$ | $\nu$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| One swing | 20 | 1.7965 s | 0.0727 s | 0.0163 s | 1.797 s | 0.016 s | 19 |
| Ten swings | 20 | 17.9735 s | 0.0633 s | 0.0141 s | 1.7974 s | 0.0014 s | 19 |

::: figure fig:rep-lab-timings {fig=f2-03-lab-timings width=1}
The simulated timings of the lab as periods. (a) Twenty timings of one swing, in the order taken. (b) Twenty timings of ten swings divided by 10, in the order taken, on the same scale. (c) Both sets as dot plots, with each mean and its band $\pm s(\bar{q})$; a dashed line marks the period from the phone, 1.7952 s.
:::

The two values of $s(q_k)$ are close, 0.073 s and 0.063 s. A timing of ten swings scatters no more than a timing of one swing, as the two-click model of @ex:rep-ten-swings predicts. Divided by 10, that scatter makes the period from ten swings 11.5 times more precise, for the same twenty timings.

The phone gives the check. From the peaks of its angular velocity over the same swings, the period is 1.7952 s, with a standard uncertainty of 0.0002 s from its sampling at 100 Hz (@eq:ins-peak-time). The difference from the timings of ten swings is
$$ 1.79735\ \mathrm{s} - 1.7952\ \mathrm{s} = 0.0022\ \mathrm{s}, \qquad u = \sqrt{0.00141^2 + 0.0002^2}\ \mathrm{s} = 0.0014\ \mathrm{s} , $$
so the difference is 1.5 times its standard uncertainty. The two results are compatible (@sec:msr-error-uncertainty). The timings of one swing differ from the phone by 0.0013 s, far less than their own uncertainty of 0.016 s.

Compare over the same swings: a swing of 10° has a period about 0.2 percent longer than a small swing, and the swing shrinks as you time.

The Type A uncertainty covers only the errors that changed between timings. If you tend to start late and stop late by the same amount, the delays cancel. But if you anticipate the stop more than the start, every timing is short by the same amount, and no number of repeats will show it. The comparison with the phone is the only test of such a shared error in this lab. @exr:rep-lab-bias asks how large a shared error your result allows.
