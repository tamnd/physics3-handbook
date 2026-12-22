---
title: Exercises
---

## Resolution

::: exercise exr:ins-predict-check {level=1 kind=computation}
Return to the three displays of @fig:ins-predict and to your predictions. (a) For each display, give the resolution, the half-width and the standard uncertainty from the resolution, if the display rounds. (b) The stopwatch truncates. What changes? (c) Does the stopwatch time a race to a hundredth of a second? Name the term that is larger than its resolution.
:::

::: exercise exr:ins-voltmeter {level=1 kind=computation}
An analogue voltmeter has a scale from 0 V to 10 V with marks every 0.2 V (@fig:ins-exr-voltmeter). Its maker gives the accuracy as $\pm 1.5$ percent of the full scale. (a) Read the pointer to the nearest mark, and find the standard uncertainty of the reading. (b) Read it to a fifth of a division, and do the same. (c) Find the standard uncertainty from the accuracy of the maker, and combine it with each of (a) and (b) for independent errors. Was the careful reading worth it?
:::

::: figure fig:ins-exr-voltmeter {fig=f2-02-exr-voltmeter width=0.8}
The dial of an analogue voltmeter from 0 V to 10 V, with marks every 0.2 V and numbers every 2 V. The pointer lies between the marks for 6.4 V and 6.6 V, about a fifth of a division above 6.4 V. A mirror strip runs along the scale. An inset magnifies the scale from 6 V to 7 V.
:::

## Shapes of distributions

::: exercise exr:ins-same-readings {level=2 kind=context}
You measure a pin five times with a digital caliper that rounds to 0.01 mm, and all five readings are 23.25 mm. The standard deviation of the readings is zero. (a) Is the standard uncertainty of the length zero? (b) What does the zero say about the scatter and the resolution? (c) Give the standard uncertainty from the resolution, and name one more term that the budget needs.
:::

::: exercise exr:ins-thermostat {level=2 kind=computation}
An oven is set to 180 °C, and its thermostat keeps the air between 178 °C and 182 °C. You read the temperature once, at a time unrelated to the cycle. Find the standard uncertainty of the reading as an estimate of the mean temperature. (a) The temperature rises and falls along straight lines. (b) It swings as a sine. (c) It jumps quickly between the limits and stays near each for most of the time. Why does the shape of the swing change the answer, when the limits are the same?
:::

## Calibration

::: exercise exr:ins-cert-95 {level=1 kind=computation}
At 20 °C, the certificate of a digital thermometer gives a correction of $+0.15$ °C. Its expanded uncertainty is 0.10 °C "at a level of confidence of 95 percent, normal distribution", with no $k$. The thermometer rounds to 0.1 °C and reads 19.8 °C. Find the corrected temperature and its standard uncertainty. State the conditions you used.
:::

::: exercise exr:ins-tape {level=1 kind=computation}
A steel tape of class II reads 2.346 m, from its hook at one end to a mark at the other, read to the nearest millimetre. (a) Find its maximum permissible error at this length [@eu2014mid]. (b) Find the standard uncertainty of the length from the class and the reading. (c) Do the same for a tape of class I, with $a_0 = 0.1$ mm and $b_0 = 0.1$ mm per metre.
:::

::: exercise exr:ins-multimeter {level=1 kind=computation}
A digital multimeter shows 4.732 V, with a step of 0.001 V. Its maker gives the accuracy on this range as $\pm(0.5\ \text{percent of the reading} + 2\ \text{digits})$, where a digit is one step of the last place. (a) Find the bound on the error. (b) Find the standard uncertainty from it, and say which shape you chose and why. (c) How much does the resolution add, if you treat it as a separate rectangle?
:::

::: exercise exr:ins-ruler-correction {level=2 kind=data}
Use the six simulated pairs of ruler and caliper readings in @sec:ins-calibration. A line through zero fits the differences, each with $u = 0.20$ mm, with the slope $s = -3.818$ parts per thousand and $u(s) = 0.939$ parts per thousand. (a) How many standard uncertainties is $s$ from zero? (b) The ruler reads $\ell_\mathrm{r} = 200.0$ mm, read at both ends to half a millimetre. Correct the reading with $\ell = \ell_\mathrm{r}/(1 + s)$. The correction $\ell - \ell_\mathrm{r}$ is close to $-s\,\ell_\mathrm{r}$, so its standard uncertainty is $\ell_\mathrm{r}\,u(s)$. Find the standard uncertainty of $\ell$ from the reading and the correction, treated as independent. (c) Which condition of a correction does the length of 200 mm stretch?
:::

## Time from a phone

::: exercise exr:ins-pendulum-timing {level=2 kind=computation}
A phone swings as the bob of a pendulum with a period near 2.006 s, and records its gyroscope at 50 Hz. You find the time of 20 periods from the largest samples. The clock is specified to $\pm 50$ ppm. Assume that the noise is small enough for the first condition of @eq:ins-peak-time. (a) Find the standard uncertainty of $T$ from the sampling, and from the clock. (b) Combine them for independent errors, and find the relative standard uncertainty of $T$. (c) The aim is a relative standard uncertainty of $g$ near $1 \times 10^{-3}$. Since $g$ goes as $1/T^2$, its relative uncertainty from $T$ is twice that of $T$. Is the timing good enough?
:::

::: exercise exr:ins-noise-data {level=2 kind=data}
The data set `accelerometer-specs` lists, for one phone accelerometer, the RMS noise and the cutoff frequency of the filter at each sampling rate from 12.5 Hz to 1600 Hz [@bosch2020bmi160]. (a) For each rate, divide the noise by the square root of the cutoff frequency. Is the result close to constant, as the text claimed in @sec:ins-clock-sampling? (b) The noise is printed to 0.1 mg. Which rows does that rounding affect most, and by how much? (c) The data sheet gives a typical noise density of 0.18 mg/√Hz, below your values of (a). By what factor would the noise bandwidth of the filter have to exceed its cutoff frequency to explain the difference?
:::

::: exercise exr:ins-lab-compare {level=2 kind=data}
Use your own results of @lab:ins-spring-period, or the simulated result $T = 0.8110(4)$ s at 50 Hz. A friend times 20 periods of the same spring with a stopwatch and gets 16.31 s. Take the error of each press of the button as rectangular within $\pm 0.1$ s, independent of the other press. (a) Find the period from the stopwatch and its standard uncertainty. (b) Are the stopwatch and the phone results compatible by @eq:msr-compatible? (c) How many periods would the stopwatch need to match the uncertainty of the phone at 50 Hz?
:::
