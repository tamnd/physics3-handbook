---
title: Exercises
---

## The gas laws

::: exercise exr:gas-predict-check {level=1 kind=computation}
Look at the answers that you wrote for @fig:gas-predict. (a) By how much did your reading at \qty{-5}{°C} differ from the \qty{183}{kPa} of @ex:gas-tyre? (b) Did you put the gauge reading at \qty{0}{°C} near zero? (c) At what Celsius temperature would the gauge of the tyre read zero, if the air stayed a gas and the volume stayed the same?
:::

::: exercise exr:gas-warm-syringe {level=1 kind=computation}
A syringe with a free piston holds \qty{30.0}{mL} of air at \qty{20}{°C}. Its outlet is closed, and it goes into a pot of water at \qty{80}{°C}. The air keeps the pressure of the room. (a) Find the volume of the air when it has the temperature of the water. (b) By what fraction did the volume grow, and by what fraction did the Celsius temperature grow?
:::

::: exercise exr:gas-syringe-data {level=3 kind=computation}
A student joins the outlet of a syringe to a pressure sensor by a short tube. At \qty{22}{°C}, she pushes the piston in slowly from \qty{60}{mL} to \qty{20}{mL}. @fig:gas-exr-syringe shows the readings. (a) Compute $pV$ for each reading, with $V$ the reading of the scale of the syringe. Is the product constant? (b) The tube and the sensor hold a small volume $V_0$ of air that the scale does not show. Show that $1/p$ is then a straight line against $V$, and find $V_0$ from the readings. (c) Find the amount of air in the syringe and the tube.
:::

::: figure fig:gas-exr-syringe {fig=t1-02-exr-syringe width=0.8}
The pressure of the air in a closed syringe against the reading of its scale, for @exr:gas-syringe-data. The readings are \qty{101.2}{kPa} at \qty{60}{mL}, \qty{120.9}{kPa} at \qty{50}{mL}, \qty{149.5}{kPa} at \qty{40}{mL}, \qty{196.2}{kPa} at \qty{30}{mL} and \qty{285.2}{kPa} at \qty{20}{mL}. Simulated readings.
:::

::: exercise exr:gas-cycle {level=2 kind=computation}
A fixed amount of gas goes round the path of @fig:gas-exr-cycle. At A it has \qty{100}{kPa}, \qty{2.0}{L} and \qty{300}{K}. From A to B it is cooled at a fixed pressure to \qty{1.0}{L}. From B to C it is warmed at a fixed volume to \qty{200}{kPa}. From C it goes back to A along a curve. (a) Find the temperatures at B and at C. (b) Show that the curve from C to A can be an isotherm. (c) Find the amount of the gas.
:::

::: figure fig:gas-exr-cycle {fig=t1-02-exr-cycle width=0.8}
A path of a fixed amount of gas on the $p$-$V$ diagram, for @exr:gas-cycle. A is at \qty{100}{kPa} and \qty{2.0}{L}, B at \qty{100}{kPa} and \qty{1.0}{L}, and C at \qty{200}{kPa} and \qty{1.0}{L}. A curve leads from C back to A.
:::

## The ideal-gas law

::: exercise exr:gas-room {level=1 kind=computation}
A room is \qty{5.0}{m} long, \qty{4.0}{m} wide and \qty{2.5}{m} high. Its air is at \qty{20}{°C} and \qty{101.3}{kPa}. (a) Find the mass of the air in the room. (b) Find the number of molecules.
:::

::: exercise exr:gas-cylinder {level=2 kind=computation}
A steel cylinder of \qty{10}{L} holds oxygen at \qty{15}{MPa} and \qty{20}{°C}. (a) Treat the oxygen as an ideal gas, and find its amount and its mass, with $M = \qty{32.0}{g/mol}$. (b) What volume would the oxygen fill at \qty{101.3}{kPa} and \qty{20}{°C}? (c) Why are these answers less sure than those of @exr:gas-room?
:::

::: exercise exr:gas-molar-mass {level=2 kind=computation}
A flask of \qty{0.500}{L} is filled with a gas at \qty{20}{°C} and \qty{101.3}{kPa}. The gas has a mass of \qty{0.0831}{g}. (a) Find its molar mass. (b) Which gas is it? (c) Why is the method of this exercise poor for a gas near the point where it condenses?
:::

::: exercise exr:gas-units {level=1 kind=computation}
(a) Show that the product $pV$ has the unit of energy. (b) Find $pV$ for one mole of an ideal gas at \qty{300}{K}. (c) Chemists often give the pressure in standard atmospheres, \qty{101.325}{kPa}, and the volume in litres. Find $R$ in litres times atmospheres for each mole and each kelvin.
:::

## Pressure from molecules

::: exercise exr:gas-mean-squares {level=1 kind=computation}
Five molecules have the speeds 200, 400, 400, 600 and \qty{800}{m/s}. (a) Find their mean speed. (b) Find the square root of the mean of the squares of their speeds. (c) Which is larger? Is it always so?
:::

