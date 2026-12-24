---
title: Solutions
---

## Check yourself

::: answer chk:tem-ready
1. The slope is $36.6/100 = 0.366$. The line is $y = 100 + 0.366\,x$, and it meets $y = 0$ at $x = -100/0.366 = -273.2$.
2. $\qty{5}{cm^2} = \qty{5e-4}{m^2}$, so the pressure is $50/(5 \times 10^{-4}) = 1.0 \times 10^{5}$ Pa, which is \qty{100}{kPa}.
3. $\mathrm{e}^{-3} = 0.050$. From $\mathrm{e}^{-x} = 0.01$, $x = \ln 100 = 4.6$.
4. Neither. After a night in one room both blocks have the temperature of the room. The metal feels colder because it takes energy from the hand faster (@sec:tem-equilibrium).
5. One bar is $10^{5}$ Pa, which is \qty{100}{kPa}.
:::

::: answer chk:tem-equilibrium
1. Both are at the temperature of the room. The tile carries energy away from the foot faster than the carpet, so the skin cools faster, and the nerves report cold.
2. It is close to an adiabatic wall, but it is not one. A hot drink stays hot for hours, so little energy crosses the wall; over a day the drink cools, so some does.
3. The copper sheet is a diathermal wall, and neither body changed, so the two bodies are in thermal equilibrium with each other.
4. The difference falls to 5 % when $\mathrm{e}^{-t/\tau} = 0.05$, at $t = \tau \ln 20 = 2 \times 3.0 = 6.0$ s.
:::

::: answer chk:tem-zeroth-law
1. Each cup is in equilibrium with the thermometer at the reading 61.0, so by the zeroth law the two cups are in thermal equilibrium with each other. Poured into two glasses that touch, neither would warm or cool the other.
2. "Lives next door to": if A lives next door to B, then B lives next door to A, but two neighbours of B on its two sides do not live next door to each other.
3. The thermometer must come to the class of the body without changing the body. A large thermometer would take or give enough energy to move the body to another class, and its reading would label the new class.
4. A state at the crossing would lie on both isotherms, so it would be in equilibrium with two baths that are not in equilibrium with each other. By the zeroth law the two baths would then be in equilibrium, which they are not. Each state belongs to one class only.
:::

::: answer chk:tem-thermometers
1. $\theta_X = (95.0 - 20.0)/(180.0 - 20.0) \times 100 = 75.0/160.0 \times 100 = 46.9$.
2. At the fixed points $X = X_0$ or $X = X_{100}$, and @eq:tem-two-point gives 0 or 100 for any property, by its construction.
3. Yes, in a range where the volume changes in one direction: above \qty{4}{°C}, or below it. A water thermometer for 10 to \qty{90}{°C} works, though poorly near its lower end, where the volume changes slowly.
4. $1.8 \times 50 + 32 = 122$ degrees Fahrenheit.
:::

::: answer chk:tem-gas-thermometer
1. $T^* = 273.16 \times 109.4/80.0 = 373.55$ K.
2. Its reading is proportional to the pressure, with zero pressure as the natural zero. One fixed point sets the factor. A platinum sensor has no natural zero of its resistance, so it needs two points: one for the zero and one for the step.
3. Helium, which reads only \qty{0.008}{K} below the limit at a filling of \qty{100}{kPa}. Carbon dioxide, which reads \qty{1.27}{K} above it.
4. The thermometric property is the pressure at a fixed volume. If the volume changed, the pressure would change for that reason too, and the reading would not label the temperature.
:::

::: answer chk:tem-absolute-zero
1. At fixed volume the pressure is proportional to $T$: $300 \times 323.15/293.15 = 331$ kPa.
2. $77 - 273.15 = -196.15$ degrees Celsius, and $1.8 \times (-196.15) + 32 = -321.07$ degrees Fahrenheit.
3. On $p_1$, with $-10.2$ kelvins for each kilopascal against $+7.5$ for $p_2$. The reading $p_1$ is the start of the long step down to zero, so an error in it moves both the start of the step and its slope.
4. No. Since 2019 the Boltzmann constant is exact, and the triple point of water is a measured value, \qty{273.16}{K} with an uncertainty of about \qty{0.1}{mK}.
:::

