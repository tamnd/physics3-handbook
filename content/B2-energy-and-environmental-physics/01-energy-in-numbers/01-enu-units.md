---
title: Energy, power and their units
---

Energy statistics use a crowd of units. A bill counts kilowatt hours, a food label kilocalories, and a report on the world exajoules or tonnes of oil. All of them measure one thing, energy, and the factors between them are fixed numbers. This section collects those factors, and turns an energy spread over a day or a year into a power.

## Energy and power

Energy is what a force transfers when it does work, or what flows as heat from a hot body to a cold one. Its unit is the joule. Power is the rate at which energy is transferred (M1, @def:power). A transfer of $\Delta E$ in a time $\Delta t$ has the mean power $P = \Delta E/\Delta t$ (S15, @eq:pwr-power), measured in watts, $\qty{1}{W} = \qty{1}{J/s}$.

The two are easy to mix up in speech, and statistics keep them apart. A power station has a power, say $\qty{1.0}{GW}$. The electricity that it sends out in a year is an energy. A country has an energy for each year, and it is also a mean power, the energy divided by the hours of the year. Most of this chapter goes back and forth between the two.

## The units of statistics

A joule is small: it lifts an apple by about a metre. So bills count energy in the kilowatt hour, the energy of $\qty{1}{kW}$ for one hour (S15, @eq:pwr-kwh):
$$ \qty{1}{kW h} = \qty{1000}{W} \times \qty{3600}{s} = \qty{3.6}{MJ} . $$ {#eq:enu-kwh}
S15 found that a kettle of $\qty{2.0}{kW}$ that runs for $\qty{3.0}{min}$ takes $\qty{0.10}{kW h}$, or $\qty{0.36}{MJ}$ (@ex:pwr-kettle). A country counts in terawatt hours. A terawatt hour is a thousand million kilowatt hours, $\qty{1}{TW h} = \qty{3.6}{PJ}$. Reports on the world count in exajoules, $\qty{1}{EJ} = \qty{1e18}{J} = \qty{277.8}{TW h}$.

Before electricity, the energy of a country was mostly coal and oil, and it was counted as tonnes of the fuel. A tonne of coal holds less energy than a tonne of oil, and coal from one mine differs from coal from another. So the agencies agreed on a fixed unit with the name of a fuel.

::: definition def:enu-toe (Tonne of oil equivalent)
The **tonne of oil equivalent** (toe) is the energy unit
$$ \text{1 toe} = \qty{41.868}{GJ} = \qty{11.63}{MW h} . $$ {#eq:enu-toe}
It is near the heat that a tonne of crude oil gives when it burns, but it is fixed by agreement, not measured. A million of them is a megatonne of oil equivalent, Mtoe.
:::

The International Energy Agency counts in toe, and so do the energy balances of Vietnam. @tbl:enu-units collects the factors.

| Unit | In joules | In kilowatt hours | Where you meet it |
| --- | --- | --- | --- |
| joule (J) | 1 | $2.778 \times 10^{-7}$ | physics |
| kilocalorie (kcal) | 4184 | $1.162 \times 10^{-3}$ | food labels |
| megajoule (MJ) | $10^{6}$ | 0.2778 | fuels, food |
| kilowatt hour (kW h) | $3.6 \times 10^{6}$ | 1 | electricity bills |
| tonne of oil equivalent (toe) | $4.1868 \times 10^{10}$ | 11 630 | national statistics |
| terawatt hour (TW h) | $3.6 \times 10^{15}$ | $10^{9}$ | countries |
| exajoule (EJ) | $10^{18}$ | $2.778 \times 10^{11}$ | the world |

: The units of energy in statistics, with their factors. The kilocalorie is the one of food labels, 4.184 kJ. {#tbl:enu-units}

::: example ex:enu-convert (A country in three units)
In 2025 Vietnam used $\qty{1305}{TW h}$ of primary energy [@owid2026energy]. Give it in exajoules and in megatonnes of oil equivalent.

*Estimate.* An exajoule is near $\qty{300}{TW h}$, so the energy is a little over 4 EJ. A toe is near $\qty{12}{MW h}$, so the energy is near $1300/12 \approx 110$ Mtoe.

*Solution.* Each terawatt hour is $\qty{3.6}{PJ}$, so
$$ \qty{1305}{TW h} = 1305 \times \qty{3.6}{PJ} = \qty{4698}{PJ} = \qty{4.70}{EJ} . $$
One toe is $\qty{11.63}{MW h}$, and $\qty{1305}{TW h}$ is $1305 \times 10^{6}$ MW h. So the energy is $1305 \times 10^{6}/11.63 = 112.2 \times 10^{6}$ toe, or 112 Mtoe.

*Check.* The world used about 167 000 TW h in 2025, which is 600 EJ. Vietnam is then $4.70/600$, near $0.8\,\%$ of the world, with $1.2\,\%$ of its people. Both units give the same ratio, as they must.
:::

## Energy per day as a power

A power that stays on transfers an energy each day. Turn it round, and an energy each day is a mean power. The energy of $\qty{1}{kW h}$ each day, spread over the 24 hours, is
$$ \qty{1}{kW h/d} = \frac{\qty{1000}{W h}}{\qty{24}{h}} = \qty{41.7}{W} . $$ {#eq:enu-kwh-day}
So a home that uses $\qty{5}{kW h}$ of electricity a day draws a mean power of about $\qty{210}{W}$. David MacKay wrote his book on the energy of Britain in kW h a day for each person [@mackay2009]. He chose that unit because a reader can picture a kilowatt hour. This chapter gives the power of a person in watts, and the conversion is @eq:enu-kwh-day.

A year has 8760 hours, or 8784 in a leap year. A power of $\qty{1}{W}$ for a year is $\qty{8.76}{kW h}$, and a power station of $\qty{1.0}{GW}$ that runs all year sends out $\qty{8.76}{TW h}$. The same factor turns the energy of a country in a year into its mean power.

## A scale of energies

The energies of daily life and of whole countries are many powers of ten apart. @fig:enu-scale puts them on one axis, where each step of the scale is a factor of ten. A phone battery holds about $\qty{15}{W h}$. A kettle takes $\qty{0.10}{kW h}$. The food of a day is $\qty{2.32}{kW h}$. The world used about $\qty{1.7e14}{kW h}$ in 2025.

::: figure fig:enu-scale {fig=b2-01-scale width=1}
Energies from a phone charge to the world in a year, on a logarithmic axis in kilowatt hours. The phone battery is a model value. The person in Vietnam, Vietnam and the world are the primary energy of 2025 [@owid2026energy]. The power station of $\qty{1}{GW}$ runs for the 8760 hours of a year.
:::

The phone and the world are 16 powers of ten apart. Between the food of a day and the energy of one person in Vietnam for a day there is a factor of 15. That factor is the subject of the next section.

::: check chk:enu-units
1. Change $\qty{0.50}{EJ}$ into terawatt hours.
2. A home uses $\qty{150}{kW h}$ of electricity in a month of 30 days. Find its mean power in watts.
3. Give 1 Mtoe in terawatt hours.
4. Mark each as an energy or a power: a bill of 300 kW h; one kilowatt hour each day; the output of a power station of $\qty{1.0}{GW}$; the yearly use of a country.
:::
