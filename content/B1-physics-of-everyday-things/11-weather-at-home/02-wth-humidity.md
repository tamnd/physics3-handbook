---
title: Water in the air
---

In late winter Hanoi can be wet without a drop of rain. Floors sweat, walls drip, and the washing never dries. A week earlier, at much the same temperature, the air felt dry and sharp. The difference is the water vapour in the air, which we cannot see. This section measures it with two numbers, the relative humidity and the dew point, and finds when drops must form.

## The pressure of the vapour

Air is a mix of gases, and each gas in a mix adds its own partial pressure to the total, by Dalton's law (@eq:gas-dalton). Water vapour is one of these gases. We write its partial pressure $p_\mathrm{v}$, the [vapour pressure]{.idx} of the air. By @eq:gas-partial it is the total pressure times the fraction of the molecules that are water. On a summer afternoon in Hanoi, $p_\mathrm{v}$ is about $\qty{30}{hPa}$ out of about $\qty{1005}{hPa}$. So 3 molecules in 100 are water.

The vapour cannot grow without limit. Chapter 7 found that above a flat surface of water, the vapour stops at the saturation vapour pressure $p_\mathrm{s}(T)$ (@def:bol-saturation). If the air holds more, the extra vapour turns into drops on any surface it finds. The ratio of what the air holds to what it could hold is the number that weather reports give.

