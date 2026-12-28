---
title: "Lab: absolute zero from a sealed jar"
---

@ex:tem-jar-zero found absolute zero from two readings of a sealed jar, $-273 \pm 4$ °C, and @fig:tem-jar-extrapolate showed why the uncertainty is so large: the line runs 273 kelvins past readings that span 100. This lab measures the line at home, with a pressure sensor and a probe inside a jar (@fig:tem-lab-setup), at six temperatures from \qty{70}{°C} down to melting ice. It fits a line to the readings, finds its zero with an uncertainty, and tests the jar for a leak with a second run. Two effects that a careless reader misses come out of the readings: the water vapour in the air, and the expansion of the glass.

::: figure fig:tem-lab-setup {fig=t1-01-lab-setup width=0.9}
The jar of @lab:tem-jar-zero, not to scale. A BMP280 pressure sensor and a DS18B20 probe hang inside a glass jar of about \qty{0.5}{L}; their cables pass through a hole in the metal lid, sealed with epoxy, to an Arduino. The jar stands in a pot of water, held down by a weight on the lid, and a second DS18B20 reads the water of the pot.
:::

::: lab lab:tem-jar-zero (Absolute zero from a sealed jar) {kind=home kit=maker}
*Goal.* Measure the pressure of the air in a sealed jar at six temperatures from \qty{70}{°C} to \qty{0}{°C}, fit a straight line, and find the Celsius temperature where the line meets zero pressure, with its uncertainty.

*Kit.* A glass jar of about \qty{0.5}{L} with a metal lid that screws on; a BMP280 pressure sensor board and two waterproof DS18B20 probes; an Arduino Uno or an ESP32 with a USB cable, jumper wires and a \qty{4.7}{k\Omega} resistor; epoxy glue and a drill of \qty{5}{mm}; a large pot, a weight of about \qty{1}{kg}, ice, the kettle and a cloth.

*Steps.*

1. Drill a hole of \qty{5}{mm} in the middle of the lid. Pass the four wires of the BMP280 and the cable of one DS18B20 through it, so that both sensors hang about halfway down the jar, clear of the glass. Fill the hole with epoxy on both sides of the lid, and let it set for a day.
2. Join the BMP280 to the Arduino by its I2C pins, and both probes to one pin with the \qty{4.7}{k\Omega} resistor. Load a sketch that prints, every \qty{2}{s}, the pressure in kilopascals to two decimals, with the highest oversampling of the BMP280, and the two temperatures with 12 bits. Put the second probe in the pot; it reads the bath.
3. Dry the inside of the jar. Fill the pot with water at about \qty{70}{°C} from the kettle and the tap, and stand the open jar in it up to the neck, with the lid resting loose on top. After \qty{15}{min}, when the probe in the jar reads within \qty{0.5}{K} of the bath, screw the lid on tight with the cloth, without lifting the jar out. Put the weight on the lid.
4. Stir the bath now and then, and wait until the probe in the jar agrees with the bath to \qty{0.2}{K} and the pressure changes by less than \qty{0.01}{kPa} in a minute. Write down the temperature in the jar and the pressure.
5. Cool the bath by about \qty{15}{K} with cold water, scooping hot water out, and wait again as in step 4. Take readings near 55, 40, 25 and \qty{10}{°C}, and last in water full of ice, stirred until it reads below \qty{0.5}{°C}.
6. Leave the jar closed overnight. The next day, take readings again in ice water, near \qty{40}{°C} and near \qty{70}{°C}, warming in steps of no more than \qty{20}{K}.

The jar is sealed hot on purpose. The BMP280 reads from 30 to \qty{110}{kPa} [@bosch2021bmp280], and air sealed at room pressure and \qty{20}{°C} would pass \qty{110}{kPa} near \qty{45}{°C}. Air sealed at \qty{70}{°C} stays at or below room pressure at every reading, and the air of the room pushes the lid tight. Each reading needs 10 to \qty{20}{min}, because the air in the jar comes to the bath with a time constant of a few minutes, as the probe of @sec:tem-equilibrium did in seconds.

::: safety
Water at \qty{70}{°C} scalds. Stand the pot on a stable table, keep the cables and the Arduino away from the edge and from the water, and close the lid with a cloth. Glass cracks when its temperature changes fast: change the bath by no more than \qty{20}{K} at a time, and never move the hot jar into ice water. The sealed jar holds less than room pressure, so its lid is hard to open; warm the jar in water at \qty{60}{°C} and it opens again. Never force the lid with a knife.
:::
:::

## The analysis

*Simulated readings.* The readings below are simulated readings, not a measurement. They come from a jar of air sealed at \qty{70.0}{°C} and \qty{100.90}{kPa}, with the water vapour of room air at \qty{20}{°C} and a relative humidity of 50 %, and a glass whose volume grows by 27 millionths for each kelvin. Each reading of the pressure has a random error of \qty{0.04}{kPa}, the size of the drift while the air settles.

