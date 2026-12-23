---
title: Real engines and power stations
---

How close do real power stations come to the limit of Carnot? The coal stations of @ex:eng-steam-limit reach about half of it. This section looks at the stations of a whole country and finds a second limit that fits them better. It also shows how a gas station gets near one half.

## The efficiency of the stations of a country

The Energy Information Administration of the United States publishes each year the *heat rate* of its power stations [@eia2025]. It is the heat of the fuel, in British thermal units, that a station burns for each kilowatt hour of electric energy it sends out. One kilowatt hour is 3412.14 British thermal units, so the efficiency is 3412.14 divided by the heat rate. The EIA counts the heat of the fuel with the water in its smoke condensed. That is up to a tenth more than a station can use.

| Kind of station | Heat rate (Btu per kW.h) | Efficiency |
| --- | --- | --- |
| Coal, steam turbine | 10040 | 0.340 |
| Natural gas, steam turbine | 10293 | 0.332 |
| Natural gas, gas turbine | 10975 | 0.311 |
| Natural gas, engines | 8853 | 0.385 |
| Natural gas, combined cycle | 7535 | 0.453 |
| Nuclear, steam turbine | 10443 | 0.327 |

The table gives the mean of each kind of station in 2025, from tests at full load [@eia2025]. @fig:eng-stations a shows that these numbers hardly changed from 2015 to 2025. Steam stations of every fuel sit near one third. The gas stations of the combined cycle stand out near 0.45, and they improved from 0.446 to 0.453 over the ten years.

::: figure fig:eng-stations {fig=t1-06-stations width=1}
(a) The efficiency of the power stations of the United States from 2015 to 2025, from their tested heat rates [@eia2025]. The lines are gas stations of the combined cycle, coal and nuclear steam stations, and gas turbines. (b) Three stations of @tbl:eng-ca: the Carnot limit, the efficiency at the largest power, $1 - \sqrt{T_\mathrm{c}/T_\mathrm{h}}$, and the efficiency observed [@curzon1975].
:::

Why are the nuclear stations below the coal ones? Their steam is cooler. The water in most reactors must stay liquid under high pressure. That keeps the steam near \qty{300}{°C}, against about \qty{550}{°C} in a coal station (@tbl:eng-ca). A lower $T_\mathrm{h}$ gives a lower Carnot limit by @eq:eng-carnot, and the real station follows its limit down.

## A limit for an engine that must give power

A Carnot engine takes in its heat with its gas at the temperature of the hot reservoir. With no difference of temperature, heat flows infinitely slowly. So the Carnot engine gives its high efficiency at zero power, and no one would build it. A real station must let heat flow fast, through a difference of temperature, and that difference costs efficiency.

Take the opposite extreme. If the gas of the engine sat at the temperature of the cold reservoir, the heat would flow in fast. But the engine would then work between equal temperatures and give no work. Between the two extremes lies a largest power. In 1975 Curzon and Ahlborn took an engine that is ideal inside. Heat flows in and out of it at rates in proportion to the differences of temperature. They found its efficiency at that point [@curzon1975]:
$$ \eta_\mathrm{CA} = 1 - \sqrt{\frac{T_\mathrm{c}}{T_\mathrm{h}}} . $$ {#eq:eng-ca}
@exr:eng-ca-derive leads you through the derivation. The result, like the Carnot efficiency, depends on the two temperatures and on nothing else.

| Station | $T_\mathrm{c}$ | $T_\mathrm{h}$ | $\eta_\mathrm{C}$ | $\eta_\mathrm{CA}$ | Observed |
| --- | --- | --- | --- | --- | --- |
| West Thurrock, coal (England) | \qty{25}{°C} | \qty{565}{°C} | 0.644 | 0.404 | 0.36 |
| CANDU, nuclear (Canada) | \qty{25}{°C} | \qty{300}{°C} | 0.480 | 0.279 | 0.30 |
| Larderello, geothermal (Italy) | \qty{80}{°C} | \qty{250}{°C} | 0.325 | 0.178 | 0.16 |

: Three power stations of the 1970s: their temperatures and their efficiencies, from the paper of Curzon and Ahlborn [@curzon1975]. The two limits come from @eq:eng-carnot and @eq:eng-ca, with the temperatures in kelvins. {#tbl:eng-ca}

The observed efficiencies lie far below the Carnot limits and close to $\eta_\mathrm{CA}$ (@fig:eng-stations b). The model is simple, and real stations are not designed only for the largest power, so the close fit is partly luck. Yet the lesson holds. An engine that must deliver power cannot have the Carnot efficiency, and the square root gives a fair guess of what it will do.

::: example ex:eng-ca (The efficiency of a station at its largest power)
Find the Curzon-Ahlborn efficiency of the station of @ex:eng-steam-limit, with steam at \qty{820}{K} and a river at \qty{290}{K}.

*Solve.* By @eq:eng-ca, $\eta_\mathrm{CA} = 1 - \sqrt{290/820} = 1 - \sqrt{0.354} = 1 - 0.595 = 0.405$.

*Check.* The Carnot limit was 0.646. The coal stations of the United States reach 0.34 [@eia2025], a little below $\eta_\mathrm{CA}$, as West Thurrock and Larderello do in @tbl:eng-ca.
:::

## The combined cycle

A gas turbine burns its fuel at a far higher temperature than a steam boiler can stand. It squeezes air, burns gas in it and lets the hot gas drive the blades of a turbine. Its gas leaves still at several hundred degrees Celsius. A gas turbine by itself thus wastes much of its heat, and the table gives it only 0.311.

The combined cycle puts that hot exhaust to use. It raises steam for a second engine, a steam turbine, which gives its heat to a river or the air. Let the gas turbine have the efficiency $\eta_1$. It turns $\eta_1 Q_\mathrm{h}$ into work and sends $(1 - \eta_1)Q_\mathrm{h}$ to the steam cycle. That cycle turns a share $\eta_2$ of it into work. The two works add, so the efficiency of the pair is
$$ \eta = \eta_1 + \eta_2\,(1 - \eta_1) . $$ {#eq:eng-combined}
A gas turbine with $\eta_1 = 0.35$ and a steam cycle with $\eta_2 = 0.30$ give $0.35 + 0.30 \times 0.65 = 0.545$, more than either. The pair works between the flame of the gas turbine and the cold water of the steam cycle. So its Carnot limit is higher than that of either engine by itself. The mean of the EIA, 0.453, is lower. It includes older stations, and it counts the heat of the water in the smoke, which no station can use.

::: check chk:eng-real
1. A station has a heat rate of 9000 British thermal units for each kilowatt hour. Find its efficiency.
2. Find the Carnot efficiency and the Curzon-Ahlborn efficiency between \qty{900}{K} and \qty{300}{K}.
3. A gas turbine with $\eta_1 = 0.40$ feeds a steam cycle with $\eta_2 = 0.35$. Find the efficiency of the pair.
4. Why does a Carnot engine give no power?
:::
