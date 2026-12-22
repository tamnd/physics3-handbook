---
title: The uncertainty budget
---

::: figure fig:bdg-opening {fig=f2-05-opening width=1}
A phone pendulum and its uncertainty budget, from simulated readings. (a) A phone in a zip bag hangs on a thread and swings through a small angle. Its length $L$ runs from the pivot to the centre of mass, which is guessed to be at the middle of the phone. (b) The six uncertainty contributions to $g$ as horizontal bars, in m/s². The bar of the centre of mass, 0.070 m/s², is about nine times as long as the next one.
:::

Hang your phone on a thread, as in the lab of Chapter 3, and let it time its own swings. Five runs of twenty swings give the period to about 0.1 ms, a part in 15 000. The length from the pivot to the centre of mass is about 0.8 m, read on a tape to half a millimetre. With a formula that corrects for the size of the phone, the amplitude and the air, these numbers give $g = \qty{9.857}{m/s^2}$. Its standard uncertainty is 0.071 m/s², seven parts in 1000.

Where does that 0.071 come from? Not from the period. @fig:bdg-opening sorts it by cause, and one bar is far longer than the rest. Nobody measured where the centre of mass of the phone is. The guess "the middle of the phone, give or take a centimetre" contributes 0.070 m/s². The timing, which took all of Chapter 3, contributes 0.0013 m/s².

The list of causes, each with its share of the uncertainty of the result, is an uncertainty budget. This chapter builds one. It writes the measurement as a model, with every correction as an input, and finds the sources of uncertainty with a diagram. It evaluates each input by Type A or Type B and combines them into one standard uncertainty. Then it finds the dominant input and decides what to improve. A pencil fixes the bar of @fig:bdg-opening in a minute. The chapter then sets the budget of the phone beside that of an absolute gravimeter, which reaches a few parts in a billion. It ends with a lab in which you build the full budget of your own phone pendulum.

## Goals

After this chapter you can:

- write a measurement model with its corrections, and name its input quantities and its output quantity;
- list the sources of uncertainty of a measurement with a cause-and-effect diagram, and say for each whether it goes into the model, is removed by the method, or is evaluated and found small;
- evaluate each input by Type A or Type B, and enter it in a budget table with its distribution and its degrees of freedom;
- combine independent inputs into the combined standard uncertainty, find each contribution by changing one input at a time, and state when that is exact and when it is only close;
- find the dominant input, and judge what an improvement of each input gains;
- compare the budget of a phone pendulum with that of an absolute gravimeter, term by term.

## Are you ready?

This chapter uses Chapter 2, the rectangular distribution, corrections and Type B evaluation (@sec:ins-rectangular, @sec:ins-calibration, @sec:ins-type-b). It uses Chapter 3, Type A evaluation and the variance of a sum (@sec:rep-standard-error, @sec:rep-type-a), and Chapter 4, distributions as densities (@sec:dis-uniform). Try the questions.

::: check chk:bdg-ready
1. A tape is read to the nearest millimetre at both ends of a length. Find the standard uncertainty of the length from the two readings. (@sec:ins-rectangular)
2. A phone clock is within $\pm 50$ ppm. Find the standard uncertainty that it gives on a period of 1.8 s. (@sec:ins-type-b)
3. Five runs give periods with $s = \qty{0.25}{ms}$. Find the standard uncertainty of their mean and its degrees of freedom. (@sec:rep-type-a)
4. Two independent errors have standard deviations 0.3 mm and 0.4 mm. Find the standard deviation of their sum. (@sec:rep-standard-error)
5. Find $1/1.001^2$ to six digits. By about what fraction does $1/x^2$ fall when $x$ grows by 0.1 percent?
:::

## Predict

Before you read on, write down your answers. (1) Three independent inputs contribute 0.3 mm, 0.4 mm and 1.2 mm to the uncertainty of a length. Is the combined standard uncertainty nearer 1.3 mm or 1.9 mm? (2) You can halve the largest contribution or the second largest. Which lowers the combined uncertainty more? (3) A correction changes a result by a tenth of its uncertainty. May you drop it, and its uncertainty with it? @sec:bdg-combining, @sec:bdg-dominant and @sec:bdg-misconceptions give the answers, and @exr:bdg-predict-check asks you to check yours.
