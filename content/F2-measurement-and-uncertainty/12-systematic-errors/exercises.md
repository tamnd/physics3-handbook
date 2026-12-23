---
title: Exercises
---

## Systematic errors and how to find them

::: exercise exr:sys-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) Does the mean of a thousand readings remove an error that is the same in every reading? (b) Did Michelson's interval of 1879 cover the modern speed of light? (c) Did the recommended values of the constants stay inside their earlier intervals?
:::

::: exercise exr:sys-mse {level=2 kind=derivation}
Use the model of @eq:sys-model. (a) Show that $\bar{x} - \mu = b + \bar{e}$, and derive @eq:sys-mse from $\langle \bar{e} \rangle = 0$ and $\langle \bar{e}^2 \rangle = \sigma^2/n$. (b) A tape has $b = \qty{0.30}{mm}$ and $\sigma = \qty{1.5}{mm}$. Find the root mean square error of the mean for $n = 1$, 10, 100 and 1000. (c) At which $n$ do the two terms of @eq:sys-mse become equal? What do readings beyond that number buy?
:::

::: exercise exr:sys-cold-tape {level=1 kind=computation}
The tape of @ex:sys-tape reads a length on a cold morning. The mean of the readings is $\bar{x} = \qty{15.2300}{m}$, and the tape is at $t = 12.0$ °C with $u(t) = 1.0$ °C. (a) Find the correction, with its sign, and the corrected length. (b) Find $u(c)$ from the two inputs. (c) Why is the part of $u(\alpha)$ smaller than in @ex:sys-tape, although $u(\alpha)$ is the same?
:::

::: exercise exr:sys-amplitude-15 {level=2 kind=computation}
A pendulum is timed at an amplitude of 15 degrees, read from the phone with $u(\theta_0) = 2$ degrees. (a) Find the factor $(1 + \theta_0^2/16)^2$ that corrects $g$. (b) By what percentage is $g$ low without it? (c) Find the standard uncertainty of the factor from $u(\theta_0)$. Is it larger or smaller than the error that the correction removes?
:::

::: exercise exr:sys-coin-stacks {level=2 kind=context}
The reader of the coin lab measures stacks of 5, 10 and 20 coins with the cylinder model. (a) Does the density change with the number of coins? (b) Which condition would you change to expose the air in the stack? (c) Why does a stack of one coin, measured at its rim with the caliper, give the same error?
:::

::: exercise exr:sys-drift {level=2 kind=data}
A kitchen scale is switched on and a 200 g mass is read on it once a minute for 40 minutes (@fig:sys-exr-drift). The readings are simulated. Their mean is 200.0302 g and $s = \qty{0.0187}{g}$. (a) Find the standard uncertainty of the mean by Chapter 3. (b) A straight line through the readings has the slope $\qty{1.45e-3}{g/min}$ with $u = \qty{0.11e-3}{g/min}$, and its residuals scatter with $s = \qty{0.0081}{g}$. Is the drift real? (c) What does the mean of the 40 readings estimate, and which number of (a) and (b) describes the scale at rest? (d) How would you measure with this scale?
:::

::: figure fig:sys-exr-drift {fig=f2-12-exr-drift width=1}
Forty simulated readings of a 200 g mass on a kitchen scale that warms up, one a minute, with a display of 0.01 g. (a) The readings against the time from 0 to 40 minutes. They climb from about 200.00 g to about 200.06 g. (b) The same readings as a histogram in cells of 0.01 g, from 199.99 g to 200.07 g. The histogram shows a broad spread and no trace of the order.
:::
