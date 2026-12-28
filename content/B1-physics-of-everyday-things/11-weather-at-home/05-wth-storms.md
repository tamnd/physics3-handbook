---
title: Fronts and storms
---

Most days the weather of Hanoi changes slowly, with the sun and the tide of @sec:wth-air-pressure. A few times each season it changes in an hour. The wind swings round, the temperature drops, the pressure jumps and rain starts. @sec:wth-air-pressure met two such days, the cold surge of January 2024 and Typhoon Yagi. This section explains them with the tools of the chapter: the weight of a column of air, the dew point, and the cooling of rising air.

## Two kinds of air

Air that sits for days over one region takes on its temperature and its water. Over Siberia in winter it becomes cold and dry. Over the South China Sea in summer it becomes warm and wet. Such a body of air, often a thousand kilometres across, is an [air mass]{.idx}. In winter the north-east monsoon pushes cold air masses south into Viet Nam, and in summer the south-west monsoon brings warm ones from the sea.

Two air masses do not mix fast. Where they meet, the change from one to the other is packed into a narrow zone.

::: definition def:wth-front (Weather front)
A **weather front** is the narrow boundary between two air masses of different temperature, and so of different density. At a [cold front]{.idx} the cold air moves forward and pushes under the warm air. At a [warm front]{.idx} the warm air moves forward and rides up over the cold air.
:::

The cold air is the denser, so it always lies underneath, as a wedge on the ground. By @eq:gas-density air at $\qty{19}{°C}$ and $\qty{1020}{hPa}$ has the density $\qty{1.216}{kg/m^3}$. Air at $\qty{23}{°C}$ and $\qty{1015}{hPa}$ has $\qty{1.194}{kg/m^3}$. The difference is only $2\,\%$, but it decides which air goes on top.

The surge of 20 January 2024 in @fig:wth-week was a cold front of this kind. Behind it the dew point fell from $\qty{20}{°C}$ to $\qty{4}{°C}$, the mark of an air mass from the dry north. A front in spring, when the cold air is weaker, shows the same steps in a few hours.

## The front of 19 March 2024

The nồm of @sec:wth-clouds ended with a cold front. @fig:wth-front shows five days of reports at Noi Bai around it. Before the front, from 16 to 18 March, the wind was a light breeze from the south-east, and $T$ and $T_\mathrm{d}$ were within a degree or two of each other.

::: figure fig:wth-front {fig=b1-11-front width=1}
A cold front at Noi Bai, 16 to 20 March 2024, local time [@smith2011]. (a)~The temperature $T$ and the dew point $T_\mathrm{d}$. (b)~The pressure, with arrows every six hours that show where the wind blows to. The dashed line marks the front, at 6:00 on 19 March.
:::

At 5:30 on 19 March it was $\qty{23}{°C}$ with a dew point of $\qty{22}{°C}$, and rain fell. At 6:00 the wind had swung to the north-east and risen from $\qty{1.5}{m/s}$ to $\qty{8.2}{m/s}$. The temperature had fallen to $\qty{20}{°C}$, and gusts reached $\qty{13.9}{m/s}$ by 7:30. By 10:00 it was $\qty{18}{°C}$ in showers, and the pressure had risen from $\qty{1016}{hPa}$ to $\qty{1022}{hPa}$. A day later the dew point was $\qty{15}{°C}$, the pressure $\qty{1025}{hPa}$, and the sky clear.

The rise of the pressure tells us how deep the cold air is. A layer of cold air of depth $D$ is denser than the warm air it replaces by the fraction $\Delta T/T$. Its extra weight adds $\Delta p = p\,(\Delta T/T)(D/H)$ to the pressure at the ground, with the scale height $H$ of @eq:wth-sea-level.

::: example ex:wth-front-depth (How deep is the cold air?)
From 5:30 to 10:00 on 19 March the pressure at Noi Bai rose by $\qty{6}{hPa}$, and the temperature fell by $\qty{5}{K}$, to $\qty{18}{°C}$. How deep was the cold air behind the front?

*Estimate.* The cold air is $2\,\%$ denser. Adding a few hectopascals, a few tenths of a percent of the weight of the whole air, needs a layer one or two tenths as deep as $H$, a kilometre or so.

*Solution.* Part of the rise is the daily tide. In March it lifts the pressure from $\qty{-0.25}{hPa}$ at 5:00 to $\qty{2.75}{hPa}$ at 10:00, a rise of $\qty{3}{hPa}$. So the front gave $\Delta p = \qty{3}{hPa}$. At $T = \qty{291.15}{K}$ the scale height is $H = RT/(M g) = \qty{8520}{m}$. Then
$$ D = \frac{\Delta p}{p}\,\frac{T}{\Delta T}\,H = \frac{3}{1016} \times \frac{291.15}{5} \times \qty{8520}{m} = \qty{1.5}{km} . $$

*Check.* After the front the airport saw cloud with its base at $\qty{1036}{m}$ at 7:00 and $\qty{1494}{m}$ at 8:00. That cloud sits near the top of the cold wedge, where the warm air rides over it, at the depth we found.
:::

## Why a front brings cloud

The cold wedge is thin. A cold front rises about one metre for each 50 to 100 metres along the ground, and a warm front about one metre for each 200 [@wallace2006]. @fig:wth-front-section shows the shape with the height stretched. The warm air ahead of a cold front is pushed up the slope of the wedge. As it rises it cools at the dry rate of @sec:wth-lapse-rate until it reaches its dew point, and then cloud forms.

