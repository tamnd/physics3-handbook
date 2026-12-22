---
title: Where the model fails
---

Put a lid on a mug of coffee, and it stays hot for longer. The steam that no longer escapes must have carried heat away, and Newton's law of cooling, @eq:fod-cooling, says nothing about it. That law rests on two conditions. The body has one temperature, and it loses heat at a rate in proportion to its excess $\Delta = T - T_\mathrm{a}$ over the room. A real mug meets neither exactly. This section shows two losses that break the second condition, and how a log plot of the readings reveals them.

## Free convection

The air that touches the mug warms up, rises and carries heat away. Over a hotter mug it rises faster and takes more heat. In a laminar layer of rising air the coefficient of heat transfer grows as the fourth root of the excess [@bergman2011]. The loss is then in proportion to $\Delta^{5/4}$, not to $\Delta$. With the time constant $\tau_0$ at the starting excess $\Delta_0$,
$$ \frac{\mathrm{d}\Delta}{\mathrm{d}t} = -\frac{\Delta}{\tau_0}\left(\frac{\Delta}{\Delta_0}\right)^{1/4} . $$ {#eq:fod-convection}
The equation is separable, and @exr:fod-convection solves it. Divide $\Delta$ by the rate of loss, and you have the local time constant, $\tau_0(\Delta_0/\Delta)^{1/4}$. It grows as the mug cools. So the time to halve the excess is not one number: each halving takes $2^{1/4} = 1.189$ times as long as the one before. The half-life of @eq:fod-half-life is constant only for a loss in proportion to what is left.

## Evaporation and a lid

An open cup also loses water to the air, and each gram that leaves takes its heat of evaporation with it. How fast the water leaves depends on the vapour pressure $p_\mathrm{s}$ at its surface. This pressure rises steeply with the temperature: \qty{2.34}{kPa} at \qty{20}{°C}, \qty{7.39}{kPa} at \qty{40}{°C} and \qty{47.4}{kPa} at \qty{80}{°C} [@wagner2002]. Our model of an open cup has two losses. Contact and radiation give Newton's law with the time constant $\tau = \qty{40}{min}$. Evaporation adds a loss in proportion to $p_\mathrm{s}(T) - p_\mathrm{s}(T_\mathrm{a})$:
$$ \frac{\mathrm{d}T}{\mathrm{d}t} = -\frac{T - T_\mathrm{a} + b\,\bigl(p_\mathrm{s}(T) - p_\mathrm{s}(T_\mathrm{a})\bigr)}{\tau} . $$ {#eq:fod-evaporation}
We chose the constant $b = \qty{1.331}{°C/kPa}$ so that evaporation carries half the loss at \qty{80}{°C} in a room at \qty{20}{°C}. It is an assumption of the model, not a measured value. A lid stops the evaporation, which leaves Newton's law with $\tau = \qty{40}{min}$. In the model the evaporation ends when the coffee is at the temperature of the room. Real air is not saturated, so a real open cup goes on evaporating and settles a little below the room.

@eq:fod-evaporation is separable, but its integral has no closed form. So we computed the curves of @fig:fod-lid with the classical Runge-Kutta method, a method of order 4, and a step of \qty{0.01}{min}. A step ten times shorter changes the temperature at \qty{60}{min} by less than \qty{1e-12}{°C}. The open cup reaches \qty{40}{°C} at \qty{28.6}{min} and the cup with a lid at $\tau\ln 3 = \qty{43.9}{min}$. The local time constant of the open cup, $(T - T_\mathrm{a})$ divided by the rate of cooling, is \qty{20.0}{min} at \qty{80}{°C}, \qty{29.9}{min} at \qty{40}{°C} and \qty{31.9}{min} at \qty{30}{°C}. It grows because evaporation takes a smaller and smaller share of the loss.

::: figure fig:fod-lid {fig=f3-12-lid width=1}
An open cup and a cup with a lid in the model of @eq:fod-evaporation, both from \qty{80}{°C} in a room at \qty{20}{°C} (dashed), computed. (a) The temperature: the open cup reaches \qty{40}{°C} at \qty{28.6}{min}, the cup with a lid at \qty{43.9}{min}. (b) The logarithm of the excess over the room, $\Delta/\Delta_0$ with $\Delta_0 = \qty{60}{°C}$: a straight line of slope $-1/\tau$ for the lid, and for the open cup a curve twice as steep at the start.
:::

## The error of the fit

To test the law on readings, plot $\ln(T - T_\mathrm{a})$ against $t$. By @eq:fod-cooling-solution it is a straight line of slope $-1/\tau$, and a least-squares line gives the slope with its uncertainty [@taylor1997]. This plot can fool you in two ways.

First, points that lie on a curve, as for the open cup, still have a best line. Its slope is then only a mean over the window of the fit. The residuals, the differences between the points and the line, show the bend as a bow, so look at them before you trust the slope.

Second, the plot needs $T_\mathrm{a}$, and your reading of the room has an error $\delta$. It moves each point by $-\delta/(T - T_\mathrm{a})$, the derivative of $\ln(T - T_\mathrm{a})$ with respect to $T_\mathrm{a}$ times $\delta$. For $\delta = \qty{0.2}{°C}$ that is 0.004 at an excess of \qty{50}{°C} but 0.04 at \qty{5}{°C}. So a wrong room bends the late end of the plot, while evaporation bends the early end. In the lab of @sec:fod-cooling-lab you will meet both.
