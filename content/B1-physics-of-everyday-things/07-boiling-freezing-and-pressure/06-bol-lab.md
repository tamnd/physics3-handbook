---
title: "Lab: boiling and freezing at home"
---

Most kitchens hold the tools for this chapter. A phone has a barometer, a digital probe thermometer costs little, and the stove, the salt and the ice are already there. In the first part of this lab you boil water and read the pressure of the air at the same moment. Then you compare the pair with the saturation curve of @sec:bol-boiling-point. In the second part you freeze salt water of known strength and test @eq:bol-freezing. Both parts check a curve from the data against your own pot.

::: lab lab:bol-boil-freeze (Boiling and freezing) {kind=home kit=kitchen}
*Goal.* Measure the boiling point of water together with the pressure of the air, and find $L_\mathrm{v}$ from readings taken at several pressures. Then measure the freezing point of salt water at four strengths, and of ice with salt.

*Kit.* A digital probe thermometer that reads to $\qty{0.1}{°C}$, with a metal probe on a cable. A small pot with a lid, a stove and a phone with a barometer and the app phyphox [@staacks2018]. Crushed ice, a bag of table salt, a kitchen scale that reads grams and four small metal cups. A large bowl, a spoon and a notebook.

::: safety
Work with an adult in the kitchen. Boiling water and steam burn, so keep the handle of the pot turned in and your hand out of the steam. Keep the cable of the thermometer away from the hot plate. A mix of ice and salt reaches $\qty{-20}{°C}$, cold enough to hurt the skin, so touch it only with gloves or a spoon.
:::

*Method, part 1.* @fig:bol-lab-boil shows the readings you will compare.

1. Check the thermometer first. Fill a cup with crushed ice and a little cold water, stir for a minute and read it. It should show $\qty{0.0}{°C}$; if not, note the offset and correct every later reading by it.
2. Put $\qty{0.5}{L}$ of water in the pot and bring it to a steady, rolling boil.
3. Hold the probe in the middle of the water, away from the bottom and the walls of the pot.
4. When the reading stays still for a minute, note it. Read the pressure on the phone at the same moment, with the phone beside the stove.
5. Repeat on other days, when the weather brings a different pressure. If you travel to a higher place, take the kit along.

*Method, part 2.* @fig:bol-lab-salt shows the readings you will compare.

1. Make four brines by mass: 10, 20, 30 and $\qty{40}{g}$ of salt, each topped up with water to $\qty{200}{g}$. These hold 5, 10, 15 and 20 percent salt. Stir until no grains are left.
2. Fill the bowl with crushed ice and stir in about a third of its mass of salt. This is your cold bath.
3. Set a cup with $\qty{50}{g}$ of one brine in the bath, put the probe in it and stir gently.
4. The reading falls, often below the freezing point, until the first crystals appear. Then it jumps up and stays flat for a while. Note the flat reading: this is the freezing point.
5. Repeat for each brine. Last, put the probe straight into the bath, add salt until some stays undissolved, stir, and note the lowest steady reading.

*Analysis, part 1.* For each pressure $p$, find the boiling point $T_\mathrm{b}$ in the data set `water-properties`, between two rows as in @ex:bol-fansipan-boiling, and the difference $T - T_\mathrm{b}$. @eq:bol-cc-boiling is not close enough here: on Fansipan it is $\qty{0.22}{K}$ off. Then plot $\ln p$ against $1/T$. By @eq:bol-cc the points lie on a line with the slope $-L_\mathrm{v}M/R$, so the slope gives $L_\mathrm{v}$.

*Analysis, part 2.* For each brine, find $b$ and the freezing point of the model, as in @ex:bol-brine. Compare both with your reading and with the data of @tbl:bol-brine.

*Sample readings, part 1.* The readings below are simulated, not measured. They imagine four days in Hanoi, two in Đà Lạt and two at the top of Fansipan, with an electric hot plate. Each pressure is a likely value for the place with a random error of $\qty{0.05}{kPa}$ added. Each temperature is the boiling point of the data at that value with an error of $\qty{0.15}{K}$ added, then rounded to $\qty{0.1}{°C}$. The last column is the boiling point of the data at the pressure read.

| Place | $p$, simulated (kPa) | $T$, simulated (°C) | $T_\mathrm{b}$, data (°C) | $T - T_\mathrm{b}$ (K) |
| --- | --- | --- | --- | --- |
| Hanoi | 100.66 | 99.9 | 99.79 | +0.11 |
| Hanoi | 100.95 | 99.9 | 99.87 | +0.03 |
| Hanoi | 101.51 | 100.1 | 100.03 | +0.07 |
| Hanoi | 101.88 | 100.0 | 100.13 | −0.13 |
| Đà Lạt | 84.31 | 94.7 | 94.90 | −0.20 |
| Đà Lạt | 84.94 | 94.9 | 95.11 | −0.21 |
| Fansipan | 68.55 | 89.2 | 89.38 | −0.18 |
| Fansipan | 69.20 | 89.8 | 89.63 | +0.17 |

