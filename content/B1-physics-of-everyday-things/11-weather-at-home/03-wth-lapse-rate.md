---
title: Rising air
---

On a sunny morning the ground warms faster than the air above it, and the air next to the ground warms in turn. Warm air is lighter than the air around it, so it rises in bubbles that hawks and gliders ride. Each bubble cools as it climbs, and at some height a cloud appears on top of it. Why does rising air cool, and how fast? The answer gives the height of the cloud base from two numbers at the ground.

## A parcel of air

Picture a lump of air the size of a house, rising from the warm ground. We call it a [parcel]{.idx} of air. It is large enough that the air around it mixes in only slowly. Air conducts heat poorly, so over the minutes of its climb the parcel gains and loses almost no heat. Its change is adiabatic, in the sense of T1 (@sec:hwk-pv-work).

As the parcel rises, the pressure around it falls, by about $\qty{11}{Pa}$ for each metre (@sec:wth-air-pressure). The parcel expands to match it, and pushes the air around it aside as it grows. That push is work done by the parcel, and with no heat coming in, the work comes out of its internal energy. So the parcel cools. @fig:wth-parcel sketches the climb.

::: figure fig:wth-parcel {fig=b1-11-parcel width=0.85}
A parcel of air rises from warm ground. The pressure around it falls, so it expands and cools. Where it has cooled to its dew point, its vapour condenses and a cloud forms. The sketch is not to scale.
:::

## The dry lapse rate

