---
title: Absolute zero and the kelvin
---

The Predict of this chapter asked you to draw a line through two readings of a sealed jar and to follow it down to zero pressure. This section draws that line, finds where it meets zero, and follows the idea from Kelvin's scale of 1848 to the kelvin of today.

## The line through two readings

Hold a gas at a fixed volume and change its temperature. On the ideal-gas scale of @sec:tem-gas-thermometer the pressure is proportional to $T$, so on any scale with the same step, such as the Celsius scale, the pressure is a straight line against the reading. In the 1840s Henri Victor Regnault measured this line for air with great care. Between melting ice and boiling water the pressure of the air grew by a factor of 1.366, almost the same for every gas that he tried.

Draw the line for three bulbs of gas with different fillings (@fig:tem-absolute-zero). Each line has its own slope, because each bulb holds a different amount of gas. Follow each line down past the range of the measurements. All three reach zero pressure at one point, \qty{-273.15}{°C}. The point does not depend on the filling, nor on the gas, as long as the pressure is low.

::: figure fig:tem-absolute-zero {fig=t1-01-absolute-zero width=0.8 interactive=tem-zero}
The pressure of three fillings of a gas at a fixed volume against the Celsius temperature. The solid parts span the range of the measurements, from \qty{0}{°C} to \qty{100}{°C}; the dashed parts follow the lines down. All three lines meet zero pressure at \qty{-273.15}{°C}. A real gas condenses before it reaches that point.
:::

::: definition def:tem-absolute-zero (Absolute zero)
**Absolute zero** is the temperature $T = 0$ of the ideal-gas scale, at which the pressure of an ideal gas at a fixed volume would fall to zero. It is \qty{-273.15}{°C}.
:::

No gas reaches absolute zero. Every real gas condenses to a liquid on the way, and the line of @fig:tem-absolute-zero stops being a line well before zero. Absolute zero is a limit of the scale, not a state that a body reaches. Chapter 14 gives it a meaning that does not need a gas: the state of lowest energy, with the molecules as still as quantum physics allows. Labs have cooled atoms to below a nanokelvin, but never to zero.

## Absolute zero from two readings

The jar of the Predict is a gas thermometer with a cheap gauge. Two readings give a line, and the line gives absolute zero.

::: example ex:tem-jar-zero (Absolute zero from a sealed jar)
A sealed glass jar of air reads $p_1 = \qty{100.0}{kPa}$ in melting ice at $\theta_1 = \qty{0.0}{°C}$, and $p_2 = \qty{136.6}{kPa}$ in boiling water at $\theta_2 = \qty{100.0}{°C}$. Find the Celsius temperature $\theta_0$ at which the line through the two readings meets zero pressure.

*The line.* The slope of the line is $(p_2 - p_1)/(\theta_2 - \theta_1) = \qty{0.366}{kPa/K}$. From the first reading, the pressure falls by $p_1$ as the temperature falls by $p_1$ divided by the slope.

*Solve.*
$$ \theta_0 = \theta_1 - p_1 \frac{\theta_2 - \theta_1}{p_2 - p_1} = \qty{-273.2}{°C} . $$
*Check.* The pressure grows by 36.6 % of its value at \qty{0}{°C} over 100 kelvins, so it falls to zero over $100/0.366 = 273$ kelvins below \qty{0}{°C}.
:::

How good is this number? A cheap gauge reads to about \qty{0.3}{kPa}. A small change of $p_1$ moves $\theta_0$ by $-10.2$ kelvins for each kilopascal, and a small change of $p_2$ by $+7.5$ kelvins for each kilopascal (math3:P1). Errors of \qty{0.3}{kPa} in each reading, independent of each other, add in quadrature to an uncertainty of
$$ 0.3 \times \sqrt{10.2^2 + 7.5^2} = 3.8 $$
kelvins. So the jar gives $\theta_0 = -273 \pm 4$ °C. The extrapolation is long: the line runs 273 kelvins past readings that span 100. A small error in the slope becomes a large error at zero. @fig:tem-jar-extrapolate shows the band of lines that the readings allow. @lab:tem-jar-zero uses more readings to narrow it.

::: figure fig:tem-jar-extrapolate {fig=t1-01-jar-extrapolate width=0.8}
The two readings of @ex:tem-jar-zero with error bars of \qty{0.3}{kPa}, the line through them and the steepest and the shallowest lines that pass through the error bars. The steepest line meets zero pressure at about \qty{-268}{°C} and the shallowest at about \qty{-279}{°C}. Simulated readings.
:::

## Kelvin's scale

