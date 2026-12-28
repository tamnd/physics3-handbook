---
title: "Lab: the electricity of a home in a day"
---

The numbers of this chapter so far come from tables. In this lab you find one of your own, the electricity of your home in one day. You read the meter of the home each hour, and you measure the largest appliances one at a time with a plug-in meter. Then you set your home beside the mean of Vietnam.

::: lab lab:enu-home-day (The electricity of a home in a day) {kind=home kit=phone}
*Goal.* Find the electricity of a home in one day from its meter, and split it among the appliances. Then compare the home per person with the mean of Vietnam.

*Kit.* The electricity meter of the home, which shows kilowatt hours to $\qty{0.1}{kW h}$. A plug-in power meter, which goes between a socket and an appliance and shows watts and kilowatt hours to $\qty{0.01}{kW h}$. A notebook, or a phone to photograph the meter.

::: safety
Only plug the meter into a socket, and the appliance into the meter. Use the plug-in meter only for appliances that have a plug and draw less than its rated current. Never open the electricity meter, a plug, a socket or the board of the home. A water heater or an air conditioner that is wired in has no plug: read its power from its label instead. Do not run an air conditioner with a window open. Ask an adult of the home before you start.
:::

*Method.* @fig:enu-lab-kit shows the two meters.

1. *The home.* Read the meter of the home every hour on the hour, from 6:00 to 23:00, and once more at 6:00 the next morning. Write down each reading and the time.
2. *The fridge.* Put the plug-in meter on the fridge for 24 hours, and read the kilowatt hours at the end.
3. *One use each.* Move the plug-in meter to the kettle for one boil and to the rice cooker for one meal. Then move it to the air conditioner for one hour at night. Write the kilowatt hours of each.
4. *The rest.* For an appliance without a plug, write its power from its label and the time it runs.
5. *The day.* Note the number of people at home, and each time the large appliances run.

::: figure fig:enu-lab-kit {fig=b2-01-lab-kit width=0.85}
The kit of the home lab, not to scale. At the left, the electricity meter of the home shows $\qty{4826.4}{kW h}$, to $\qty{0.1}{kW h}$. At the right, a plug-in meter between a socket and a kettle shows the power in watts and the energy to $\qty{0.01}{kW h}$. The readings are simulated.
:::

*Analysis.* The difference of two readings of the home meter is the energy of the hour between them. Divided by the hour, it is the mean power of the hour. The meter shows tenths of a kilowatt hour, so each reading is low by up to $\qty{0.1}{kW h}$. Each difference may then be off by $\qty{0.1}{kW h}$ either way. A difference over one hour carries an error of $\qty{0.1}{kW}$ in the mean power. The day as a whole, from 6:00 to 6:00, is a single difference, with the same error of $\qty{0.1}{kW h}$.

The sum of the appliances measured one at a time, scaled to the times they ran, should be less than the meter. The gap is everything you did not measure: lamps, fans, a television, chargers and the standby of many devices.

*Sample record.* The record below is simulated, not measured. It is for a model home of four people in Hanoi on a hot day of June, with an air conditioner in one bedroom. Use it to test your analysis before you take your own data. The meter of the home read as follows.

| Time | 6:00 | 7:00 | 8:00 | 9:00 | 10:00 | 11:00 | 12:00 | 13:00 | 14:00 | 15:00 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Reading (kW h) | 4826.4 | 4826.6 | 4826.7 | 4827.1 | 4827.3 | 4827.7 | 4827.8 | 4828.0 | 4828.1 | 4828.2 |

| Time | 16:00 | 17:00 | 18:00 | 19:00 | 20:00 | 21:00 | 22:00 | 23:00 | 6:00 next day |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Reading (kW h) | 4828.5 | 4828.6 | 4829.0 | 4829.3 | 4830.8 | 4831.1 | 4831.3 | 4832.0 | 4837.0 |