::: answer chk:tem-molecules
1. At \qty{77}{K}, $k_\mathrm{B}T = \qty{6.6e-3}{eV}$; at \qty{5772}{K}, \qty{0.50}{eV}.
2. By the ratio of the kelvin temperatures, $373.15/273.15 = 1.37$.
3. They have the same mean kinetic energy, $\tfrac32 k_\mathrm{B}T$. The helium molecule is 11 times lighter, so it moves faster, by a factor of about $\sqrt{11} = 3.3$.
4. No. The air in the carriages moves with the train, and the common motion of the molecules is not part of their random motion. The temperature is the same as at the station.
:::

## Exercises

::: answer exr:tem-predict-check
(a) and (b) Your own values. (c) No: the pressure of a gas cannot be negative.
:::

::: solution exr:tem-predict-check
(a) and (b) depend on your answer. A guess within 4 kelvins of \qty{-273.2}{°C} lies inside the uncertainty. (c) The pressure of a gas is the force of its molecules on the walls, and it cannot be negative. So the line cannot go below zero pressure, and no gas can be colder than the point where it meets zero. A real gas condenses before it gets there.
:::

::: answer exr:tem-probe-two
(a) $\tau = 4.55$ s. (b) 29.1 s.
:::

::: solution exr:tem-probe-two
(a) The difference falls from \qty{60.0}{K} to \qty{20.0}{K} in \qty{5.0}{s}, a factor of 3. So $\mathrm{e}^{-5.0/\tau} = 1/3$, and $\tau = 5.0/\ln 3 = 4.55$ s. (b) The difference must fall by a factor of 600, which takes $\tau \ln 600 = 4.55 \times 6.40 = 29.1$ s.
:::

::: answer exr:tem-fever
(a) About \qty{36.4}{°C}. (b) About 96 s. (c) It computes the end value from the first readings.
:::

::: solution exr:tem-fever
(a) The start difference is \qty{12}{K}. After \qty{60}{s}, three time constants, it is $12\,\mathrm{e}^{-3} = 0.60$ K. The thermometer reads about \qty{36.4}{°C}. (b) $20 \ln(12/0.1) = 20 \ln 120 = 96$ s, about a minute and a half. (c) An electronic thermometer fits the exponential to the readings of the first seconds and computes its end value, so it does not need to wait for the probe.
:::

::: answer exr:tem-not-equal
A is not in equilibrium with C.
:::

::: solution exr:tem-not-equal
Suppose that A were in equilibrium with C. B is in equilibrium with A, and by symmetry so is C. Then B and C are each in equilibrium with the third body A, and by the zeroth law they are in equilibrium with each other. That contradicts the statement that B is not in equilibrium with C. So A is not in equilibrium with C.
:::

::: answer exr:tem-column
(a) 12.0, 172.0 and 60.0 mm. (b) 30.0. (c) 86.0 degrees Fahrenheit.
:::

::: solution exr:tem-column
(a) The column is \qty{12.0}{mm} in melting ice, \qty{172.0}{mm} in boiling water and \qty{60.0}{mm} in the bath. (b) $(60.0 - 12.0)/(172.0 - 12.0) \times 100 = 48.0/160.0 \times 100 = 30.0$. (c) $1.8 \times 30.0 + 32 = 86.0$ degrees Fahrenheit.
:::

::: answer exr:tem-pt-room
(a) \qty{20.23}{°C}. (b) \qty{19.99}{°C}. (c) The straight line reads \qty{0.24}{K} high.
:::

::: solution exr:tem-pt-room
(a) $(107.790 - 100.000)/38.506 \times 100 = 20.23$ °C. (b) Solve $1 + A\theta + B\theta^2 = 1.07790$ for $\theta$, with the root near 20: $\theta = 19.99$ °C. The sensor is at \qty{20.0}{°C}. (c) The straight line reads \qty{0.24}{K} high. At \qty{50}{°C} it read \qty{0.37}{K} high. The difference is largest in the middle of the range and zero at the fixed points.
:::

::: answer exr:tem-thermistor
(a) 33.62 and 0.698 kilohms. (b) 5.99 kilohms. (c) 83.9 and 44.5.
:::