::: definition def:wth-relative-humidity (Relative humidity)
The **relative humidity** $\varphi$ of air at the temperature $T$ compares the partial pressure of its water vapour with the saturation pressure at $T$:
$$ \varphi = \frac{p_\mathrm{v}}{p_\mathrm{s}(T)} . $$ {#eq:wth-rh}
It is given in percent. Air with $\varphi = 100\,\%$ is saturated.
:::

The relative humidity depends on the temperature as much as on the water. Warm the air, and $p_\mathrm{s}$ grows while $p_\mathrm{v}$ stays, so $\varphi$ falls. Cool it, and $\varphi$ rises.

## A formula for the saturation pressure

To find $\varphi$ we need $p_\mathrm{s}$ at any temperature. A table works, but meteorologists use a formula. In 1844 Gustav Magnus measured the vapour pressure of water and fitted his data with an exponential of a ratio [@magnus1844]. With the coefficients that fit modern data best [@alduchov1996] it reads
$$ p_\mathrm{s}(T) = \qty{6.1094}{hPa} \times \exp\left(\frac{17.625\,T}{243.04 + T}\right) , $$ {#eq:wth-magnus}
with $T$ the number of degrees Celsius. This is the [Magnus formula]{.idx}. At $\qty{0}{°C}$ the exponential is 1, and $p_\mathrm{s} = \qty{6.11}{hPa}$.

How good is it? @fig:wth-saturation a draws the saturation pressure of the data set `water-properties` [@lemmon2026], and panel b the error of the formula against it. From $\qty{0}{°C}$ to $\qty{50}{°C}$ the formula stays within $0.26\,\%$ of the data. At $\qty{30}{°C}$ the data give $\qty{42.47}{hPa}$ and the formula $\qty{42.37}{hPa}$. That is far better than any weather report needs. The formula also has the shape that the law of Clausius and Clapeyron (@eq:bol-cc) predicts, as @exr:wth-magnus-cc shows.

::: figure fig:wth-saturation {fig=b1-11-saturation width=1 interactive=wth-dew-point}
(a) The saturation vapour pressure of water from $\qty{0}{°C}$ to $\qty{40}{°C}$ [@lemmon2026], with the air of @ex:wth-dew-point. At $\qty{30}{°C}$ and $\varphi = 70\,\%$ the vapour pressure is $\qty{29.7}{hPa}$. The curve falls to that pressure at $\qty{23.9}{°C}$, the dew point. (b) The error of the Magnus formula @eq:wth-magnus against the data, in percent.
:::

## The dew point

Now cool a sample of air without adding or removing water, at the same total pressure. Its vapour pressure stays the same, while $p_\mathrm{s}$ falls with the temperature. At some temperature the two meet, and the air is saturated. Cool it further, and drops form. In @fig:wth-saturation a, cooling moves the point of the air to the left until it hits the curve.

::: definition def:wth-dew-point (Dew point)
The **dew point** $T_\mathrm{d}$ of air is the temperature at which it becomes saturated when cooled with its pressure and its water unchanged. Its vapour pressure is the saturation pressure at the dew point: $p_\mathrm{v} = p_\mathrm{s}(T_\mathrm{d})$.
:::

So the dew point measures the water itself, whatever the temperature. With @eq:wth-rh the relative humidity is $\varphi = p_\mathrm{s}(T_\mathrm{d})/p_\mathrm{s}(T)$. Put the Magnus formula into this ratio, take the logarithm and solve for $T_\mathrm{d}$:
$$ T_\mathrm{d} = \frac{243.04\,u}{17.625 - u} , \qquad u = \ln\varphi + \frac{17.625\,T}{243.04 + T} , $$ {#eq:wth-dew-point}
again with the temperatures in degrees Celsius and $\varphi$ as a fraction.

::: example ex:wth-dew-point (A glass on a summer afternoon)
The air is at $\qty{30}{°C}$ with $\varphi = 70\,\%$. How cold must a glass of water be before drops form on it?

*Estimate.* Near room temperature $p_\mathrm{s}$ doubles about every $\qty{12}{K}$ (@sec:bol-boiling-point). We need $p_\mathrm{s}$ to fall to 0.7 of its value, about half of a halving, so about $\qty{6}{K}$ lower. The dew point is near $\qty{24}{°C}$.

*Solution.* By @eq:wth-magnus, $p_\mathrm{s}(30) = \qty{42.37}{hPa}$, so $p_\mathrm{v} = 0.70 \times 42.37 = \qty{29.66}{hPa}$. For @eq:wth-dew-point,
$$ u = \ln 0.70 + \frac{17.625 \times 30}{243.04 + 30} = -0.3567 + 1.9365 = 1.5799 , $$
$$ T_\mathrm{d} = \frac{243.04 \times 1.5799}{17.625 - 1.5799} = \qty{23.9}{°C} . $$

*Check.* @eq:wth-magnus at $\qty{23.9}{°C}$ gives $\qty{29.6}{hPa}$, the vapour pressure of the air. Water from the tap in a Hanoi summer is near $\qty{28}{°C}$, so the glass stays dry. Add ice, and it fogs well before the water reaches $\qty{0}{°C}$.
:::

The rule works the other way too. Air that is warmed keeps its dew point and loses relative humidity.

::: example ex:wth-warmed (A cool morning warms up)
At dawn the air is at $\qty{10}{°C}$ with $\varphi = 90\,\%$. By the afternoon it has warmed to $\qty{25}{°C}$ and gained no water. What is its relative humidity now?

*Estimate.* Between $\qty{10}{°C}$ and $\qty{25}{°C}$, $p_\mathrm{s}$ doubles a little more than once. So $\varphi$ falls to a little less than half, near $40\,\%$.

*Solution.* By @eq:wth-magnus, $p_\mathrm{s}(10) = \qty{12.26}{hPa}$ and $p_\mathrm{s}(25) = \qty{31.62}{hPa}$. The vapour pressure is $0.90 \times 12.26 = \qty{11.03}{hPa}$ and does not change. Then
$$ \varphi = \frac{\qty{11.03}{hPa}}{\qty{31.62}{hPa}} = 0.349 = 34.9\,\% . $$

*Check.* The dew point stays at $\qty{8.4}{°C}$ all day, by @eq:wth-dew-point. The relative humidity fell by more than half, though no water left the air.
:::

Dew, mist and damp walls all come from the same step: something cools air below its dew point. On a clear night the grass loses heat to the sky and cools below the dew point of the air, and dew forms on it. A glass of iced water does the same in a minute. T1 shows why water must leave the air then: above saturation the vapour has the higher chemical potential (@ex:phs-evaporation). In Hanoi, the damp days of late winter that people call nồm come after a cold spell. Walls and floors are still cold when warm, damp air comes in from the sea. Its dew point is above the temperature of the walls, and water runs down them. @exr:wth-nom follows one such week in the data.

## One day of humidity

@fig:wth-day returns to 5 July 2024, the day of the opening. Panel a draws the two pressures of @eq:wth-rh from the reports, with the Magnus formula. The vapour pressure $p_\mathrm{s}(T_\mathrm{d})$ hardly changes all day; it stays between 30 and $\qty{36}{hPa}$. The saturation pressure at the air temperature climbs from $\qty{34}{hPa}$ at dawn to $\qty{56}{hPa}$ in the early afternoon.

::: figure fig:wth-day {fig=b1-11-day width=1}
One day of humidity at Noi Bai, 5 July 2024, from the half-hourly reports [@smith2011]. (a) The saturation pressure at the temperature of the air, and the vapour pressure, both by @eq:wth-magnus. (b) The relative humidity: $94\,\%$ at dawn, $53\,\%$ from 13:30 to 14:30.
:::

So the relative humidity of panel b falls from $94\,\%$ at dawn to $53\,\%$ at 13:30, though the water in the air stays the same. At dawn the air was within one degree of its dew point, and the 6:00 report gave mist. The steps in the curve come from the reports: they give $T$ and $T_\mathrm{d}$ in whole degrees. Near $\qty{25}{°C}$, $p_\mathrm{s}$ grows by about $6\,\%$ for each kelvin. So a dew point that may be wrong by half a degree gives $\varphi$ to about $\pm 3\,\%$. For the water in the air, the dew point is the better number to quote.

## Damp heat

Why does $\qty{34}{°C}$ in Hanoi feel worse than $\qty{34}{°C}$ in a desert? The body sheds its heat in hot weather by sweating, and the sweat cools the skin only when it evaporates (@sec:bdy-keeping-warm). The rate at which water leaves the skin is set by a gap. It is the difference between the vapour pressure at the wet skin, near $p_\mathrm{s}(\qty{35}{°C}) = \qty{56}{hPa}$, and that of the air. In dry air the gap is wide. On 5 July at 13:00 the air held $\qty{30}{hPa}$, so the gap was only about half as wide. Much of the sweat dripped off instead of cooling.

The **heat index** puts a number on this. Steadman built a model of a clothed person walking in the shade, who loses heat through the skin and the breath [@steadman1979]. For each temperature and humidity he found the temperature of drier air that would feel the same. The US National Weather Service computes the heat index with a fit to his tables in degrees Fahrenheit [@rothfusz1990; @nws2022heatindex]. @fig:wth-heat-index draws it in degrees Celsius.

::: figure fig:wth-heat-index {fig=b1-11-heat-index width=0.9}
The heat index of the US National Weather Service against the temperature of the air, for relative humidities of 40, 60 and $80\,\%$ [@nws2022heatindex]. The dashed line marks a heat index equal to the temperature. The dot is Noi Bai at 13:00 on 5 July 2024: $\qty{34}{°C}$ and $56\,\%$, with a heat index of $\qty{41}{°C}$.
:::

At 13:00 on 5 July the air was at $\qty{34}{°C}$ with the dew point $\qty{24}{°C}$, so $\varphi = 56\,\%$ and the heat index was $\qty{41}{°C}$. At $\qty{35}{°C}$ and $60\,\%$ it is $\qty{45}{°C}$, ten degrees above the air. The index assumes shade and a light wind. In full sun the body takes in much more heat, and the real strain is higher than the number says.

::: check chk:wth-humidity
1. Air at $\qty{25}{°C}$ holds water vapour at $\qty{15.8}{hPa}$, and $p_\mathrm{s}(25) = \qty{31.7}{hPa}$. What is its relative humidity?
2. On 5 July 2024 the relative humidity fell from $94\,\%$ to $53\,\%$ between dawn and the early afternoon. Did the air lose water? What happened?
3. A can from the fridge, at $\qty{8}{°C}$, fogs at once in Hanoi in July. In the cold surge of January 2024, with the dew point $\qty{4}{°C}$, it stays dry. Why?
:::
