---
title: Problems
---

Give each answer with the number of significant figures of the data. A year has 8760 hours unless the problem says otherwise. A value marked as a model value is a round number for a model, not a measurement.

## Units and one person

::: exercise exr:enu-phone (The charger of a phone) {level=1 kind=computation}
A phone battery takes in $\qty{15}{W h}$ each day, a model value. The charger passes $80\,\%$ of the energy from the socket into the battery. (a) Find the energy from the socket in a year, in kW h. (b) Find the mean power of the charger. (c) Give it as a percentage of the electricity per person of Vietnam in 2025, $\qty{348}{W}$.
:::

::: exercise exr:enu-units-vn (The electricity of Vietnam in three units) {level=1 kind=computation}
Vietnam generated $\qty{310}{TW h}$ of electricity in 2025 [@owid2026energy]. (a) Give it in exajoules. (b) Give it in megatonnes of oil equivalent. (c) Give it as a mean power in gigawatts, and find how many power stations of $\qty{1.0}{GW}$ running all year would make it.
:::

::: exercise exr:enu-countries (Three countries in 2025) {level=1 kind=data}
The table gives the primary energy and the population of three countries in 2025 [@owid2026energy].

| Country | Primary energy (TW h) | Population (millions) |
| --- | --- | --- |
| Indonesia | 3199 | 285.7 |
| Egypt | 1102 | 118.4 |
| Germany | 2790 | 84.1 |

(a) Find the energy per person of each country as a mean power in kilowatts, and in kW h a day. (b) Give each as a multiple of the power of food, $\qty{96.9}{W}$. (c) Name the countries above the world mean of $\qty{2.31}{kW}$.
:::

::: exercise exr:enu-vn-growth (Thirty-five years of growth) {level=2 kind=data}
In 1990 Vietnam used $\qty{66.62}{TW h}$ of primary energy and had 65.50 million people. In 2025 it used $\qty{1305.3}{TW h}$ and had 101.6 million people [@owid2026energy]. (a) Find the energy per person in kW h in both years, and the factor of growth. (b) Find the mean growth each year in percent, if the growth was steady. (c) Find the time in which the energy per person doubled at that rate. (d) Find the factor of growth of the population and of the total energy. Show that the second is the product of the first and the factor of (a).
:::

## Primary, final and useful energy

::: exercise exr:enu-two-shares (A country counted twice) {level=2 kind=computation}
A model country burns fuels with $\qty{400}{TW h}$ of chemical energy in a year. Its dams generate $\qty{41}{TW h}$ of electricity, and its reactors $\qty{33}{TW h}$ at an efficiency of $33\,\%$. (a) Find the primary energy of the country and the shares of hydro and of nuclear power by the physical energy content method. (b) Do the same by the substitution method, with $\eta_\text{s} = 0.410$. (c) Explain why the order of hydro and nuclear power changes between the two counts.
:::

::: exercise exr:enu-share-proof (Why substitution makes the share larger) {level=3 kind=derivation}
A country has the primary energy $F$ from fuels, counted the same way by both methods, and a source without fuel that makes the electricity $e$. Write the share of the source by the physical energy content method, $s_\text{phys}$, and by the substitution method with the factor $\eta_\text{s}$, $s_\text{sub}$. Show that $s_\text{sub} > s_\text{phys}$ whenever $0 < \eta_\text{s} < 1$ and $F > 0$, and that the two are equal when $\eta_\text{s} = 1$. Then show that $s_\text{sub}/s_\text{phys} < 1/\eta_\text{s}$, as in @ex:enu-shares-vn.
:::

::: exercise exr:enu-gas-stove (A kettle or a gas stove) {level=2 kind=computation}
To boil tea, $\qty{1.0}{kg}$ of water is heated from $\qty{25}{°C}$ to $\qty{100}{°C}$, with $c = \qty{4.19}{kJ/(kg.K)}$. (a) Find the useful energy. (b) Find the primary energy for the electric kettle of @ex:enu-chain, fed by the coal station of $38\,\%$ and the grid of $94\,\%$. (c) A gas stove puts $40\,\%$ of the energy of the gas into the water, a model value. Find the primary energy of the gas. (d) Repeat (b) for a gas power station of $55\,\%$. Say which way of boiling the water uses the least primary energy.
:::
