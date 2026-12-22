---
title: Exercises
---

## Rates and separable equations

::: exercise exr:fod-predict-check {level=1 kind=computation}
The mug of @fig:fod-predict, in a room at \qty{20}{°C}, loses a third of its excess over the room in each ten minutes. (a) Without logarithms, find its temperature at 40 and at 60 minutes. (b) The straight line of the figure reaches the room at thirty minutes. What fraction of its excess at the start does the mug still have then? (c) When does the mug reach \qty{25}{°C}? Compare with your prediction.
:::

::: exercise exr:fod-classify {level=1 kind=derivation}
For each equation, say whether it is separable, linear, both or neither, and give its constant solutions, if any. (a) $\mathrm{d}N/\mathrm{d}t = -\lambda N$. (b) $\mathrm{d}v/\mathrm{d}t = g - cv^2/m$. (c) $\mathrm{d}T/\mathrm{d}t = -(T - T_\mathrm{a})/\tau$ in a room that warms, with $T_\mathrm{a} = \qty{20}{°C} + bt$ and $b \ne 0$. (d) $\mathrm{d}y/\mathrm{d}t = ty^2$. (e) $\mathrm{d}y/\mathrm{d}t = y + t$. (f) $\mathrm{d}h/\mathrm{d}t = -k\sqrt{h}$.
:::

::: exercise exr:fod-tank {level=2 kind=computation}
A tank drains by Torricelli's law @eq:fod-torricelli with $k = \qty{0.010}{m^{1/2}/s}$, from the depth $h_0 = \qty{0.40}{m}$. (a) Separate the variables and find $h(t)$, the solution that @sec:fod-rates quoted. (b) When is the tank empty, and when is the depth half of $h_0$? (c) The coffee never reaches the room, but the tank empties at a finite time. Which property of the right side of each equation at its constant solution makes the difference?
:::

::: exercise exr:fod-probe {level=1 kind=data}
A probe thermometer at the room temperature \qty{20}{°C} is put into boiling water at \qty{100}{°C} at $t = 0$, and @fig:fod-exr-probe shows its reading. Take the probe to obey the cooling law with the water as its room. (a) Read from the graph the time at which the reading has gone 63.2 percent of the way to \qty{100}{°C}, and so the time constant. (b) Draw the tangent at the start, read its slope, and find the time constant a second way. (c) How long after it is put in does the reading lie within \qty{0.5}{°C} of \qty{100}{°C}?
:::

::: figure fig:fod-exr-probe {fig=f3-12-exr-probe width=0.5}
The reading of the probe of @exr:fod-probe against the time after it is put into boiling water, on a grid of \qty{5}{s} and \qty{10}{°C}.
:::

::: exercise exr:fod-milk {level=2 kind=computation}
A mug holds \qty{200}{g} of coffee at \qty{80}{°C} in a room at \qty{20}{°C}, and loses a third of its excess over the room in each ten minutes. You will add \qty{50}{g} of milk from the fridge at \qty{5}{°C} and drink ten minutes from now. Take the same heat per gram per degree for the coffee and the milk, and the same time constant before and after the milk. (a) Find the temperature at which you drink if you add the milk now. (b) Find it if you add the milk right before you drink. (c) Explain the difference from the rate law. (d) A mug with more liquid has a longer time constant. Does this change the answer to (c)?
:::

::: exercise exr:fod-radon-counts {level=2 kind=data}
A detector counts the decays of a sealed sample of radon for ten minutes at a time. It counts 1250 decays at the start and 870 decays in the same window \qty{2.00}{d} later. Take the background as zero. (a) Find the decay constant and the half-life. (b) A count $N$ has the standard uncertainty $\sqrt{N}$. Find the uncertainty of $\ln(1250/870)$ and of the half-life. (c) Compare with the half-life of @ex:fod-radon.
:::

