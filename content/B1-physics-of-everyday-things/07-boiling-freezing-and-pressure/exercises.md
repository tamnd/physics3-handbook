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

## The pressure cooker

::: exercise exr:bol-valve (An electric cooker in Đà Lạt) {level=1 kind=computation}
An electric pressure cooker has no weight on its valve. A spring and a sensor hold the steam at a gauge pressure of $\qty{70}{kPa}$, a model value. (a) In Đà Lạt the standard atmosphere gives $\qty{84.56}{kPa}$. Find the pressure inside. (b) Use @eq:bol-cc-boiling from $\qty{99.97}{°C}$ at $\qty{101.325}{kPa}$ to find the boiling point inside. The data give $\qty{112.25}{°C}$. (c) Do the same on Fansipan, at $\qty{68.86}{kPa}$ outside, where the data give $\qty{109.04}{°C}$. (d) Why does a cooker that holds a gauge pressure lose some of its heat on a mountain?
:::

::: exercise exr:bol-cooker-egg (An egg in a cooker on Fansipan) {level=1 kind=computation}
On Fansipan the cooker of @ex:bol-cooker boils at $\qty{114.9}{°C}$. (a) Use @eq:cok-egg-time with $\tau = \qty{398.4}{s}$ to find when the centre of the egg of @ex:cok-egg-60 reaches $\qty{85}{°C}$, from $\qty{4}{°C}$. (b) Compare with $\qty{24.2}{min}$ in an open pot on Fansipan and $\qty{16.9}{min}$ in an open pot at $\qty{100}{°C}$.
:::

::: exercise exr:bol-flash (Opening a cooker on Fansipan) {level=2 kind=computation}
A cooker on Fansipan holds $\qty{2.0}{kg}$ of water at $\qty{114.9}{°C}$, and its lid is forced open. The data give the enthalpy of the liquid as $\qty{482.2}{kJ/kg}$ at $\qty{114.9}{°C}$ and $\qty{374.9}{kJ/kg}$ at $\qty{89.5}{°C}$ [@lemmon2026]. At $\qty{89.5}{°C}$ they give $L_\mathrm{v} = \qty{2283.8}{kJ/kg}$ and a vapour density of $\qty{0.416}{kg/m^3}$. (a) What fraction of the water turns to steam? (b) Find the mass and the volume of the steam. (c) Estimate the fraction again with $c = \qty{4184}{J/(kg K)}$ in place of the enthalpies. (d) Why is the fraction larger than in Hanoi?
:::

::: exercise exr:bol-rate (How fast does food soften?) {level=2 kind=derivation}
@sec:bol-pressure-cooker took a rate that doubles for each $\qty{10}{K}$. Suppose instead that the rate grows as $e^{-E/(RT)}$. (a) Find $E$ such that the rate doubles from $\qty{100}{°C}$ to $\qty{110}{°C}$. (b) With this $E$, find the factor by which the rate grows from $\qty{99.94}{°C}$ to $\qty{120.38}{°C}$, the open pot and the cooker in Hanoi. Compare with $2^{2.05} = 4.1$. (c) Do the same for Fansipan, from $\qty{89.50}{°C}$ to $\qty{114.92}{°C}$. Where does the cooker save more time?
:::

## Freezing and salt

::: exercise exr:bol-skater (Does the skate melt the ice?) {level=1 kind=computation}
A skater of $\qty{60}{kg}$ stands on one blade, $\qty{10}{cm}$ long and $\qty{3}{mm}$ wide. (a) Find the pressure under the blade. (b) Use $\mathrm{d}T/\mathrm{d}p = \qty{-7.41e-8}{K/Pa}$ from @sec:bol-freezing to find the change of the melting point. (c) On a turn the skater leans onto an edge only $\qty{1}{mm}$ wide. Find the change now. (d) Can pressure melt the ice of a rink at $\qty{-5}{°C}$?
:::

::: exercise exr:bol-sea (Sea water) {level=1 kind=computation}
Sea water holds about 3.5 percent salt by mass. Take all of it as table salt, with $M = \qty{0.05844}{kg/mol}$ and $i = 2$. (a) Find $b$. (b) Use @eq:bol-freezing to find the freezing point, and compare with the data, $\qty{-2.07}{°C}$. (c) With $K_\mathrm{b} = \qty{0.513}{K kg/mol}$, find the boiling point of sea water at $\qty{101.325}{kPa}$.
:::

::: exercise exr:bol-freezing-derive (The freezing point from the vapour pressure) {level=3 kind=derivation}
In salt water the water molecules are the fraction $x_\mathrm{w}$ of all the particles, and the ions the fraction $x_\mathrm{s} = 1 - x_\mathrm{w}$. By Raoult's rule the vapour pressure of the water is $x_\mathrm{w}\,p_\mathrm{s}(T)$. Ice stays in balance with the solution where its own vapour pressure equals this value. Near $T_\mathrm{f}$ the vapour pressure of ice divided by that of pure water is $\exp[-(L_\mathrm{f}M/R)(1/T - 1/T_\mathrm{f})]$. (a) Show that the balance gives $\ln x_\mathrm{w} = -(L_\mathrm{f}M/R)(1/T - 1/T_\mathrm{f})$. (b) For small $x_\mathrm{s}$, show that $\Delta T_\mathrm{f} \approx RT_\mathrm{f}^2 x_\mathrm{s}/(L_\mathrm{f}M)$. (c) In a weak solution $x_\mathrm{s} \approx i b M$. Show that this gives @eq:bol-freezing. (d) Evaluate $x_\mathrm{s}$ and $\Delta T_\mathrm{f}$ by (b) for brine with 5 percent salt, and compare with $\qty{3.34}{K}$ from @ex:bol-brine.
:::

::: exercise exr:bol-can-ice (A can in ice) {level=1 kind=computation}
A can holds $\qty{0.35}{kg}$ of soft drink at $\qty{30}{°C}$. Take the drink as water, and leave out the can. (a) Find the heat that leaves the drink as it cools to $\qty{0}{°C}$. (b) What mass of ice melts to take up this heat? (c) Why does the can cool faster in ice with salt than in plain ice?
:::

## The lab

::: exercise exr:bol-lab-i (Salt from the lab) {level=2 kind=data}
In @sec:bol-lab the brine with 5 percent salt froze at $\qty{-2.8}{°C}$, a simulated reading. (a) Use @eq:bol-freezing with $b = \qty{0.9006}{mol/kg}$ to find the value of $i$ that this reading gives. (b) Find $i$ from the data, $\qty{-3.03}{°C}$. (c) Why does salt in water act like fewer than two particles for each formula unit?
:::

::: exercise exr:bol-lab-pot (The bottom of the pot) {level=1 kind=computation}
A tall stock pot holds water to a depth of $\qty{20}{cm}$, with the density $\qty{958}{kg/m^3}$ at $\qty{100}{°C}$. (a) By how much does the pressure at the bottom exceed the pressure at the surface? (b) With the slope $\qty{3.62}{kPa/K}$ of @sec:bol-boiling-point, by how much is the boiling point at the bottom higher? (c) Could the thermometer of @sec:bol-lab see this difference?
:::
