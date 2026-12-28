---
title: Problems
---

Give each answer with the number of significant figures of the data. Unless a problem says otherwise, take $g = \qty{9.807}{m/s^2}$, $M = \qty{0.02896}{kg/mol}$ for dry air and $M_\mathrm{w} = \qty{0.018015}{kg/mol}$ for water. Use the Magnus formula @eq:wth-magnus for the saturation pressure.

## The pressure of the air

::: exercise exr:wth-dalat (The barometer in Đà Lạt) {level=1 kind=computation}
A barometer in Đà Lạt, $\qty{1500}{m}$ above the sea, reads $\qty{850}{hPa}$ on a morning when the air is at $\qty{18}{°C}$. (a) Find the scale height $H$ of air at this temperature. (b) Use @eq:wth-sea-level to find the sea-level pressure that the weather service reports. (c) What fraction of the air of the Earth lies below Đà Lạt?
:::

::: exercise exr:wth-air-mass (The weight of a low) {level=1 kind=computation}
(a) Find the mass of the air above each square metre at $\qty{1013}{hPa}$ and at $\qty{985}{hPa}$, the low of Typhoon Yagi at Noi Bai. (b) By what percentage does the low hold less air? (c) Find the change of the force of the air on a roof of $\qty{60}{m^2}$. Why does the roof not lift off?
:::

::: exercise exr:wth-tide-rule (A rule that the tide can fool) {level=2 kind=data}
A rule of thumb says that a fall of more than $\qty{3}{hPa}$ in three hours warns of bad weather. In September, the daily tide at Noi Bai (@fig:wth-tide) is $+\qty{1.23}{hPa}$ at 11:00, $-\qty{1.52}{hPa}$ at 14:00 and $-\qty{1.94}{hPa}$ at 17:00. (a) By how much does the tide by itself lower the reading from 11:00 to 14:00? (b) A barometer falls by $\qty{4}{hPa}$ from 11:00 to 14:00. How much of the fall is the weather? (c) It falls by another $\qty{4}{hPa}$ from 14:00 to 17:00. How much of this fall is the weather? Which of the two falls should worry you?
:::

::: exercise exr:wth-yagi-back (After the storm) {level=2 kind=data}
After Typhoon Yagi, the pressure at Noi Bai rose from $\qty{985}{hPa}$ at 18:00 on 7 September 2024 to $\qty{994}{hPa}$ at midnight (@fig:wth-yagi). The September tide is $-\qty{1.86}{hPa}$ at 18:00 and $+\qty{0.79}{hPa}$ at midnight. (a) Find the mean rate of rise in hectopascals per hour. (b) How much of the rise was the tide, and how much the weather? (c) How much air came back above each square metre? Compare it with the $\qty{84}{kg}$ that left in the nine hours before the low (@ex:wth-yagi-fall).
:::

## Water in the air

::: exercise exr:wth-twenty (A cool room) {level=1 kind=computation}
The air in a room is at $\qty{20}{°C}$ with a relative humidity of $50\,\%$. (a) Find the saturation pressure and the vapour pressure. (b) Find the dew point with @eq:wth-dew-point. (c) A can from the fridge at $\qty{5}{°C}$ and a glass of tap water at $\qty{15}{°C}$ stand on the table. On which one does water form?
:::

::: exercise exr:wth-afternoon (A hot afternoon) {level=1 kind=data}
At 14:00 on 5 July 2024 Noi Bai reported $\qty{35}{°C}$ with the dew point $\qty{24}{°C}$. (a) Find the relative humidity. (b) In the evening the air keeps its vapour and cools to $\qty{30}{°C}$. What is the relative humidity then? (c) Compare your answers with @fig:wth-day.
:::

