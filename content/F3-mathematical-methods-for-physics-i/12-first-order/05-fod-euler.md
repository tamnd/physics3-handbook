---
title: Solving by computer
---

Leave the mug by an open window on a warm morning, and $T_\mathrm{a}$ changes while the coffee cools. A leaf changes its shape as it falls, and the drag changes with it. Most first-order equations of real life have no solution in a formula. The slope at each point is still known, so a computer can follow the direction field step by step. In this section you meet the simplest method of this kind and a better one. You measure their errors on the coffee, because there you know the exact solution.

## Euler's method

At a point $(t_n, y_n)$ the equation @eq:fod-general gives the slope $f(t_n, y_n)$. Follow this slope for a short time $h$, the *step*, along the tangent line @eq:ser-tangent-line:
$$ t_{n+1} = t_n + h , \qquad y_{n+1} = y_n + h\,f(t_n, y_n) . $$ {#eq:fod-euler}
Then take the slope at the new point and repeat. This is *Euler's method*. The chain of steps follows the direction field, but not exactly. Each step keeps the slope of its start while the true curve bends away (@fig:fod-euler-steps).

::: figure fig:fod-euler-steps {fig=f3-12-euler-steps width=0.8 interactive=euler-steps}
Euler's method on the coffee of @ex:fod-coffee: five steps of $h = \qty{6}{min}$, each along the slope at its start, and the exact solution (accent). The chain falls too fast because the slope shrinks during each step, and at thirty minutes it is at \qty{34.888}{°C} against \qty{37.778}{°C}, \qty{2.890}{°C} low (bar).
:::

For the coffee, with $\tau = \qty{24.663}{min}$, one step of \qty{3}{min} from \qty{80}{°C} goes along the slope \qty{-2.4328}{°C/min} to $80 - 7.2984 = \qty{72.7016}{°C}$. The law gives $20 + 60\,e^{-3/24.663} = \qty{73.1280}{°C}$. The step multiplies the excess by $1 - h/\tau = 0.87836$, where the law multiplies it by $e^{-h/\tau} = 0.88547$. The series of the exponential begins with the same two terms, $1 - h/\tau$, and the difference starts at the term $h^2/(2\tau^2)$.

## The error of one step and of many

Taylor's formula with the remainder, @eq:ser-remainder, says how far one step misses. If the true solution passes through $(t_n, y_n)$, then
$$ y(t_n + h) = y_n + h\,y'(t_n) + \frac{h^2}{2}\,y''(\xi) $$
for some $\xi$ between $t_n$ and $t_n + h$, and $y'(t_n) = f(t_n, y_n)$. So the error of one step is
$$ y(t_n + h) - y_{n+1} = \frac{h^2}{2}\,y''(\xi) , \qquad \left|\, y(t_n + h) - y_{n+1} \right| \le \frac{M h^2}{2} , $$ {#eq:fod-euler-local}
where $M$ bounds $|y''|$ on the step. The bound needs a solution with a continuous second derivative. For the first step of the coffee, $y'' = 60/\tau^2\,e^{-t/\tau}$ is at most \qty{0.0986}{°C/min^2}, and the bound $Mh^2/2 = \qty{0.444}{°C}$ is close to the miss of \qty{0.426}{°C}.

To reach a fixed time $T$ you need $N = T/h$ steps. Each one adds an error of the size $h^2$. The later steps carry the early errors along, and the equation makes them shrink or grow. So the error at $T$ is of the size $N h^2 = Th$: it falls in proportion to the step. A method whose error at a fixed time falls as $h^p$ is of *order* $p$, and Euler's method is of order 1. For an $f$ whose partial derivative $\partial f/\partial y$ is bounded, math3:N1, Chapter 13, turns this count into a proof with a bound.

## The improved Euler method

Euler's method errs because it uses the slope of the start for the whole step. The mean of the slopes at the two ends is a better choice. You do not know the end yet, so first make a trial Euler step and take the slope there. Then go back to the start and step again with the mean:
$$ k_1 = f(t_n, y_n) , \quad k_2 = f(t_n + h, y_n + h k_1) , \quad y_{n+1} = y_n + \frac{h}{2}\,(k_1 + k_2) . $$ {#eq:fod-heun}
This is the *improved Euler method*. Its error in one step is of the size $h^3$. At a fixed time the error is of the size $h^2$, so the method is of order 2 (@exr:fod-heun-order). The price is two slopes in each step in place of one.

::: example ex:fod-euler-error (Ten steps and a hundred)
Solve the cooling law of the coffee, $\mathrm{d}T/\mathrm{d}t = -(T - \qty{20}{°C})/\tau$ with $\tau = \qty{24.663}{min}$ and $T(0) = \qty{80}{°C}$, up to thirty minutes. Use Euler's method and the improved Euler method, each with 10 and with 100 steps. Compare with the exact $T(\qty{30}{min}) = 20 + 60\,(2/3)^3 = \qty{37.7778}{°C}$.

*Estimate.* Five Euler steps miss by \qty{2.89}{°C} (@fig:fod-euler-steps). If the error is in proportion to $h$, ten steps miss by about \qty{1.4}{°C} and a hundred by about \qty{0.14}{°C}.

*Euler.* With $h = \qty{3}{min}$ the chain ends at \qty{36.4013}{°C}, \qty{1.3764}{°C} low; with $h = \qty{0.3}{min}$ at \qty{37.6457}{°C}, \qty{0.1321}{°C} low. A step ten times shorter gives an error 10.4 times smaller.

*Improved Euler.* With $h = \qty{3}{min}$ it ends at \qty{37.8363}{°C}, \qty{0.0585}{°C} high; with $h = \qty{0.3}{min}$ at \qty{37.77832}{°C}, \qty{0.00054}{°C} high. A step ten times shorter gives an error 109 times smaller.

*Compare the work.* The improved method with 100 steps uses 200 slopes. Euler's method with 200 steps misses by \qty{0.0659}{°C}, 120 times more.

*Check.* With 1000 steps the Euler error is \qty{0.01316}{°C}, ten times less again, and the improved error \qty{5.3e-6}{°C}, a hundred times less: the slopes 1 and 2 of @fig:fod-euler-error a hold over the whole range. Each Euler step lands below the curve, since the curve becomes less steep during the step. The improved method ends a little above it. It takes the second slope at the trial point, which lies too low, and there the slope is not steep enough.
:::

## A step that is too long

For the decay $\mathrm{d}y/\mathrm{d}t = -y/\tau$, each Euler step multiplies $y$ by $1 - h/\tau$. For $h < \tau$ the factor lies between 0 and 1, and the chain decays as it should. For $\tau < h < 2\tau$ the factor is negative but smaller than 1 in size. The chain then swings from one side of zero to the other, which no cooling body does, but it still decays. For $h > 2\tau$ the size of the factor passes 1, and the chain swings wider and wider (@fig:fod-euler-error b). A stable chain therefore needs $h < 2\tau$. If a problem has several time constants, the shortest one sets this limit, even if you have no interest in that process.

::: figure fig:fod-euler-error {fig=f3-12-euler-error width=1}
(a) The size of the error at thirty minutes of Euler's method and of the improved Euler method for the coffee of @ex:fod-euler-error, against the step, on logarithmic scales. The points lie on lines of slope 1 and 2. (b) Euler's method on a decay with steps of $1.5\,\tau$ (factor $-0.5$ per step) and $2.5\,\tau$ (factor $-1.5$, open dots), against the exact curve (accent). The first chain swings and decays; the second swings and grows.
:::

A shorter step is not free. Each step costs time, and each one rounds its result to the digits that the computer keeps. If the step is tiny, the rounding errors of many steps add up. A step that is too short can then be as bad as one that is too long. Volume F5 takes up the rounding.

::: check chk:fod-euler
1. Take one Euler step of $\mathrm{d}y/\mathrm{d}t = -y$ from $y(0) = 1$ with $h = 0.1$, and compare with $e^{-0.1}$.
2. By what factor does the error at a fixed time fall when the step is halved, for Euler's method and for the improved method?
3. For a mug with $\tau = \qty{25}{min}$, what is the longest Euler step for which the chain does not swing, and the longest for which it does not grow?
:::
