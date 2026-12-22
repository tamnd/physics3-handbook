---
title: Misconceptions
---

Six wrong ideas about first-order equations are common, also among students who can solve them. Each one below comes with the evidence against it.

::: misconception mis:fod-constant-rate (A cooling body cools at a constant rate)
The rate is in proportion to the excess over the room, and the excess falls (@eq:fod-cooling). The coffee of @ex:fod-coffee lost \qty{20}{°C} in its first ten minutes, while its excess fell from \qty{60}{°C} to \qty{40}{°C}; in the next ten it loses a third of the \qty{40}{°C}, \qty{13.33}{°C}. At twenty minutes it is at \qty{46.67}{°C}, not \qty{40}{°C}, and it reaches \qty{40}{°C} at \qty{27.10}{min} (@fig:fod-predict, @sec:fod-separable).
:::

::: misconception mis:fod-half-life-amount (The half-life depends on how much is left)
For a decay at a rate in proportion to the amount, $N(t + \tau\ln 2) = N(t)/2$ for every $t$ and every $N_0$ (@eq:fod-half-life, @sec:fod-separable): a gram of radon-222 and a microgram both halve in \qty{3.8232}{d}. A halving time that changes is the sign of another law, such as the free convection of @sec:fod-limits, where each halving of the excess takes 1.189 times as long as the one before.
:::

::: misconception mis:fod-no-limit (A body falls faster and faster through the air)
The drag grows with the speed until it equals the weight, and then the speed stops growing (@sec:fod-drag). The coffee filter of @ex:fod-filter reaches 95 percent of its terminal speed of \qty{1.20}{m/s} after \qty{0.224}{s} and \qty{0.171}{m}. A stone also has a terminal speed; it is larger, and a short drop ends before the stone gets near it.
:::

::: misconception mis:fod-small-step (A smaller Euler step is always better)
The error of Euler's method falls in proportion to $h$ only while the arithmetic is exact (@sec:fod-euler). A computer stores a temperature near \qty{50}{°C} in double precision, and the numbers of double precision are \qty{7.1e-15}{°C} apart there. The coffee at \qty{50}{°C} cools at \qty{1.216}{°C/min}; with $h = \qty{1e-15}{min}$ the step $hf$, \qty{1.2e-15}{°C}, is less than half that spacing, and the sum rounds back to \qty{50}{°C}: the computed coffee never cools. Long before that, the rounding errors of many steps add up, which sets a best step for each method.
:::

::: misconception mis:fod-never-ends (An exponential never ends, so its time constant is of no use)
The excess falls to 5.0 percent after $3\tau$ and to 0.67 percent after $5\tau$ (@sec:fod-separable). The excess of \qty{60}{°C} of the coffee drops below the \qty{0.1}{°C} that a kitchen thermometer resolves after $\tau\ln 600 = 6.40\,\tau$, or \qty{157.8}{min}: for every measurement the cooling has ended. The time constant says how soon, and it is the number that the lab measures (@lab:fod-cooling-mug).
:::

::: misconception mis:fod-room-no-role (The temperature of the room has no role)
The rate is in proportion to $T - T_\mathrm{a}$, not to $T$ (@eq:fod-cooling): coffee at \qty{80}{°C} cools twice as fast in a room at \qty{20}{°C} as in one at \qty{50}{°C}. The room enters the analysis too. In the lab an error of \qty{0.2}{°C} in $T_\mathrm{a}$ moves the late time constant by \qty{0.33}{min}, more than three times its error from the scatter (@lab:fod-cooling-mug, @sec:fod-limits).
:::