::: solution exr:tem-thermistor
(a) In melting ice, $R = 10.00 \times \exp(3950 \times (1/273.15 - 1/298.15)) = 33.62$ kilohms. In boiling water, $R = 0.698$ kilohms. (b) At \qty{310.15}{K}, $R = 5.99$ kilohms. (c) On the straight-line scale of the resistance: $(5.99 - 33.62)/(0.698 - 33.62) \times 100 = 83.9$. On the scale of the logarithm: $(\ln 5.99 - \ln 33.62)/(\ln 0.698 - \ln 33.62) \times 100 = 44.5$. Neither is near 37. A thermistor is calibrated against a curve, never on a two-point scale.
:::

::: answer exr:tem-agree
(a) $-40$. (b) \qty{574.59}{K}.
:::

::: solution exr:tem-agree
(a) Set $1.8\,\theta + 32 = \theta$, which gives $\theta = -40$: minus forty is the same on both scales. (b) A kelvin reading $T$ is $1.8\,(T - 273.15) + 32$ in Fahrenheit. Setting this equal to $T$ gives $0.8\,T = 459.67$, so $T = 574.59$ K, which is \qty{301.44}{°C}.
:::

::: answer exr:tem-bath-data
(a) $T^* = 302.9135 + 0.002645\,p_\mathrm{tp}$. (b) \qty{302.914}{K}, with an uncertainty of \qty{0.003}{K}. (c) Yes.
:::

::: solution exr:tem-bath-data
(a) The least-squares line is $T^* = 302.9135 + 0.002645\,p_\mathrm{tp}$, with $T^*$ in kelvins and $p_\mathrm{tp}$ in kilopascals. (b) The value at zero filling is \qty{302.914}{K}. The scatter of the points about the line is \qty{0.002}{K}, which gives an uncertainty of \qty{0.003}{K} on the value at zero. (c) Yes: \qty{302.9146}{K} lies well inside the uncertainty.
:::

::: answer exr:tem-co2
(a) \qty{373.151}{K}. (b) Below about \qty{0.8}{kPa}. (c) Its slope is the smallest, so its error is small.
:::

::: solution exr:tem-co2
(a) The slope is $(374.415 - 373.783)/50 = 0.01264$ kelvins for each kilopascal, and the line reaches $373.783 - 50 \times 0.01264 = 373.151$ K at zero filling. (b) The error is $0.01264$ kelvins for each kilopascal of filling, so a filling below about \qty{0.8}{kPa} gives an error below \qty{0.01}{K}. At such a low pressure the gauge must read to a few pascals. (c) Helium has the smallest slope of all, so a moderate filling of helium already reads close to the limit, and the gauge can work at a pressure where it is accurate. Helium also stays a gas down to a few kelvins.
:::

::: answer exr:tem-freezer
\qty{88.2}{kPa}, and a force of about \qty{65}{N} on the lid.
:::

::: solution exr:tem-freezer
At a fixed volume the pressure is proportional to $T$: $101.3 \times 255.15/293.15 = 88.2$ kPa. The air outside presses on the lid with \qty{101.3}{kPa}, and the air inside with only \qty{88.2}{kPa}. On a lid of \qty{50}{cm^2} the difference is a force of about \qty{65}{N}.
:::

::: answer exr:tem-twice
\qty{293.15}{°C}.
:::

::: solution exr:tem-twice
The pressure doubles when the temperature in kelvins doubles: from \qty{283.15}{K} to \qty{566.3}{K}, which is \qty{293.15}{°C}. A ratio of temperatures means something on the kelvin scale only, and \qty{20}{°C} is warmer than \qty{10}{°C} by 3.5 %, not by a factor of 2.
:::

::: answer exr:tem-its90
\qty{-38.8344}{°C} and $-37.90$ degrees Fahrenheit.
:::

::: solution exr:tem-its90
$234.3156 - 273.15 = -38.8344$ degrees Celsius, and $1.8 \times (-38.8344) + 32 = -37.90$ degrees Fahrenheit. A mercury thermometer freezes at about \qty{-39}{°C}, and an Arctic winter is often colder than that. Thermometers for the cold use alcohol, which freezes at about \qty{-114}{°C}.
:::

