---
title: The pressure of the air
---

A weather app shows a number such as $\qty{1008}{hPa}$ beside the temperature, and most people skip it. Yet that number is the weight of all the air above each square metre around you, and its changes can warn of a storm a day ahead. To read it well we need three things. We need to know what a barometer measures, how the number swings on a quiet day, and how it falls when a storm comes.

## What the barometer reads

Chapter 7 found that the air at the ground carries the weight of the whole column above it (@sec:bol-pressure). About ten tonnes of air stand on each square metre (@ex:bol-air-mass). Weather reports give the pressure in hectopascals: $\qty{1}{hPa} = \qty{100}{Pa}$, so the standard pressure $\qty{101.325}{kPa}$ is $\qty{1013.25}{hPa}$. A [hectopascal]{.idx} is the old millibar under a new name, so old books and new apps agree.

A barometer reads the pressure where it stands, the station pressure. It falls as you climb, by @eq:bol-hydrostatic. Air at $\qty{30}{°C}$ near the ground has the density $\qty{1.16}{kg/m^3}$, so the pressure falls by $\rho g = \qty{11.4}{Pa}$, about $\qty{0.11}{hPa}$, for each metre up. A phone carried from the ground floor to the tenth floor sees the pressure drop by about $\qty{3}{hPa}$. A station in Đà Lạt, $\qty{1500}{m}$ up, reads near $\qty{850}{hPa}$ on any day.

