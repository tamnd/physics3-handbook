---
title: The flows of a country
---

@sec:enu-primary-final followed one kilowatt hour along a chain. A country has many chains at once. Coal, oil, gas and wood enter, and they branch into power stations, refineries, engines and stoves. This section follows them all for Vietnam in one year, from the official balance of the country.

## The energy balance of a country

Each year the statistics office of a country fills a large table of its energy. The United Nations gathers these tables in one book, in the same form for every country [@unsd2025balances].

::: definition def:enu-balance (National energy balance)
The **national energy balance** of a country is a table of all its energy in one year. Each column is a carrier: coal, oil, gas, biomass, electricity and heat. The rows give the supply and the inputs and outputs of each conversion. Further rows give the own use and losses of the energy industries, and the final consumption by sector.
:::

The supply is what the country produces, plus its imports and what it takes from stocks. The exports and the fuel of ships and planes on foreign trips are taken off. For Vietnam in 2023 the total energy supply was $\qty{1219.3}{TW h}$, counted by physical energy content [@unsd2025balances]. It includes $\qty{108.2}{TW h}$ of wood and other biomass, which the data of @sec:enu-one-person leave out. The table and its sums are kept in the data set data/B2/vietnam-balance.

## Final energy by sector

The final consumption of Vietnam in 2023 was $\qty{857.6}{TW h}$. Of this, $\qty{31.0}{TW h}$ was not burnt at all. Oil and gas went into plastics, fertiliser and asphalt, and the table calls this non-energy use. The other $\qty{826.6}{TW h}$ is the final energy of the country.

::: figure fig:enu-sectors {fig=b2-01-sectors width=0.92}
The final energy of Vietnam in 2023 by sector and by carrier, in TW h [@unsd2025balances]. "Other" joins agriculture, forestry and fishing, commerce and public services, and other consumers. The $\qty{31.0}{TW h}$ of oil and gas used for plastics, fertiliser and asphalt is left out.
:::

@fig:enu-sectors splits the final energy by sector. Industry used $\qty{444.5}{TW h}$, $53.8\,\%$ of it, and half of that as coal. Transport used $\qty{178.2}{TW h}$, $21.6\,\%$, almost all of it oil. Homes used $\qty{123.5}{TW h}$, $14.9\,\%$, and the other sectors $\qty{80.5}{TW h}$, $9.7\,\%$. Electricity was $\qty{252.0}{TW h}$, or $30.5\,\%$ of the final energy.

## The Sankey diagram of Vietnam

A Sankey diagram draws each flow as a band as wide as the energy it carries (S15, @sec:cen-energy-forms). @fig:enu-sankey draws the balance of Vietnam in this way. At the left are the sources. At the right is the final consumption by sector, with the bands of electricity in purple.

::: figure fig:enu-sankey {fig=b2-01-sankey width=1}
The Sankey diagram of Vietnam in 2023, drawn to scale from the energy balance [@unsd2025balances]. The node of generation holds the power stations and the electricity of water, wind and sun. Grey bands that turn up or down are rejected energy. The net of the other conversions joins refineries, coke ovens and the statistical difference.
:::

Two nodes take the sources apart. The node of generation takes the fuels of the power stations, $\qty{471.2}{TW h}$, and the electricity of dams, wind and sunlight, $\qty{119.5}{TW h}$. The fuels used directly, $\qty{625.1}{TW h}$, go to engines, furnaces and stoves. The grid takes the electricity of generation and $\qty{3.5}{TW h}$ of imports. It delivers $\qty{252.0}{TW h}$ to the users.

Most of the energy that leaves the picture goes up from the power stations. A coal station turns only about a third of its fuel into electricity, and Chapter 4 explains why. The rest leaves as warm water and warm flue gas.

::: definition def:enu-rejected (Rejected energy)
The **rejected energy** of a conversion is the part of its input that leaves as heat to the surroundings and serves no user. It is not destroyed; it warms the air, the rivers and the sea.
:::

## Each node conserves energy