The plug-in meter gave $\qty{1.10}{kW h}$ for the fridge in 24 hours and $\qty{0.12}{kW h}$ for one boil of the kettle. It gave $\qty{0.32}{kW h}$ for one meal in the rice cooker and $\qty{0.65}{kW h}$ for one hour of the air conditioner. The water heater is wired in. Its label says $\qty{2.5}{kW}$, and it ran for half an hour from 19:00. The kettle boiled twice, the rice cooker cooked twice, and the air conditioner ran from 22:00 to 6:00.

The day. From 6:00 to 6:00 the home used $4837.0 - 4826.4 = \qty{10.6}{kW h}$, a mean power of $\qty{10.6}{kW h}/\qty{24}{h} = \qty{0.442}{kW}$. @fig:enu-lab-hours shows the power of each hour. It is low by day, peaks at $\qty{1.5}{kW}$ in the hour of the water heater, and stays high all night with the air conditioner.

::: figure fig:enu-lab-hours {fig=b2-01-lab-hours width=0.9}
The simulated meter readings of the home lab as the mean power of each hour from 6:00 to 23:00. The night from 23:00 to 6:00 is one mean. The bars show the error of $\qty{0.1}{kW}$ that the tenths of the meter give to each hour. The dashed line is the mean power of the fridge, $\qty{0.046}{kW}$. The readings are simulated, not measured.
:::

The appliances. The air conditioner ran 8 hours, $8 \times \qty{0.65}{kW h} = \qty{5.20}{kW h}$. The water heater used $\qty{2.5}{kW} \times \qty{0.5}{h} = \qty{1.25}{kW h}$. Cooking took $2 \times 0.12 + 2 \times 0.32 = \qty{0.88}{kW h}$, and the fridge $\qty{1.10}{kW h}$. Together that is $\qty{8.43}{kW h}$, and the rest of the home used $10.6 - 8.43 = \qty{2.17}{kW h}$, with the error of $\qty{0.1}{kW h}$ of the meter. @fig:enu-lab-sankey draws the day as a Sankey diagram. The air conditioner took $5.20/10.6 = 49\,\%$ of it.

::: figure fig:enu-lab-sankey {fig=b2-01-lab-sankey width=0.85}
The Sankey diagram of the simulated day of the home lab, to scale. The air conditioner takes $\qty{5.20}{kW h}$ of the $\qty{10.6}{kW h}$ of the meter, and the rest of the home $\qty{2.17}{kW h}$. The water heater takes $\qty{1.25}{kW h}$, the fridge $\qty{1.10}{kW h}$ and cooking $\qty{0.88}{kW h}$. The readings are simulated, not measured.
:::

Per person. The four people used $10.6/4 = \qty{2.65}{kW h}$ each. In 2023 the homes of Vietnam used $\qty{2.34}{kW h}$ of electricity a day for each person (@sec:enu-estimates). So on a hot day the model home used $2.65/2.34 = 1.13$ times the mean. The electricity of all of Vietnam was $\qty{8.36}{kW h}$ a day for each person in 2025 (@ex:enu-estimates). The home is $2.65/8.36 = 32\,\%$ of it; factories, shops and offices use the rest.

*Model.* The meter counts final energy at the home. Where it came from coal or gas, the fuel behind it was about three times as much, by the node of @ex:enu-node. One hot day is not a year. In winter the air conditioner is off, and the day of the home may be half as large. The hourly readings also hide the short peaks: the kettle draws about $\qty{2}{kW}$ for three minutes, but its hour shows only $\qty{0.12}{kW h}$ above the base.

*Questions.* Compare your home per person with the mean of $\qty{2.34}{kW h}$ a day, and name the appliance that explains most of the difference. Find the share of the fridge in your day, and compare it with the sample record. On a night without the air conditioner, read the meter when the home goes to sleep and again in the morning. Divide the difference by the hours between to find the base load of your home, and explain why one hour would be too short.
:::

The lab gives two numbers that the exercises use. The model home of four used $\qty{10.6}{kW h}$ in a hot day of June, $\qty{2.65}{kW h}$ for each person. Its air conditioner used $\qty{5.20}{kW h}$ of it in a night.
