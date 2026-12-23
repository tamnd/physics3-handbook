---
title: Problems
---

Give each answer with the number of significant figures of the data. A value marked as a model value is a round number for a model, not a measurement. Unless a problem gives other values, take $g = \qty{9.81}{m/s^2}$, $R = \qty{8.314}{J/(mol K)}$, $M = \qty{0.0290}{kg/mol}$ for air and $M = \qty{0.018015}{kg/mol}$ for water. For water take $c = \qty{4184}{J/(kg K)}$, $L_\mathrm{f} = \qty{334}{kJ/kg}$ and $L_\mathrm{v} = \qty{2256}{kJ/kg}$ at $\qty{100}{°C}$.

## The pressure of the air

::: exercise exr:bol-lift (Ears in a fast lift) {level=1 kind=computation}
A lift carries you $\qty{300}{m}$ up a tall tower in under a minute. (a) Take the density of the air as constant, $\qty{1.225}{kg/m^3}$, and use @eq:bol-hydrostatic to find the fall of the pressure. (b) What fraction of the pressure at the ground is this? (c) The eardrum has an area of about $\qty{0.65}{cm^2}$, a model value. Find the force on it before the air inside the ear has adjusted.
:::

::: exercise exr:bol-bag (The bag of crisps) {level=1 kind=computation}
A bag of crisps is sealed in Hanoi at $\qty{101.20}{kPa}$ and $\qty{30}{°C}$ with $\qty{0.80}{L}$ of air. It travels to Đà Lạt, where the standard atmosphere gives $\qty{84.56}{kPa}$. Take the bag as loose, so the air inside has the pressure outside. (a) Find the volume of the air at Đà Lạt at the same temperature. (b) The air at Đà Lạt is at $\qty{20}{°C}$. Find the volume now. (c) Which matters more for the bag, the height or the cooling?
:::

::: exercise exr:bol-scale-height (Scale heights) {level=2 kind=computation}
(a) Use @eq:bol-scale-height to find the scale height of the air over Hanoi in summer, at $\qty{303}{K}$, and over Siberia in winter, at $\qty{243}{K}$. (b) The air of Mars is mostly carbon dioxide, with $M = \qty{0.0440}{kg/mol}$, at about $\qty{210}{K}$, with $g = \qty{3.71}{m/s^2}$. Find its scale height. (c) Explain in words why a colder atmosphere has a smaller scale height.
:::

::: exercise exr:bol-trip (A phone on the road to Đà Lạt) {level=2 kind=data}
A student reads the barometer of a phone on a bus from the coast up to Đà Lạt. At seven points she notes the height from a map and the pressure. At the heights 0, 250, 500, 750, 1000, 1250 and $\qty{1500}{m}$ the phone reads 100.54, 97.59, 94.64, 91.89, 89.17, 86.50 and $\qty{83.85}{kPa}$. These readings are simulated, not measured: they come from the standard atmosphere on a day of low pressure, with a small noise added.

(a) Use @eq:bol-isothermal with the first and the last readings to find the scale height. (b) Do the same with the standard atmosphere, $\qty{101.325}{kPa}$ at $\qty{0}{m}$ and $\qty{84.56}{kPa}$ at $\qty{1500}{m}$. Why is the result less than $\qty{8435}{m}$? (c) @fig:bol-exr-trip compares the readings with the standard. By what fraction are the readings low, and what does this say about the weather of that day? (d) Could the phone have found the height of Đà Lạt from its last reading? Explain.
:::

::: figure fig:bol-exr-trip {fig=b1-07-exr-trip width=0.8}
Simulated readings of a phone barometer on the road to Đà Lạt (open dots) against the height from a map. The solid curve is the pressure of the U.S. Standard Atmosphere of 1976 [@ussa1976]. The readings are not measured: they are the standard pressure times 0.992, with a small noise added.
:::

## Melting, boiling, evaporation

::: exercise exr:bol-meter (The latent heat from an energy meter) {level=2 kind=data}
A kettle stands on a kitchen scale, and its plug goes through an energy meter. The water boils, and the lid is held open so that the kettle does not switch off. Over $\qty{300}{s}$ of boiling the meter counts $\qty{0.154}{kW.h}$, and the mass falls from $\qty{1.712}{kg}$ to $\qty{1.483}{kg}$. These readings are simulated. (a) Find the energy in joules and the mass that boiled away. (b) Find $L_\mathrm{v}$ from these readings, and compare it with $\qty{2256}{kJ/kg}$. (c) If the true value is $\qty{2256}{kJ/kg}$, find the mean power that the kettle loses to the room while it boils. (d) Why does the method need the water to boil all the time, and not only to be hot?
:::