::: exercise exr:fod-troposphere {level=3 kind=derivation}
In the lowest \qty{11}{km} of the standard atmosphere the temperature falls in a straight line, $T = T_0 - Lz$ with $T_0 = \qty{288.15}{K}$ and $L = \qty{6.5}{K/km}$ (@fig:fod-pressure b). (a) Solve $\mathrm{d}p/\mathrm{d}z = -Mg\,p/\bigl(RT(z)\bigr)$ with $p(0) = p_0$ and show that $p = p_0\,(T/T_0)^{n}$ with $n = Mg/(RL)$. Find $n$ with the values of @sec:fod-separable. (b) Find $p$ at \qty{5}{km} and \qty{10}{km}, and compare with the data \qty{54048.3}{Pa} and \qty{26499.9}{Pa} of `ussa1976` and with the isothermal model at \qty{288.15}{K}. (c) Show that the formula of (a) tends to @eq:fod-barometric as $L \to 0$.
:::

## Linear equations

::: exercise exr:fod-bleeder {level=1 kind=computation}
The capacitor of a camera flash, \qty{470}{\micro F} charged to \qty{300}{V}, has a resistor of \qty{100}{kΩ} across it, which empties it when the power is cut. (a) Find the time constant. (b) How long does the voltage take to fall to \qty{30}{V}? (c) Find the energy $\tfrac12 CV^2$ stored at the start and the power in the resistor at the start.
:::

::: exercise exr:fod-house {level=3 kind=derivation}
In a summer heat wave the air outside a closed house swings as $T_\mathrm{out} = 28 + 6\cos\bigl(\omega(t - \qty{15}{h})\bigr)$ in \unit{°C}, warmest at three in the afternoon, with $\omega = 2\pi/\qty{24}{h}$. The air inside follows it by the cooling law, $\mathrm{d}T/\mathrm{d}t = -(T - T_\mathrm{out})/\tau$, with $\tau = \qty{6.0}{h}$ (@fig:fod-exr-house). (a) Show that the steady solution is $T = 28 + 6r\cos\bigl(\omega(t - \qty{15}{h}) - \varphi\bigr)$ with $r = 1/\sqrt{1 + (\omega\tau)^2}$ and $\tan\varphi = \omega\tau$. (b) Find $r$, $\varphi$ and the delay $\varphi/\omega$ of the warmest time inside, and the warmest and the coolest temperature inside. (c) What becomes of the transient, and how much of it is left after two days?
:::

::: figure fig:fod-exr-house {fig=f3-12-exr-house width=0.8}
The air outside the house of @exr:fod-house, swinging between \qty{22}{°C} and \qty{34}{°C} each day, and the air inside (accent), which swings about the same middle, less and later.
:::

::: exercise exr:fod-square {level=2 kind=computation}
The battery of @ex:fod-rc-charge is switched into the loop for one second and out of it for one second, again and again (@fig:fod-exr-square). After a few periods the voltage of the capacitor rises from $V_\mathrm{lo}$ to $V_\mathrm{hi}$ in each second with the battery and falls back in each second without it. (a) Write @eq:fod-rc-solution for each of the two stretches, and find $V_\mathrm{hi}$ and $V_\mathrm{lo}$. (b) Find their mean, and compare with half the emf. (c) Starting from an empty capacitor, from which peak on are the peaks within \qty{0.01}{V} of $V_\mathrm{hi}$?
:::

::: figure fig:fod-exr-square {fig=f3-12-exr-square width=0.8}
The emf of @exr:fod-square, \qty{9.0}{V} and zero in turn for a second each (dashed), and the voltage of the capacitor (accent), which settles into a steady swing between two levels (dotted).
:::

## Drag

::: exercise exr:fod-fog {level=2 kind=computation}
A droplet of fog is a sphere of water, of density \qty{1000}{kg/m^3} and radius \qty{10}{\micro m}, in air of viscosity $\eta = \qty{1.8e-5}{Pa.s}$ and density \qty{1.2}{kg/m^3}. Its drag is $6\pi\eta r v$, and $g = \const{g}$. (a) Find its terminal speed. (b) Find the time constant of @eq:fod-linear-drag. (c) How long does it take to settle by \qty{100}{m} in still air? (d) Find its Reynolds number $\rho_\mathrm{air}v\,(2r)/\eta$, and say whether linear drag was the right choice.
:::

