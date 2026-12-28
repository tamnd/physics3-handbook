---
title: Energy in numbers
---

::: figure fig:enu-opening {fig=b2-01-opening width=1}
The primary power of one person in 2025 [@owid2026energy]. It is the energy that a country used in the year, divided by its people and by the 8760 hours of the year. The dashed line near zero is the power of 2000 kcal of food a day, $\qty{97}{W}$. Each bar counts coal, oil, gas, nuclear, hydro, wind and solar, by the method of physical energy content of @sec:enu-primary-final. Wood and dung burnt at home are left out.
:::

A person eats about 2000 kilocalories a day. Spread over the 24 hours, that is a power of about $\qty{100}{W}$, the power of an old light bulb. In 2025 the mean person in the world used $\qty{2.31}{kW}$ of primary energy, more than twenty times as much. The mean person in Vietnam used $\qty{1.47}{kW}$, and the mean person in the United States $\qty{8.57}{kW}$. @fig:enu-opening compares eleven of these numbers with the power of food.

Where all that power goes is the question of this chapter. It is not in the body of each person. Most of it burns in power stations, engines, furnaces and stoves. A large part leaves them as heat before any of it does a job that a person wanted. To follow it we need numbers that we can compare: the energy of a meal, a tank of petrol, a power station and a country.

This chapter builds those numbers. We start with the units that energy statistics use, and turn any energy of a year into watts per person. Then we read the real numbers of the world, Vietnam and other countries, from 1965 to 2025. Then we split the energy of a country into primary, final and useful energy, and see that even the count of primary energy depends on a choice of method. Last we follow all the flows of Vietnam in one diagram, make estimates of our own, and measure the electricity of a home.

## Goals

After this chapter you can:

- move between the units of energy that statistics use (J, kW h, TW h, EJ and toe), and turn the energy of a year into a mean power in watts;
- turn the energy of a country into a power per person, and compare it with the power of food, with the year and the source of the data;
- read the growth of the energy and the electricity of Vietnam since 1965, and say what a mean over a country hides;
- tell primary, final and useful energy apart, and follow one kilowatt hour from coal to hot water with the losses at each step;
- explain the substitution method and the method of physical energy content, and compute the share of a source by both;
- read and draw the Sankey diagram of a country from its energy balance, and check that each node conserves energy;
- estimate the energy of a trip, a shower or a flight to within a factor of two, and check the estimate against a mean;
- measure the electricity of a home over a day, and compare it with the mean of the country.

## Are you ready?

This chapter uses power, the kilowatt hour and efficiency from S15, and the heat that warms water from T1. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:enu-ready
1. A lamp of $\qty{9.0}{W}$ stays on for $\qty{5.0}{h}$. Find the energy in joules and in kilowatt hours. (S15, @eq:pwr-kwh)
2. A motor takes in $\qty{500}{J}$ of electrical energy and does $\qty{400}{J}$ of work. Find its efficiency. (S15, @eq:pwr-efficiency)
3. A power station of efficiency 0.40 feeds a line of efficiency 0.95. Find the efficiency of the two together. (S15, @eq:pwr-chain)
4. Find the heat that warms $\qty{2.0}{kg}$ of water by $\qty{10}{K}$. Take $c = \qty{4.19}{kJ/(kg.K)}$. (T1, @eq:cal-specific)
:::

## Predict

A country used $\qty{1305}{TW h}$ of primary energy in a year, and it has 102 million people. Before you read on, write down a guess of the power of each person: near $\qty{100}{W}$, near $\qty{1500}{W}$ or near $\qty{15000}{W}$. Then guess the part of the energy of the coal burnt in a power station that ends as heat in the water of a kettle. @sec:enu-one-person answers the first question, and @sec:enu-primary-final the second.