::: exercise exr:bol-iced-tea (Ice in a glass of tea) {level=1 kind=computation}
A glass holds $\qty{0.30}{kg}$ of tea at $\qty{30}{°C}$. Take the tea as water, and leave out the glass and the room. (a) What mass of ice at $\qty{0}{°C}$ brings the tea to $\qty{5}{°C}$? (b) What mass of water at $\qty{0}{°C}$ would do the same? (c) Why is ice so much better?
:::

::: exercise exr:bol-sweat (Sweat on a run) {level=2 kind=computation}
A runner on a hot day loses $\qty{1.0}{kg}$ of sweat each hour. On the skin, at $\qty{34}{°C}$, the latent heat is $\qty{2420}{kJ/kg}$ (@fig:bol-latent). (a) Find the power that the sweat carries off if all of it evaporates. (b) On a humid day 40 percent of the sweat drips off without evaporating. Find the power now. (c) Why does sweat that drips off not cool the body?
:::

::: exercise exr:bol-puddle (A drying puddle) {level=2 kind=estimation}
A puddle of $\qty{1.0}{m^2}$ with a depth of $\qty{2.0}{mm}$ dries in $\qty{3.0}{h}$ on a street at $\qty{30}{°C}$. (a) Find the mass of the water. (b) Find the energy that evaporates it, with $L_\mathrm{v} = \qty{2430}{kJ/kg}$ at $\qty{30}{°C}$. (c) Find the mean power per square metre. (d) Name two places this energy could come from.
:::

## The boiling point

::: exercise exr:bol-town (A town at 1000 metres) {level=1 kind=computation}
The standard atmosphere gives $\qty{89.88}{kPa}$ at $\qty{1000}{m}$. (a) Use @eq:bol-cc-boiling from $\qty{99.97}{°C}$ at $\qty{101.325}{kPa}$ with $L_\mathrm{v} = \qty{2256}{kJ/kg}$ to find the boiling point there. (b) The data give $\qty{96.65}{°C}$. By how much does the equation miss? (c) What does the rule of $\qty{3.3}{K}$ per kilometre give?
:::

::: exercise exr:bol-slope (The boiling point near sea level) {level=2 kind=derivation}
(a) From @eq:bol-cc-slope, show that a small change $\Delta p$ of the pressure near $T_1$ and $p_1$ changes the boiling point by $\Delta T_\mathrm{b} = RT_1^2\,\Delta p/(L_\mathrm{v}Mp_1)$. (b) Evaluate $\Delta T_\mathrm{b}/\Delta p$ in kelvins per kilopascal at $T_1 = \qty{373.12}{K}$ and $p_1 = \qty{101.325}{kPa}$. (c) The data give a slope of $\qty{3.62}{kPa/K}$ at $\qty{100}{°C}$. What value of $\Delta T_\mathrm{b}/\Delta p$ does this give, and why do the two differ?
:::

::: exercise exr:bol-tiny-bubble (How small a bubble can grow) {level=2 kind=computation}
A bubble of radius $r$ in water has a pressure inside that is larger by $2\gamma/r$ than the water around it, with $\gamma = \qty{0.0589}{N/m}$ near $\qty{100}{°C}$. (a) For what radius is $2\gamma/r$ one atmosphere, $\qty{101.325}{kPa}$? (b) In a pot at sea level, near the surface, the vapour in such a bubble must reach two atmospheres. The data give the boiling point $\qty{120.63}{°C}$ at $\qty{202.65}{kPa}$. What does this say about the temperature at which a bubble this small can grow? (c) Why does water in a scratched pot boil close to $\qty{100}{°C}$?
:::

::: exercise exr:bol-everest-tea (Tea on Everest) {level=2 kind=computation}
A climber on the top of Everest, where the pressure is $\qty{33.7}{kPa}$, melts snow at $\qty{-10}{°C}$ to make $\qty{0.50}{kg}$ of boiling water. Take $c = \qty{2100}{J/(kg K)}$ for ice. (a) Use @sec:bol-boiling-point to find the boiling point there. (b) Find the energy that turns the snow into boiling water. (c) The stove gives $\qty{1.5}{kW}$, and half of it goes into the pot. How long does it take? (d) Why is tea made on Everest weak?
:::
