---
title: Misconceptions
---

The mug, the coffee filter and the lab have already given you the numbers that test these six ideas. For each one, look for the number that speaks against it before you read on.

::: misconception mis:fod-constant-rate (A cooling body cools at a constant rate)
The rate is in proportion to the excess over the room, and the excess falls (@eq:fod-cooling). The coffee of @ex:fod-coffee lost \qty{20}{°C} in its first ten minutes, a third of its excess of \qty{60}{°C}. In the next ten it loses a third of the \qty{40}{°C} that are left, \qty{13.33}{°C}. At twenty minutes it is at \qty{46.67}{°C}, not \qty{40}{°C}, and it reaches \qty{40}{°C} at \qty{27.10}{min} (@fig:fod-predict, @sec:fod-separable).
:::

::: misconception mis:fod-half-life-amount (The half-life depends on how much is left)
For a decay at a rate in proportion to the amount, $N(t + \tau\ln 2) = N(t)/2$ for every $t$ and every $N_0$ (@eq:fod-half-life, @sec:fod-separable). A gram of radon-222 and a microgram both halve in \qty{3.8232}{d}. If the halving time changes, another law is at work. In the free convection of @sec:fod-limits, for example, each halving of the excess takes 1.189 times as long as the one before.
:::

::: misconception mis:fod-no-limit (A body falls faster and faster through the air)
The drag grows with the speed until it equals the weight, and then the speed stops growing (@sec:fod-drag). The coffee filter of @ex:fod-filter reaches 95 percent of its terminal speed of \qty{1.20}{m/s} after \qty{0.224}{s} and \qty{0.171}{m}. A stone has a terminal speed too. It is much larger, and a short drop ends before the stone gets near it.
:::

::: misconception mis:fod-small-step (A smaller Euler step is always better)
The error of Euler's method falls in proportion to $h$ only while the arithmetic is exact (@sec:fod-euler). Near \qty{50}{°C} the numbers that a computer can store in double precision are \qty{7.1e-15}{°C} apart. The coffee at \qty{50}{°C} cools at \qty{1.216}{°C/min}. With $h = \qty{1e-15}{min}$ the step $hf$ is \qty{1.2e-15}{°C}, less than half that spacing, and the sum rounds back to \qty{50}{°C}. The computed coffee never cools. At steps far longer than this one, the rounding errors of many steps already add up. So each method has a best step.
:::

::: misconception mis:fod-never-ends (An exponential never ends, so its time constant is of no use)
The excess falls to 5.0 percent after $3\tau$ and to 0.67 percent after $5\tau$ (@sec:fod-separable). A kitchen thermometer resolves \qty{0.1}{°C}. The excess of \qty{60}{°C} of the coffee drops below that after $\tau\ln 600 = 6.40\,\tau$, or \qty{157.8}{min}. From then on your thermometer cannot tell the coffee from the room. The time constant says how soon this happens, and it is the number that the lab measures (@lab:fod-cooling-mug).
:::

::: misconception mis:fod-room-no-role (The temperature of the room has no role)
The rate is in proportion to $T - T_\mathrm{a}$, not to $T$ (@eq:fod-cooling): coffee at \qty{80}{°C} cools twice as fast in a room at \qty{20}{°C} as in one at \qty{50}{°C}. You need the room in the analysis too. In the lab an error of \qty{0.2}{°C} in $T_\mathrm{a}$ moves the late time constant by \qty{0.33}{min}, more than three times its error from the scatter (@lab:fod-cooling-mug, @sec:fod-limits).
:::