The eight differences have the mean $\qty{-0.04}{K}$, with a standard deviation of $\qty{0.15}{K}$ and a standard error of $0.15/\sqrt 8 = \qty{0.05}{K}$. The mean lies within one standard error of zero, so the readings agree with the data. A straight line fitted to $\ln p$ against $1/T$ has the slope $s = \qty{-4956(68)}{K}$. With $M = \qty{0.018015}{kg/mol}$ this gives
$$ L_\mathrm{v} = -\frac{Rs}{M} = \qty{2287(31)}{kJ/kg} . $$
Over the same range the data give $L_\mathrm{v}$ from $\qty{2256}{kJ/kg}$ at $\qty{100}{°C}$ to $\qty{2284}{kJ/kg}$ at $\qty{89.5}{°C}$ [@lemmon2026]. The same fit on the data themselves, from $\qty{89.5}{°C}$ to $\qty{99.94}{°C}$, gives $\qty{2303}{kJ/kg}$. It lies above the table values because the vapour is not an ideal gas. The simulated value lies within one standard error of both.

::: figure fig:bol-lab-boil {fig=b1-07-lab-boil width=0.85}
The boiling point of water against the pressure of the air. The curve is from the data set `water-properties` [@lemmon2026]. The dots are eight simulated readings of a pot and a phone barometer, in Hanoi, Đà Lạt and on Fansipan. The readings are simulated, not measured.
:::

*Sample readings, part 2.* These readings are also simulated, not measured. Each comes from the data of @bodnar1993 with a random error of $\qty{0.2}{K}$ added, then rounded to $\qty{0.1}{°C}$.

| Salt by mass (%) | Reading, simulated (°C) | Data (°C) | Model (°C) |
| --- | --- | --- | --- |
| 5 | −2.8 | −3.03 | −3.34 |
| 10 | −7.0 | −6.61 | −7.06 |
| 15 | −10.9 | −11.03 | −11.22 |
| 20 | −16.8 | −16.71 | −15.89 |

The readings differ from the data by $\qty{0.23}{K}$, $\qty{0.39}{K}$, $\qty{0.13}{K}$ and $\qty{0.09}{K}$, about the size of the error put in. They differ from the model by up to $\qty{0.9}{K}$. The pattern is that of @tbl:bol-brine: warmer than the model in weak brine, colder in strong brine. The bath of ice with salt in excess is simulated at $\qty{-20.6}{°C}$, $\qty{0.6}{K}$ above the eutectic point. Heat leaking in from the room keeps a real bath a little warmer than $\qty{-21.2}{°C}$.

::: figure fig:bol-lab-salt {fig=b1-07-lab-salt width=0.85}
The freezing point of salt water against the salt by mass. The solid curve is a fit to measured data [@bodnar1993], and the dashed curve is the model of @eq:bol-freezing. The dots are four simulated readings of brines. The open circle is a simulated bath of ice with salt in excess, drawn at the eutectic make-up. The readings are simulated, not measured.
:::

*Model and limits.* The simulated readings cannot test the data, because they came from them. They show what a thermometer good to $\qty{0.15}{K}$ can resolve. It sees the drop of $\qty{10}{K}$ between Hanoi and Fansipan with ease. It even sees the change of about $\qty{0.3}{K}$ from a day of high pressure to a day of low. A real pot adds errors of its own. The water at the bottom is a little hotter than at the top. It carries the weight of the water above it, and it touches the hot metal. Tap water holds a little dissolved salt, which raises the boiling point. For the brines, the first crystals are pure ice, so the brine left behind grows stronger, and the flat part slowly sinks. Read it at once after the jump.

*Questions.* Does the thermometer read the same at the top and at the bottom of the pot? How much salt must you add to $\qty{0.5}{L}$ of water to raise its boiling point by the $\qty{0.15}{K}$ your thermometer can resolve? Why does the brine supercool below its freezing point before the crystals appear?
:::

The lab gives two numbers that the exercises use. The simulated pot gives $L_\mathrm{v} = \qty{2287(31)}{kJ/kg}$ from readings at three heights. The simulated brines freeze within a few tenths of a kelvin of the data, and the brine of 5 percent freezes at $\qty{-2.8}{°C}$. A pot, a phone and a freezer bag of ice are enough to see both ends of the liquid range of water move.
