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

## What temperature measures

::: exercise exr:tem-kt {level=1 kind=computation}
(a) Find $k_\mathrm{B}T$ in electronvolts for the cosmic microwave background, at \qty{2.725}{K}, and for the core of the Sun, at \qty{1.57e7}{K}. (b) At what temperature is $k_\mathrm{B}T$ equal to \qty{1}{eV}? (c) A photon of green light carries \qty{2.3}{eV}. At what temperature is $k_\mathrm{B}T$ that large? Find it on @fig:tem-ladder.
:::

::: exercise exr:tem-two-gases {level=1 kind=computation}
A room at \qty{20}{°C} holds a little helium, of molar mass \qty{4.0026}{g/mol}, and carbon dioxide, of \qty{44.01}{g/mol}. (a) Find the mean kinetic energy of a molecule of each, by @eq:tem-mean-energy. (b) The mean kinetic energy is $\tfrac12 m$ times the mean of the square of the speed. Find the square root of the mean square speed of each molecule. (c) By what factor is helium faster?
:::

::: exercise exr:tem-room-energy {level=2 kind=estimation}
A room of \qty{5}{m} by \qty{4}{m} by \qty{2.5}{m} holds air at \qty{20}{°C} and \qty{101.3}{kPa}. A gas at low pressure has $p V = N k_\mathrm{B} T$ for $N$ molecules, as Chapter 2 shows. (a) Estimate the number of molecules in the room. (b) Estimate the kinetic energy of their random motion. (c) Compare it with the kinetic energy of a car of \qty{1200}{kg} at \qty{30}{m/s}. (d) By how much does the energy of (b) grow when the same molecules warm by \qty{1}{K}?
:::

## The jar lab

::: exercise exr:tem-lab-two-point {level=1 kind=computation}
Use only two readings of run 1 in @lab:tem-jar-zero: \qty{83.48}{kPa} at \qty{10.4}{°C} and \qty{100.87}{kPa} at \qty{69.8}{°C}. (a) Find the Celsius temperature where the line through them meets zero pressure. (b) Each pressure has an error of \qty{0.04}{kPa}. Find the uncertainty of the zero, as in @sec:tem-absolute-zero. (c) The fit of five readings gives \qty{0.9}{K}. Why does it not do much better than the two end points?
:::

::: exercise exr:tem-lab-dew {level=2 kind=data}
@fig:tem-exr-dew shows the largest pressure that water vapour can have against the temperature, and the pressure that the vapour of the jar of @lab:tem-jar-zero would have if none of it condensed. (a) Read the dew point of the sealed air, where the two curves cross. (b) Find how much the vapour pressure falls short of the line in ice water at \qty{0.3}{°C}. (c) A reader seals the jar in a dry room, with \qty{0.47}{kPa} of vapour at \qty{20}{°C} instead of \qty{1.17}{kPa}. Does the reading in ice water still lie below the line?
:::

::: figure fig:tem-exr-dew {fig=t1-01-exr-dew width=0.8}
For @exr:tem-lab-dew. The saturated vapour pressure of water from 0 to \qty{30}{°C} (curve), and the pressure of the water vapour sealed in the jar of @lab:tem-jar-zero at \qty{70}{°C}, \qty{1.17}{kPa}, as it would be at each temperature if none of it condensed (line). Below the crossing the vapour condenses as dew.
:::

::: exercise exr:tem-lab-glass {level=3 kind=derivation}
A jar holds a fixed amount of an ideal gas, so that $p V / T$ does not change. Its volume is $V = V_\mathrm{s}\,(1 + \beta(\theta - \theta_\mathrm{s}))$, where $\beta$ is the expansion of the volume for each kelvin and $V_\mathrm{s}$ the volume at the temperature $\theta_\mathrm{s}$ of the sealing. Two readings are taken at $\theta_1$ and $\theta_2$, with the kelvin temperatures $T_1$ and $T_2$. (a) Show that, to first order in $\beta$, the line through the two readings meets zero pressure at $\theta_0 = \qty{-273.15}{°C} - \beta T_1 T_2$, whatever $\theta_\mathrm{s}$. (b) Find the shift for the readings at 10.4 and \qty{69.8}{°C} with $\beta = 2.7 \times 10^{-5}$ per kelvin. (c) A jar of borosilicate glass expands a third as much as the soda-lime glass of a kitchen jar. By how much does it move the zero?
:::

::: exercise exr:tem-lab-probe {level=2 kind=data}
A reader checks the probe of the jar against a calibrated thermometer in five stirred baths. @fig:tem-exr-probe-cal shows the reading of the probe less that of the thermometer. (a) Fit a straight line to the five points, and give the error of the probe at \qty{0}{°C} and the growth of its error for each kelvin. (b) If the probe of @lab:tem-jar-zero had this error, its readings $\theta$ would be $0.058 + 1.0050$ times the true temperatures. Correct the zero of \qty{-275.1}{°C} from the fit, before the correction for the glass. (c) Which uncertainty of the lab does the check remove?
:::

::: figure fig:tem-exr-probe-cal {fig=t1-01-exr-probe-cal width=0.8}
For @exr:tem-lab-probe. The reading of a DS18B20 probe less that of a calibrated thermometer in five stirred baths, with error bars of \qty{0.02}{K}: \qty{0.06}{K} at \qty{0.0}{°C}, 0.14 at 17.5, 0.24 at 35.2, 0.32 at 52.6 and 0.41 at \qty{70.1}{°C}. Simulated readings.
:::

::: exercise exr:tem-lab-leak {level=2 kind=data}
A second jar of @lab:tem-jar-zero is sealed at \qty{70}{°C} with a poor seal, and then kept at \qty{20.0}{°C}. @fig:tem-exr-leak shows its pressure for a day. (a) Find the rate at which the pressure rises. Take the rate as constant in what follows. (b) Its run 1 takes readings at 70, 55, 40, 25 and \qty{10}{°C}, one every \qty{45}{min}. Find how much the leak adds to each reading, and how it changes the slope of the line. Take the line of the good jar, $p = \qty{80.448}{kPa} + \qty{0.29248}{kPa/K} \times \theta$, and find the new zero. (c) The leak adds a straight line to the readings. Can the fit of run 1 show it? What shows it?
:::

::: figure fig:tem-exr-leak {fig=t1-01-exr-leak width=0.8}
For @exr:tem-lab-leak. The pressure of a jar with a poor seal, sealed at \qty{70}{°C} and kept at \qty{20.0}{°C}, read every \qty{2}{h} for \qty{24}{h}, with error bars of \qty{0.02}{kPa}. It rises from \qty{86.30}{kPa} to \qty{87.50}{kPa}. Simulated readings.
:::