::: answer exr:tem-kt
(a) \qty{2.35e-4}{eV} and \qty{1.35}{keV}. (b) About \qty{11600}{K}. (c) About \qty{2.7e4}{K}.
:::

::: solution exr:tem-kt
In electronvolts, $k_\mathrm{B}T$ is $T$ times $k_\mathrm{B}/e = \qty{8.617e-5}{eV/K}$. (a) $2.725 \times 8.617 \times 10^{-5} = 2.35 \times 10^{-4}$ eV, and $1.57 \times 10^{7} \times 8.617 \times 10^{-5} = 1353$ eV. (b) $T = 1/(8.617 \times 10^{-5}) = \qty{11605}{K}$. (c) $T = 2.3/(8.617 \times 10^{-5}) = \qty{26700}{K}$. On the ladder it lies between the surface of the Sun and its corona: the light of the Sun is made by a gas at a temperature where $k_\mathrm{B}T$ is a fifth of the energy of a green photon.
:::

::: answer exr:tem-two-gases
(a) \qty{6.07e-21}{J} for both. (b) \qty{1352}{m/s} for helium and \qty{408}{m/s} for carbon dioxide. (c) 3.32.
:::

::: solution exr:tem-two-gases
(a) By @eq:tem-mean-energy the mean kinetic energy depends on $T$ only: $1.5 \times \qty{4.047e-21}{J} = \qty{6.07e-21}{J}$ for both, as in @ex:tem-thermal-energy. (b) A molecule of helium has the mass $\qty{4.0026e-3}{kg/mol} / N_\mathrm{A} = \qty{6.646e-27}{kg}$, and one of carbon dioxide \qty{7.308e-26}{kg}. The mean square speed is twice the mean kinetic energy over the mass, so its square root is $\sqrt{2 \times 6.07 \times 10^{-21} / 6.646 \times 10^{-27}} = \qty{1352}{m/s}$ for helium and \qty{408}{m/s} for carbon dioxide. (c) The ratio is $\sqrt{44.01/4.0026} = 3.32$, the square root of the ratio of the masses.
:::

::: answer exr:tem-room-energy
(a) About $1.25 \times 10^{27}$. (b) About \qty{7.6}{MJ}. (c) 14 times the \qty{540}{kJ} of the car. (d) About \qty{26}{kJ}.
:::

::: solution exr:tem-room-energy
(a) The room holds \qty{50}{m^3}, so $N = pV/(k_\mathrm{B}T) = 101300 \times 50 / (4.047 \times 10^{-21}) = 1.25 \times 10^{27}$. (b) Each molecule has $\tfrac32 k_\mathrm{B}T$ on average, so the total is $\tfrac32 N k_\mathrm{B} T = \tfrac32 pV = 1.5 \times 101300 \times 50 = \qty{7.6}{MJ}$. (c) The car has $\tfrac12 \times 1200 \times 30^2 = \qty{540}{kJ}$; the random motion of the air in one room has 14 times as much. (d) The energy is proportional to $T$, so it grows by $\qty{7.6}{MJ}/293.15 = \qty{26}{kJ}$ for each kelvin.
:::

::: answer exr:tem-lab-two-point
(a) \qty{-274.7}{°C}. (b) \qty{1.0}{K}. (c) The end points fix the slope.
:::

::: solution exr:tem-lab-two-point
(a) The slope is $(100.87 - 83.48)/(69.8 - 10.4) = \qty{0.29276}{kPa/K}$, so $\theta_0 = 10.4 - 83.48/0.29276 = \qty{-274.7}{°C}$. (b) With $\Delta\theta = \qty{59.4}{K}$ and $\Delta p = \qty{17.39}{kPa}$, a change of the lower pressure moves the zero by $-(\Delta\theta/\Delta p)(1 + p_1/\Delta p) = -19.8$ kelvins for each kilopascal, and a change of the upper by $(\Delta\theta/\Delta p)(p_1/\Delta p) = +16.4$ kelvins for each kilopascal. In quadrature, $0.04 \times \sqrt{19.8^2 + 16.4^2} = \qty{1.0}{K}$. (c) The uncertainty of a slope falls with the sum of the squares of the distances of the readings from their mean. The two end points give $2 \times 29.7^2 = \qty{1764}{K^2}$, and all five readings \qty{2217}{K^2}, only a quarter more. The three readings in the middle check that the line is straight, but they add little to its slope.
:::

