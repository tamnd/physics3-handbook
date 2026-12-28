---
title: Misconceptions
---

Three wrong ideas about derivatives and interpolation, each with the evidence against it.

::: misconception mis:drv-smaller-step (A smaller step is always more accurate)
A smaller step reduces the truncation error, and it raises every error that is divided by the step. For the sine at 1 the central difference is best near $h = 8 \times 10^{-6}$. At $h = 10^{-12}$ the bound on its round-off leaves fewer than four correct digits (@sec:drv-best-step). With measured data the turn comes much sooner. The velocity of the simulated spring is best near $h = 0.04$ s, and at 0.01 s its error is more than three times as large (@sec:drv-noisy-data). At a jump, such as the stop of the phone, a smaller step makes the jerk larger without end (@sec:drv-phone-lab). Choose the step from the size of the errors and of the derivatives, as @eq:drv-central-best and @eq:drv-noisy-step do.
:::

::: misconception mis:drv-more-points (A polynomial through more points fits better)
Through equally spaced points of Runge's function, the polynomial gets worse with every row of the table in @sec:drv-interpolation. With 21 points its error is about 60, while the function lies between 0 and 1. The error formula @eq:drv-interp-error shows why. The node product grows near the ends, and the high derivatives of the function grow faster than the factorial. More points help when they are Chebyshev nodes, or when they are joined by a spline instead of one polynomial. With measured values, a curve through every point also follows every error. A fit with fewer parameters, such as the line through a window of readings, does better (@sec:drv-noisy-data).
:::

::: misconception mis:drv-data-derivative (The derivative of data is as good as the data)
Every difference divides the errors of the data by a small step. Take positions with an error of 1 mm, read every 0.01 s. They give velocities with a noise of 0.071 m/s, and accelerations with a noise of 24.5 m/s² (@sec:drv-noisy-data). The second is six times the amplitude of the true acceleration. The split times of Bolt carry 0.02 s, which is 1 percent of the time at 10 m and 0.2 percent at 100 m. Yet the central speed at 50 m carries 1.7 percent (@sec:drv-differences). A derivative of data needs its own uncertainty, worked out from the weights that the method gives to the readings.
:::
