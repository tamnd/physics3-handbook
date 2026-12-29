---
title: Problems
---

Give each answer with its unit and with the number of significant figures that the data allow. Take $g = \const{g}$, the density of fresh water as \qty{1000}{kg/m^3} and the air pressure as \qty{101}{kPa}. Treat water as a liquid that does not compress. Leave out friction in a fluid and the drag of the air unless the problem gives them.

## Pressure

::: exercise exr:flu-heel (A heel and an elephant) {level=1 kind=computation}
A person of \qty{55}{kg} stands for a moment on the heel of one shoe, which has an area of \qty{1.5}{cm^2}. An elephant of \qty{5000}{kg} stands on its four feet, and each foot has an area of \qty{0.12}{m^2}. (a) Find the pressure under the heel and the pressure under the feet of the elephant. (b) Compare the two pressures with each other, and compare the second one with the air pressure. Say which of the two is more likely to dent a soft wooden floor, and give the reason.
:::

::: exercise exr:flu-tower (A water tower) {level=2 kind=context}
The surface of the water in a water tower stands \qty{25}{m} above a tap on the ground floor of a house. A second tap is \qty{9.0}{m} higher, on an upper floor, and both taps are closed, so the water in the pipes is at rest. (a) Find the pressure at the tap on the ground floor, both above the air pressure and in total. (b) Find the same two pressures at the upper tap, and the difference between the two taps. (c) A washing machine needs at least \qty{150}{kPa} above the air pressure at its tap. Find how high the water surface must stand above that tap to give this pressure.
:::

## Floating and weighing

::: exercise exr:flu-iceberg (An iceberg) {level=2 kind=context}
Ice has a density $\rho_\text{ice} = \qty{917}{kg/m^3}$, and sea water has a density $\rho_\text{sea} = \qty{1025}{kg/m^3}$ [@urone2022, Section 11.2]. An iceberg floats in the sea with part of its volume above the water line, @fig:flu-exr-iceberg. (a) Show that the part of its volume under the surface is $\rho_\text{ice}/\rho_\text{sea}$, and find the value of this part. (b) An iceberg has a volume of \qty{2.0e4}{m^3}. Find its mass and its weight, and the volumes of the ice under the surface and above it. (c) A block of the same ice floats in fresh water. Find the part of its volume under the surface, and say whether it floats higher or lower than in the sea.
:::

::: figure fig:flu-exr-iceberg {fig=s15-13-exr-iceberg width=0.7}
An iceberg in sea water, seen in cut, with the densities of the ice and of the water. Look at how much of the ice stands above the water line.
:::

::: exercise exr:flu-statue (Is the statue gold?) {level=2 kind=data}
A seller says that a small statue is made of pure gold, and you test it with a spring scale that reads to \qty{0.01}{N}. The scale reads \qty{4.83}{N} in air and \qty{4.58}{N} when the statue hangs fully under fresh water. (a) Find the buoyant force on the statue, its density and its volume. (b) The drop in the reading may be off by \qty{0.01}{N}. Take the buoyant force as \qty{0.26}{N} and then as \qty{0.24}{N}, and find the range of the density. (c) Gold has a density of \qty{19320}{kg/m^3}, and copper has \qty{8800}{kg/m^3} [@urone2022, Section 11.2]. Find the reading under water for a statue of copper with the same weight. Say whether the readings support the claim of the seller, and how far.
:::

## Flow

::: exercise exr:flu-nozzle (A hose with a nozzle) {level=1 kind=computation}
A garden hose has an inner diameter of \qty{1.6}{cm}, and water flows in it at \qty{1.2}{m/s}. The nozzle at its end has an opening \qty{0.50}{cm} across. (a) Find the volume flow rate in cubic metres each second and in litres each minute. (b) Find the speed of the water as it leaves the nozzle. (c) Find the time that the hose takes to fill a watering can of \qty{8.0}{L}.
:::

::: exercise exr:flu-stream (The stream from a tap) {level=2 kind=computation}
A tap lets out a steady stream of water that is \qty{1.2}{cm} across and moves at \qty{0.40}{m/s}. (a) Find the volume flow rate in cubic metres each second and in litres each minute. (b) Find the speed of the water and the width of the stream at \qty{5.0}{cm} and at \qty{20}{cm} below the tap. (c) Find how much the stream narrows in the first \qty{5.0}{cm} of the fall and in the next \qty{15}{cm}, and explain the difference.
:::

## Bernoulli's equation

::: exercise exr:flu-artery (A narrow artery) {level=2 kind=context}
Blood has a density of \qty{1050}{kg/m^3} [@urone2022, Section 11.2]. It flows at \qty{0.30}{m/s} in an artery with an inner diameter of \qty{4.0}{mm}. A fatty deposit narrows a short length of the artery to \qty{2.0}{mm} across. Treat the artery as level and the blood as a liquid with no friction. (a) Find the speed of the blood in the narrow part, and how much lower the pressure is there. (b) Real blood has some friction, or viscosity. Name the condition of Bernoulli's equation that it breaks. Say whether the real drop in pressure is larger or smaller than your answer to (a).
:::

::: exercise exr:flu-best-hole (Where to drill the hole) {level=3 kind=derivation}
A wide tank stands on the floor and holds water \qty{1.00}{m} deep, @fig:flu-exr-best-hole. Three small holes in its side are \qty{0.25}{m}, \qty{0.50}{m} and \qty{0.75}{m} above the floor. A hole at the height $H$ above the floor is at the depth $h$ below the surface of the water. Its jet leaves level and reaches the floor at the horizontal distance $R = 2\sqrt{hH}$ from the hole, as in @ex:flu-jet. Take the level of the water as fixed while the jets run. (a) Find $R$ for each hole, and check $R$ for the middle hole with the speed of its jet and its time of fall. (b) Let the water stand at the height $D$ above the floor, so that $h + H = D$. Show that $4hH = D^2 - (h - H)^2$. Use this to find the height of the hole whose jet goes furthest, and the range of that jet. (c) Show that two holes at the heights $H$ and $D - H$ throw their jets equally far.
:::