::: exercise exr:fod-skydiver {level=2 kind=computation}
A skydiver of \qty{80}{kg} falls at the terminal speed \qty{55}{m/s} and opens a canopy, after which the terminal speed is \qty{5.0}{m/s}. Take quadratic drag and $g = \const{g}$, and let the canopy open at once. (a) Find the drag constant $c$ before and after. (b) Show that $v = v_\mathrm{t}\coth(gt/v_\mathrm{t} + x_0)$ solves @eq:fod-quadratic-drag for $v > v_\mathrm{t}$. Find $x_0$ for the start at \qty{55}{m/s}, and the time to slow to \qty{6.0}{m/s}. (c) Find the deceleration right after the opening, in units of $g$. What does it say about how a canopy must open?
:::

## Solving by computer

::: exercise exr:fod-euler-hand {level=1 kind=computation}
Take three Euler steps of $h = \qty{0.05}{s}$ for the filter of @ex:fod-filter, @eq:fod-quadratic-drag with $v_\mathrm{t} = \qty{1.20}{m/s}$ and $g = \const{g}$, from rest. Compare each value with @eq:fod-tanh. Why does the chain lie above the curve here, while for the coffee of @fig:fod-euler-steps it lay below?
:::

::: exercise exr:fod-heun-order {level=3 kind=derivation}
(a) For $\mathrm{d}y/\mathrm{d}t = -y/\tau$, show that one step of the improved Euler method @eq:fod-heun multiplies $y$ by $1 - x + x^2/2$, with $x = h/\tau$. (b) Compare with the series of $e^{-x}$, @eq:ser-exp, and find the error of one step to the lowest order in $x$. (c) Explain why the error at a fixed time is of the size $h^2$. (d) Check (b) with the coffee of @ex:fod-euler-error and $h = \qty{3}{min}$. (e) For which $x$ does the chain decay, and can it swing from one side of zero to the other?
:::

::: exercise exr:fod-stable {level=2 kind=computation}
A program follows the coffee of @ex:fod-coffee for an hour, and also the reading of a probe in it, which obeys $\mathrm{d}T_\mathrm{p}/\mathrm{d}t = -(T_\mathrm{p} - T)/\tau_\mathrm{p}$ with $\tau_\mathrm{p} = \qty{7.5}{s}$. It uses Euler's method with one step $h$ for both. (a) What is the longest step for which an error in the probe reading does not grow, and the longest for which it does not swing? (b) How many steps does the hour need at the longest stable step? (c) With $h = \qty{1}{min}$, by what factor does an error in the probe reading grow in each step, and in ten steps? (d) The coffee by itself would allow steps of many minutes. What sets the step?
:::


## Limits and the lab

::: exercise exr:fod-convection {level=3 kind=derivation}
A mug that loses heat only by free convection obeys @eq:fod-convection. (a) Separate the variables and show that $\Delta = \Delta_0\,(1 + t/(4\tau_0))^{-4}$. (b) With $\Delta_0 = \qty{60}{°C}$ and $\tau_0 = \qty{20}{min}$, find the times at which the excess is \qty{30}{°C}, \qty{15}{°C} and \qty{7.5}{°C}, and the three halving times. (c) Show that each halving time is $2^{1/4}$ times the one before. (d) Compare the excess at \qty{60}{min} with that of Newton's law with $\tau = \tau_0$, and explain why the mug of free convection is the warmer at every time after the start.
:::

::: exercise exr:fod-two-mugs {level=2 kind=data}
A second mug, the same as in @lab:fod-cooling-mug but with a saucer on it as a lid, in the same room at \qty{21.4}{°C}, gives the simulated readings \qty{78.0}{°C}, \qty{65.5}{°C}, \qty{55.7}{°C}, \qty{48.1}{°C} and \qty{42.2}{°C} at 0, 10, 20, 30 and 40 minutes. (a) Find the time constant from each pair of neighbouring readings. (b) Find the same for the open mug of the lab from its readings at 0 and 10 minutes and at 30 and 40 minutes. (c) What does the lid change, and what does that say about evaporation? (d) When does each mug reach \qty{50}{°C}?
:::

::: exercise exr:fod-room-error {level=2 kind=computation}
In @lab:fod-cooling-mug suppose the room had been read as \qty{22.4}{°C}, \qty{1.0}{°C} too high. (a) By how much does that change $\ln(T - T_\mathrm{a})$ at 0, 20 and 40 minutes? (b) From (a), estimate the new slope of the line through the minutes 20 to 40 and its time constant. (c) Which way does the error bend the log plot, and how could you tell it from evaporation?
:::
