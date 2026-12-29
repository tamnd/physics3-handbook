---
title: Pressure
---

Press a drawing pin into a board with your thumb. The point slides into the wood, but the head does not hurt your thumb. The pin is light and at rest, so your thumb and the board push on it with forces of the same size. At the point this force acts on a tiny area, while at the head it spreads over a wide one. Why does the area matter so much?

## Force on an area

A force that pushes at right angles on a surface spreads over its area. The **pressure** is the size of this force divided by the area [@urone2022, Section 11.3]:
$$ p = \frac{F}{A} . $$ {#eq:flu-pressure}
Here $F$ is the force at right angles to the surface, like the normal force of @sec:wgt-normal. The area that it acts on is $A$. The unit of pressure is the **pascal**, Pa, and one pascal is one newton on each square metre: $\qty{1}{Pa} = \qty{1}{N/m^2}$. You met the same unit for stress in @sec:spr-materials. A pascal is a small pressure: a sheet of office paper of \qty{80}{g/m^2} presses on a table with only about \qty{0.8}{Pa}.

A person of \qty{60}{kg} stands in soft snow, @fig:flu-snow. By @eq:wgt-weight, their weight is $\qty{60}{kg} \times \const{g} = \qty{589}{N}$. In boots, the two soles have an area of about \qty{0.040}{m^2} in all, so the pressure on the snow is
$$ p = \frac{\qty{589}{N}}{\qty{0.040}{m^2}} = \qty{14.7}{kPa} . $$
Snow shoes have ten times the area, about \qty{0.40}{m^2} for the pair. The same weight then gives a tenth of the pressure, \qty{1.5}{kPa}, and the person sinks much less. Wide tyres help a tractor on soft ground in the same way, because they spread its weight over a larger area.

::: figure fig:flu-snow {fig=s15-13-snow width=0.7}
The same person stands in snow in boots and on snow shoes. Look at how far the feet sink in each case, and at the area that carries the weight.
:::

## The pressure of the air

The air around us presses too, and at sea level its pressure is about \qty{101}{kPa} [@urone2022, Section 11.4]. As in @sec:wgt-lift-lab, each square metre of the ground carries the weight of the air above it. That weight is about \qty{101}{kN}, as large as the weight of about \qty{10000}{kg}. How can we stand this load?

A fluid is a liquid or a gas, anything that flows. In a fluid at rest, the pressure at a point pushes equally in every direction [@ling2016, Section 14.1]. The force from a pressure always acts at right angles to the surface that it pushes on [@urone2022, Section 11.3]. So the air pushes up under your hand as hard as it pushes down on top of it. The fluids inside your body push outward with about the same pressure, so the pushes balance and you do not feel them.

## Pressure in a liquid

How does the pressure change as you go down under water? Picture a column of the water in a tank, @fig:flu-column. Its top is at the surface, and its bottom is at a depth $h$ below the surface. Its cross section has the area $A$. The density of a material is its mass for each unit of volume, $\rho = m/V$, in $\mathrm{kg/m^3}$. Fresh water has a density of \qty{1000}{kg/m^3} [@urone2022, Section 11.2].

::: figure fig:flu-column {fig=s15-13-column width=0.5}
A column of the water in a tank, from the surface down to the depth $h$. Look at the three forces along the vertical, and at the side pushes that cancel.
:::

The column has the volume $Ah$, so its mass is $\rho A h$ and its weight is $\rho A h g$. The air pushes down on its top with the force $p_0 A$, where $p_0$ is the air pressure at the surface. The water below pushes up on its bottom with $pA$, where $p$ is the pressure at the depth $h$. The pushes on the sides cancel. The column is at rest, so the up force equals the two down forces (@sec:inr-equilibrium):
$$ pA = p_0 A + \rho A h g . $$
Divide both sides by $A$ to find the **pressure in a liquid** at the depth $h$:
$$ p = p_0 + \rho g h . $$ {#eq:flu-depth}

This holds for a liquid at rest with one density throughout, where $h$ is the depth below the surface. The area $A$ has dropped out, so the pressure depends only on the depth, not on the shape or the width of the vessel [@ling2016, Section 14.1]. The term $\rho g h$ is the extra pressure from the water above, and many pressure gauges show this extra part only.

## A diver and a dam

::: example ex:flu-depth (A diver at 10 m)
A diver swims \qty{10.0}{m} below the surface of a lake of fresh water. Find the pressure on the diver, and compare it with the air pressure at the surface.

Inputs: $h = \qty{10.0}{m}$, the depth below the surface; $\rho = \qty{1000}{kg/m^3}$; $p_0 = \qty{101}{kPa}$; $g = \const{g}$.

Estimate: with $g \approx \qty{10}{m/s^2}$, the water adds about $1000 \times 10 \times 10 = 100000$ pascals, or \qty{100}{kPa}. So $p$ is about \qty{200}{kPa}.

*The water.* The extra pressure from the water is
$$ \rho g h = \qty{1000}{kg/m^3} \times \const{g} \times \qty{10.0}{m} = \qty{98100}{Pa} = \qty{98.1}{kPa} . $$

*The total.* By @eq:flu-depth, add the air pressure:
$$ p = \qty{101}{kPa} + \qty{98.1}{kPa} = \qty{199.1}{kPa} \approx \qty{199}{kPa} . $$

Units: $\mathrm{kg/m^3} \times \mathrm{m/s^2} \times \mathrm{m} = \mathrm{(kg\,m/s^2)/m^2} = \mathrm{N/m^2} = \mathrm{Pa}$.

Check: at $h = 0$ the formula gives $p_0$, the pressure at the surface. At \qty{10.0}{m}, $p$ is about twice $p_0$. So each \qty{10}{m} of water adds about as much pressure as the whole air above.
:::

At \qty{20}{m}, the same steps give \qty{297}{kPa}, about three times $p_0$, @fig:flu-diver. A diver feels the change first in the ears. The water pushes the eardrum inward, while the air behind it is still at the pressure of the surface. Divers push air from the throat into the space behind the eardrum, and the pushes on it balance again.

::: figure fig:flu-diver {fig=s15-13-diver width=0.9}
(a) The pressure in a lake at three depths, with a diver at two of them. (b) A dam that holds back the water of a lake. Look at how the push of the water on the dam grows from the surface to the bottom.
:::

Why is a dam thicker at the bottom than at the top? The pressure on its wall grows with the depth, so the push on each square metre is largest at the bottom. The wall must therefore be strongest, and thickest, at the bottom [@urone2022, Section 11.4]. The air pushes on both sides of the dam, so only the part $\rho g h$ counts.

::: check chk:flu-pressure
1. Your thumb pushes on the head of a drawing pin with \qty{20}{N}. The head has an area of \qty{1.0e-4}{m^2}, and the point an area of \qty{1.0e-7}{m^2}. Find the pressure on your thumb and the pressure under the point.
2. A swimming pool of fresh water has a depth of \qty{2.0}{m}. Find the extra pressure from the water at the bottom, and the total pressure there.
3. At what depth in fresh water is the pressure three times the air pressure at the surface?
4. A narrow tube and a wide tank both hold fresh water to a depth of \qty{0.50}{m}. Compare the pressures at their bottoms, and give your reason.
:::
