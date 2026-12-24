---
title: Phase equilibria
---

::: figure fig:phs-opening {fig=t1-12-opening width=1}
A pot of water on five fires, at five heights. Each pot boils at the temperature where the vapour of water pushes as hard as the air of that place. In Hanoi, at \qty{10}{m}, the water boils at \qty{99.9}{°C}, in Đà Lạt at \qty{95.0}{°C}, and on Fansipan at \qty{89.5}{°C}. In La Paz it boils at \qty{87.8}{°C}, and on the top of Everest at \qty{70.2}{°C}. The pressures are those of the standard atmosphere [@ussa1976], and the boiling points come from the NIST data [@lemmon2026].
:::

On the top of Everest a climber melts snow on a small stove and brings it to the boil. It boils at about \qty{70}{°C}. That is hot enough for tea, though the tea is weak, and far too cool for pasta, which stays hard after half an hour. In a pressure cooker at home the same water boils at about \qty{120}{°C}, and beans soften in a quarter of the time. Why does the boiling point fall with the pressure, and by how much?

Chapter 7 of B1 answered the second half. It took the slope of the curve of the vapour pressure from the Clausius-Clapeyron equation and found the boiling point at each place of @fig:phs-opening. It stated that equation without a derivation and said that the derivation belongs to T1. This chapter gives it, and the reason behind it is wider than boiling. Two forms of one substance can meet, as water and steam, or ice and water, or dry ice and its gas. Each form has a Gibbs energy for each mole. Matter goes from the form where it is higher to the form where it is lower. The two forms can live side by side only where the two are equal.

That one condition draws a map. For each substance, a plane of temperature and pressure splits into regions of solid, liquid and gas, with lines between them. The lines meet at one point and one of them stops at another. The slope of each line follows from the same condition, and it takes three lines of algebra. On the line between water and steam the slope gives the boiling point on a mountain. On the line between ice and water it says that ice melts when it is squeezed, though only a little.

The chapter starts with the maps of water and of carbon dioxide. It then turns the condition of equal Gibbs energy into a rule and derives the slope of each line from it. That slope is tested on the NIST data for water, from the melting point to near the end of the line. It is then integrated to find the boiling point on Everest to a few tenths of a kelvin. The line between ice and water follows, with the skater, the glacier and the wire that cuts ice. Last, a lab makes hot water boil in a syringe and measures the curve of the vapour pressure. The chapter uses the latent heat of @sec:cal-latent-heat, the entropy of melting of @sec:ent-changes and the Gibbs energy of @sec:fre-gibbs.

## Goals

After this chapter you can:

- read a phase diagram, find its triple point and its critical point, and say which phase is stable at a given state;
- explain why a cylinder of liquid carbon dioxide keeps its pressure until it is nearly empty;
- define the chemical potential of a pure substance and use it to say which way matter goes between two phases;
- derive the Clausius-Clapeyron equation from the equality of the chemical potentials, and test it on the data of water;
- integrate it with a latent heat that changes with the temperature, and find the boiling point at any pressure.
- find how much pressure lowers the melting point of ice, and judge whether pressure explains the skate, the glacier and the wire;
- measure the vapour pressure of water with a syringe and a pressure sensor, and find the latent heat from the readings.

## Are you ready?

Try these questions first. If an answer is wrong, read @sec:cal-latent-heat, @sec:ent-changes or @sec:fre-gibbs again.

::: check chk:phs-ready
1. How much heat boils away \qty{0.20}{kg} of water at \qty{100}{°C}, with $L_\mathrm{v} = \qty{2256}{kJ/kg}$?
2. Find the change of the entropy of that water as it boils.
3. Write the Gibbs energy $G$ in terms of $H$, $T$ and $S$, and its change $\mathrm{d}G$ in terms of $\mathrm{d}T$ and $\mathrm{d}p$.
4. A process runs at a fixed temperature and a fixed pressure. What does the sign of $\Delta G$ tell you about it?
5. One mole of an ideal gas is squeezed at a fixed temperature from the pressure $p_1$ to $p_2$. Show that its Gibbs energy grows by $RT\ln(p_2/p_1)$.
:::

## Predict

Before you read on, look at @fig:phs-predict. A machine for soda water at home makes the water fizzy from a small steel cylinder of carbon dioxide. The cylinder sits in a kitchen at \qty{20}{°C}, and a gauge shows its pressure. Each bottle of soda takes some gas out of it. How does the reading of the gauge change from the first bottle to the last? Sketch the pressure against the number of bottles, and give a reason. @sec:phs-phases gives the answer.

::: figure fig:phs-predict {fig=t1-12-predict width=0.7}
A steel cylinder of carbon dioxide for a soda machine at home, with a pressure gauge on its valve, in a kitchen at \qty{20}{°C}. Beside it stand a full bottle and an empty one.
:::