A node of a Sankey diagram is a place where energy is converted or split. Energy is conserved (S15, @sec:cen-energy-forms), so over a year all that enters a node also leaves it,
$$ \sum E_\text{in} = \sum E_\text{out} . $$ {#eq:enu-node}
For the power stations, the outflows are the electricity and the rejected energy. @fig:enu-node draws this node.

::: example ex:enu-node (The power stations of Vietnam)
In 2023 the fuel power stations of Vietnam burnt $\qty{397.3}{TW h}$ of coal, $\qty{7.4}{TW h}$ of oil, $\qty{52.9}{TW h}$ of gas and $\qty{13.6}{TW h}$ of biomass. They sent out $\qty{154.6}{TW h}$ of electricity [@unsd2025balances]. Find the rejected energy and the efficiency of the fuel power stations as a whole.

*Estimate.* The fuels add to near 470, and about a third of that is near 155. So about two thirds, some 300, must be rejected.

*Solution.* The inflow is
$$ E_\text{in} = 397.3 + 7.4 + 52.9 + 13.6 = \qty{471.2}{TW h} . $$
By @eq:enu-node the rejected energy is $\qty{471.2}{TW h} - \qty{154.6}{TW h} = \qty{316.6}{TW h}$. By @eq:pwr-efficiency the efficiency is
$$ \eta = \frac{154.6}{471.2} = 0.328 . $$

*Check.* The model coal station of @ex:enu-chain has $\eta = 0.38$. The real fleet is lower; Chapter 4 shows how the efficiency of a station depends on its design and its load. Coal is $397.3/471.2 = 84\,\%$ of the fuel, so the fleet behaves like its coal units.
:::

::: figure fig:enu-node {fig=b2-01-node width=0.8 interactive=enu-sankey}
The node of the fuel power stations of Vietnam in 2023, to scale, in TW h [@unsd2025balances]. Four fuels enter at the left, $\qty{471.2}{TW h}$ in all. Electricity leaves at the right, $\qty{154.6}{TW h}$, and $\qty{316.6}{TW h}$ of rejected energy turns up. The two outflows add to the inflow. In the moving figure a slider sets the efficiency. It starts at $154.6/471.2 = 0.3281$.
:::

Suppose the fleet had another efficiency and sent out the same $\qty{154.6}{TW h}$. The fuel would then be $\qty{154.6}{TW h}/\eta$. A fleet of $45\,\%$ would burn $\qty{343.6}{TW h}$ and reject $\qty{189.0}{TW h}$, $\qty{127.6}{TW h}$ less than in 2023.

The grid is a node too. It takes $274.1 + 3.5 = \qty{277.6}{TW h}$ and gives $\qty{252.0}{TW h}$ to the users. The other $\qty{25.6}{TW h}$ is the power stations' own use, $\qty{7.52}{TW h}$, and the losses of the lines and transformers, $\qty{18.04}{TW h}$. The losses are $18.04/277.6 = 6.5\,\%$ of the electricity, near the 6 percent of the model grid of @ex:enu-chain.

The rejected energy before the users is then $316.6 + 25.6 + 19.5 = \qty{361.7}{TW h}$, or $29.7\,\%$ of the supply. The last term is a net of several rows. Refineries reject $\qty{13.1}{TW h}$, and other conversions of biomass, such as the making of charcoal, $\qty{15.0}{TW h}$. The table also shows a statistical difference of $\qty{30.2}{TW h}$, energy supplied but not found in any use. Against these, the coke ovens show $\qty{38.5}{TW h}$ of coke made from no coal at all. Their coal is most likely counted in the final use of industry instead. A real conversion cannot make energy, so this gain is a feature of the table, not of the ovens.

## Two thirds rejected

The users reject energy as well. A car engine turns about a fifth of its fuel into motion, and a factory furnace loses heat through its walls and its chimney. The Lawrence Livermore National Laboratory draws the energy of the United States each year with these losses at the users [@llnl2026flow]. It takes the efficiency of the users as $65\,\%$ for homes and commerce, $49\,\%$ for industry and $21\,\%$ for transport.

::: figure fig:enu-llnl {fig=b2-01-llnl width=0.9}
The energy of the United States in 2024, in quads (1 quad is $\qty{1.055}{EJ}$) [@llnl2026flow]. It is redrawn in a simpler form from the chart of the Lawrence Livermore National Laboratory and the US Department of Energy. Each bar splits the input of a sector into energy services and rejected energy. Electricity counts both in generation and in the sectors that use it, so only the top bar is the whole country.
:::

@fig:enu-llnl shows the result for 2024. Of 94.6 quads, about $\qty{100}{EJ}$, the chart draws 62.27 quads as rejected and 32.34 quads as energy services. That is $65.8\,\%$ rejected, two thirds. Transport rejects the most, 22.35 quads of its 28.29 quads, and generation next, 19.21 quads. @exr:enu-useful-vn applies the same efficiencies to Vietnam.

## What a Sankey diagram does not show

A Sankey diagram of a year is a sum over the year. It does not show when the energy flows. The grid of Vietnam must meet the peak of a hot afternoon, not the mean, and Chapter 10 returns to this. It does not show where the energy flows. Many coal stations and dams stand far from the homes they feed, at the end of long lines. And it does not show what the energy costs, or the carbon dioxide that each band releases. Chapters 3 and 13 take up those questions.

::: check chk:enu-flows
1. A node of a Sankey diagram has an inflow of $\qty{80}{TW h}$ and two outflows. One is $\qty{52}{TW h}$. Find the other.
2. Explain why the final energy of Vietnam in 2023 is smaller than its total energy supply.
3. From @fig:enu-sectors, name the sector that used the most electricity, and the sector that used almost none.
4. Explain why the coke ovens of the balance seem to make energy, and why a real conversion cannot.
:::
