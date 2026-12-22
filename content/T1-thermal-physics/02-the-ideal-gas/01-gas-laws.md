---
title: The gas laws
---

Close the outlet of a bicycle pump with your thumb and push the handle in. The further it goes, the harder the air pushes back. Leave a closed plastic bottle in the sun, and its sides grow tight. A gas fills any container that it is in, and it pushes on every wall. How hard it pushes depends on how much we squeeze it and how warm it is. Three laws, found between 1662 and 1802, say by how much, and this section joins them into one equation.

## Pressure

To say how hard a gas pushes, we need a number that does not depend on the size of the wall. A large wall feels more force than a small one, so we divide the force by the area. The gas pushes on each part of a wall along the normal to the wall. The **pressure** of the gas is that force on a small area of the wall, divided by the area:
$$ p = \frac{F}{A} . $$ {#eq:gas-pressure}
Its unit is the pascal, one newton on each square metre. That is a small unit. The air at sea level has a pressure of about \qty{101}{kPa}. Each square metre of the ground carries the weight of ten tonnes of air. A gas in equilibrium has the same pressure on every wall, in every direction and at every point, if its weight is small. Chapter 1 read the pressure from a gauge, but where does the force come from? @sec:gas-kinetic-pressure answers that.

A tyre gauge does not show this pressure. It reads the gauge pressure, which is the pressure of the gas less that of the air outside. A flat tyre still holds air at the pressure of the room, yet its gauge reads zero. To tell the two apart, the pressure itself is sometimes called the absolute pressure. In a formula of this book, $p$ is always the absolute pressure.

## Boyle's law

How does the pressure change when we squeeze a gas? In 1662 Robert Boyle answered with a glass tube bent into a J (@fig:gas-boyle-tube) [@boyle1662]. Mercury in the bend trapped air in the closed short leg. He poured more mercury into the open long leg, a little at a time. The mercury rose in the short leg too and squeezed the air into a shorter length. At each step he read the length of the air and the difference $h$ between the two levels of mercury. The trapped air then carried the pressure of the atmosphere, 29 1/8 inches of mercury on that day, plus the column $h$.

::: figure fig:gas-boyle-tube {fig=t1-02-boyle-tube width=0.7}
Boyle's J-tube, not to scale. Air is trapped in the closed short leg. Mercury poured into the long leg squeezes it. The pressure on the trapped air is that of the atmosphere plus the column of height $h$; the length of the air gives its volume.
:::

The tube had the same bore along its length, so the length of the air measured its volume. Boyle read 25 steps, from 48 quarter inches down to 12. Here is a part of his table, with the pressure in inches of mercury:

| Length of the air (quarter inches) | Pressure (inches of mercury) | Length times pressure |
| --- | --- | --- |
| 48 | 29.13 | 1398 |
| 40 | 35.31 | 1413 |
| 32 | 44.19 | 1414 |
| 24 | 58.81 | 1412 |
| 16 | 87.88 | 1406 |
| 12 | 117.56 | 1411 |

Look at the last column. Halve the volume of the air, and its pressure doubles, so their product stays the same. It stays within 1 % while the pressure grows fourfold. @fig:gas-boyle-data plots all 25 readings. Against the volume, the pressure falls along a curve. Against one over the volume, it lies on a straight line through the origin.

::: figure fig:gas-boyle-data {fig=t1-02-boyle-data width=1}
Boyle's readings of 1662 [@boyle1662]. (a) The pressure of the trapped air, in inches of mercury, against its length in quarter inches, which measures its volume: a hyperbola. (b) The same pressure against one over the length. The points lie close to the straight line through the origin with the slope 1407, the best fit.
:::

::: definition def:gas-boyle (Boyle's law)
**Boyle's law**: for a fixed amount of gas at a fixed temperature, the pressure is inversely proportional to the volume,
$$ pV = \text{constant} . $$ {#eq:gas-boyle}
:::

Boyle did not control the temperature. But his room changed little during the readings, and the air in the thin tube kept the temperature of the room. The law holds for any gas at low pressure. At high pressure it fails, by an amount that depends on the gas, and @sec:gas-mixtures shows how much.

## Isotherms

Boyle's law is easiest to see in a picture. A fixed amount of gas has a state set by two numbers, for instance its pressure and its volume. So each state is a point on a plot of the pressure against the volume, the $p$-$V$ diagram. The states at one temperature form an isotherm, the term of @sec:tem-zeroth-law. By Boyle's law, each isotherm of a gas is a hyperbola $p = \text{constant}/V$ (@fig:gas-isotherms). A warmer gas has a larger product $pV$, so its isotherm lies higher and further out.

::: figure fig:gas-isotherms {fig=t1-02-isotherms width=0.8 interactive=gas-isotherms}
Three isotherms of one mole of a gas at low pressure on the $p$-$V$ diagram, at 200, 300 and \qty{400}{K}. Each is a hyperbola. The point marks a state at \qty{300}{K}, \qty{100}{kPa} and \qty{24.9}{L}; squeezing it slowly at that temperature moves it along its isotherm.
:::

## Charles's law

Boyle held the temperature fixed. What happens if we hold the pressure fixed instead, and warm the gas? It expands, and by a surprising rule. Jacques Charles found around 1787 that several gases expand by the same fraction for the same warming, but he never published it. In 1802 Joseph Louis Gay-Lussac measured it with care [@gaylussac1802]. From melting ice to boiling water, air, oxygen, nitrogen, hydrogen and carbon dioxide all grew by 100/266.66 of their volume. The volume grew in equal steps with the temperature of a mercury thermometer. The modern value is 100/273.15.

So the volume of a gas at fixed pressure, plotted against the Celsius temperature, is a straight line. Follow it down to zero volume. For every amount of gas and every pressure, the line gets there at \qty{-273.15}{°C} (@fig:gas-charles). This is the zero of the kelvin scale, which Chapter 1 found from the pressure of a gas at fixed volume. Two different experiments point to one zero. On the kelvin scale, both lines pass through the origin.

::: figure fig:gas-charles {fig=t1-02-charles width=1}
(a) The volume of three amounts of a gas at a fixed pressure against the Celsius temperature. The lines go down to zero volume at \qty{-273.15}{°C}; a real gas condenses before it gets there. (b) The law of Chapter 1: the pressure of a gas at a fixed volume against the kelvin temperature, for three fillings. The lines pass through the origin.
:::

::: definition def:gas-charles (Charles's law)
**Charles's law**: for a fixed amount of gas at a fixed pressure, the volume is proportional to the thermodynamic temperature,
$$ \frac{V}{T} = \text{constant} . $$ {#eq:gas-charles}
:::

The law of the pressure at fixed volume, $p/T = \text{constant}$, is often called Gay-Lussac's law, though Guillaume Amontons found its first form around 1700. @sec:tem-absolute-zero used it to find absolute zero.

## The equation of state

Each law holds one of the three quantities fixed, so the three laws are three slices of one law. To find that law, take a fixed amount of gas from the state $(p_1, V_1, T_1)$ to $(p_2, V_2, T_2)$ in two steps. First change its volume at the temperature $T_1$ to $V'$, so that the pressure becomes $p_2$. By Boyle's law, $p_1 V_1 = p_2 V'$. Then warm it at the pressure $p_2$ to $T_2$. By Charles's law, $V'/T_1 = V_2/T_2$. Eliminate $V'$:
$$ \frac{p_1 V_1}{T_1} = \frac{p_2 V_2}{T_2} . $$ {#eq:gas-combined}
So for a fixed amount of gas at low pressure, $pV/T$ is a constant. A relation like this, between the pressure, the volume and the temperature of a body, is its **equation of state**. Given two of the three, it fixes the third. This is why a state of the gas is a point of the $p$-$V$ diagram. But what is the constant? @sec:gas-ideal-law finds it for a given amount of gas.

::: example ex:gas-bubble (A bubble from a diver)
A diver at a depth of \qty{20}{m} in a lake breathes out a bubble of \qty{1.0}{cm^3}. The water is at \qty{10}{°C} at that depth and at \qty{20}{°C} at the surface. The air above the lake is at \qty{101.3}{kPa}. Find the volume of the bubble at the surface, if it keeps the temperature of the water around it.

*The pressures.* At the depth the pressure is that of the air plus that of the water above, $\rho g h = 1000 \times 9.81 \times 20 = \qty{196.2}{kPa}$, so $p_1 = \qty{297.5}{kPa}$. At the surface $p_2 = \qty{101.3}{kPa}$. The temperatures are $T_1 = \qty{283.15}{K}$ and $T_2 = \qty{293.15}{K}$.

*Solve.* By @eq:gas-combined,
$$ V_2 = V_1 \frac{p_1}{p_2} \frac{T_2}{T_1} = \qty{1.0}{cm^3} \times \frac{297.5}{101.3} \times \frac{293.15}{283.15} = \qty{3.04}{cm^3} . $$
*Check.* The pressure falls by a factor of 2.94, and the volume grows by about that factor, with 3.5 % more from the warming. A diver who rises holding a breath has the same problem inside the lungs. This is why divers are taught to breathe out on the way up.
:::

::: check chk:gas-laws
1. A gauge reads \qty{150}{kPa} on a gas in a room where the air is at \qty{100}{kPa}. What is the pressure of the gas?
2. A syringe holds \qty{60}{mL} of air at \qty{100}{kPa}. Its outlet is closed and the piston is pushed in slowly to \qty{20}{mL}. Find the pressure.
3. A balloon of \qty{2.0}{L} at \qty{27}{°C} is put in a freezer at \qty{-23}{°C}. Find its volume, if its pressure does not change.
4. Boyle read 70 11/16 inches of mercury at the length of 20 quarter inches. Does this reading agree with his law within 1 %?
:::
