---
title: Heat capacity
---

Why does a litre of water need minutes to warm on a stove, when the empty pan needs seconds? The flame gives both the same heat each second. They differ in the heat that each one needs for a rise of one kelvin. This section names that amount and compares it for common materials.

## Heat for each kelvin

Give a body a small heat $\delta Q$ and let its temperature rise by $\mathrm{d}T$. We write $\delta Q$ and not $\mathrm{d}Q$ because heat is not a quantity that the body holds (@sec:hwk-heat-and-work). The ratio of the two tells how hard the body is to warm.

::: definition def:cal-heat-capacity (Heat capacity)
The **heat capacity** $C$ of a body is the heat that it takes in for each kelvin of rise in its temperature,
$$ C = \frac{\delta Q}{\mathrm{d}T} . $$ {#eq:cal-heat-capacity}
It is measured in joules per kelvin.
:::

The heat depends on the path, so $C$ depends on what else happens while the body warms. A solid or a liquid at the pressure of the air hardly changes its volume. The work on it is then tiny, and nearly all the heat goes into its internal energy. A gas is different, and @sec:cal-cp-cv gives it two heat capacities. Until then we treat solids and liquids, and $C$ has one value.

A full bath has a large heat capacity, and a teaspoon of the same water a small one. The heat capacity belongs to a body. To speak of a material, we divide by the mass.

::: definition def:cal-specific-heat-capacity (Specific heat capacity)
The **specific heat capacity** $c$ of a material is the heat capacity of a body of it divided by its mass, $c = C/m$. It is measured in \unit{J/(kg.K)}. While $c$ stays fixed, a body of mass $m$ that takes in the heat $Q$ warms by $\Delta T$, with
$$ Q = m c \,\Delta T . $$ {#eq:cal-specific}
:::

For most materials $c$ changes little over a few tens of kelvins. Liquid water at the pressure of the air stays between \qty{4179}{J/(kg.K)} and \qty{4219}{J/(kg.K)} from \qty{0}{°C} to \qty{95}{°C} [@lemmon2026]. That spread is \qty{1}{\%}. This book uses $c = \qty{4186}{J/(kg.K)}$ for water, as Chapter 3 did. The tables give \qty{4188}{J/(kg.K)} at \qty{15}{°C} and \qty{4184}{J/(kg.K)} at \qty{20}{°C}, so 4186 is the value near \qty{17}{°C}.

Chemists often count a substance in moles. The heat capacity of one mole is then the natural measure.

::: definition def:cal-molar-heat-capacity (Molar heat capacity)
The **molar heat capacity** $C_\mathrm{m}$ of a substance is the heat capacity of a body of it divided by its amount of substance, $C_\mathrm{m} = C/n$. It is measured in \unit{J/(mol.K)}. With the molar mass $M$ in kilograms per mole,
$$ C_\mathrm{m} = M c . $$ {#eq:cal-molar}
:::

## Water stands out

@fig:cal-materials shows $c$ for twelve materials near room temperature. Water heads the list by far. Per kilogram, it takes almost twice the heat of oak, nearly five times that of aluminium and eleven times that of copper. This is why the litre of water in the pan takes so long to warm. A large heat capacity does not make a body hot. It tells how much heat a change of temperature costs, while the temperature tells which way heat flows.

::: figure fig:cal-materials {fig=t1-04-materials width=1}
The specific heat capacity of twelve materials near \qty{25}{°C}. The metals come from the JANAF tables [@chase1998] and water from the NIST tables [@lemmon2026]. The rest are typical values from engineering tables [@bergman2011]. Air is taken at a fixed pressure.
:::

Two causes work together. First, water is made of light molecules, with a molar mass of \qty{18.0}{g/mol}. A kilogram of water holds \qty{55.5}{mol} of molecules, and a kilogram of copper holds only \qty{15.7}{mol} of atoms. Each particle can take a share of the heat, so more particles take more heat.

Second, each water molecule takes much more than a metal atom does. By @eq:cal-molar, water has $C_\mathrm{m} = 0.018015 \times 4181 = \qty{75.3}{J/(mol.K)}$, about $9R$. The metals of the figure have close to $3R = \qty{24.9}{J/(mol.K)}$ for each atom. @sec:cal-dulong-petit explains this value of $3R$ and tests it. In liquid water, neighbouring molecules are held together by hydrogen bonds. As the water warms, some of these bonds stretch and break, and that takes energy. Ice holds the same molecules in a rigid lattice. Its molar heat capacity is $0.018 \times 2100 = \qty{38}{J/(mol.K)}$, half that of the liquid.

The two causes can pull apart. Per kilogram, aluminium takes seven times the heat of lead, $897/129.5 = 6.9$. Per mole of atoms, the two take nearly the same: \qty{24.2}{J/(mol.K)} for aluminium and \qty{26.8}{J/(mol.K)} for lead. A lead atom is heavier, so a kilogram holds fewer of them.

::: example ex:cal-bath (Heating a bath)
A bath holds \qty{150}{L} of water at \qty{15}{°C}, straight from the tap. Find the heat that warms it to \qty{40}{°C}. How long does a heater of \qty{10}{kW} take?

*Solve.* A litre of water has a mass of \qty{1.0}{kg}, so $m = \qty{150}{kg}$. By @eq:cal-specific,
$$ Q = m c \,\Delta T = \qty{150}{kg} \times \qty{4186}{J/(kg.K)} \times \qty{25}{K} = \qty{15.7}{MJ} . $$
One kilowatt hour is \qty{3.6}{MJ}, so this is \qty{4.36}{kW.h}. The heater gives \qty{10}{kJ} each second, so it needs $\qty{15.7}{MJ}/\qty{10}{kW} = \qty{1570}{s}$, or \qty{26}{min}.

*Check.* Round $c$ to \qty{4}{kJ/(kg.K)}. Then $150 \times 25 \times 4$ kilojoules make \qty{15}{MJ}, close to the answer. A water heater in a home has about this power, and it does take a good part of an hour to fill a hot bath.
:::

::: check chk:cal-heat-capacity
1. How much heat warms \qty{2.0}{kg} of water from \qty{20}{°C} to \qty{70}{°C}?
2. A copper pan of \qty{1.2}{kg} takes in \qty{23}{kJ} of heat. By how much does its temperature rise?
3. Find the molar heat capacity of aluminium from $c = \qty{897}{J/(kg.K)}$ and $M = \qty{26.98}{g/mol}$. Compare it with $3R$.
4. A cup of \qty{0.25}{kg} of tea at \qty{80}{°C} and a bath of \qty{150}{kg} of water at \qty{40}{°C} stand in a room at \qty{20}{°C}. Which is hotter? Which gives more heat to the room as it cools to \qty{20}{°C}?
:::