The rate comes from T1. It found that an ideal gas that changes without heat keeps $pV^\gamma$ fixed (@eq:hwk-adiabat). With the ideal gas law $pV = nRT$ to remove $V$, this means $T$ is proportional to $p^{(\gamma - 1)/\gamma}$. A small change of the pressure then changes the temperature by
$$ \frac{\mathrm{d}T}{T} = \frac{\gamma - 1}{\gamma}\,\frac{\mathrm{d}p}{p} . $$
The pressure around the parcel falls with the height by @eq:bol-hydrostatic, which for air of one temperature reads $\mathrm{d}p/p = -Mg\,\mathrm{d}z/(RT)$. The parcel and the air around it are at nearly the same temperature, so the two $T$ cancel:
$$ \mathrm{d}T = -\frac{\gamma - 1}{\gamma}\,\frac{Mg}{R}\,\mathrm{d}z . $$
Dry air is mostly nitrogen and oxygen, molecules of two atoms with $\gamma = 7/5$. So $(\gamma - 1)/\gamma = 2/7$, and the specific heat capacity of dry air at constant pressure is $c_p = 7R/(2M)$. The factor in front of $\mathrm{d}z$ is $g/c_p$. The rate at which a rising parcel of dry air cools is the [dry lapse rate]{.idx}
$$ \Gamma_\mathrm{d} = -\frac{\mathrm{d}T}{\mathrm{d}z} = \frac{g}{c_p} . $$ {#eq:wth-dry-lapse}
Here "dry" means only that no vapour condenses. The vapour in the parcel raises $c_p$ by up to about two percent, in the damp air of a Hanoi summer.

The result has a plain meaning in terms of energy. Rearranged, it says that $c_p T + gz$ stays the same for each kilogram of the parcel. The parcel pays for each metre of height with heat, at the rate of $g$ joules for each kilogram [@wallace2006].

::: example ex:wth-dry-lapse (How fast a parcel cools)
Find the dry lapse rate, with $M = \qty{0.02896}{kg/mol}$ for dry air.

*Estimate.* Lifting $\qty{1}{kg}$ by $\qty{1}{km}$ takes about $\qty{10}{kJ}$. If that comes from air with a heat capacity near $\qty{1}{kJ/(kg.K)}$, the air cools by about $\qty{10}{K}$.

*Solution.* The heat capacity is
$$ c_p = \frac{7R}{2M} = \frac{3.5 \times \const{R}}{\qty{0.02896}{kg/mol}} = \qty{1005}{J/(kg.K)} . $$
Then @eq:wth-dry-lapse gives
$$ \Gamma_\mathrm{d} = \frac{\qty{9.807}{m/s^2}}{\qty{1005}{J/(kg.K)}} = \qty{9.76e-3}{K/m} = \qty{9.76}{K/km} . $$

*Check.* Tables give $c_p = \qty{1004}{J/(kg.K)}$ for dry air [@wallace2006], so the model of molecules of two atoms holds well. A parcel that leaves the ground at $\qty{34}{°C}$ is at $\qty{24}{°C}$ one kilometre up.
:::

## The dew point of a rising parcel

The parcel carries its water vapour with it. As it rises, the fraction of its molecules that are water stays the same. So by @eq:gas-partial its vapour pressure falls in step with its total pressure. A lower vapour pressure means a lower dew point. So the dew point of the parcel falls too, but much more slowly than its temperature.

How slowly? The vapour pressure falls as $\mathrm{d}\ln p_\mathrm{v}/\mathrm{d}z = -Mg/(RT)$, like the pressure. The dew point follows $p_\mathrm{v} = p_\mathrm{s}(T_\mathrm{d})$. By the Magnus formula, $\ln p_\mathrm{s}$ grows with $T_\mathrm{d}$ at the rate $17.625 \times 243.04/(243.04 + T_\mathrm{d})^2$ for each kelvin. Divide the first rate by the second:
$$ \Gamma_\mathrm{dp} = -\frac{\mathrm{d}T_\mathrm{d}}{\mathrm{d}z} = \frac{Mg}{RT}\,\frac{(243.04 + T_\mathrm{d})^2}{17.625 \times 243.04} , $$ {#eq:wth-dew-lapse}
with $T$ the temperature of the air in kelvin and $T_\mathrm{d}$ in degrees Celsius. For a dew point of $\qty{24}{°C}$ in air near $\qty{27}{°C}$, $Mg/(RT) = \qty{1.138e-4}{m^{-1}}$ and the second factor is $\qty{16.65}{K}$. So $\Gamma_\mathrm{dp} = \qty{1.9}{K/km}$.

## The cloud base

At the ground the parcel is warmer than its dew point by $T - T_\mathrm{d}$. As it rises, the gap closes at $\Gamma_\mathrm{d} - \Gamma_\mathrm{dp} = 9.76 - 1.9 = \qty{7.9}{K/km}$. Where the gap is gone, the parcel is saturated. Its vapour starts to condense on the specks of dust and salt that air always carries. That height is the **cloud base**:
$$ z_\mathrm{b} = \frac{T - T_\mathrm{d}}{\Gamma_\mathrm{d} - \Gamma_\mathrm{dp}} \approx \qty{125}{m/K} \times (T - T_\mathrm{d}) . $$ {#eq:wth-cloud-base}
The factor $1/\qty{7.9}{K/km}$ is $\qty{127}{m/K}$ for a dew point of $\qty{24}{°C}$, and $\qty{125}{m/K}$ for a dew point of $\qty{10}{°C}$. Meteorologists round it to $\qty{125}{m/K}$ [@lawrence2005]. This is the rule of the opening of the chapter.

::: example ex:wth-cloud-base (The cloud base of a hot afternoon)
The air at the ground is at $\qty{32}{°C}$ with the dew point $\qty{24}{°C}$. How high is the base of the cumulus clouds?

*Estimate.* The gap of $\qty{8}{K}$ closes at about $\qty{8}{K}$ for each kilometre, so the base is near $\qty{1}{km}$.

*Solution.* By @eq:wth-cloud-base, $z_\mathrm{b} = \qty{125}{m/K} \times \qty{8}{K} = \qty{1000}{m}$. With the rates of this section, $z_\mathrm{b} = \qty{8}{K}/(\qty{7.87}{K/km}) = \qty{1.02}{km}$.

*Check.* At $\qty{1.02}{km}$ the parcel is at $32 - 9.76 \times 1.02 = \qty{22.0}{°C}$, and its dew point at $24 - 1.9 \times 1.02 = \qty{22.1}{°C}$. The two agree to the rounding. @fig:wth-crossing draws the two lines.
:::

::: figure fig:wth-crossing {fig=b1-11-crossing width=0.85 interactive=wth-parcel}
Air leaves the ground at $\qty{32}{°C}$ with the dew point $\qty{24}{°C}$. As it rises, its temperature falls at $\qty{9.76}{K/km}$ and its dew point at $\qty{1.9}{K/km}$. The lines meet at the cloud base, $\qty{1.02}{km}$. Above it the parcel no longer cools at the dry rate (dotted).
:::

The rule also answers the second guess of the chapter opening. On a sunny morning the air at the ground is near its dew point, so the cloud base is low. As the day warms, $T$ climbs while $T_\mathrm{d}$ stays, and the base rises. @tbl:wth-july5 follows 5 July 2024 at Noi Bai.

| Local time | $T$ (°C) | $T_\mathrm{d}$ (°C) | Base, reported (m) | Base, @eq:wth-cloud-base (m) |
| --- | --- | --- | --- | --- |
| 8:00 | 27 | 26 | 213 | 125 |
| 10:00 | 31 | 26 | 488 | 625 |
| 11:30 | 33 | 26 | 792 | 875 |
| 12:00 | 33 | 25 | 975 | 1000 |
| 13:00 | 34 | 24 | 1250 | 1250 |
| 14:30 | 35 | 24 | 1402 | 1375 |
| 16:00 | 34 | 26 | 1097 | 1000 |

: The base of the lowest cloud at Noi Bai on 5 July 2024 [@smith2011]. The last column applies @eq:wth-cloud-base to the reported temperature and dew point. The reports give heights in hundreds of feet, so 1250 m is 4100 ft. {#tbl:wth-july5}

From late morning to late afternoon the rule is within $\qty{150}{m}$ of the report. The reports round the temperatures to whole degrees, and that by itself makes the rule uncertain by about $\qty{50}{m}$, and by $\qty{125}{m}$ at most.

## A year of clouds

One good day is not a test, so try the rule on a whole year. @fig:wth-cloud-base takes the reports of Noi Bai in 2024 from 13:00 to 15:30, when the ground is hottest. It keeps those with a few or scattered clouds and no rain. These are the clouds that rising bubbles make. There are 1007 such reports.

::: figure fig:wth-cloud-base {fig=b1-11-cloud-base width=1}
The base of the lowest cloud against $T - T_\mathrm{d}$ at Noi Bai [@smith2011]. The 1007 reports are from 13:00 to 15:30 in 2024, with a few or scattered clouds and no rain. Grey dots: the reports, spread a little sideways so that they can be seen. Black dots and bars: the mean and the standard deviation for each whole kelvin. Line: the rule @eq:wth-cloud-base. When there is no cloud below $\qty{1500}{m}$, the reports name none, so the shaded band above that height holds no reports.
:::

The means follow the line. For a gap of $\qty{5}{K}$ the mean base is $\qty{701}{m}$, against $\qty{625}{m}$ by the rule. For $\qty{8}{K}$ it is $\qty{1042}{m}$, against $\qty{1000}{m}$. The best straight line through the origin has the slope $\qty{125}{m/K}$, and the correlation is 0.81. Single clouds scatter by about $\qty{170}{m}$ about the mean. The rule gives the base of the clouds of an afternoon, not of each cloud.

Two ends of the graph need care. At gaps of 12 and $\qty{13}{K}$ the means fall below the line. The reports give the base only below $\qty{1500}{m}$, and higher clouds count as no cloud at all, so the sample loses its high bases. At gaps of 1 and $\qty{2}{K}$ the means lie above the line. In such damp air, low cloud also forms in other ways than in rising bubbles. And a gap of $\qty{1}{K}$ in whole degrees may be anything from 0.5 to $\qty{1.5}{K}$. Between these ends the rule holds well.

## Soundings of the air

Twice a day a balloon rises from the weather station of Hanoi. It carries a small radio set that reports the pressure, the temperature and the dew point. These soundings are kept in a world archive [@durre2018]. @fig:wth-sounding shows two of them.

::: figure fig:wth-sounding {fig=b1-11-sounding width=1}
Two soundings of the air over Hanoi [@durre2018]. (a) 7:00 on 15 July 2024: the temperature up to $\qty{18}{km}$ (solid), with the US Standard Atmosphere (dashed) [@ussa1976]. The coldest point, $\qty{-81.9}{°C}$ at $\qty{17.8}{km}$, is the tropopause. (b) 19:00 on 5 July 2024, the lowest $\qty{2}{km}$: the temperature (filled dots) and the dew point (open dots). The lines start from the values at the ground, with the dry lapse rate and with @eq:wth-dew-lapse.
:::

Panel b tests the two rates. At 19:00 on 5 July the ground air was at $\qty{31.0}{°C}$ with the dew point $\qty{25.0}{°C}$. At the level of $\qty{930}{hPa}$, $\qty{688}{m}$ up, the balloon measured $\qty{24.4}{°C}$. The dry lapse rate predicts $\qty{24.3}{°C}$. The dew point there was $\qty{23.1}{°C}$, against $\qty{23.7}{°C}$ from @eq:wth-dew-lapse. After a hot afternoon, rising bubbles have stirred the lowest kilometre to the dry lapse rate. The air near $\qty{700}{m}$ is close to saturation. The rule gives a base at $\qty{750}{m}$ for this air.

Panel a shows the whole height of the weather. From the ground to the tropopause the air cools on average by about $\qty{6}{K}$ for each kilometre, less than the dry rate. Above the cloud base, a rising parcel warms itself with the latent heat of the water that condenses, so it cools more slowly. @sec:wth-clouds takes up this moist rate. Above the tropopause the air warms again, and the weather stops. Over the tropics the tropopause is higher and colder than in the standard atmosphere, which is a mean for middle latitudes.

::: check chk:wth-lapse
1. A parcel leaves the ground at $\qty{33}{°C}$ and rises $\qty{1.5}{km}$ without reaching its dew point. What is its temperature?
2. The air at the ground is at $\qty{30}{°C}$ with the dew point $\qty{22}{°C}$. How high is the cloud base by the rule?
3. Why does the air in a closed bottle not cool when you carry it up a hill, while a rising parcel does?
:::
