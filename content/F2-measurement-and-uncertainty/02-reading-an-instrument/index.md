---
title: Reading an instrument
---

::: figure fig:ins-three-readings {fig=f2-02-opening width=1}
One coin read by three instruments. (a) A ruler with marks every millimetre: the edge of the coin lies between 23 mm and 24 mm, and the reading is 23 mm. (b) A digital caliper that shows 23.25 mm. (c) A phone that shows 23 mm from a photograph of the coin on a grid. (d) The interval of values behind each reading, drawn on one line of length: 1 mm wide for the ruler and the phone, 0.01 mm wide for the caliper.
:::

Measure one coin three times. A ruler with marks every millimetre gives 23 mm. A digital caliper gives 23.25 mm. A phone app that measures a photograph gives 23 mm (@fig:ins-three-readings). The three readings agree, but they do not say the same thing. The ruler says that the edge was nearer to the mark for 23 mm than to its neighbours; the caliper says the same about 23.25 mm. Behind each reading is an interval of lengths that would all have given the same reading, and the widths of the intervals differ by a factor of 100.

A reading is not the length. It is a number that the instrument chose, for a reason, from the list of numbers it can show. This chapter turns that reason into a standard uncertainty. It asks how wide the interval behind a reading is, how the values are spread inside it, and what other information can narrow it or shift it. The answer is a Type B evaluation (@sec:msr-error-uncertainty): an uncertainty found from what you know about the instrument, not from the scatter of repeated readings.

The chapter starts with the resolution of a display, derives the standard uncertainty of values spread evenly over an interval, and gives the other shapes that a GUM user meets. It reads a calibration certificate and a specification. Then it turns to time, which a phone measures from samples stamped by a quartz clock. In the lab you time a phone bobbing on a spring and find the Type B uncertainty of its period.

## Goals

After this chapter you can:

- find the resolution of an analogue scale and of a digital display, and the half-width of the interval behind one reading;
- derive the standard uncertainty $a/\sqrt{3}$ of the rectangular distribution, and say when it applies;
- choose a triangular, a U-shaped or a normal distribution when the information supports it, and use its divisor;
- turn a calibration certificate or a specification into a correction and a standard uncertainty;
- name the sources of a Type B evaluation, and say how well a Type B uncertainty is known;
- find the uncertainty of the time of a peak in a sampled signal;
- time the period of a phone on a spring, and write the Type B budget of the period.

## Are you ready?

This chapter uses Chapter 1: the standard uncertainty, the result form 23.25(3) mm, and the rule for the uncertainty of a sum or a difference of independent quantities (@eq:msr-u-difference). It also uses the area under a graph and the integral of a power of $x$ (math3:N1, Chapters 10 and 11). Try the questions.

::: check chk:ins-ready
1. Write 23.25 mm with a standard uncertainty of 0.03 mm in the short form and with the sign $\pm$. (@sec:msr-measurement)
2. Two lengths have independent errors, with $u(x_1) = 0.3$ mm and $u(x_2) = 0.4$ mm. Find the standard uncertainty of $x_2 - x_1$ and of $x_1 + x_2$. (@sec:msr-measurement)
3. Find $\int_{-a}^{a} x^2 \, dx$. (math3:N1, Chapters 10 and 11)
4. A function is $1/(2a)$ for $-a \le x \le a$ and 0 elsewhere. Draw it, and find the area under it. (math3:N1, Chapters 10 and 11)
5. A clock gains 1 s a day. How many parts per million is that? (S23, percentages)
:::

## Predict

::: figure fig:ins-predict {fig=f2-02-predict width=1}
Three displays. (a) A ruler with marks every millimetre, with the edge of an object between the marks for 23 mm and 24 mm. (b) A digital thermometer that shows 21.4 °C. (c) A stopwatch that shows 9.87 s.
:::

Before you read on, write down your answers about @fig:ins-predict. For each display, what is the smallest change of the quantity that would change the reading? Is the standard uncertainty of each reading the smallest step, half of it, or something else? Does the stopwatch, which shows hundredths of a second, measure the time of a race to a hundredth of a second? @sec:ins-resolution and @sec:ins-rectangular give the answers, and @exr:ins-predict-check asks you to check yours.