::: answer exr:tem-lab-dew
(a) About \qty{6}{°C}. (b) About \qty{0.31}{kPa}. (c) No.
:::

::: solution exr:tem-lab-dew
(a) The line falls from \qty{1.03}{kPa} at \qty{30}{°C} to \qty{0.93}{kPa} at \qty{0}{°C}, and the curve falls much faster. They cross near \qty{6}{°C}, where both are about \qty{0.95}{kPa}. (b) At \qty{0.3}{°C} the line gives $1.17 \times 273.45/343.15 = \qty{0.93}{kPa}$ and the curve \qty{0.62}{kPa}, so the vapour falls short by \qty{0.31}{kPa}, close to the \qty{0.27}{kPa} of the lab. (c) The vapour would have $0.47 \times 273.45/343.15 = \qty{0.37}{kPa}$ at \qty{0.3}{°C}, below the \qty{0.62}{kPa} that the air can hold. No dew forms, and the reading lies on the line.
:::

::: answer exr:tem-lab-glass
(b) \qty{-2.6}{K}. (c) About \qty{-0.9}{K}.
:::

::: hint exr:tem-lab-glass
Write $p = C\,T/(1 + \beta(\theta - \theta_\mathrm{s}))$ with a constant $C$, and keep the first order: $p \approx C\,T\,(1 - \beta(\theta - \theta_\mathrm{s}))$. With $T = \theta + \qty{273.15}{K}$, the difference $T_2 \theta_2 - T_1 \theta_1$ is $(\theta_2 - \theta_1)(\theta_1 + \theta_2 + \qty{273.15}{K})$. Put $p_1$ and $p_2 - p_1$ into $\theta_0 = \theta_1 - p_1 (\theta_2 - \theta_1)/(p_2 - p_1)$ and expand to first order in $\beta$.
:::

::: answer exr:tem-lab-probe
(a) \qty{0.058}{K} at \qty{0}{°C}, growing by \qty{0.0050}{K} for each kelvin. (b) \qty{-273.8}{°C}. (c) The uncertainty of \qty{2.0}{K} from the probe.
:::

::: solution exr:tem-lab-probe
(a) The least squares line through the five points has the intercept \qty{0.058}{K} and the slope 0.0050, and the points lie within \qty{0.01}{K} of it. (b) The line of the pressure meets zero where the probe reads $\theta = \qty{-275.1}{°C}$. The true temperature there is $(\theta - 0.058)/1.0050 = -275.16/1.0050 = \qty{-273.8}{°C}$, \qty{1.3}{K} higher. (c) The error of the probe, which the lab took as up to \qty{0.5}{K} at \qty{70}{°C} and \qty{2.0}{K} in the zero, is now measured and corrected. What remains is the uncertainty of the calibrated thermometer.
:::

::: answer exr:tem-lab-leak
(a) \qty{0.050}{kPa/h}. (b) 0, 0.04, 0.08, 0.11 and \qty{0.15}{kPa}; the slope falls by \qty{0.0025}{kPa/K}, and the zero moves to \qty{-278.0}{°C}. (c) No; a second run does.
:::

::: solution exr:tem-lab-leak
(a) The pressure rises by \qty{1.20}{kPa} in \qty{24}{h}, which is \qty{0.050}{kPa/h}. (b) The readings come 0, 0.75, 1.5, 2.25 and \qty{3}{h} after the first, so the leak adds 0, 0.0375, 0.075, 0.1125 and \qty{0.15}{kPa}. The colder readings come later, so the leak adds $\qty{0.0025}{kPa/K} \times (70 - \theta)$: the slope falls to $0.29248 - 0.0025 = \qty{0.28998}{kPa/K}$, and the value at \qty{0}{°C} rises to $80.448 + 0.175 = \qty{80.623}{kPa}$. The new line meets zero at $-80.623/0.28998 = \qty{-278.0}{°C}$, \qty{2.9}{K} lower. (c) A straight line added to a straight line is a straight line, so the points still lie on the fit, and the scatter does not grow. Only a second run shows the leak: a day later every reading at the same temperature is \qty{1.2}{kPa} higher.
:::
