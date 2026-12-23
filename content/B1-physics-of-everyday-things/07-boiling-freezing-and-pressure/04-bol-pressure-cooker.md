---
title: The pressure cooker
---

Many kitchens keep a pressure cooker for bones, beans and tough meat. Lock its lid, set it on the flame, and after a while the small weight on top starts to rock and hiss. Beans that need two hours in an open pot come out soft in half an hour. The flame is the same and so is the water, so what has changed? Only the pressure inside, and @sec:bol-boiling-point has shown what the pressure does to the boiling point.

## The weight on the valve

In an open pot the steam leaves as fast as it forms, and the water boils at the boiling point of the place. Lock the lid, and the steam has nowhere to go. It gathers above the water and its pressure climbs. Since water boils only where $p_\mathrm{s}(T)$ equals the pressure above it, the boiling point climbs too.

Something has to stop the climb, or the pot would burst. On the lid sits a narrow pipe, the vent, closed by a loose weight (@fig:bol-cooker). The steam pushes the weight up over the area $A$ of the vent, while the air and gravity push it down. Once the push of the steam wins, the weight lifts, a puff of steam escapes, and the weight drops back. That is the rocking and the hiss. The pressure inside therefore stays near
$$ p = p_\mathrm{a} + \frac{mg}{A} , $$ {#eq:bol-cooker}
where $m$ is the mass of the weight and $p_\mathrm{a}$ is the pressure of the air outside. The part $mg/A$ is the *gauge pressure*, the amount by which the inside exceeds the outside.

::: definition def:bol-pressure-cooker (Pressure cooker)
A **pressure cooker** is a pot with a sealed lid and a valve. The valve holds the steam inside at a fixed pressure above the pressure of the air. Water in it boils where $p_\mathrm{s}$ equals this higher pressure, so it boils hotter than in an open pot.
:::

::: figure fig:bol-cooker {fig=b1-07-cooker width=0.7}
A pressure cooker in cross-section, not to scale. Steam fills the space above the water. A loose weight of mass $m$ closes the vent of area $A$ on the lid. The steam lifts the weight when its pressure exceeds $p_\mathrm{a} + mg/A$, and a puff of steam escapes.
:::

::: example ex:bol-cooker (How hot is the cooker?)
The weight on the valve of a cooker has the mass $\qty{72}{g}$, and the vent has a diameter of $\qty{3.0}{mm}$. Find the gauge pressure. Then find the temperature of the boiling water inside, in Hanoi and on Fansipan.

*Estimate.* The weight is about $\qty{0.7}{N}$, and the vent has an area of about $\qty{7}{mm^2}$. That is $\qty{0.1}{N}$ on each square millimetre, or $\qty{1e5}{Pa}$: about one atmosphere more than outside.

*Solution.* The vent has the area $A = \pi(\qty{1.5e-3}{m})^2 = \qty{7.07e-6}{m^2}$. By @eq:bol-cooker the gauge pressure is
$$ \frac{mg}{A} = \frac{\qty{0.072}{kg} \times \qty{9.81}{m/s^2}}{\qty{7.07e-6}{m^2}} = \qty{99.9}{kPa} . $$
In Hanoi the air gives $\qty{101.20}{kPa}$ (@tbl:bol-places), so the steam is at $\qty{201.1}{kPa}$. The data set `water-properties` puts the boiling point at this pressure at $\qty{120.4}{°C}$ [@lemmon2026]. On Fansipan the steam is at $68.86 + 99.9 = \qty{168.8}{kPa}$, and the water boils at $\qty{114.9}{°C}$.

*Check.* Near $\qty{100}{°C}$ the curve rises by $\qty{3.62}{kPa}$ for each kelvin, so $\qty{99.9}{kPa}$ would mean $\qty{28}{K}$. The curve gets steeper as it climbs, so the true rise to $\qty{120.4}{°C}$ is smaller. On Fansipan the cooker is $\qty{5.5}{K}$ cooler than in Hanoi, but still hotter than any open pot at sea level.
:::

@fig:bol-cooker-curve shows the four boiling points on the saturation curve. The same weight adds the same $\qty{99.9}{kPa}$ everywhere, but not the same number of kelvins. On Fansipan it adds $\qty{25.4}{K}$, in Hanoi $\qty{20.5}{K}$, because the curve is flatter lower down.

::: figure fig:bol-cooker-curve {fig=b1-07-cooker-curve width=0.85}
The saturation vapour pressure of water from $\qty{60}{°C}$ to $\qty{130}{°C}$, from the data set `water-properties` [@lemmon2026]. The dotted lines mark an open pot and a cooker with a gauge pressure of $\qty{99.9}{kPa}$, in Hanoi and on Fansipan. They meet the curve at $\qty{99.9}{°C}$ and $\qty{120.4}{°C}$ in Hanoi, and at $\qty{89.5}{°C}$ and $\qty{114.9}{°C}$ on Fansipan.
:::

The lid has to hold this pressure. A lid $\qty{22}{cm}$ across has the area $\qty{0.0380}{m^2}$, and $\qty{99.9}{kPa}$ pushes on it with $\qty{3.80}{kN}$. That is the weight of $\qty{387}{kg}$, as if five grown people stood on the lid, but pushing from inside. So the lid locks into the rim, and a cooker carries a second valve that opens if the vent ever clogs.

## Why food cooks faster

Hotter water heats food faster, but by how much depends on what the cooking has to do. Take the egg of @ex:cok-egg-60, which is done when its centre reaches $\qty{85}{°C}$. In water at $\qty{100}{°C}$, @eq:cok-egg-time gives $\qty{16.9}{min}$ from the fridge. In the cooker at $\qty{120.4}{°C}$ the logarithm is $\ln[2 \times 116.4/35.4] = 1.883$. The time becomes $\qty{398.4}{s} \times 1.883 = \qty{750}{s}$, or $\qty{12.5}{min}$, only about a quarter shorter. For an egg the heat must still creep in by conduction, and the hotter water speeds that creep only a little.

Beans and tough meat are different. Their middle reaches the temperature of the water within minutes, and then they wait. The slow part is a chemical change: starch takes up water and the tough fibres of meat turn soft. Such changes need each molecule to gather an energy $E$ per mole, much as a molecule needs $L_\mathrm{v}M$ per mole to leave the water. So their rate grows with the same steep factor $e^{-E/(RT)}$ as the evaporation of @sec:bol-boiling-point.

Suppose, as a model, that the rate of these changes doubles for each $\qty{10}{K}$. The cooker in Hanoi is $\qty{20.5}{K}$ hotter than the open pot, so the rate grows by $2^{2.05} = 4.1$. Beans that need two hours in the open pot then need $\qty{120}{min}/4.1 = \qty{29}{min}$. The doubling for each $\qty{10}{K}$ is an assumption, not a law. It stands for an energy of about $\qty{82}{kJ/mol}$ near $\qty{100}{°C}$, and real foods differ from it (@exr:bol-rate).

## Opening the cooker

Why does the manual say never to force open a hot cooker? Inside, the water sits at $\qty{120.4}{°C}$ under $\qty{201.1}{kPa}$. Remove the lid, and the pressure falls at once to $\qty{101.20}{kPa}$. The water is now $\qty{20.5}{K}$ above its boiling point, so $p_\mathrm{s}(T) > p$ everywhere in it. Bubbles grow all through the liquid, not only at the bottom, and the water boils all at once.

The energy for this burst comes from the water itself, which cools to $\qty{99.94}{°C}$. Each kilogram gives up the difference of its enthalpy, from $\qty{505.5}{kJ/kg}$ to $\qty{418.9}{kJ/kg}$ [@lemmon2026]. That is $\qty{86.6}{kJ}$, and it turns $86.6/2256.5 = 0.0384$ kg of water into steam. In a cooker with $\qty{2.0}{kg}$ of water, $\qty{77}{g}$ of steam appears in a moment. At $\qty{0.597}{kg/m^3}$ it fills $\qty{129}{L}$, and it throws hot food out with it. So let the cooker cool, or let the steam out through the valve first, and open the lid only when the hiss has stopped.

::: check chk:bol-pressure-cooker
1. A weight of $\qty{100}{g}$ sits on a vent of diameter $\qty{3.0}{mm}$. What gauge pressure does it give?
2. Why does the weight on a cooker rock and hiss, and not lift once and stay up?
3. Why does a pressure cooker shorten the time for beans more than the time for an egg?
:::
