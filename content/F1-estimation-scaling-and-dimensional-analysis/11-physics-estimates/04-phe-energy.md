---
title: Estimates of energy
---

A kilogram of butter, of petrol or of uranium holds energy, but the amounts differ by a factor of millions. The amounts follow from the sizes of the atomic energies of @sec:phe-atoms. This section puts them on one ladder, and then uses the ladder for a car, a person and the Sun.

## Energy for each kilogram

The energy that a store holds for each kilogram of its mass is its **specific energy**. A chemical reaction moves electrons from one bond to another. Each bond holds a few electronvolts, as @sec:phe-atoms found, and the atoms that carry the bonds have masses of some ten atomic mass units. So a chemical fuel holds about
$$ \frac{E}{m} \approx \frac{\qty{1}{eV}}{10\,m_\mathrm{u}} = \qty{9.6e6}{J/kg} $$ {#eq:phe-chem-rule}
for each electronvolt that each group of 10 u gives. A good fuel gives a few electronvolts, so chemical fuels lie near $\qty{1e7}{J/kg}$ to $\qty{1e8}{J/kg}$. Butter holds $\qty{3.0e7}{J/kg}$ [@usda2019sr] and petrol $\qty{4.3e7}{J/kg}$ [@heywood1988].

A nucleus holds its parts with millions of electronvolts. A fission of uranium 235 frees about 200 MeV from one nucleus of 235 u, so a kilogram of uranium holds $\qty{8.2e13}{J/kg}$. This is 1.9 million times the energy of petrol, near the ratio of a MeV to an eV. When four hydrogen atoms become one helium atom, they lose 0.0287 u of mass and free 26.7 MeV. That is $\qty{6.4e14}{J/kg}$, or 0.71 % of $mc^{2}$.

@fig:phe-ladder puts these values on one log axis, together with two mechanical energies. A car at 100 km/h has $v^{2}/2 = \qty{386}{J/kg}$, and a mass lifted by 1 km has $g \times \qty{1}{km} = \qty{9.8}{kJ/kg}$. An alkaline AA cell gives about $\qty{2.9}{A.h}$ at a mean of 1.2 V and weighs 23 g [@energizer2026]. Its 12.5 kJ make $\qty{5.4e5}{J/kg}$.

::: figure fig:phe-ladder {fig=f1-11-ladder width=1 interactive=phe-energy-ladder}
The energy for each kilogram of nine stores of energy, on one log axis from $10^{2}$ to $10^{17}$ J/kg. The mechanical energies are at the left, the chemical ones in the middle and the nuclear ones at the right. The two dashed lines are 1 eV for each 10 u, by @eq:phe-chem-rule, and 1 MeV for each 1 u.
:::

The ladder has two groups, and between them is a gap of a factor of about a million. Each group sits near its own energy for each particle: an electronvolt for each 10 u, or a megaelectronvolt for each 1 u. Mechanical energies are lower still. A mass needs the speed $\sqrt{2 \times \qty{4.3e7}{J/kg}} = \qty{9.3}{km/s}$ before its kinetic energy is as large as the energy of its own mass of petrol.

::: example ex:phe-butter (Butter against TNT)
Is there more energy in a kilogram of butter or in a kilogram of TNT?

*Inputs.* Butter: $\qty{3.0e7}{J/kg}$, with 0.81 kg of fat in each kilogram [@usda2019sr]. TNT: $\qty{4.184e6}{J/kg}$, the value that the ton of TNT uses as a unit.

*The ratio.* $\qty{3.0e7}{J/kg} / \qty{4.184e6}{J/kg} = 7.2$. A kilogram of butter holds 7 times more.

*The oxygen.* Butter burns with oxygen from the air, and TNT carries its own. A typical fat, $\mathrm{C}_{51}\mathrm{H}_{98}\mathrm{O}_{6}$, needs 72.5 molecules of oxygen, or 2.87 kg of oxygen for each kilogram. For butter that is 2.33 kg. Butter with its oxygen holds $\qty{3.0e7}{J}/\qty{3.33}{kg} = \qty{9.0e6}{J/kg}$, still 2.2 times more than TNT.

*Check.* TNT frees its energy in some microseconds, and a body frees the energy of butter over hours. An explosive is strong in power, not in energy.
:::

## A car and a person

A car of 1500 kg at 100 km/h has the kinetic energy $\frac{1}{2}mv^{2} = \qty{0.58}{MJ}$. This is the energy of 13.5 g of petrol or of 19 g of butter. An engine turns about a quarter of the energy of its fuel into work. So a start to 100 km/h uses about 50 g of petrol. When the car brakes, all of this energy goes into its brakes as heat.

A person eats about 2000 kcal a day, or 8.4 MJ. Spread over a day this is a power of
$$ P = \frac{\qty{8.4e6}{J}}{\qty{86400}{s}} \approx \qty{97}{W} , $$
the power of an old lamp of 100 W. For a short time a person gives much more. @fig:phe-power shows the most power that a fit adult can give on a bicycle, against the time of the effort.

::: figure fig:phe-power {fig=f1-11-power width=0.8}
The most power that a fit adult can give on a bicycle, against the time of the effort, on log axes. The curve is a model with typical values, $P = \qty{250}{W} + \qty{20}{kJ}/(t + \qty{15}{s})$, not a measurement. The dotted line is the power of the food of a day, 97 W.
:::

For ten seconds a person can give about 1000 W. For an hour the power falls to about 250 W, and for a whole day it falls toward the power of the food. Muscles turn about a quarter of the energy of food into work, so 250 W of work needs about 1000 W of food. That is why an hour of hard cycling burns about 860 kcal.

## How long can the Sun shine?

The Sun has the mass $M_\odot = \qty{1.99e30}{kg}$ and gives the power $L_\odot = \qty{3.83e26}{W}$ [@williams2024sun]. Its life is the energy it can free, divided by this power. The kind of fuel sets the answer.

::: example ex:phe-sun (The life of the Sun)
Find how long the Sun can shine if it burns hydrogen to helium, and if it were a chemical fuel like butter.

*Inputs.* $M_\odot = \qty{1.99e30}{kg}$, $L_\odot = \qty{3.83e26}{W}$, $\qty{6.4e14}{J/kg}$ for hydrogen to helium and $\qty{3.0e7}{J/kg}$ for butter. Only the core of the Sun is hot enough to burn hydrogen. Take a tenth of the mass.

*Nuclear.* $t = 0.1 \times \qty{1.99e30}{kg} \times \qty{6.4e14}{J/kg}/\qty{3.83e26}{W} = \qty{3.3e17}{s}$, or 10.5 billion years.

*Chemical.* With all its mass as butter, $t = \qty{1.99e30}{kg} \times \qty{3.0e7}{J/kg}/\qty{3.83e26}{W} = \qty{1.6e11}{s}$, or about 4900 years.

*Check.* Rocks on the Earth are 4 billion years old, and the Sun has shone through all that time. A chemical Sun fails by a factor of a million. A nuclear Sun has used less than half of its fuel.
:::

In the 19th century Kelvin had no nuclear energy. He took the energy that the Sun frees as it slowly shrinks under its own gravity, about $GM_\odot^{2}/R_\odot$. This gives a life of about 31 million years, still too short for the rocks. @fig:phe-sun puts the three lives on one axis. Each fuel gives a different life, and only the nuclear one is longer than the age of the Earth.

::: figure fig:phe-sun {fig=f1-11-sun width=0.8}
The life of the Sun at its present power for three fuels, on a log axis of time in years. A chemical fuel like butter lasts about 4900 years. The energy of gravity that Kelvin used lasts 31 million years, and hydrogen to helium in a tenth of the mass 10.5 billion years. The dashed line is the age of the Earth, 4.5 billion years.
:::

::: check chk:phe-energy
1. A sugar has $\qty{1.7e7}{J/kg}$. By @eq:phe-chem-rule, how many electronvolts does each group of 10 u give?
2. A car of 1000 kg goes at 50 km/h. Find its kinetic energy and the mass of butter with the same energy.
3. A person of 70 kg climbs 1000 m in 2 hours. Find the power of the work against gravity.
:::
