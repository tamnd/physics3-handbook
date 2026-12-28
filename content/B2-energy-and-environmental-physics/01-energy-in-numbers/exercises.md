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

## Flows, estimates and the lab

::: exercise exr:enu-refinery-node (From crude oil to motion) {level=2 kind=data}
In 2023 the refineries of Vietnam took in $\qty{668057}{TJ}$ of crude oil and sent out $\qty{620729}{TJ}$ of oil products [@unsd2025balances]. @fig:enu-ex-refinery draws the node. (a) Give both flows in TW h, and find the efficiency of the refineries. (b) A petrol motorbike turns $21\,\%$ of the energy of its fuel into motion, the efficiency of transport in @fig:enu-llnl. Find the part of the crude oil that ends as motion. (c) An electric motorbike turns $80\,\%$ of the electricity from the socket into motion, a model value. It is charged from the fuel power stations of @ex:enu-node through the grid of @sec:enu-flows, which delivers $\qty{252.0}{TW h}$ of each $\qty{277.6}{TW h}$. Find the part of the fuel that ends as motion, and compare the two motorbikes.
:::

::: figure fig:enu-ex-refinery {fig=b2-01-ex-refinery width=0.6}
The node of the refineries of Vietnam in 2023, to scale [@unsd2025balances]. Crude oil enters at the left, oil products leave at the right, and a thin grey band of rejected energy turns up.
:::

::: exercise exr:enu-useful-vn (Useful energy in Vietnam) {level=2 kind=data}
@fig:enu-ex-useful gives the final energy of each sector of Vietnam in 2023 [@unsd2025balances]. Above each bar it gives the efficiency of the users that the chart of @fig:enu-llnl takes for the United States [@llnl2026flow]. (a) Find the useful energy of each sector. (b) Find the useful energy of the country, as a share of its final energy, $\qty{826.6}{TW h}$, and of its supply, $\qty{1219.3}{TW h}$. (c) Add the energy that the users reject to the $\qty{361.7}{TW h}$ rejected before them. Give the share of the supply that is rejected in all, and compare it with the United States.
:::

::: figure fig:enu-ex-useful {fig=b2-01-ex-useful width=0.8}
The final energy of four sectors of Vietnam in 2023, in TW h [@unsd2025balances; @llnl2026flow]. The efficiency of the users of each sector is written above its bar. The efficiencies are those that the Lawrence Livermore National Laboratory takes for the United States.
:::

::: exercise exr:enu-lab-home (A month of the model home) {level=2 kind=data}
The model home of @lab:enu-home-day used $\qty{10.6}{kW h}$ on a hot day of June, of which the air conditioner used $\qty{5.20}{kW h}$. @fig:enu-ex-meter shows its meter at 6:00 on 1 June and at 6:00 on 1 July. (a) Find the mean energy of a day of June and compare it with the day of the lab. (b) An inverter air conditioner uses $35\,\%$ less electricity for the same cooling, a model value. Find what it would save in a day like that of the lab, and its share of that day. (c) Take the electricity of one night of the old air conditioner as made by the fuel power stations of @ex:enu-node. It is carried by the grid of @sec:enu-flows, which delivers $\qty{252.0}{TW h}$ of each $\qty{277.6}{TW h}$. Find the fuel that the power stations burn for it.
:::

::: figure fig:enu-ex-meter {fig=b2-01-ex-meter width=0.7}
The electricity meter of the model home of the lab at 6:00 on 1 June, $\qty{4826.4}{kW h}$, and at 6:00 on 1 July, $\qty{5130.6}{kW h}$. The readings are simulated.
:::

::: exercise exr:enu-rice-cooker (A rice cooker that keeps warm) {level=1 kind=computation}
@fig:enu-ex-cooker shows the power of a rice cooker, a model. It draws $\qty{600}{W}$ for $\qty{30}{min}$ to cook, and then $\qty{40}{W}$ for $\qty{3}{h}$ to keep the rice warm. (a) Find the energy of the cooking, of the keeping warm and of the whole meal. (b) Find the share of the keeping warm. (c) A home of four cooks two such meals a day. Find the energy for each person in a day. Give it as a share of the $\qty{2.34}{kW h}$ of electricity that a person in Vietnam uses at home in a day.
:::

::: figure fig:enu-ex-cooker {fig=b2-01-ex-cooker width=0.8}
The power of a model rice cooker against the time: $\qty{600}{W}$ for $\qty{30}{min}$ to cook, then $\qty{40}{W}$ for $\qty{3}{h}$ to keep warm. The area under each part is its energy.
:::

::: exercise exr:enu-solar-roof (Panels on a roof in Hanoi) {level=2 kind=computation}
A home in Hanoi puts $\qty{20}{m^2}$ of solar panels on its roof (@fig:enu-ex-roof). The sunlight on a level surface in Hanoi is about $\qty{1330}{kW h/m^2}$ a year [@gsa2026]; take the same on the panels. The panels turn $20\,\%$ of the sunlight into electricity, and the inverter and wires pass on $85\,\%$ of that, both model values. (a) Find the electricity of the roof in a year, and its mean in a day. (b) Compare it with the day of the model home of @lab:enu-home-day. (c) Explain why the roof still cannot run the air conditioner of that home at night without a battery or the grid.
:::

::: figure fig:enu-ex-roof {fig=b2-01-ex-roof width=0.65}
A home with $\qty{20}{m^2}$ of solar panels on its roof, not to scale. Sunlight of $\qty{1330}{kW h/m^2}$ a year falls on the panels, which pass $20\,\%$ of it on as electricity. An inverter passes $85\,\%$ of that to the home.
:::