::: exercise exr:gas-hit-count {level=2 kind=estimation}
Estimate the number of molecules that hit each square centimetre of a wall in each second, in the air of a room. Take $2.5 \times 10^{25}$ molecules in a cubic metre, and say that half of them move towards the wall. Give each of these a component of the velocity across the wall of $\sqrt{\overline{v^2}/3}$, with $\sqrt{\overline{v^2}} = \qty{502}{m/s}$. Compare with the exact value of @sec:gas-kinetic-pressure, $2.9 \times 10^{23}$.
:::

::: exercise exr:gas-flat-gas {level=3 kind=derivation}
Atoms that sit on a flat surface can move along it freely, like a gas in two dimensions. Take $N$ such atoms of mass $m$ on a square of side $L$ with walls on its edges. (a) Find the mean force of one atom on one edge. (b) Find the force of all of them on each unit length of the edge. This is a pressure in two dimensions. Give it in terms of $N$, $m$, $L^2$ and $\overline{v^2}$.
:::

## Temperature and the speed of molecules

::: exercise exr:gas-rms-match {level=1 kind=computation}
At what temperature do the molecules of oxygen, $M = \qty{32.00}{g/mol}$, have the root-mean-square speed that the molecules of hydrogen, $M = \qty{2.016}{g/mol}$, have at \qty{300}{K}?
:::

::: exercise exr:gas-room-energy {level=2 kind=computation}
(a) The molecules of the air in the room of @exr:gas-room move from place to place. Find the kinetic energy of this motion for all of them, at \qty{101.3}{kPa}. (b) A heater warms the room from 15 to \qty{22}{°C}. Some air leaves through the gaps around the door, so the pressure stays the same. Does the energy of (a) change?
:::

::: exercise exr:gas-helium-escape {level=2 kind=computation}
(a) Find $v_\mathrm{rms}$ for atoms of helium, $M = \qty{4.003}{g/mol}$, at the top of the atmosphere, at \qty{1000}{K}. (b) Compare it with the escape speeds of the Earth, \qty{11.2}{km/s}, and of the Moon, \qty{2.4}{km/s}. (c) The Earth makes helium all the time, in the decay of uranium and thorium in its rocks. Yet the air holds only 5 parts in a million of it. Why?
:::

## Mixtures and real gases

::: exercise exr:gas-nitrox {level=1 kind=computation}
Divers often breathe nitrox, a mixture of 32 % oxygen and 68 % nitrogen by the number of molecules. Take the limit of the partial pressure of oxygen as \qty{140}{kPa}, and $\rho g = \qty{10.1}{kPa/m}$. (a) Find the greatest depth for nitrox. (b) Find it for air, with 20.95 % oxygen. (c) Nitrox has less nitrogen than air. What does a diver gain from that?
:::

::: exercise exr:gas-dew-point {level=2 kind=computation}
The air of a room at \qty{25}{°C} has a relative humidity of 60 %. The saturated vapour pressure of water is \qty{3.17}{kPa} at \qty{25}{°C}, and 1.71, 1.82, 1.94 and \qty{2.06}{kPa} at 15, 16, 17 and \qty{18}{°C}. (a) Find the partial pressure of the water vapour. (b) Find the dew point. (c) Does a glass of cold water at \qty{10}{°C} fog in this room?
:::

::: exercise exr:gas-co2-volume {level=2 kind=computation}
The second virial coefficient of carbon dioxide at \qty{0}{°C} is \qty{-149}{cm^3/mol} [@dymond1980]. (a) Find the volume of one mole of carbon dioxide at \qty{0}{°C} and \qty{500}{kPa} from the ideal-gas law, and with the correction $V = RT/p + B$. (b) Find $Z$. (c) By what fraction does a tank at this pressure hold more carbon dioxide than the ideal-gas law gives?
:::

## The syringe lab

::: exercise exr:gas-lab-two-readings {level=1 kind=data}
Find $V_\mathrm{d}$ from only the first and the last readings of the table of @lab:gas-syringe-count, with Boyle's law and the hidden volume. Compare with the fit of all six readings.
:::

::: exercise exr:gas-lab-bottle {level=2 kind=data}
This time the syringe of @lab:gas-syringe-count, at \qty{10}{mL} and \qty{100.80}{kPa}, is joined by a short tube to a closed jar with a pressure sensor. When the piston is pulled out to \qty{60}{mL}, the sensor reads \qty{91.80}{kPa}. (a) Find the volume of the jar and the tube. (b) Each pressure has a random error of \qty{0.02}{kPa}. Find the uncertainty of the volume. (c) Would a syringe of \qty{10}{mL} do as well?
:::

::: exercise exr:gas-lab-hand {level=3 kind=data}
At the reading of \qty{60}{mL} in @lab:gas-syringe-count, a student holds the barrel in her hand and warms the trapped air by \qty{2}{K}. (a) By how much does the pressure rise? (b) How large an error in reading the scale would change the pressure by as much? Compare it with the random error of \qty{0.15}{mL}.
:::
