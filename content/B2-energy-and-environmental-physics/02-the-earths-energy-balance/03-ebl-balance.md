---
title: Radiative equilibrium
---

The Earth takes in $\qty{241.5}{W/m^2}$ of sunlight on the mean square metre (@sec:ebl-albedo). It cannot keep this energy, or it would warm without end. It loses energy to space as infrared, by the law of T1, $M = \varepsilon\sigma T^4$ (@eq:htr-stefan). This section balances the two flows and finds the temperature at which they match.

## Absorbed equals emitted

Space has no air to carry heat away by conduction or convection. The only way out for the energy of a planet is radiation. A planet in a steady state sends out, as infrared, as much power as it takes in as sunlight.

::: definition def:ebl-energy-balance (Planetary energy balance)
A planet is in **planetary energy balance** when the sunlight it absorbs and the infrared it sends out to space carry the same power. For a planet of albedo $\alpha$ under the flux $S_0$, per square metre of its surface,
$$ \frac{S_0}{4}(1-\alpha) = F_\text{out} . $$ {#eq:ebl-balance}
:::

The left side uses the factor 4 of @eq:ebl-quarter and the share $1-\alpha$ of @eq:ebl-albedo. The right side is the mean infrared flux that leaves the top of the air. A planet out of balance warms or cools until the two sides match. @fig:ebl-balance draws both sides against the temperature of a body that sends out infrared as a black body, with $\varepsilon = 1$.

::: figure fig:ebl-balance {fig=b2-02-balance width=0.85 interactive=ebl-balance}
The two sides of the energy balance against the temperature. The flat line is the sunlight that the Earth absorbs, $\qty{241.2}{W/m^2}$, from $S_0 = \qty{1361}{W/m^2}$ and $\alpha = 0.291$. The curve is the infrared $\sigma T^4$ of a black body. They cross at $\qty{255}{K}$. Below that temperature the absorbed sunlight is larger and the body warms; above it the body cools. In the moving figure sliders set $S_0$ and $\alpha$, and the lines cross at $T_\mathrm{e}$.
:::

The crossing is stable. A body colder than the crossing takes in more than it sends out, so it warms. A body warmer than the crossing sends out more, so it cools. Either way it moves back to the crossing.

::: definition def:ebl-emission-temperature (Emission temperature)
The **emission temperature** $T_\mathrm{e}$ of a planet is the temperature of a black body that sends out the same infrared power per square metre. For a planet in energy balance, $\sigma T_\mathrm{e}^4 = (S_0/4)(1-\alpha)$, so
$$ T_\mathrm{e} = \left[ \frac{S_0(1-\alpha)}{4\sigma} \right]^{1/4} . $$ {#eq:ebl-te}
:::

The emission temperature is not the temperature of the ground. It measures the infrared that leaves the top of the air. That infrared comes partly from the ground and partly from the air and the clouds. A1 finds the same temperature for exoplanets from the power of the star and the distance, and calls it the equilibrium temperature (A1, @eq:exo-teq).

::: example ex:ebl-te (The emission temperature of the Earth)
Find the emission temperature of the Earth, with $S_0 = \qty{1361}{W/m^2}$, $\alpha = 0.291$ and $\sigma = \qty{5.670e-8}{W/(m^2 K^4)}$.

*Estimate.* About $\qty{240}{W/m^2}$ is absorbed. A black body at $\qty{300}{K}$ sends out $\sigma \times 300^4 \approx \qty{460}{W/m^2}$. Half of that needs a temperature lower by the factor $2^{1/4} \approx 1.19$, near $\qty{250}{K}$.

*Solution.* The absorbed flux is $\qty{1361}{W/m^2} \times 0.709/4 = \qty{241.2}{W/m^2}$. Then
$$ T_\mathrm{e} = \left( \frac{\qty{241.2}{W/m^2}}{\qty{5.670e-8}{W/(m^2 K^4)}} \right)^{1/4} = \left( \qty{4.254e9}{K^4} \right)^{1/4} = \qty{255.4}{K} . $$
This is $-\qty{17.8}{°C}$.

*Check.* CERES measures the infrared that leaves, $\qty{240.5}{W/m^2}$ [@loeb2018]. A black body sends this out at $(240.5/5.670\times10^{-8})^{1/4}\,\mathrm{K} = \qty{255.2}{K}$, close to $T_\mathrm{e}$.
:::

The CERES record also shows that the balance is close but not exact. Of the $\qty{340.5}{W/m^2}$ that arrives, $\qty{99.0}{W/m^2}$ goes back as sunlight and $\qty{240.5}{W/m^2}$ leaves as infrared. That leaves $\qty{1.0}{W/m^2}$ in the Earth. This small gap matters for the climate, but it changes $T_\mathrm{e}$ by only a quarter of a kelvin.

## How $T_\mathrm{e}$ changes

The fourth root makes $T_\mathrm{e}$ slow to change. Take the logarithm of @eq:ebl-te and differentiate. A small change $\Delta F$ in the absorbed flux $F = (S_0/4)(1-\alpha)$ gives
$$ \frac{\Delta T_\mathrm{e}}{T_\mathrm{e}} = \frac{1}{4} \frac{\Delta F}{F} . $$ {#eq:ebl-sensitivity}
A change of 1 percent in the absorbed sunlight changes $T_\mathrm{e}$ by only 0.25 percent.

::: example ex:ebl-sensitivity (Two changes of the absorbed sunlight)
Find the change of $T_\mathrm{e}$ for a rise of $\qty{1}{W/m^2}$ in the absorbed sunlight, and for a rise of 0.01 in the albedo.

*Estimate.* $\qty{1}{W/m^2}$ is about 0.4 percent of $\qty{241}{W/m^2}$, so $T_\mathrm{e}$ rises by about 0.1 percent of $\qty{255}{K}$, a quarter of a kelvin.

*Solution.* By @eq:ebl-sensitivity, $\Delta T_\mathrm{e} = T_\mathrm{e}\,\Delta F/(4F) = \qty{255.4}{K} \times 1/(4 \times 241.2) = \qty{0.26}{K}$. A rise of 0.01 in the albedo lowers the absorbed flux by $\qty{340.25}{W/m^2} \times 0.01 = \qty{3.40}{W/m^2}$. So $\Delta T_\mathrm{e} = -3.40 \times \qty{0.26}{K} = -\qty{0.9}{K}$.

*Check.* From @eq:ebl-te directly, $\alpha = 0.301$ gives $T_\mathrm{e} = \qty{254.5}{K}$, lower by $\qty{0.9}{K}$.
:::

@fig:ebl-te-albedo shows $T_\mathrm{e}$ for every albedo. A black planet, $\alpha = 0$, would be at $\qty{278.3}{K}$. A planet as white as fresh snow, $\alpha = 0.8$, would be at $\qty{186.1}{K}$. Near the Earth the curve falls by $\qty{0.9}{K}$ for each 0.01 of albedo. The fall of 0.005 in the albedo from 2001 to 2022 (@sec:ebl-albedo) thus raised $T_\mathrm{e}$ by about $\qty{0.45}{K}$. The solar cycle changes $S_0$ by $\qty{1.1}{W/m^2}$, and $T_\mathrm{e}$ by only $\qty{0.05}{K}$.

::: figure fig:ebl-te-albedo {fig=b2-02-te-albedo width=0.85}
The emission temperature of @eq:ebl-te against the albedo, for $S_0 = \qty{1361}{W/m^2}$. The dot marks the Earth, $\alpha = 0.291$ and $T_\mathrm{e} = \qty{255}{K}$.
:::

## The mean of $T$ and the mean of $T^4$

The balance fixes the infrared that leaves, and so the mean of $T^4$ over the planet. It does not fix the mean of $T$. A planet with hot days and cold nights sends out more infrared than a planet at one temperature with the same mean. The hot parts send out far more, because of the fourth power. Hence a planet with large swings of temperature has a mean temperature below $T_\mathrm{e}$. In symbols, the mean $\bar T$ is at most the fourth root of the mean of $T^4$:
$$ \bar T \le \left( \overline{T^4} \right)^{1/4} , $$ {#eq:ebl-means}
with equality only when $T$ is the same everywhere. The inequality between means is proved in Math 3.0 (math3:N1).

The Moon is the test. It has no air and an albedo of 0.11 [@williams2024]. Its day lasts about 29.5 Earth days, long enough for the ground to come close to balance with the sunlight at each moment. The Diviner radiometer on the Lunar Reconnaissance Orbiter has mapped the temperature of the Moon at all hours of its day [@williams2017moon]. @fig:ebl-moon shows the mean temperature of the band within $\qty{5}{°}$ of the equator against the local time.

::: figure fig:ebl-moon {fig=b2-02-moon width=1}
The temperature of the surface of the Moon within $\qty{5}{°}$ of its equator against the local time, from the Diviner radiometer [@williams2017moon]. The thick line is the data. The thin line is a model with no heat capacity, in balance with the sunlight at each moment and at absolute zero at night. The dashed lines mark the mean of the data, $\qty{217}{K}$, and the fourth root of the mean of $T^4$, $\qty{290}{K}$.
:::

At noon the measured surface reaches $\qty{390.9}{K}$, and before dawn it falls to $\qty{95.0}{K}$. The mean over the lunar day is $\qty{217.0}{K}$. The fourth root of the mean of $T^4$ is $\qty{290.3}{K}$, far above the mean.

A simple model explains the second number. Suppose the ground has no heat capacity. At the subsolar point it is then in balance with the full sunlight, $\sigma T_\text{ss}^4 = S_0(1-\alpha)$, so
$$ T_\text{ss} = \left( \frac{\qty{1361}{W/m^2} \times 0.89}{\qty{5.670e-8}{W/(m^2 K^4)}} \right)^{1/4} = \qty{382.3}{K} . $$
At the equator the daily mean of the sunlight is $S_0(1-\alpha)/\pi$, as in @sec:ebl-sunlight. So the mean of $T^4$ is $T_\text{ss}^4/\pi$, and its fourth root is $\qty{382.3}{K}/\pi^{1/4} = \qty{287.2}{K}$. That is within 1 percent of the measured $\qty{290.3}{K}$.

The model fails for the mean of $T$. With nights at absolute zero, it gives a mean of $\qty{164.3}{K}$ at the equator, against the measured $\qty{217.0}{K}$. The real ground stores heat in the day and gives it off at night, which keeps the night near $\qty{100}{K}$. The heat capacity moves the mean of $T$ a great deal, and the mean of $T^4$ little. Over the whole Moon, @eq:ebl-te with $\alpha = 0.11$ gives $T_\mathrm{e} = \qty{270.3}{K}$. Yet the mean temperature of its equator is only $\qty{217.0}{K}$, and the poles are colder still. A planet with oceans and air that carry heat to the night side has a mean temperature closer to its $T_\mathrm{e}$.

This answers the question of the opening of the chapter. An Earth without air would also have no clouds, so its albedo would be near that of the ground, 0.125. @eq:ebl-te then gives $T_\mathrm{e} = \qty{269.2}{K}$, or $-\qty{4.0}{°C}$. With hot days and cold nights, like the Moon, its mean temperature would be lower still. The real Earth, with its air, has a mean surface temperature near $\qty{288}{K}$ [@williams2024earth]. @sec:ebl-planets compares it with the other planets, and Chapter 3 explains the difference.

## Balance over the whole Earth, not at each place

The balance holds for the Earth as a whole, not for each latitude. @fig:ebl-zonal compares the sunlight absorbed in each band of latitude with the infrared that leaves it, from the CERES data. Near the equator the bands absorb $\qty{323.2}{W/m^2}$ and send out $\qty{251.6}{W/m^2}$. Near the poles they send out more than they absorb. The two curves cross near $\qty{37}{°}$ S and $\qty{36}{°}$ N.

::: figure fig:ebl-zonal {fig=b2-02-zonal width=1}
The sunlight absorbed and the infrared sent out by each band of latitude at the top of the air. The values are means of 2001 to 2022 from CERES [@loeb2018]. The horizontal axis is spaced as the sine of the latitude, so equal widths hold equal areas. The shaded surplus of the tropics is carried by the air and the ocean towards the poles.
:::

The tropics do not warm without end, and the poles do not cool. Winds and ocean currents carry the surplus of the tropics towards the poles. Adding up the surplus over the area from the South Pole gives this flow. At its largest it is $\qty{5.8}{PW}$, or $\qty{5.8e15}{W}$, northwards near $\qty{36}{°}$ N, and $\qty{5.7}{PW}$ southwards near $\qty{37}{°}$ S. That is some three hundred times the primary power of the world. B6 follows how the air and the ocean share it.

::: check chk:ebl-balance
1. Find $T_\mathrm{e}$ of a planet at 1 au with albedo 0.5.
2. A planet absorbs $\qty{100}{W/m^2}$ on the mean square metre. Find its emission temperature.
3. Find the rise of the absorbed sunlight, in percent, that raises $T_\mathrm{e}$ by 1 percent.
4. Explain why the night side of the Moon does not fall to absolute zero.
:::