::: exercise exr:wth-magnus-cc (Magnus meets Clausius and Clapeyron) {level=3 kind=derivation}
(a) Take the logarithm of @eq:wth-magnus and show that its slope is
$$ \frac{\mathrm{d}\ln p_\mathrm{s}}{\mathrm{d}t} = \frac{17.625 \times 243.04}{(243.04 + t)^2} , $$
where $t$ is the temperature in degrees Celsius that @eq:wth-magnus calls $T$. (b) The slope @eq:bol-cc-slope of Clausius and Clapeyron gives $\mathrm{d}\ln p_\mathrm{s}/\mathrm{d}T = L_\mathrm{v}M_\mathrm{w}/(RT^2)$. Compare the two slopes at $\qty{0}{°C}$, $\qty{20}{°C}$ and $\qty{40}{°C}$, where $L_\mathrm{v}$ is 2.501, 2.453 and $\qty{2.406}{MJ/kg}$. (c) With a constant $L_\mathrm{v}$ the slope would fall as $1/T^2$. Show that the Magnus slope falls faster, and explain from the values of $L_\mathrm{v}$ why that suits the data.
:::

::: exercise exr:wth-nom (Damp walls) {level=2 kind=data}
@fig:wth-exr-nom shows the temperature and the dew point at Noi Bai from 23 January to 2 February 2024. The daily mean dew point was $\qty{10.2}{°C}$ on 29 January, $\qty{13.0}{°C}$ on 30 January, $\qty{15.6}{°C}$ on 31 January and $\qty{17.8}{°C}$ on 1 February. Suppose that the thick walls and tiled floors of a house have stayed at $\qty{12}{°C}$ after the cold week. (a) On which day did water first form on them? (b) On 1 February, find the vapour pressure of the air and the saturation pressure at the wall. What fraction of its vapour does air give up when it cools at the wall? (c) Should you open the windows on such a day? Give a reason from the graph.
:::

::: figure fig:wth-exr-nom {fig=b1-11-exr-nom width=1}
The temperature (upper line) and the dew point (lower line) at Noi Bai from 23 January to 2 February 2024 [@smith2011]. After a cold week, warm damp air arrives, and the dew point climbs by about $\qty{10}{K}$ in four days. The bar marks the days with fog.
:::

::: exercise exr:wth-ac-water (Water from an air conditioner) {level=2 kind=computation}
An air conditioner draws in room air at $\qty{30}{°C}$ with a relative humidity of $70\,\%$. About $\qty{150}{m^3}$ of this air passes each hour close to the cold coil, and leaves it saturated at $\qty{12}{°C}$. (a) Find the mass of vapour in each cubic metre of the room air, with $\rho_\mathrm{v} = p_\mathrm{v}M_\mathrm{w}/(RT)$. (b) The pressure stays the same, so the fraction of the molecules that are water falls in the ratio $p_\mathrm{s}(\qty{12}{°C})/p_\mathrm{v}$. What fraction of the vapour stays in the air? (c) How many litres of water run out of the drain pipe each hour?
:::

::: exercise exr:wth-heat (Which afternoon is worse) {level=1 kind=data}
Use @fig:wth-heat-index. (a) Read the heat index at $\qty{32}{°C}$ and $80\,\%$. (b) One afternoon is at $\qty{36}{°C}$ and $40\,\%$, another at $\qty{32}{°C}$ and $70\,\%$. Estimate the heat index of each. Which one is harder on the body? (c) Why does a fan help less on a damp day than on a dry day at the same temperature?
:::

## Rising air

::: exercise exr:wth-two-bases (Two days, two skies) {level=1 kind=computation}
(a) Use @eq:wth-cloud-base to find the cloud base on two days. On the first the air is at $\qty{30}{°C}$ with the dew point $\qty{22}{°C}$. On the second it is at $\qty{25}{°C}$ with the dew point $\qty{24}{°C}$. (b) What does the sky look like on the second day? (c) A paraglider pilot rides rising bubbles up to the cloud base. Which day is better for a long flight?
:::

::: exercise exr:wth-parcel-rise (A parcel at 13:00) {level=2 kind=computation}
At 13:00 on 5 July 2024 a parcel leaves the ground at $\qty{34}{°C}$ with the dew point $\qty{24}{°C}$. Take $\Gamma_\mathrm{dp} = \qty{1.9}{K/km}$. (a) Find its temperature and its dew point $\qty{500}{m}$ up. (b) At what height do they meet? (c) What is its temperature there? (d) Compare your height with the base of $\qty{1250}{m}$ that the airport reported.
:::

