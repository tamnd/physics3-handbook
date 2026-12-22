---
title: Misconceptions
---

Six wrong ideas about units and dimensions are common.

::: misconception mis:dim-unit-is-dimension (A unit and a dimension are the same thing)
The metre, the foot and the light-year are three units of one dimension, $\mathsf{L}$ (@sec:dim-dimensions). A unit is a size that people agree on, and a dimension is the kind of quantity. Two quantities with one dimension can be added after you convert them to one unit. Two quantities with different dimensions can never be added.
:::

::: misconception mis:dim-dimensionless-empty (A dimensionless quantity has no meaning)
A strain of 0.25 says that a band is a quarter longer than before, and an angle of 1.5 rad says that the arc is one and a half radii long (@sec:dim-dimensionless). The number is the same in all units, and that makes it more useful, not less. Chapter 5 builds whole laws of physics from such numbers.
:::

::: misconception mis:dim-homogeneous-right (A formula that is homogeneous is right)
Homogeneity is a test that a formula must pass, not a proof that it is right. The formula $s = ut + at^{2}$ is homogeneous and wrong by the factor $\frac{1}{2}$ (@sec:dim-homogeneity). The check finds a wrong power or a missing quantity, and it cannot find a wrong pure number.
:::

::: misconception mis:dim-log-of-length (You can take the logarithm of 5 m)
The logarithm, the exponential and the sine take pure numbers. A log axis labelled in metres plots the logarithm of the length divided by 1 m, and a change of unit moves the axis but does not change its spacing (@sec:dim-homogeneity). Write $\ln(x/x_0)$ with a stated $x_0$.
:::

::: misconception mis:dim-degree-derivative (Degrees and radians give the same derivative of the sine)
With $\theta$ in degrees, $\mathrm{d}(\sin\theta)/\mathrm{d}\theta = (\pi/180)\cos\theta$, a factor of 0.01745 smaller than the rule of calculus (@sec:dim-dimensionless). The rule $\mathrm{d}(\sin\theta)/\mathrm{d}\theta = \cos\theta$ holds only in radians. Write angles in radians before you take a derivative or a series.
:::

::: misconception mis:dim-constant-no-unit (A constant in a formula has no unit)
The 20 of the rule $d = v + v^{2}/20$ is 20 mph²/ft, and in SI units it is the acceleration $2a_\text{b} = 13.1$ m/s² (@sec:dim-stopping-lab). A constant that makes the two sides of a rule agree carries the units that are missing. Find its unit before you use the rule in other units.
:::
