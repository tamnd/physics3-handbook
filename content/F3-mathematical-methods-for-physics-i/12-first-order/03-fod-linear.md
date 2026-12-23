---
title: Linear equations
---

Press the button of a camera flash and wait for the lamp that says "ready". In that time a battery fills a capacitor. Move a cold thermometer into a warm bath, and you wait again. In both cases something from outside, the battery or the bath, pulls a quantity toward itself. In the equation this pull is a *source*, a term that may change with the time. If the unknown and its derivative enter only to the first power, one trick solves all these equations. In this section you find it, and use it on a circuit and a thermometer.

## The RC circuit

A battery of emf $\mathcal{E}$, a switch, a resistor $R$ and a capacitor $C$ form one loop (@fig:fod-rc-charge a). Close the switch, and a current $I = \mathrm{d}Q/\mathrm{d}t$ brings the charge $Q$ to the capacitor. The voltages round the loop add up to the emf: $RI + Q/C = \mathcal{E}$. In terms of the voltage $V = Q/C$ of the capacitor,
$$ RC\,\frac{\mathrm{d}V}{\mathrm{d}t} + V = \mathcal{E} . $$ {#eq:fod-rc}
The product $RC$ is a time, since an ohm is a volt per ampere and a farad is a coulomb per volt. The current is largest at the start, $\mathcal{E}/R$, when the capacitor is empty. It dies away as $V$ comes close to $\mathcal{E}$.

## The integrating factor

Equation @eq:fod-rc has the form
$$ \frac{\mathrm{d}y}{\mathrm{d}t} + p(t)\,y = q(t) , $$ {#eq:fod-linear}
the general *linear* first-order equation: $y$ and $y'$ appear to the first power, and the coefficients $p$ and $q$ may depend on $t$. The left side is almost the derivative of a product. Multiply the equation by the *integrating factor* $\mu(t) = e^{\int p\,\mathrm{d}t}$, which has $\mu' = p\mu$. The left side becomes $\mu y' + \mu' y = (\mu y)'$, so $(\mu y)' = \mu q$, and one integral from $t_0$ to $t$ gives
$$ y(t) = \frac{1}{\mu(t)} \left( \mu(t_0)\,y(t_0) + \int_{t_0}^{t} \mu(s)\,q(s)\,\mathrm{d}s \right) . $$ {#eq:fod-linear-solution}
The condition is that $p$ and $q$ are continuous on the interval. Then @eq:fod-linear-solution is the only solution, and it exists on the whole interval, not only near $t_0$.

The solution has two parts. With $q = 0$ the equation is *homogeneous*, and its solutions are the multiples of $1/\mu$. The integral of $q$ adds one solution of the full equation. Take any two solutions of @eq:fod-linear: their difference solves the homogeneous equation. So each solution is one particular solution plus a solution of the homogeneous equation. Chapter 13 uses the same split for equations of second order.

For the circuit, $p = 1/(RC)$ and $q = \mathcal{E}/(RC)$, so $\mu = e^{t/RC}$, and with $V(0) = V_0$:
$$ V(t) = \mathcal{E} + (V_0 - \mathcal{E})\,e^{-t/RC} . $$ {#eq:fod-rc-solution}
The constant $\mathcal{E}$ is the *steady state*, which the source holds, and $(V_0 - \mathcal{E})\,e^{-t/RC}$ is the *transient*, which dies away with the time constant $RC$. With a constant source the equation is separable as well: it is the cooling law with the room at $\mathcal{E}$. The integrating factor pays off when the source changes.

::: figure fig:fod-rc-charge {fig=f3-12-rc-charge width=1}
(a) A battery of emf $\mathcal{E} = \qty{9.0}{V}$, a switch $S$, a resistor of \qty{10}{kΩ} and a capacitor of \qty{100}{\micro F} in one loop. (b) The voltage of the capacitor after the switch closes, $V = \mathcal{E}(1 - e^{-t/RC})$ with $RC = \qty{1.000}{s}$, which rises toward $\mathcal{E}$ (dashed). The tangent at the start (dashed) reaches $\mathcal{E}$ at $t = RC$, where the curve is at $0.632\,\mathcal{E}$ (dot).
:::

::: example ex:fod-rc-charge (Charging a capacitor)
A capacitor of \qty{100}{\micro F}, empty at the start, charges through \qty{10}{kΩ} from a battery of \qty{9.0}{V} (@fig:fod-rc-charge). Find the time constant, the voltage after one second, the time to reach 90 percent of the emf, and the current at the start.

*Estimate.* The time constant is $10^4 \times 10^{-4}$ in seconds, one second, and after one time constant the capacitor has about two thirds of the emf, near \qty{6}{V}.

*Time constant.* $RC = (\qty{1.0e4}{Ω})(\qty{1.00e-4}{F}) = \qty{1.000}{s}$.

*Voltage.* By @eq:fod-rc-solution with $V_0 = 0$, $V(\qty{1}{s}) = \qty{9.0}{V} \times (1 - e^{-1}) = \qty{5.689}{V}$.

*Ninety percent.* $1 - e^{-t/RC} = 0.90$ at $t = RC\ln 10 = \qty{2.303}{s}$.

*Current.* At the start $V = 0$, so the whole emf is across the resistor: $I_0 = \qty{9.0}{V}/\qty{1.0e4}{Ω} = \qty{0.90}{mA}$.

*Check.* Put the solution back: $RC\,V' = \mathcal{E}\,e^{-t/RC}$ and $V = \mathcal{E} - \mathcal{E}\,e^{-t/RC}$ add up to $\mathcal{E}$. The current $I = C\,\mathrm{d}V/\mathrm{d}t = (\mathcal{E}/R)\,e^{-t/RC}$ falls with the same time constant, and its integral, $C\mathcal{E} = \qty{0.90}{mC}$, is the final charge. After $5RC$ the voltage is \qty{8.939}{V}, 99.3 percent of the emf.
:::

## A switch that opens and closes

Now let the switch take the battery out of the loop and put it back. The source is $\mathcal{E}$ for a while, then $0$, then $\mathcal{E}$ again (@fig:fod-rc-switch). In each stretch it is constant, so @eq:fod-rc-solution holds, with the voltage at the start of the stretch as $V_0$. While the battery is out, the capacitor drives a current back through the resistor and discharges with the same time constant. The voltage has no jumps. A jump of $V$ would need a jump of the charge, and so an infinite current, which the resistor does not allow. The current, $(\mathcal{E} - V)/R$, does jump at each switch.

::: figure fig:fod-rc-switch {fig=f3-12-rc-switch width=0.8 interactive=rc-switch}
The circuit of @ex:fod-rc-charge with the battery switched into the loop from 0 to \qty{3}{s} and from 5 to \qty{6}{s}, and out of it in between (dashed). The voltage of the capacitor follows each change with the time constant \qty{1.000}{s}: \qty{8.552}{V} at \qty{3}{s}, \qty{1.157}{V} at \qty{5}{s} and \qty{6.115}{V} at \qty{6}{s}. It bends at each switch but does not jump.
:::

## A source that changes

A thermometer reads its own temperature, not that of the water round it. Its probe obeys the cooling law with the water in place of the room. The time constant $\tau$ of such a probe is a few seconds. If the water warms at the steady rate $a$ from $T_0$, the reading $T$ obeys
$$ \frac{\mathrm{d}T}{\mathrm{d}t} + \frac{T}{\tau} = \frac{T_0 + at}{\tau} , $$
a linear equation with a source that grows. Here $\mu = e^{t/\tau}$, and @eq:fod-linear-solution needs $\int_0^t (T_0 + as)\,e^{s/\tau}\,\mathrm{d}s/\tau$, which integration by parts, @eq:itg-parts, gives. With $T(0) = T_0$ the result is
$$ T(t) = T_0 + at - a\tau\left(1 - e^{-t/\tau}\right) . $$ {#eq:fod-ramp-solution}
The steady part $T_0 + a(t - \tau)$ runs parallel to the water, $a\tau$ below it. The probe shows now the temperature that the water had a time $\tau$ ago. The transient $a\tau\,e^{-t/\tau}$ dies away, and after $\tau\ln 20 = 3.0\,\tau$ the lag is at 95 percent of $a\tau$. Let the water warm at \qty{0.30}{°C/s}, and take a probe with $\tau = \qty{6.0}{s}$. Its reading ends up \qty{1.80}{°C} behind, and at \qty{30}{s} it is already \qty{1.788}{°C} behind (@fig:fod-lag).

::: figure fig:fod-lag {fig=f3-12-lag width=0.8}
Water that warms from \qty{20}{°C} at \qty{0.30}{°C/s}, and the reading of a probe with $\tau = \qty{6.0}{s}$ in it, @eq:fod-ramp-solution. The reading bends away at the start and then runs parallel to the water, $a\tau = \qty{1.8}{°C}$ below it or \qty{6.0}{s} behind it, as the two steps at \qty{30}{s} show.
:::

The lag is a property of the probe, not of the water. A slow thermometer reads too low by $a\tau$ in a steady rise, and too high by the same amount in a steady fall. This happens to a weather station in the morning sun, and to the temperature sensor of a car. A probe with a short time constant cures it. So does a correction: add $\tau$ times the measured rate to the reading.

::: check chk:fod-linear
1. Which of these are linear: $\mathrm{d}y/\mathrm{d}t = ty + \sin t$, $\mathrm{d}y/\mathrm{d}t = y^2$, $\mathrm{d}y/\mathrm{d}t + y/t = 1$?
2. Find the integrating factor of $\mathrm{d}y/\mathrm{d}t + 2y = 4$, and the solution with $y(0) = 0$.
3. Find the time constant of a capacitor of \qty{47}{\micro F} that charges through \qty{22}{kΩ}.
4. Why can the current in an RC circuit jump when a switch closes, while the voltage of the capacitor cannot?
:::
