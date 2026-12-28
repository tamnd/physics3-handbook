---
title: Misconceptions
---

Three wrong ideas about integration, each with the evidence against it.

::: misconception mis:qdr-simpson-better (Simpson's rule is always better than the trapezoid rule)
Simpson's rule has the order 4 and the trapezoid rule the order 2. That holds for an integrand with four continuous derivatives that is not periodic. For a smooth periodic integrand over a full period, the trapezoid rule converges faster than any power. For the dipole integral $Z$ with 8 panels, its error is $1.3 \times 10^{-6}$, and Simpson's is $-1.1 \times 10^{-2}$ (@sec:qdr-romberg). The pendulum of @sec:qdr-singular shows the same from 16 panels on. For $\sqrt{x}$ on $[0, 1]$, both rules fall by the same factor 2.8 per halving (@sec:qdr-trapezoid). Simpson's rule is an extrapolation, and it helps only where the error has the form that it removes.
:::

::: misconception mis:qdr-more-points (More points always help)
More points help at the rate of the order, and that rate can be slow. For the pendulum at 170° in the angle $\theta$, 1000 midpoints leave an error of $-0.036$. In the variable $\varphi$, 16 trapezoids leave $0.0025$, and 32 leave $7 \times 10^{-6}$ (@sec:qdr-singular). The change of variable did more than 60 times as many points could. With measured data, points do not touch the offset at all. A rate of 1000 readings per second in place of 100 leaves the drift $b t^2/2$ of @eq:qdr-offset-drift as it was. Past a point, the sum of many values also gathers round-off.
:::

::: misconception mis:qdr-noisy-integral (The integral of noisy data is noisy)
An integral adds the readings, and their random errors partly cancel. A derivative divides their differences by a small step (@sec:drv-noisy-data). Over the motion of the phone, readings with 1.3 percent of noise relative to the friction give a position with 0.3 percent (@sec:qdr-twice). The random part of the position error grows with time only as $t^{3/2}$. An offset does not average out, and its part grows as $t^2$. In an hour at rest the noise of the phone moves the position by about 400 m, and its offset by 106 km. When an integral of data goes wrong, look first for an offset.
:::
