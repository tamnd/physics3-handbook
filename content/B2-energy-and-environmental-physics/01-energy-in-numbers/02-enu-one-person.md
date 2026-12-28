---
title: How much one person uses
---

A country of a hundred million people uses a thousand terawatt hours, and the number means little to anyone. Divide it by the people and by the hours of the year, and it becomes a power, like that of a kettle or a lamp. This section makes that division, and compares the result with the power of the food that a body burns.

## The power of food

A body turns food into heat and work all day. An adult who eats 2000 kcal a day, or $\qty{8370}{kJ}$ with $\qty{1}{kcal} = \qty{4.184}{kJ}$, runs at a mean power of
$$ P_\text{food} = \frac{2000 \times \qty{4184}{J}}{\qty{86400}{s}} = \qty{96.9}{W} . $$ {#eq:enu-food}
So a person is a source of heat of about $\qty{100}{W}$, like an old light bulb. The food of a day is $\qty{2.32}{kW h}$, the dot of food in @fig:enu-scale. The rest of this section measures the energy of a country against this $\qty{97}{W}$.

## Energy per person

The energy of a country goes into factories, lorries, homes, shops and power stations. Most of it never passes through the hands of a single person. Still, a fair way to compare a country of 100 million with one of 1.4 billion is to divide by the people.

::: definition def:enu-per-person (Energy per person)
The **energy per person** of a country is its primary energy in a year divided by its population. As a mean power,
$$ p = \frac{E}{N\, \Delta t} , $$ {#eq:enu-per-person}
where $E$ is the primary energy of the year, $N$ the number of people and $\Delta t$ the year, 8760 hours.
:::

Primary energy is the energy of the fuels and other sources before any conversion, and @sec:enu-primary-final defines it with care. In @eq:enu-per-person, an energy in kilowatt hours over a time in hours gives a power in kilowatts. The same $p$ can be written in kW h a day with @eq:enu-kwh-day.

::: example ex:enu-vietnam (One person in Vietnam)
In 2025 Vietnam used $\qty{1305.3}{TW h}$ of primary energy and had 101.6 million people [@owid2026energy]. Find the energy per person in kW h a year, as a mean power, and in kW h a day. Compare it with the power of food.

*Estimate.* A thousand terawatt hours over a hundred million people is ten thousand kilowatt hours each. A year is near ten thousand hours, so the power is near $\qty{1}{kW}$.

*Solution.* The energy of one person in the year is
$$ \frac{E}{N} = \frac{1305.3 \times 10^{9}\ \mathrm{kW\,h}}{101.6 \times 10^{6}} = \qty{12847}{kW h} . $$
Over the 8760 hours of the year, @eq:enu-per-person gives
$$ p = \frac{\qty{12847}{kW h}}{\qty{8760}{h}} = \qty{1.47}{kW} . $$
A day holds $12\,847/365 = 35.2$ kW h. The ratio to food is $1470/96.9 = 15$.

*Check.* With @eq:enu-kwh-day, $35.2 \times \qty{41.7}{W} = \qty{1.47}{kW}$, the same power. Each person in Vietnam has the energy of about 15 bodies working for them, day and night.
:::

The same division for the world in 2025 gives $\qty{166754}{TW h}$ over 8.232 billion people, $\qty{20257}{kW h}$ each, or $\qty{2.31}{kW}$. That is 24 times the power of food. @fig:enu-opening shows the spread between countries. A person in the United States runs at $\qty{8.57}{kW}$, in China $\qty{3.63}{kW}$ and in India $\qty{0.85}{kW}$. Vietnam, at $\qty{1.47}{kW}$, sits below the world mean and above India.

## Sixty years of growth

@fig:enu-per-person follows the energy per person since 1965. The axis is logarithmic, so equal steps up are equal factors, and a straight rise is a steady rate of growth.

::: figure fig:enu-per-person {fig=b2-01-per-person width=0.92 interactive=enu-per-person}
Primary energy per person as a mean power, from 1965 to 2025, on a logarithmic axis [@owid2026energy]. The dashed line is the power of food, $\qty{96.9}{W}$. The data count commercial fuels and electricity, not firewood that people gather. In the moving figure a slider sets the last year drawn, and the readout gives the power per person in that year.
:::

Three kinds of history show in the graph. The United States and the United Kingdom were rich in 1965 and have used less per person since about 2000. The United States fell from $\qty{10.6}{kW}$ in 2000 to $\qty{8.57}{kW}$, and the United Kingdom from $\qty{5.16}{kW}$ in 2000 to $\qty{2.87}{kW}$, near half. Its peak was $\qty{5.41}{kW}$ in 1973. Both use energy with less waste, and both bring in goods that are made elsewhere. China rose from $\qty{236}{W}$ in 1965 to $\qty{761}{W}$ in 1990 and $\qty{3.63}{kW}$ in 2025. It passed the United Kingdom in 2021.

Vietnam is the third kind. Through the war and the hard years after it, the energy per person stayed between 90 and $\qty{250}{W}$. In 1990 it was $\qty{116}{W}$, a little above the power of food. Since then it has grown more than tenfold, faster than that of any other country in the graph. The world mean rose slowly over the same years, from $\qty{1.42}{kW}$ in 1965 to $\qty{2.31}{kW}$.

## Electricity per person

Electricity is the part of the energy that a person meets most often, at the socket. @fig:enu-electricity gives the electricity generated in each country, divided by its people, as a mean power.

::: figure fig:enu-electricity {fig=b2-01-electricity width=0.92}
Electricity generated per person as a mean power, from 1985 to 2025, on a logarithmic axis [@owid2026energy]. The dashed line is the power of food, $\qty{96.9}{W}$. Vietnam crosses it between 2008 and 2009.
:::

In 1985 each person in Vietnam had $\qty{9.8}{W}$ of electricity, less than a small lamp. By 2025 it was $\qty{348}{W}$, from $\qty{310}{TW h}$ generated in the year. The line of Vietnam crossed the power of food between 2008 and 2009. China rose from $\qty{44}{W}$ to $\qty{853}{W}$ and passed the United Kingdom in 2018. The world mean is $\qty{441}{W}$.

The electricity per person is a quarter of the energy per person in Vietnam, since $348/1467 = 0.24$. The rest is coal and oil burned in power stations, factories, engines and stoves. A part of the coal also makes the electricity itself, and @sec:enu-primary-final counts that part.

## The people behind the mean

A mean can hide the spread. @fig:enu-population draws every country of 2024 as a bar. Its width is the population and its height the energy per person, so its area is the energy of the country. The bars are sorted from the lowest to the highest.

::: figure fig:enu-population {fig=b2-01-population width=0.95}
The countries of 2024, sorted by primary energy per person [@owid2026energy]. The width of each bar is the population, its height the power per person, and its area the energy of the country. The dashed line is the world mean, $\qty{2.29}{kW}$. Bars above $\qty{12}{kW}$, small countries such as Iceland and Qatar, are cut.
:::

The world mean in 2024 was $\qty{2.29}{kW}$, and 61 percent of the people lived in countries below it. The poorer half of the people, in the countries up to Indonesia, used 13 percent of the energy. The upper end holds a few small countries with cheap power and heavy industry. Iceland, which smelts aluminium with hydro and geothermal electricity, ran at $\qty{25}{kW}$ per person. A mean also hides the spread inside one country. A family in a city with a car and an air conditioner uses many times the energy of a family on a farm. @fig:enu-population cannot show that.

At the lower end the numbers fall below the power of food. Burundi shows $\qty{32}{W}$ per person and the Democratic Republic of the Congo $\qty{36}{W}$. People there do not live on a third of a day's food. The statistics count fuels that are traded, and leave out the wood and charcoal that families gather or make for cooking. In such countries most of the energy that people use is that wood, and the data miss it. So the left end of @fig:enu-population is too low, and a number below $\qty{97}{W}$ is a sign that a source is missing from the count.

::: check chk:enu-one-person
1. Thailand had 71.6 million people in 2025 and an energy per person of $\qty{2.22}{kW}$. Find its primary energy in the year in TW h.
2. Give the world mean of 2025, $\qty{2.31}{kW}$, in kW h a day.
3. From @fig:enu-per-person, name the country whose energy per person fell between 2000 and 2025 by about half.
4. Explain why the energy per person of Burundi in the data is below the power of food.
:::