::: figure fig:flu-exr-best-hole {fig=s15-13-exr-best-hole width=0.6}
A wide tank on the floor with water \qty{1.00}{m} deep and three small holes in its side, drawn to scale. Look at the depth of each hole below the surface and at its height above the floor.
:::

## The lab

::: exercise exr:flu-lab-ratio (One more hole) {level=1 kind=computation}
In a bottle like that of @sec:flu-bottle-lab, a hole lies \qty{15}{cm} below the water mark and \qty{20}{cm} above the tray. (a) Find the speed of its jet and the time of fall to the tray. (b) Find the range from theory, and check it as the product of the speed and the time. (c) Three runs land \qty{33.0}{cm}, \qty{33.6}{cm} and \qty{33.2}{cm} from the wall. Find the mean range and its ratio to the range from theory.
:::

::: exercise exr:flu-lab-level (How fast the level falls) {level=2 kind=computation}
A bottle \qty{10.0}{cm} across has a round hole \qty{4.0}{mm} across in its side, and its cap is off. The hole is \qty{20}{cm} below the water level and \qty{12}{cm} above the tray. (a) Find the speed of the jet and the volume flow rate, in cubic metres each second and in litres each minute. (b) Find how fast the level falls at the start. At that rate, find the time for a fall of \qty{2.0}{cm}. (c) Find the range from theory at the start and after the fall of \qty{2.0}{cm}. (d) A learner takes $h$ at the start of a run but reads $R$ at its end. Find the ratio of $R$ to $2\sqrt{hH}$ that the learner gets for a jet with no loss. Say what the learner wrongly concludes.
:::

::: exercise exr:flu-lab-tall (A taller bottle) {level=2 kind=data}
A second group repeats the lab of @sec:flu-bottle-lab with a bottle of \qty{2}{L} on a box \qty{8}{cm} high. Its three holes are \qty{5}{cm}, \qty{13}{cm} and \qty{21}{cm} above the bottom of the bottle, and the mark is at \qty{28}{cm}. @tbl:flu-exr-tall gives the ranges. They are simulated readings, made with the same kind of model as @tbl:flu-lab-readings. (a) Find $h$ and $H$ for each hole. (b) Find the range from theory and the mean range for each hole. (c) Find the ratio of the two for each hole. (d) Each reading of $R$ may be off by \qty{0.5}{cm}, and each reading of $h$ and $H$ by \qty{0.3}{cm}. Estimate the error of each ratio, and state what the group can claim.

| Hole | $R$ in three runs (cm) |
| --- | --- |
| bottom | 33.6, 33.2, 32.9 |
| middle | 34.0, 33.8, 34.6 |
| top | 27.1, 26.8, 27.1 |

: The ranges of the three jets of the taller bottle. Simulated readings. {#tbl:flu-exr-tall}
:::

::: exercise exr:flu-lab-tilt (A hole drilled at a slant) {level=3 kind=derivation}
A hole drilled at a slant gives a jet that leaves at a small angle $\theta$ above the horizontal, at the speed $v = \sqrt{2gh}$. The hole is at the height $H$ above the tray. Take $\theta$ in radians, so small that $\cos\theta \approx 1$ and $\sin\theta \approx \theta$. (a) Show that the jet falls to the tray in the time $t \approx t_0 + v\theta/g$, where $t_0 = \sqrt{2H/g}$ is the time for a level jet. (b) Show that the range is $R \approx 2\sqrt{hH}\,(1 + \theta\sqrt{h/H})$. (c) Find the share by which a slant of \qty{2}{°} up lengthens each jet of @sec:flu-bottle-lab. For the bottom hole, compare the result with the exact range of \qty{35.1}{cm}. (d) Say which hole needs the most care when you drill it.
:::

## Misconceptions

::: exercise exr:flu-mis-hose (The jet that stings) {level=2 kind=context}
A jet from a nozzle stings the hand. A learner concludes that its water has a higher pressure than the water in the hose. A garden hose \qty{2.0}{cm} across carries water at \qty{0.90}{m/s} to a level nozzle \qty{0.70}{cm} across. (a) Find the speed of the jet and the flow rate in litres each minute. (b) The jet moves in the open air, so its pressure is \qty{101}{kPa}. Use Bernoulli's equation to find the pressure in the hose. (c) The jet hits a hand and stops at the middle of the patch it hits. Find the pressure there. (d) Say what the learner gets right and what the learner gets wrong.
:::

::: exercise exr:flu-mis-flask (A can and a flask) {level=2 kind=context}
A can with straight sides holds more water than a flask that narrows to the top. A learner concludes that the can presses harder on its bottom. Both have a flat bottom of \qty{0.020}{m^2} and hold water \qty{18}{cm} deep. The can holds \qty{3.6}{L}, and the flask holds \qty{1.8}{L}. (a) Find the pressure of the water at each bottom, above the air pressure. (b) Find the force of the water on each bottom and the weight of the water in each vessel. (c) The water in the flask weighs less than the force on its bottom. Explain where the rest of the force comes from. (d) A small hole opens in the side of each vessel, \qty{18}{cm} below the surface. Find the speed of each jet.
:::