| Run | $\theta$ (°C) | $p$ (kPa) |
| --- | --- | --- |
| 1 | 69.8 | 100.87 |
| 1 | 55.2 | 96.55 |
| 1 | 40.3 | 92.29 |
| 1 | 25.1 | 87.78 |
| 1 | 10.4 | 83.48 |
| 1 | 0.3 | 80.27 |
| 2 | 0.2 | 80.23 |
| 2 | 40.1 | 92.16 |
| 2 | 69.9 | 100.90 |

*The fit.* Fit a straight line to the first five readings of run 1 by least squares. Its slope is \qty{0.2925(9)}{kPa/K}, and the points scatter about it by \qty{0.04}{kPa}, as the random error. The line meets zero pressure at $\theta_0 = -275.1$ °C. The uncertainty of the zero comes from the uncertainty of the slope, as in @sec:tem-absolute-zero, and is \qty{0.9}{K}.

*The vapour.* The reading in ice water lies \qty{0.27}{kPa} below the line, more than six times the scatter (@fig:tem-lab-fit (b)). The air of the jar holds water vapour, \qty{1.17}{kPa} of it when it was sealed. Cooled to \qty{0.3}{°C}, the vapour would have \qty{0.93}{kPa}, but water vapour at \qty{0.3}{°C} cannot hold more than \qty{0.62}{kPa}: the rest condenses as dew on the glass, and the pressure falls by \qty{0.31}{kPa} below the line. The vapour of the sealed air condenses below about \qty{6}{°C} (@exr:tem-lab-dew), so the five readings above it are not touched. The fit leaves the reading in ice water out.

::: figure fig:tem-lab-fit {fig=t1-01-lab-fit width=1}
Simulated readings of @lab:tem-jar-zero. (a) The pressure of the sealed air against the Celsius temperature, with the line fitted to the five readings from \qty{10}{°C} to \qty{70}{°C} and followed down to zero pressure at \qty{-275.1}{°C}; the hollow point is the reading in ice water. (b) Each reading less the line, with error bars of \qty{0.04}{kPa}: run 1 (filled) and run 2, a day later (hollow). The readings in ice water lie \qty{0.27}{kPa} low, where the water vapour condenses.
:::

*The glass.* The volume of the jar is not fixed. Its glass expands by about 9 millionths of its length for each kelvin, so the volume grows by 27 millionths for each kelvin. In ice water the jar is \qty{0.19}{\%} smaller than at \qty{70}{°C}, and the pressure is \qty{0.19}{\%} higher than in a rigid jar. That small bend tilts the line and moves its zero down by about \qty{2.7}{K} for the readings of the table (@exr:tem-lab-glass). With this correction the zero is at $-275.1 + 2.7 = -272.4$ °C.

*The leak.* Run 2, a day later, lies on the line of run 1 within \qty{0.03}{kPa} at 40 and \qty{70}{°C}, and its reading in ice water agrees with that of run 1. The pressure in the jar is below that of the room, so a leak would let air in and raise every reading. Over 14 hours the readings rose by less than \qty{0.03}{kPa}. Over the three hours of run 1 the leak moves the zero by less than \qty{0.1}{K}.

*The other errors.* The DS18B20 is good to \qty{0.5}{K} from $-10$ to \qty{85}{°C} [@maxim2019ds18b20]. An error of the probe that grows to \qty{0.5}{K} at \qty{70}{°C} changes the slope by 0.7 % and moves the zero by \qty{2.0}{K}; this is the largest error of the lab. An error of \qty{0.1}{kPa} in every pressure moves the zero by \qty{0.3}{K}, and so does an error of a tenth in the expansion of the glass. Added in quadrature with the \qty{0.9}{K} of the fit, the uncertainty is \qty{2.3}{K}.

*The result.* The jar gives absolute zero at $\theta_0 = -272.4 \pm 2.3$ °C. It agrees with \qty{-273.15}{°C} within a third of its uncertainty, and its uncertainty is smaller than the \qty{3.8}{K} of the two readings of @ex:tem-jar-zero.

*What the lab shows.* A jar, a pressure sensor of three dollars and a probe find a temperature 273 kelvins below melting ice, to within one percent. The straight line of the ideal gas carries the readings across that gap. More readings narrow the band of @fig:tem-jar-extrapolate a little, but the gain comes mostly from the precision of each reading: the end points fix the slope, as @exr:tem-lab-two-point shows. The jar is a gas thermometer like that of @sec:tem-gas-thermometer, with its errors: the vapour is a gas that does not stay a gas, and the bulb changes its volume. A better probe, checked at a second fixed point, is the next step (@exr:tem-lab-probe).