::: exercise exr:wth-cp (Heat capacity from the shape of a molecule) {level=2 kind=derivation}
(a) For an ideal gas, $c_p - c_V = R/M$ and $\gamma = c_p/c_V$. Show that $c_p = \gamma R/((\gamma - 1)M)$, and find $c_p$ of dry air with $\gamma = 1.4$. (b) Find the dry lapse rate of an atmosphere of pure argon, with $\gamma = 5/3$ and $M = \qty{0.03995}{kg/mol}$, under the same $g$. (c) Argon differs from air in two ways: its atoms are heavier than the molecules of air, and they cannot spin. Explain in words how each makes the lapse rate larger.
:::

::: exercise exr:wth-mountain (The wind of Laos) {level=3 kind=computation}
In early summer, a west wind crosses the Trường Sơn range from Laos into central Vietnam. People call it gió Lào, the wind of Laos, and it is hot and dry. @fig:wth-exr-mountain sketches the path. The air starts at the foot of the ridge, $\qty{200}{m}$ up, at $\qty{27}{°C}$ with the dew point $\qty{23}{°C}$. It climbs to the crest at $\qty{1700}{m}$ and comes down to the coast at sea level. Inside the cloud the rising air cools by only about $\qty{5}{K/km}$, since the vapour that condenses gives up its latent heat. The rain falls out on the slope. (a) At what height does the cloud form, and what is the temperature there? (b) Find the temperature at the crest. (c) The air that comes down is clear, so it warms at the dry rate. Find its temperature at the coast. (d) At the crest the dew point equals the temperature. On the way down the dew point rises by about $\qty{1.8}{K/km}$. Find the relative humidity at the coast, and compare it with that at the foot.
:::

::: figure fig:wth-exr-mountain {fig=b1-11-exr-mountain width=0.85}
Damp air crosses a ridge. It starts at the foot, $\qty{200}{m}$ up, at $\qty{27}{°C}$ with the dew point $\qty{23}{°C}$. It rises over the crest at $\qty{1700}{m}$ and comes down to the coast at sea level. A cloud sits on the slope that faces the wind, and rain falls from it. The sketch is not to scale.
:::

## Clouds and fog

::: exercise exr:wth-kelvin (Drops on nothing) {level=1 kind=computation}
A drop of pure water of radius $r$ grows only in air whose vapour pressure is above saturation by the fraction $\qty{1.1}{nm}/r$ (@sec:wth-clouds). (a) Find that fraction, in percent, for $r = \qty{0.05}{µm}$, $\qty{0.5}{µm}$ and $\qty{5}{µm}$. (b) The air in a cloud is $0.5\,\%$ above saturation. What is the smallest drop of pure water that can grow in it? (c) Drops start on grains of sea salt far smaller than your answer to (b). What does the salt do?
:::

::: exercise exr:wth-bottle-hard (A harder squeeze) {level=2 kind=computation}
Repeat @ex:wth-bottle with a harder squeeze. The saturated air at $\qty{25.0}{°C}$ is held at $\qty{108.0}{kPa}$ and released fast to $\qty{101.3}{kPa}$. (a) Find the temperature after the release. (b) Find the vapour pressure and the dew point after the release. (c) By how many kelvins is the air below its dew point? Compare with the gentler squeeze of the example. (d) Now the bottle is opened slowly, so that the air stays at $\qty{25.0}{°C}$. What is its relative humidity after the release, and does a cloud form?
:::

::: exercise exr:wth-fog-night (A night of fog) {level=2 kind=data}
@fig:wth-exr-fog shows the reports of Noi Bai from 18:00 on 1 February to 12:00 on 2 February 2024. The wind was $\qty{2.1}{m/s}$ or less all night. (a) At 18:00 the air was at $\qty{21}{°C}$ with the dew point $\qty{18}{°C}$. Find the cloud base by @eq:wth-cloud-base and compare it with the reported $\qty{427}{m}$. (b) From 2:00 to 9:00 the airport reported fog. What does the rule give when $T = T_\mathrm{d}$, and what did the airport report? (c) At 12:00 the air was at $\qty{23}{°C}$ with the dew point $\qty{20}{°C}$, and the base was reported at $\qty{305}{m}$. Explain in a sentence or two how the fog went.
:::

