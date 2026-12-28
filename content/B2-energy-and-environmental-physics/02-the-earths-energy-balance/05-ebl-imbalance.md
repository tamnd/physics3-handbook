---
title: Heat capacity and the imbalance
---

The balance of @sec:ebl-balance is a steady state. It says where a planet settles, not how fast it gets there. When the sunlight or the air changes, the planet is out of balance for a while, and it warms or cools. The rate depends on how much heat it must store to change its temperature. This section adds that heat capacity, finds the time a planet takes to settle, and reads how far the Earth is from balance today.

## The heat capacity of the climate

Wind and waves stir the top of the ocean. They keep a layer some tens of metres deep at nearly one temperature, the mixed layer. Below it the water is colder and mixes with the surface only slowly. To warm the surface of the sea by a kelvin, the whole mixed layer must warm with it.

::: definition def:ebl-heat-capacity (Climate heat capacity)
The **climate heat capacity** $c_\mathrm{a}$ is the energy that warms one square metre of the surface, with the layer that warms with it, by one kelvin. For a mixed layer of water of depth $H$, density $\rho$ and specific heat capacity $c$,
$$ c_\mathrm{a} = \rho c H . $$ {#eq:ebl-ca}
Its unit is $\mathrm{J/(m^2 K)}$.
:::

Take a mixed layer of $H = \qty{70}{m}$, a model value, with $\rho = \qty{1000}{kg/m^3}$ and $c = \qty{4180}{J/(kg K)}$. Then $c_\mathrm{a} = \qty{1000}{kg/m^3} \times \qty{4180}{J/(kg K)} \times \qty{70}{m} = \qty{2.93e8}{J/(m^2 K)}$. The air above holds far less. Its whole mass is $\qty{5.1e18}{kg}$ [@williams2024earth], about $\qty{1.0e4}{kg}$ over each square metre. With $c = \qty{1004}{J/(kg K)}$, the whole column of air holds $\qty{1.0e7}{J/(m^2 K)}$, as much as $\qty{2.4}{m}$ of water. The ocean sets the pace.

## The equation of a warming planet

A planet with a heat capacity warms at the rate of the gap between what it takes in and what it sends out. Per square metre,
$$ c_\mathrm{a} \frac{\mathrm{d}T}{\mathrm{d}t} = F_\text{in} - F_\text{out} , $$ {#eq:ebl-warming}
with $F_\text{in} = (S_0/4)(1-\alpha)$ and $F_\text{out} = \sigma T^4$ for a black body. When the two sides match, $T$ stays at $T_\mathrm{e}$, as in @sec:ebl-balance.

A gap of $\qty{1}{W/m^2}$ warms the mixed layer of $\qty{70}{m}$ at $\qty{1}{W/m^2}/\qty{2.93e8}{J/(m^2 K)} = \qty{3.41e-9}{K/s}$. Over a year of $\qty{3.156e7}{s}$ that is $\qty{0.108}{K}$. A small gap, kept for decades, adds up to kelvins.

The gap does not stay fixed. As the planet warms it sends out more, and the gap closes. Near $T_\mathrm{e}$ the output rises in a straight line, with the slope of $\sigma T^4$:
$$ F_\text{out} \approx \sigma T_\mathrm{e}^4 + \lambda_\mathrm{c} (T - T_\mathrm{e}) , \qquad \lambda_\mathrm{c} = 4\sigma T_\mathrm{e}^3 . $$ {#eq:ebl-lambda}
At $T_\mathrm{e} = \qty{255.4}{K}$, $\lambda_\mathrm{c} = 4 \times \qty{5.670e-8}{W/(m^2 K^4)} \times (\qty{255.4}{K})^3 = \qty{3.78}{W/(m^2 K)}$. Each kelvin of warming sends out $\qty{3.78}{W/m^2}$ more. Chapter 3 names this slope the Planck response, and finds how the air changes it.

## The relaxation time

Let the absorbed sunlight rise by a step $\Delta F$, and write $\Delta T = T - T_\mathrm{e}$. @eq:ebl-warming with @eq:ebl-lambda becomes $c_\mathrm{a}\,\mathrm{d}\Delta T/\mathrm{d}t = \Delta F - \lambda_\mathrm{c}\Delta T$. This is the equation of a mug of tea that cools in a room, which T1 solves (T1, @eq:htr-cooling; math3:N4). The planet settles at $\Delta T_\infty = \Delta F/\lambda_\mathrm{c}$, where the gap is closed. From a start $T_0$ it moves towards the end $T_\infty$ as
$$ T(t) = T_\infty + (T_0 - T_\infty)\,e^{-t/\tau} , \qquad \tau = \frac{c_\mathrm{a}}{\lambda_\mathrm{c}} . $$ {#eq:ebl-relax}
The relaxation time $\tau$ is the time to close 63 percent of the way, since $1 - e^{-1} = 0.63$. For the mixed layer of $\qty{70}{m}$,
$$ \tau = \frac{\qty{2.93e8}{J/(m^2 K)}}{\qty{3.78}{W/(m^2 K)}} = \qty{7.75e7}{s} = \qty{2.46}{yr} . $$
@fig:ebl-step shows how the planet closes the gap after a step of $\qty{1}{W/m^2}$.

::: figure fig:ebl-step {fig=b2-02-step width=0.9 interactive=ebl-relax}
The warming of a model planet after the absorbed sunlight rises by a step of $\qty{1}{W/m^2}$ at $t = 0$, by @eq:ebl-relax. The mixed layer is $\qty{70}{m}$ deep and $\lambda_\mathrm{c} = \qty{3.78}{W/(m^2 K)}$, so $\tau = \qty{2.46}{yr}$. The dashed line is the end, $\qty{0.265}{K}$ above the start. The dotted lines mark 63 percent of the way at $t = \tau$. The thin line from the origin has the first slope, $\Delta F/c_\mathrm{a}$. In the moving figure sliders set the depth of the mixed layer and the step $\Delta F$.
:::

::: example ex:ebl-relax (A step of one watt)
The absorbed sunlight of the model planet rises by $\Delta F = \qty{1}{W/m^2}$ and stays there. Take $c_\mathrm{a} = \qty{2.93e8}{J/(m^2 K)}$ and $\lambda_\mathrm{c} = \qty{3.78}{W/(m^2 K)}$. Find the final warming, and the warming after 1 year and after 5 years.

*Estimate.* At first the planet warms at $\qty{0.108}{K}$ a year. The end is a little over a quarter of a kelvin. So it gets there in a few years.

*Solution.* The final warming is $\Delta T_\infty = \qty{1}{W/m^2}/\qty{3.78}{W/(m^2 K)} = \qty{0.265}{K}$. With $\tau = \qty{2.46}{yr}$, after 1 year $\Delta T = \qty{0.265}{K} \times (1 - e^{-1/2.46}) = \qty{0.265}{K} \times 0.334 = \qty{0.0885}{K}$. After 5 years $\Delta T = \qty{0.265}{K} \times (1 - e^{-5/2.46}) = \qty{0.265}{K} \times 0.869 = \qty{0.230}{K}$.

*Check.* After 1 year the warming is less than the $\qty{0.108}{K}$ of the first rate, because the output has already risen. After 5 years, two relaxation times, the gap has closed by 87 percent.
:::

The relaxation time grows with the depth of the layer. A pond of $\qty{2}{m}$ settles in weeks, and the mixed layer in a few years. The deep ocean, which takes up heat over centuries, makes the real Earth slower still. The model of a single layer also takes $\lambda_\mathrm{c}$ from a black body. The real Earth sends out less than this for each kelvin, because warm air holds more water vapour, and that makes $\tau$ longer. Chapter 3 follows both effects.

## The imbalance today

The CERES record of @sec:ebl-albedo measures both sides of the balance from space, month by month.

::: definition def:ebl-imbalance (Earth's energy imbalance)
The **Earth's energy imbalance** $F_\text{net}$ is the sunlight absorbed by the whole Earth less the infrared it sends to space, per square metre of its surface and over a year or more. When $F_\text{net} > 0$ the Earth gains energy.
:::

Over 2001 to 2022 the mean was $\qty{1.05}{W/m^2}$, and every year was above zero (@fig:ebl-ex-years). @fig:ebl-imbalance shows the months. They swing by about $\qty{10}{W/m^2}$ either way with the seasons. The mean over each 12 months removes the seasons. It ran from $\qty{0.16}{W/m^2}$ in the year to September 2002 to $\qty{2.19}{W/m^2}$ in the year to July 2023. The mean of 2012 to 2022, $\qty{1.33}{W/m^2}$, is larger than that of 2001 to 2011, $\qty{0.77}{W/m^2}$.

::: figure fig:ebl-imbalance {fig=b2-02-imbalance width=1}
The net flux into the Earth at the top of the air, sunlight in less sunlight and infrared out, from CERES for March 2000 to October 2023 [@loeb2018]. The upper graph gives each month. The lower graph gives the mean over the 12 months that end with each month, on a larger scale. The dashed lines mark the mean of 2001 to 2022, $\qty{1.05}{W/m^2}$.
:::

The radiometers of CERES see the changes of $F_\text{net}$ well, but not its size. The record ties its mean to the heat stored by the ocean, which floats measure as they dive and rise [@ceres2026dqs]. So the size of the gap, about $\qty{1}{W/m^2}$, comes from the ocean, and its changes from month to month come from CERES.

## Where the heat goes

Von Schuckmann and colleagues added up the heat stored by the ocean, the land, the ice and the air [@vonschuckmann2023]. From 1971 to 2020 the Earth gained $\qty{381}{ZJ}$, with an error of $\qty{61}{ZJ}$. A zettajoule is $\qty{1e21}{J}$. Spread over the surface of $\qty{5.10e14}{m^2}$ and the 50 years, that is an imbalance of $\qty{0.47}{W/m^2}$. The paper gives $\qty{0.48}{W/m^2}$, with an error of $\qty{0.1}{W/m^2}$. For 2006 to 2020 they found $\qty{0.76}{W/m^2}$, closer to the CERES record. @fig:ebl-heat-store shows where the heat went.

::: figure fig:ebl-heat-store {fig=b2-02-heat-store width=0.85}
Where the energy gained by the Earth from 1971 to 2020 went, $\qty{381}{ZJ}$ in all, from the shares of von Schuckmann and colleagues [@vonschuckmann2023]. The ocean took 89 percent, the land 6 percent, the melting of ice 4 percent and the air 1 percent.
:::

The ocean took $0.89 \times \qty{381}{ZJ} = \qty{339}{ZJ}$. The air took only 1 percent, $\qty{3.8}{ZJ}$. Yet that small share warms the whole air by $\qty{3.8e21}{J}/(\qty{5.1e18}{kg} \times \qty{1004}{J/(kg K)}) = \qty{0.74}{K}$. The ocean, with $\qty{1.4e21}{kg}$ of water [@williams2024earth], warms far less for each joule. So the thermometers in the air show the warming first, while the ocean stores almost all of it.

::: check chk:ebl-imbalance
1. Find the climate heat capacity of a mixed layer of $\qty{50}{m}$.
2. Find the relaxation time of that layer with $\lambda_\mathrm{c} = \qty{3.78}{W/(m^2 K)}$, in years.
3. A planet has no ocean, and only its air stores heat, $\qty{1.0e7}{J/(m^2 K)}$. Find its relaxation time in days.
4. From @fig:ebl-imbalance, say whether the Earth gained or lost energy in the year to July 2023, and at what rate.
:::