::: figure fig:wth-front-section {fig=b1-11-front-section width=1}
A cold front in cross-section, drawn, with the height stretched about 50 times. The cold air (left) moves to the right and pushes under the warm, damp air. The warm air rises over the wedge, cools, and forms cloud and rain above the front. Not to scale.
:::

The warm air need not rise far. On the morning of 19 March it had $T - T_\mathrm{d} = \qty{1}{K}$, so by @eq:wth-cloud-base its cloud base was about $\qty{125}{m}$ up. Pushed $\qty{1.5}{km}$ up the wedge, it rose far above its cloud base and rained. Behind the front the dry, cold air has a much higher cloud base, and the sky clears. A warm front climbs so gently that its cloud arrives first as high, thin cloud, hundreds of kilometres ahead of the rain.

## Inside a typhoon

A typhoon is a low that feeds on the warm sea. Over water warmer than about $\qty{26}{°C}$, air spirals in towards the centre along the surface and picks up vapour. Near the centre it rises in a ring of tall cloud, the eyewall, and the vapour condenses. The latent heat warms the air of the core. In the middle, in the eye, air sinks slowly and the sky can be clear. Spiral bands of rain lie further out. @fig:wth-typhoon shows the parts.

::: figure fig:wth-typhoon {fig=b1-11-typhoon width=1}
A typhoon in cross-section, drawn. Air spirals in along the sea surface, rises in the eyewall and flows out at the top, near the tropopause. In the eye at the centre the air sinks. Rain bands lie outside the eyewall. Not to scale.
:::

Why is the pressure at the centre so low? The column of air over the eye is warmer, and so lighter, than the air around it. The pressures inside and outside are close at the top, near $\qty{15}{km}$. Below that, a warm column gains less pressure with depth than a cold one.

::: example ex:wth-warm-core (The warm core of Yagi)
At its peak Yagi had $\qty{915}{hPa}$ at the centre [@wmo2025asia], against about $\qty{1010}{hPa}$ in the air far from it. Suppose both columns have the same pressure at $D = \qty{15}{km}$, and the air around has the mean temperature $\overline{T} = \qty{250}{K}$. How much warmer must the core be?

*Estimate.* The two pressures differ by $10\,\%$. The column is about two scale heights deep, so a column warmer by $5\,\%$, about $\qty{12}{K}$, would do it.

*Solution.* As in @eq:wth-sea-level, the pressure in each column grows downward as $e^{z/H}$, with $H = R\overline{T}/(M g)$. The column warmer by $\Delta T$ has $H$ larger by the fraction $\Delta T/\overline{T}$, so
$$ \ln\frac{p_\mathrm{out}}{p_\mathrm{in}} = \frac{D}{H}\,\frac{\Delta T}{\overline{T}} . $$
With $H = \qty{7318}{m}$ at $\qty{250}{K}$ and $\ln(1010/915) = 0.0988$,
$$ \Delta T = \overline{T}\,\frac{H}{D}\,\ln\frac{p_\mathrm{out}}{p_\mathrm{in}} = \qty{250}{K} \times \frac{7318}{15000} \times 0.0988 = \qty{12}{K} . $$

*Check.* Warming the $\qty{1e4}{kg}$ of air over each square metre by $\qty{12}{K}$ takes $\qty{1e4}{kg} \times \qty{1005}{J/(kg.K)} \times \qty{12}{K} = \qty{1.2e8}{J}$. The latent heat of $\qty{2.45}{MJ/kg}$ gives that much when $\qty{49}{kg}$ of vapour condenses, which is $\qty{49}{mm}$ of rain. The eyewall of a typhoon rains that much in a few hours.
:::

Over land the typhoon loses its warm water. Its core cools and fills, as Yagi did after it came ashore on 7 September.

The wind at Noi Bai shows where Yagi went. @fig:wth-yagi-turn plots it every two hours. A rule of 1857, due to Buys Ballot, says that in the northern hemisphere a person who stands with the wind at their back has the low on their left. Near the ground, friction turns the wind about $30°$ in towards the low, so the low lies a little ahead of the left hand [@wallace2006].

::: figure fig:wth-yagi-turn {fig=b1-11-yagi-turn width=1}
The wind at Noi Bai from 6:00 on 7 September to 6:00 on 8 September 2024, local time [@smith2011]. Each arrow shows where the wind blows to, with its length set by the mean speed. The wind turned clockwise, from the north-west through the north and the east to the south-east.
:::

At 18:00 the wind blew from $330°$, so the low lay to the east. By midnight it came from $100°$, and the low was to the south-west. The centre of Yagi had passed to the south of the airport, moving west, and the wind had turned clockwise as it went by.

::: check chk:wth-storms
1. Why does the cold air at a front lie under the warm air, and never on top?
2. The pressure rises after a cold front passes. Explain why, with the weight of the column of air.
3. On 19 March the warm air ahead of the front had its cloud base near $\qty{125}{m}$. After the front, the airport saw $T = \qty{20}{°C}$ and $T_\mathrm{d} = \qty{15}{°C}$. Where was the new cloud base by @eq:wth-cloud-base?
4. During a storm the wind at your home turns from the north to the west. Did the low pass to your north or to your south?
:::