So the raw readings of two stations at different heights cannot be compared. Weather services turn each reading into the pressure that the station would have at sea level. They take the air below it at the temperature of the station. That pressure is what maps and airports use. Airports call it QNH, and it is the number of the METAR reports in this chapter. For a station at the height $z$, the air of one temperature of @eq:bol-isothermal gives
$$ p_0 = p\,e^{z/H} , \qquad H = \frac{RT}{Mg} , $$ {#eq:wth-sea-level}
where $p$ is the station pressure and $H$ the scale height of @eq:bol-scale-height.

::: example ex:wth-sea-level (A barometer high in a tower)
A phone on the fortieth floor of a tower in Hanoi, $\qty{120}{m}$ above the sea, reads $\qty{1000.0}{hPa}$. The air is at $\qty{30}{°C}$. What is the pressure at sea level?

*Estimate.* At about $\qty{0.11}{hPa}$ for each metre, $\qty{120}{m}$ of air adds about $\qty{13}{hPa}$. The answer is near $\qty{1013}{hPa}$.

*Solution.* The scale height at $T = \qty{303.15}{K}$ is
$$ H = \frac{RT}{Mg} = \frac{\const{R} \times \qty{303.15}{K}}{\qty{0.02896}{kg/mol} \times \qty{9.807}{m/s^2}} = \qty{8874}{m} . $$
Then @eq:wth-sea-level gives
$$ p_0 = \qty{1000.0}{hPa} \times e^{120/8874} = \qty{1000.0}{hPa} \times 1.01362 = \qty{1013.6}{hPa} . $$

*Check.* The standard atmosphere of @eq:bol-standard gives $\qty{1014.4}{hPa}$, and air at $\qty{15}{°C}$ gives $\qty{1014.3}{hPa}$. The temperature of the column changes the answer by less than $\qty{1}{hPa}$ for so short a column.
:::

## Highs and lows

A weather map draws lines through the places with the same sea-level pressure, every $\qty{4}{hPa}$. These lines are [isobars]{.idx}, and @fig:wth-map sketches a map with them. Where the pressure is higher than all around, the map writes H for a high. Where it is lower, it writes L for a low. Air is pushed from high pressure toward low pressure, harder where the isobars crowd together.

::: figure fig:wth-map {fig=b1-11-map width=0.9}
A sketch of a weather map, not of a real day. Isobars every $\qty{4}{hPa}$ ring a low (L) and a high (H). The arrows show the wind near the ground. In the northern half of the Earth it turns anticlockwise around a low and clockwise around a high. It crosses the isobars at a small angle toward the low.
:::

The air does not flow straight down the slope of pressure. The Earth turns under it, and in the northern half of the Earth this turns moving air to the right. The wind ends up blowing nearly along the isobars, anticlockwise around a low and clockwise around a high. Near the ground, friction slows the wind, and it crosses the isobars at a small angle toward the low. So air flows into a low near the ground and must go up there. Rising air makes clouds, as @sec:wth-lapse-rate shows, and that is why lows bring bad weather.

Hanoi lies between two great pressure systems that take turns. In winter, cold dense air over Siberia and China builds a vast high, and Hanoi sits on its southern edge. In summer the land of Asia heats up, and a broad low lies over the continent. The METAR reports of Noi Bai, the airport of Hanoi, show the swing [@smith2011]. The mean pressure of January 2024 was $\qty{1019.8}{hPa}$, and the mean of July was $\qty{1002.6}{hPa}$. The difference, $\qty{17}{hPa}$, is about $\qty{175}{kg}$ more air on each square metre in winter.

## The daily tide of the air

Watch a barometer on a calm day, and the needle does not stand still. @fig:wth-tide shows it for a whole year of reports. For each month we take the mean pressure of each hour of the day and subtract the mean of the month. What is left is the swing that repeats every day.

::: figure fig:wth-tide {fig=b1-11-tide width=1}
The daily tide of the pressure at Noi Bai, Hanoi, in 2024 [@smith2011]. For January, April and July, each curve gives the mean pressure (QNH) of each local hour minus the mean of the month. The pressure is highest near 9:00 and lowest near 16:00, with a smaller second high near 22:00.
:::

The pattern is the same in every month. The pressure is highest at 9:00 to 10:00 and lowest at 16:00. A smaller second high comes near 22:00 to 23:00, and a shallow low before dawn. From the highest hour to the lowest, the swing is $\qty{4.2}{hPa}$ in January, $\qty{5.2}{hPa}$ in April and $\qty{3.3}{hPa}$ in July. Over the year the mean high is $+\qty{2.1}{hPa}$ at 9:00 and the mean low $-\qty{2.3}{hPa}$ at 16:00.

This is a [pressure tide]{.idx}, but the Moon does not drive it. Its highs come at the same hours of the clock all year, so they follow the Sun. Each morning sunlight warms the air, at the ground and high up, where ozone and water vapour absorb it. The whole atmosphere rings like a bell struck once a day, and it rings most strongly with a period of 12 hours. Maps from weather stations around the world show this tide of twelve hours [@dai1999]. In the tropics it swings by 1 to $\qty{1.3}{hPa}$ each way, with peaks near 10:00 and 22:00. Over land a once-daily swing adds to it, and together they make the curves of @fig:wth-tide.

The tide matters when you read a barometer. A fall of $\qty{4}{hPa}$ from 10:00 to 16:00 is a normal afternoon in Hanoi, not a storm. To see the weather, compare the reading with the reading at the same hour the day before.

## A cold surge in January

Now look at a week when the weather changed. @fig:wth-week shows the reports of Noi Bai from 18 to 26 January 2024.

::: figure fig:wth-week {fig=b1-11-week width=1}
A cold surge at Noi Bai, 18 to 26 January 2024, local time [@smith2011]. (a) The pressure. (b) The temperature $T$ and the dew point $T_\mathrm{d}$. Late on 20 January the wind turns from the south-east to the north-east, the air cools and dries, and the pressure climbs for three days.
:::

Until the evening of 20 January a south-east wind brought warm, damp air from the sea. The temperature swung between $\qty{20}{°C}$ at night and $\qty{27}{°C}$ in the afternoon. The pressure rose and fell with the daily tide, between $\qty{1011}{hPa}$ and $\qty{1018}{hPa}$. The lowest reading came at 15:00 on 19 January, the hour of the afternoon low of the tide. Between 21:00 and midnight on 20 January the wind swung to the north-east, a little rain fell, and the air cooled by 4 degrees. By the night of 22 January the temperature was $\qty{11}{°C}$, and the pressure stood at $\qty{1028}{hPa}$. It reached $\qty{1032}{hPa}$ at 9:30 on 24 January.

The boundary between the warm air and the cold air is a [cold front]{.idx}. Behind it, cold air from the high over China spread south along the ground. Cold air is denser than warm air at the same pressure, so a column of it weighs more. The rise of $\qty{21}{hPa}$ runs from a low of the daily tide to a high, and about $\qty{4}{hPa}$ of it is the tide. The other $\qty{17}{hPa}$ is about $\qty{170}{kg}$ more air on each square metre. The dew point fell too, from $\qty{20}{°C}$ to about $\qty{4}{°C}$, which @sec:wth-humidity explains. @sec:wth-storms comes back to this front.

## Typhoon Yagi

Typhoon Yagi was the strongest tropical cyclone of 2024 [@wmo2025asia]. At its peak, on 5 September over the South China Sea, its centre had the pressure $\qty{915}{hPa}$, and its winds blew at 105 knots. It crossed Hainan Island and made landfall in northern Viet Nam on 7 September, then weakened fast over land. @fig:wth-yagi shows what the airport of Hanoi saw.

::: figure fig:wth-yagi {fig=b1-11-yagi width=1 interactive=wth-yagi}
Typhoon Yagi at Noi Bai, 6 to 9 September 2024, local time [@smith2011]. (a) The pressure (solid), and the pressure with the daily tide of September taken away (dashed). The lowest reading is $\qty{985}{hPa}$ at 18:00 and 18:30 on 7 September. (b) The mean wind (line) and the gusts (dots).
:::

On 6 September the pressure still swung with the tide, between $\qty{997}{hPa}$ and $\qty{1002}{hPa}$. On the morning of 7 September it read $\qty{997}{hPa}$ at 9:00. Then it fell by about $\qty{1}{hPa}$ each hour, to $\qty{985}{hPa}$ at 18:00. The mean wind rose to $\qty{15.4}{m/s}$, and gusts reached $\qty{24.7}{m/s}$, about $\qty{90}{km/h}$. As the storm passed, the wind turned from the north-west through the north to the east. By the night of 8 September the pressure was back above $\qty{1000}{hPa}$.

Part of that fall was the tide. The mean tide of September is $+\qty{1.9}{hPa}$ at 9:00 and $-\qty{1.9}{hPa}$ at 18:00. So even a calm day would have lost $\qty{3.8}{hPa}$ between these hours. The dashed curve of @fig:wth-yagi a takes the tide away, and the fall of the storm itself stands out.

::: example ex:wth-yagi-fall (The air that the storm took away)
The pressure at Noi Bai fell from $\qty{997}{hPa}$ at 9:00 to $\qty{985}{hPa}$ at 18:00 on 7 September 2024. How much of the fall was the storm, and how much air did it take from the column above each square metre?

*Estimate.* The tide gives about $\qty{4}{hPa}$ of the fall, so the storm gave about $\qty{8}{hPa}$. Each hectopascal is $\qty{100}{Pa}$, the weight of about $\qty{10}{kg}$ on a square metre. The storm took about $\qty{80}{kg}$ from each square metre.

*Solution.* The fall is $\qty{12}{hPa}$. The tide changes from $+\qty{1.9}{hPa}$ to $-\qty{1.9}{hPa}$, which is $\qty{3.8}{hPa}$ of it. The storm gave $\Delta p = 12 - 3.8 = \qty{8.2}{hPa} = \qty{820}{Pa}$. The pressure is the weight of the column on each square metre, so the mass that left each square metre is
$$ \frac{\Delta p}{g} = \frac{\qty{820}{Pa}}{\qty{9.807}{m/s^2}} = \qty{84}{kg/m^2} . $$

*Check.* At $\qty{985}{hPa}$ the column still holds $\qty{98500}{Pa}/g = \qty{10040}{kg}$ on each square metre. The storm at Hanoi removed less than one percent of the air. In the eye at sea, $\qty{915}{hPa}$ means about a tenth of the air was gone.
:::

::: check chk:wth-pressure
1. A phone on the ground floor reads $\qty{1008.0}{hPa}$. What does it read on the tenth floor, $\qty{30}{m}$ higher, in air at $\qty{30}{°C}$?
2. A barometer in Hanoi reads $\qty{1010}{hPa}$ at 10:00 and $\qty{1006}{hPa}$ at 16:00. Is a storm coming? What reading would tell you more?
3. Why do weather maps use the sea-level pressure and not the pressure that each station reads?
:::
