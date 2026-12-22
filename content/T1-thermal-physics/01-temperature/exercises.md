---
title: Exercises
---

## Equilibrium and the zeroth law

::: exercise exr:tem-predict-check {level=1 kind=computation}
Look at the answer that you wrote for @fig:tem-predict. (a) By how many kelvins did it differ from the \qty{-273.2}{°C} of @ex:tem-jar-zero? (b) Was it inside the uncertainty of \qty{4}{K} of that example? (c) Did you think that the line could go on below the point where it meets zero pressure? Say why the gas cannot.
:::

::: exercise exr:tem-probe-two {level=1 kind=computation}
A probe at \qty{20.0}{°C} goes into stirred water at \qty{80.0}{°C}. After \qty{5.0}{s} it reads \qty{60.0}{°C}. (a) Find the time constant of the probe, with the exponential law of @eq:tem-lag. (b) How long after it went in does it read within \qty{0.1}{K} of the water?
:::

::: exercise exr:tem-fever {level=2 kind=estimation}
A clinical thermometer at \qty{25}{°C} goes under the tongue of a patient at \qty{37}{°C}. Under the tongue its time constant is about \qty{20}{s}. (a) The nurse reads it after one minute. By how much does it read low? (b) How long must the nurse wait for an error of \qty{0.1}{K}? (c) Why does an electronic clinical thermometer show its reading after a few seconds? Think of what it can compute from the start of the curve.
:::

::: exercise exr:tem-not-equal {level=2 kind=derivation}
The bodies A and B are in thermal equilibrium with each other, and B is not in thermal equilibrium with C. Use the zeroth law and the symmetry of thermal equilibrium to show that A is not in thermal equilibrium with C.
:::

## Thermometers and scales

::: exercise exr:tem-column {level=1 kind=computation}
@fig:tem-exr-column shows the column of a liquid-in-glass thermometer three times: in melting ice, in boiling water and in a bath. (a) Read the three lengths. (b) Find the reading of the bath on the two-point scale of the column. (c) Give it in degrees Fahrenheit.
:::

::: figure fig:tem-exr-column {fig=t1-01-exr-column width=0.8}
A liquid-in-glass thermometer for @exr:tem-column, beside a ruler in millimetres. (a) In melting ice. (b) In boiling water at one standard atmosphere. (c) In a bath. The column starts at the zero of the ruler.
:::

::: exercise exr:tem-pt-room {level=2 kind=computation}
A Pt100 sensor of @ex:tem-pt100 reads \qty{107.790}{\Omega} in a room. (a) Find its reading on the straight-line scale of its resistance. (b) Find its reading on the standard curve, from the quadratic. (c) Give the difference, and compare with the difference at \qty{50}{°C}.
:::

::: exercise exr:tem-thermistor {level=2 kind=computation}
A thermistor has the resistance \qty{10.00}{k\Omega} at \qty{25}{°C} and follows the law $R = R_{25}\,\exp\left(\beta\,(1/T - 1/T_{25})\right)$ with $\beta = \qty{3950}{K}$ and $T_{25} = \qty{298.15}{K}$. (a) Find its resistance in melting ice and in boiling water. (b) Find its resistance at a body temperature of \qty{37.0}{°C}. (c) Find its reading at \qty{37.0}{°C} on a two-point scale of its resistance, and on a two-point scale of the logarithm of its resistance.
:::

::: exercise exr:tem-agree {level=1 kind=computation}
(a) At what temperature do a Celsius thermometer and a Fahrenheit thermometer give the same number? (b) At what temperature do a kelvin thermometer and a Fahrenheit thermometer give the same number?
:::

## The gas thermometer and absolute zero

::: exercise exr:tem-bath-data {level=2 kind=computation}
A constant-volume gas thermometer of nitrogen sits in a cell of melting gallium. @fig:tem-exr-bath-data shows its reading $T^*$ for four fillings, with the filling pressure $p_\mathrm{tp}$ at the triple point. The readings are simulated. (a) Fit a straight line to the four points. (b) Find the temperature of the cell on the ideal-gas scale, and its uncertainty from the scatter of the points. (c) ITS-90 gives the melting point of gallium as \qty{302.9146}{K}. Do the two agree?
:::

::: figure fig:tem-exr-bath-data {fig=t1-01-exr-bath-data width=0.8}
The reading $T^*$ of a gas thermometer of nitrogen in a cell of melting gallium, for @exr:tem-bath-data, at the fillings 20, 40, 60 and \qty{80}{kPa}: \qty{302.966}{K}, \qty{303.021}{K}, \qty{303.070}{K} and \qty{303.126}{K}. Simulated readings.
:::

::: exercise exr:tem-co2 {level=2 kind=computation}
Use the readings of carbon dioxide in the table of @sec:tem-gas-thermometer. (a) Find the straight line through the readings at 50 and \qty{100}{kPa}, and its value at zero filling. (b) How low must the filling be for an error below \qty{0.01}{K}? (c) Why do the national labs use helium?
:::

::: exercise exr:tem-freezer {level=1 kind=computation}
A jar is closed in a room at \qty{20}{°C}, where the air pressure is \qty{101.3}{kPa}. Then it goes into a freezer at \qty{-18}{°C}. Find the pressure of the air in the jar, if its volume does not change. Why is the lid hard to open?
:::

::: exercise exr:tem-twice {level=1 kind=computation}
A gas at a fixed volume is at \qty{10}{°C}. To what Celsius temperature must you heat it to double its pressure? What does the answer say about the claim that \qty{20}{°C} is twice as hot as \qty{10}{°C}?
:::

::: exercise exr:tem-its90 {level=1 kind=computation}
The triple point of mercury is a fixed point of ITS-90, at \qty{234.3156}{K}. Give it in degrees Celsius and in degrees Fahrenheit. Why is mercury no use in a thermometer for the Arctic winter?
:::
