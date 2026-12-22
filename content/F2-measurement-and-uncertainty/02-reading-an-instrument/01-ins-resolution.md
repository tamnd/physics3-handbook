---
title: Resolution
---

Every instrument shows its result as one number from a list. A ruler with marks every millimetre offers the lengths 0 mm, 1 mm, 2 mm and so on. A caliper that shows two decimals offers 23.24 mm, 23.25 mm, 23.26 mm. A stopwatch offers whole hundredths of a second. Between two numbers of the list the instrument has no way to answer, so many values of the quantity give the same reading.

The **resolution** of an instrument is the smallest change in the measured quantity that causes a change in the reading that can be seen [@jcgm2012vim]. We write it $\delta x$. For a digital display it is the step of the last digit: 0.01 mm for the caliper, 0.01 s for the stopwatch. If a display shows more digits than its sensor can follow, the last digit flickers, and the true resolution is coarser than the step.

## The interval behind a reading

Most digital displays round: they show the number of the list nearest to the value that the sensor delivered. A reading $r$ then means that the value lay between $r - \delta x/2$ and $r + \delta x/2$. The **half-width** of the interval behind one reading is
$$ a = \frac{\delta x}{2} , $$ {#eq:ins-half-width}
and the value is $r$ give or take $a$. @fig:ins-rounding shows the rounding at work: as the true length slides along, the reading jumps in steps of $\delta x$, and the error stays between $-a$ and $+a$.

::: figure fig:ins-rounding {fig=f2-02-digital-interval width=1 interactive=display-rounding}
A digital display that rounds. (a) The reading against the true value: a staircase with steps of height $\delta x = 0.01$ mm, centred on the line where the reading equals the true value. (b) The error, the reading minus the true value, against the true value: a sawtooth between $-a$ and $+a$, with $a = \delta x/2 = 0.005$ mm. In the moving figure a slider sets the true value, and the reading and the error follow.
:::

@eq:ins-half-width has two conditions. The display must round to the nearest step, and the step must be the true resolution. Some displays truncate: they drop the digits beyond the last one, so a reading $r$ means a value between $r$ and $r + \delta x$. The half-width is still $\delta x/2$, but the interval is not centred on the reading. Its centre is $r + \delta x/2$, and the reading is too low by $\delta x/2$ on average. That is a known systematic effect, and the remedy is a correction (@sec:ins-calibration), not a larger uncertainty.

::: example ex:ins-stopwatch (A stopwatch that truncates)
A stopwatch shows 9.87 s. Its manual says that it truncates, as many stopwatches do. Find the interval behind the reading, the corrected value and the half-width.

*Estimate.* The step is 0.01 s, so the interval is 0.01 s wide, and the correction is half of that.

*The interval.* A truncating display shows 9.87 s for every time from 9.870 s up to 9.880 s.

*The corrected value.* The centre of the interval is $9.87 + 0.005 = 9.875$ s. The correction is $+\qty{0.005}{s}$, and the half-width is $a = \qty{0.005}{s}$.

*Check.* A rounding display gives the same half-width with no correction. Here both are small: the reaction time of the hand that starts and stops the watch is near 0.1 s, twenty times the half-width (Chapter 3).
:::

## Analogue scales

On an analogue scale, such as a ruler or a dial, you decide where the pointer or the edge lies, so your eye and the scale set the resolution together (@fig:ins-analogue). If you read only to the nearest mark, the half-width is half the distance between marks, as for a digital display. A careful reader can read to a fifth of a division. Then the half-width is a tenth of a division, a value that you choose by judgement, not one fixed by the instrument. Chapter 3 shows how to test such a judgement with repeated readings.

::: figure fig:ins-analogue {fig=f2-02-analogue-scale width=1}
Reading an analogue scale. (a) A pointer between the marks for 2.3 and 2.4 on a dial. Read to the nearest mark, the reading is 2.3 with a half-width of half a division. Read to a fifth of a division, it is 2.34 with a half-width of a tenth of a division. (b) Parallax: the eye looks at a pointer that stands above the scale. Seen straight on, the pointer covers the mark for 2.34; seen from the left or from the right, it covers a mark on the other side.
:::

Two effects widen the interval. The first is the width of the marks and of the pointer: a mark 0.2 mm wide takes a fifth of a millimetre division. The second is parallax: a pointer that stands above the scale seems to move against the scale when the eye moves. Seen at an angle, the reading shifts by the height of the pointer above the scale times the tangent of the angle (@fig:ins-analogue b). A good meter has a mirror behind the pointer. Line up the pointer with its image, and the eye is straight above it.

On a ruler 2 mm thick, read from 20° off the vertical, parallax moves the mark about $2 \times \tan 20° = 0.7$ mm, more than half a division. Lay the ruler on its edge, so that the marks touch the object.

Each effect is a reason to make $a$ larger than half a division, by an amount you judge. The rest of the chapter takes $a$ as given.

::: check chk:ins-resolution
1. A kitchen scale shows 1 g steps and rounds. It reads 253 g. Give the interval behind the reading and its half-width.
2. A digital thermometer shows 21.4 °C and truncates. Give the interval behind the reading, the corrected value and the half-width.
3. A meter has its pointer 3 mm above its scale. You read it from 10° off the line of sight that is square to the scale. How far does the reading shift?
:::
