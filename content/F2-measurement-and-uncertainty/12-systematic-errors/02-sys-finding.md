---
title: Finding systematic errors
---

A systematic error hides in the scatter, so it has to be found from outside the readings. Four ways do this. You change one condition and watch the result. You measure with a second method. You measure a value that is already known. And you plot the results in the order you took them. Each way catches some errors and misses others.

## Change one condition

A systematic effect often depends on a condition of the measurement. Change that condition on purpose, keep the rest, and see whether the result moves. If it moves by more than its uncertainty allows, the result depends on something that the model leaves out.

The amplitude of a pendulum is such a condition. The formula $g = 4\pi^2 L/T^2$ holds for small swings. At an amplitude $\theta_0$ the period is longer, and to a first approximation
$$ T = T_0 \left( 1 + \frac{\theta_0^2}{16} \right) , $$ {#eq:sys-amplitude}
where $T_0$ is the period of a small swing and $\theta_0$ is in radians. The next term of the series is $11\theta_0^4/3072$, and Chapter 2 of F3 derives the whole series. A $g$ found from $T$ without the factor is low by about $\theta_0^2/8$, since $g$ goes as $1/T^2$. @fig:sys-amplitude shows $g$ found that way at amplitudes from 5 to 30 degrees, computed from the exact period. Without the correction, $g$ falls with the amplitude: by 0.38 percent at 10 degrees and by 3.4 percent at 30 degrees. With the factor $(1 + \theta_0^2/16)^2$ of @eq:bdg-pendulum-model, the line is flat to 0.001 percent at 10 degrees and to 0.054 percent at 30 degrees.

::: figure fig:sys-amplitude {fig=f2-12-amplitude width=1}
The relative error of $g$ from the period of a pendulum, in percent, against the amplitude from 0 to 30 degrees. It is computed from the exact period, not measured. Without the correction the error falls from 0 to $-3.39$ percent, through $-0.38$ percent at 10 degrees. With the factor $(1 + \theta_0^2/16)^2$ it stays within 0.06 percent of zero, and is $-0.054$ percent at 30 degrees.
:::

This test finds an effect only if you vary its condition. A pendulum always timed at 10 degrees shows no trend, and the error of 0.38 percent stays hidden. The free fall of Chapter 8 is the same. Every drop had the phone on the table, 1 m above the floor, so every time was long by the same 2.9 ms (@sec:cmb-free-fall-lab). Move the phone to the floor, and the delay of the sound changes. The lab at the end of this chapter does both.

## A second method

Two methods with different physics have different systematic errors. If both agree within their uncertainties, neither has an error large enough to show. If they disagree, at least one of them has an error, and the test of compatibility of Chapter 8 says how sure you can be. That test found the delay of the sound: the falling ball and the pendulum gave $\zeta = -3.45$ (@sec:cmb-free-fall-lab).

Agreement is weaker evidence than it seems. Two methods can share an error, such as a tape that reads both lengths, or a constant that both use. And a result that agrees with the one you expect invites less checking than one that does not. A **blind analysis** hides the result from the analysts until every correction is fixed. It guards against that danger, and it comes later in this chapter.

## A known value

Measure something whose value you already know, and compare. A scale is checked with a calibrated mass, a clock with a time signal, a thermometer with melting ice. The known value has an uncertainty too. The test is again one of compatibility: is the difference within about twice the standard uncertainty of the difference?

The coin of Chapter 7 failed such a test. Its density came out 7.26 g/cm³, with $u_\mathrm{c} = 0.025$ g/cm³, against 8.9 g/cm³ for the alloy of copper and nickel (@sec:cov-coin-lab). No input of the budget could explain a gap of 65 standard uncertainties. The error was in the model: the rim and the relief stand above the face, so the stack holds air.

::: example ex:sys-coin (The coin by a second method)
*Simulated readings.* A glass of water stands on the kitchen scale of the coin lab, and the scale is set to zero. The ten coins hang in the water on a thread, clear of the glass. The scale now reads the mass of the water they push aside, $m_\mathrm{w} = \qty{5.6}{g}$. The water at 20 °C has $\rho_\mathrm{w} = \qty{0.9982}{g/cm^3}$. Find the density of the metal, and the volume of the air in the stack.

*Estimate.* The coins push aside about 5.6 cm³ of water, against 6.9 cm³ for the cylinder of the stack. So the density should come out near $50/5.6$, about 9 g/cm³.

*The density.* The metal has the volume $V = m_\mathrm{w}/\rho_\mathrm{w}$, so $\rho = m\rho_\mathrm{w}/m_\mathrm{w} = 50.0 \times 0.9982/5.6\ \mathrm{g/cm^3} = \qty{8.9125}{g/cm^3}$.

*The uncertainty.* One scale weighs both $m$ and $m_\mathrm{w}$, so its calibration error is the same fraction of each. It cancels in the ratio, a covariance that helps. The display, $0.05/\sqrt{3}\ \mathrm{g} = \qty{0.0289}{g}$ in each reading, does not cancel. It gives $u_\mathrm{r}(\rho) = \sqrt{(0.0289/50.0)^2 + (0.0289/5.6)^2} = 0.519$ percent, so $u(\rho) = \qty{0.046}{g/cm^3}$.

*The air.* The cylinder of the stack holds 6.891 cm³ and the metal 5.610 cm³. So the air is $\qty{1.281}{cm^3}$, 18.6 percent of the stack.

*Meaning.* The second method gives 8.91 g/cm³, compatible with the alloy. It does not use the shape of the coins, so it does not share their error. The cylinder model overstated the volume by a factor of 1.23.
:::

::: figure fig:sys-coin {fig=f2-12-coin width=1}
The density of the coin of Chapter 7 by two routes, in g/cm³, on a line from 7.0 to 9.2. Each value has a bar of $\pm 2$ standard uncertainties. The stack as a cylinder (simulated): $7.256 \pm 0.051$. The coins in water (simulated): $8.912 \pm 0.092$. A dashed line marks about 8.9, the density of the alloy of 75 percent copper and 25 percent nickel. The cylinder lies far to the left of the water and of the alloy.
:::

## Plot against time

Plot the results in the order that you took them. A slow drift, a jump after a pause or a change between days shows up on such a plot. A histogram of the same values hides it. Michelson's readings of @sec:sys-michelson differ from day to day, and the plot against the date shows it.

None of the four ways is complete. Each tests the effects that its change of condition, its second method or its known value can expose. An effect that all your methods share, and that no condition you vary affects, passes every test.

::: check chk:sys-finding
1. A pendulum is timed at 20 degrees, and $g$ is found without the amplitude correction. By what percentage is it low, to a first approximation?
2. In @ex:sys-coin, why does the calibration of the scale drop out of $\rho$?
3. Two methods agree within their uncertainties. Give one way in which both could still be wrong.
:::
