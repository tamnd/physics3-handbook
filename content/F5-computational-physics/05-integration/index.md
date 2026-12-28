---
title: Integration
---

::: figure fig:qdr-opening {fig=f5-05-opening width=1}
Simulated readings of an accelerometer at rest for one hour, read every 0.01 s, integrated twice. (a) The position error with the offset of 0.0163 m/s² left in the readings. The lower curve keeps a residual of 0.0017 m/s² after the offset is subtracted. The curves are $b t^2/2$. (b) The position error from the random error of 0.0314 m/s² by itself, for one simulated run, with the band of one standard deviation $\pm\sigma\sqrt{\Delta t\, t^3/3}$.
:::

A submarine under the polar ice cannot see the stars, and the radio signals of satellites do not reach it. It still has to know where it is. An *inertial navigator* tells it, with no signal from outside. Three accelerometers measure the acceleration along three axes, and gyroscopes keep track of the directions of those axes. A computer integrates each acceleration once to get a velocity, and once more to get a position.

A phone carries the same kind of accelerometer. In the lab of @sec:drv-phone-lab, a phone lay on a table, a finger pushed it, and it slid to a stop. Its record of 400 accelerations says nothing about where the phone ended up. So the chapter asks: how far did the phone move, by its own accelerometer and nothing else? The ruler gave $0.363 \pm 0.002$ m.

The answer has two parts. The first is the rule that turns samples into an integral. Chapter 3 of Volume F3 gave three such rules: the midpoint, trapezoid and Simpson rules. They differ in how fast their error falls as the step shrinks, and this chapter builds faster ones.

The second part is the error of the data, and it matters more. At rest, the phone's accelerometer read 0.0163 m/s² on average, not 0. Integrate that offset $b$ once, and the velocity grows as $b t$. Integrate again, and the position grows as $b t^2/2$. After one hour that is

$$ \frac{b t^2}{2} = \frac{0.0163\ \mathrm{m/s^2} \times (3600\ \mathrm{s})^2}{2} = 105.6\ \mathrm{km}. $$

@fig:qdr-opening (a) shows this drift in a simulated run. Subtract the offset measured at rest, and a residual of 0.0017 m/s² still drifts 11 km in the hour. The random error of the readings does far less harm: about 390 m after an hour (@fig:qdr-opening b). An inertial navigator that must stay within 1 km for an hour needs an offset below $2 \times 1000/3600^2 = 1.5 \times 10^{-4}$ m/s². That is 16 millionths of $g$.

The chapter builds the tools in order. @sec:qdr-trapezoid gives the trapezoid and Simpson rules their errors, and estimates the error from two steps. @sec:qdr-romberg removes the leading errors one after the other, in Romberg's table, and explains why periodic functions need no help. @sec:qdr-gauss places the points of the rule where they do the most good. @sec:qdr-singular treats integrands that become infinite and intervals that never end, with the period of a pendulum and the law of Stefan and Boltzmann. @sec:qdr-twice integrates measured accelerations twice and follows the offset and the noise into the position. The lab of @sec:qdr-phone-lab finds how far the phone moved.

## Goals

After this chapter you can:

- integrate a function by the composite trapezoid and Simpson rules, and give the error of each with its order and its conditions;
- estimate the error of a rule from its results with two steps, and correct the result with that estimate;
- build Romberg's table, and say why the trapezoid rule converges fast for a smooth periodic function;
- find the nodes and weights of a Gauss-Legendre rule, and use it where the integrand can be evaluated anywhere;
- remove an infinite integrand or an infinite interval by a change of variable;
- integrate a record of accelerations twice, and give the position error caused by an offset and by noise;
- measure a distance with the accelerometer of a phone, with its uncertainty.

## Are you ready?

This chapter uses the definite integral as a limit of sums, and the trapezoid and Simpson rules of Chapter 3 of Volume F3. It also uses Taylor series, and Richardson extrapolation (@sec:drv-richardson). Try the questions.

::: check chk:qdr-ready
1. Find $\int_0^\pi \sin x\,\mathrm{d}x$ exactly.
2. Write the trapezoid rule for $\int_a^b f\,\mathrm{d}x$ with $n$ panels of the width $h$.
3. A method has the error $c h^2$. It gives 0.53960 with the step $h$ and 0.54020 with the step $h/2$. Give the extrapolated value.
4. Readings have independent errors of standard deviation $\sigma$. What is the standard deviation of the sum of $N$ of them?
:::

## Predict

Before you read on, write down your answers. (1) The trapezoid rule with 4 panels gives $\int_0^\pi \sin x\,\mathrm{d}x$ with an error of about $-0.10$. What is its error with 8 panels: about $-0.05$, $-0.025$ or $-0.006$? (2) For $\int_0^{2\pi} e^{\cos x}\,\mathrm{d}x$, is Simpson's rule with 8 panels better or worse than the trapezoid rule with 8 panels? (3) An accelerometer at rest reads an offset of 0.01 m/s². After how long has the computed position drifted by 1 m? @sec:qdr-trapezoid, @sec:qdr-romberg and @sec:qdr-twice give the answers, and @exr:qdr-predict-check asks you to check yours.