In 1848 William Thomson, later Lord Kelvin, proposed a scale with its zero at the point where the line of the air thermometer meets zero pressure [@thomson1848]. With Regnault's factor of 1.366, that point was at $-100/0.366$, about \qty{-273}{°C}. Thomson did not want a scale tied to air. He built his scale on the efficiency of a perfect engine, as Chapter 7 does, and in the 1850s he and Joule showed that it agrees with the air thermometer to within a small correction. The temperature of the rest of this book is Thomson's.

The unit of that scale has had three definitions. In 1954 the 10th General Conference on Weights and Measures fixed the temperature of the triple point of water at exactly \qty{273.16}{K}. The number made one step of the new scale equal to one step of the Celsius scale, which was then set by melting ice and boiling water. In 1967 the unit got its present name, the kelvin, with the symbol K and no degree sign. Since 20 May 2019 the kelvin rests on a constant of nature: the Boltzmann constant has the exact value $k_\mathrm{B} = \const{k_B}$ [@bipm2019]. A kelvin is the change of temperature that changes the thermal energy $k_\mathrm{B} T$ by the value of $k_\mathrm{B}$ in joules. @sec:tem-molecules explains what that energy is. The triple point of water is now a measured value, \qty{273.16}{K} with an uncertainty of about \qty{0.1}{mK}.

The Celsius scale today is defined from the kelvin, not from ice and boiling water.

::: definition def:tem-celsius (The Celsius temperature)
The Celsius temperature $\theta$ of a body is its thermodynamic temperature $T$ less \qty{273.15}{K}:
$$ \theta = T - \qty{273.15}{K} . $$ {#eq:tem-celsius}
:::

A step of one degree Celsius is a step of one kelvin. Melting ice at one standard atmosphere is within a few millikelvins of \qty{0}{°C}, and water boils at about \qty{99.97}{°C}, both now measured, not defined. The Fahrenheit scale is defined from the Celsius scale: a reading in degrees Fahrenheit is $1.8\,\theta + 32$ with $\theta$ in degrees Celsius. @fig:tem-three-scales sets the three scales side by side.

::: figure fig:tem-three-scales {fig=t1-01-three-scales width=1}
The kelvin, Celsius and Fahrenheit scales side by side, with absolute zero, the boiling point of liquid nitrogen, the triple point of water, the temperature of a human body and the boiling point of water at one standard atmosphere.
:::

A ratio of two temperatures means something on the kelvin scale only. A day at \qty{20}{°C} is not twice as hot as a day at \qty{10}{°C}: the ratio of their temperatures is $293.15/283.15 = 1.035$. A difference means the same on the kelvin and the Celsius scale, and this book writes a difference in kelvins.

## The International Temperature Scale

A gas thermometer is slow and hard to use. Labs and factories need a scale that any good lab can realise with platinum sensors and a few cells of pure metals. The **International Temperature Scale** of 1990, ITS-90, is that scale [@prestonthomas1990]. It assigns exact temperatures to seventeen fixed points, such as the triple points of hydrogen (\qty{13.8033}{K}), neon, oxygen, argon, mercury and water (\qty{273.16}{K}), the melting point of gallium, and the freezing points of indium, tin, zinc, aluminium, silver (\qty{1234.93}{K}), gold and copper. Between the fixed points it names the instrument and the formula. From \qty{13.8033}{K} to the freezing point of silver, the instrument is a platinum resistance thermometer with fixed reference functions. Above silver, it is the radiation of a hot body, by Planck's law. Below \qty{13.8}{K}, it is the vapour pressure of helium and a helium gas thermometer.

The values of ITS-90 were the best measurements of the thermodynamic temperature in 1990. Later measurements, with acoustic and other gas thermometers, show that ITS-90 differs from $T$ by a few millikelvins near room temperature and more at the ends. The kelvin of 2019 lets a lab measure $T$ directly, without the fixed points, but for most work ITS-90 remains the practical scale. A platinum sensor in a factory is calibrated against it, and the IEC curve of @ex:tem-pt100 approximates its reference function.

::: check chk:tem-absolute-zero
1. A tyre holds air at \qty{20}{°C} and \qty{300}{kPa}, measured from zero pressure. On a hot road the air warms to \qty{50}{°C} at about the same volume. Find the new pressure.
2. Convert \qty{77}{K}, the boiling point of nitrogen, to degrees Celsius and to degrees Fahrenheit.
3. In @ex:tem-jar-zero, which reading does the uncertainty of $\theta_0$ depend on more, $p_1$ or $p_2$? Why?
4. Since 2019, is the triple point of water exactly \qty{273.16}{K}? What is exact instead?
:::