::: figure fig:wth-exr-fog {fig=b1-11-exr-fog width=1}
A night of fog at Noi Bai, 1 to 2 February 2024, local time [@smith2011]. (a)~The temperature $T$ and the dew point $T_\mathrm{d}$ in the hourly reports. (b)~The reported height of the lowest cloud. The band marks the hours with fog, when the airport could not see the sky and gave the height to which it could see upward.
:::

::: exercise exr:wth-thunder-climb (How fast a storm cloud climbs) {level=3 kind=estimation}
Cloud air leaves its base at $\qty{1}{km}$ at the temperature of the air around, $\qty{24}{°C}$. Inside the cloud it cools by $\qty{4.5}{K/km}$, while the air around cools by $\qty{6.0}{K/km}$. (a) How much warmer than the air around is the cloud air at $\qty{5}{km}$? (b) The upward force on each kilogram of warm air is about $g\,\Delta T/T$. Find it at $\qty{5}{km}$. (c) Estimate the work done on each kilogram from $\qty{1}{km}$ to $\qty{5}{km}$, and the speed it would reach if none of it were lost. (d) Measured upward winds in thunderstorms are often 10 to $\qty{20}{m/s}$. Name one thing that takes away part of the speed.
:::

## Fronts and storms

::: exercise exr:wth-surge-depth (The depth of the January surge) {level=2 kind=data}
In the cold surge of January 2024 (@fig:wth-week), the pressure at Noi Bai rose by $\qty{21}{hPa}$ in three days. It went from about $\qty{1011}{hPa}$ at the afternoon low of the tide to $\qty{1032}{hPa}$ near its morning high. About $\qty{4}{hPa}$ of the rise is the tide. The night temperature fell by $\qty{9}{K}$, to $\qty{11}{°C}$. (a) Use the model of @ex:wth-front-depth to find the depth of the cold air. (b) Compare it with the depth of the front of 19 March. (c) The model of one layer gives too large a depth here. Name two things that it leaves out.
:::

::: exercise exr:wth-front-slope (Under the wedge) {level=1 kind=computation}
A cold front rises $\qty{1}{m}$ for each $\qty{80}{m}$ along the ground. (a) How far behind the front at the ground is the cold air $\qty{1.5}{km}$ deep? (b) The front moves at $\qty{30}{km/h}$. How long after the front passes your home is the cold air that deep above you? (c) Why do the cloud and the rain of a cold front last for a shorter time than those of a warm front?
:::

::: exercise exr:wth-yagi-where (Where was Yagi?) {level=2 kind=data}
At Noi Bai on 7 and 8 September 2024 the wind blew from $300°$ at 14:00, from $350°$ at 20:00, from $50°$ at 22:00 and from $120°$ at 6:00 the next morning (@fig:wth-yagi-turn). (a) Use the rule of Buys Ballot, with the wind turned $30°$ in towards the low, to find the direction of the low at each time. (b) Sketch the path of the low past the airport. (c) Had the centre passed to the north of the airport, which way would the wind have turned?
:::

::: exercise exr:wth-typhoon-rain (The heat in the rain) {level=2 kind=computation}
A typhoon drops $\qty{100}{mm}$ of rain in a day over a disc of radius $\qty{100}{km}$. (a) Find the mass of the rain. (b) Find the latent heat released when that much vapour condenses, with $L = \qty{2.45}{MJ/kg}$. (c) Find the mean power in watts. How many power stations of $\qty{1}{GW}$ would match it?
:::

## The lab

::: exercise exr:wth-lab-cup (How good is the cup?) {level=2 kind=data}
Use the sample readings of @lab:wth-home-station, or your own. (a) For each day find the cup reading minus the airport dew point. Find the mean and the standard deviation. (b) The cup reads low because its wall is warmer than the water. If you add the mean of (a) back to each reading, how does the cloud base from the cup change? (c) Find the mean of the corrected base minus the reported base. Is the cup or the rounding of the airport report the larger source of error?
:::
