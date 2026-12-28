---
title: Other planets
---

@eq:ebl-te needs only the sunlight and the albedo of a planet. It should then work for the other rocky planets as well as for the Earth. NASA keeps a fact sheet for each planet with the sunlight, the albedo and the measured temperature of the surface [@williams2024mercury; @williams2024venus; @williams2024earth; @williams2025mars]. This section puts the four inner planets side by side and asks where the formula holds.

## Four planets, one formula

The flux at each planet follows from the inverse square, $S = S_0/d^2$ with $d$ in astronomical units. Mercury, at 0.387 au, gets almost seven times the sunlight of the Earth. Mars, at 1.524 au, gets less than half. The albedo spreads even more widely, from 0.068 for the dark rock of Mercury to 0.77 for the clouds of Venus.

| Planet | $d$ (au) | $S$ ($\mathrm{W/m^2}$) | $\alpha$ | $T_\mathrm{e}$ (K) | Surface (K) | Air at the surface (bar) |
| --- | --- | --- | --- | --- | --- | --- |
| Mercury | 0.387 | 9082.7 | 0.068 | 439.5 | 440 | none |
| Venus | 0.723 | 2601.3 | 0.77 | 226.6 | 737 | 92 |
| Earth | 1.000 | 1361.0 | 0.291 | 255.4 | 288 | 1.014 |
| Mars | 1.524 | 586.2 | 0.250 | 209.8 | 214 | 0.00636 |

: The inner planets. The flux, the albedo, the surface temperature and the pressure of the air come from the NASA fact sheets [@williams2024mercury; @williams2024venus; @williams2024earth; @williams2025mars]. For the Earth the albedo is the CERES value of @sec:ebl-albedo. The column $T_\mathrm{e}$ is @eq:ebl-te. The surface value of Mercury comes from the balance itself, not from a mean of measured temperatures. {#tbl:ebl-planets}

@fig:ebl-planets draws the two columns of temperature. For Mars the emission temperature lands close to the surface. For Mercury the two agree only because the surface value comes from the balance itself, as shown below. For the Earth it falls short by about $\qty{33}{K}$. For Venus it falls short by more than $\qty{500}{K}$.

::: figure fig:ebl-planets {fig=b2-02-planets width=0.9}
The emission temperature of @eq:ebl-te and the mean temperature of the surface for the four inner planets, from the NASA fact sheets [@williams2024mercury; @williams2024venus; @williams2024earth; @williams2025mars]. The planets run from the Sun outwards. The number above each pair is the surface less $T_\mathrm{e}$. The surface value of Mercury comes from the balance itself, so its pair is no test of @eq:ebl-te.
:::

::: example ex:ebl-venus (The emission temperature of Venus)
Venus gets $S = \qty{2601.3}{W/m^2}$ and has the albedo 0.77. Find its emission temperature, and the emission temperature it would have with the albedo of the Earth, 0.291.

*Estimate.* Venus gets about twice the sunlight of the Earth but keeps only about a quarter of it. That is about half of the sunlight that reaches the Earth, but the Earth keeps 0.7 of its sunlight. So Venus keeps about $0.5/0.7 \approx 0.7$ of what the Earth keeps on each square metre. Its temperature is lower by the factor $0.7^{1/4} \approx 0.915$, so about $\qty{255}{K} \times 0.915 \approx \qty{233}{K}$.

*Solution.* The absorbed flux is $\qty{2601.3}{W/m^2} \times 0.23/4 = \qty{149.6}{W/m^2}$. Then
$$ T_\mathrm{e} = \left( \frac{\qty{149.6}{W/m^2}}{\qty{5.670e-8}{W/(m^2 K^4)}} \right)^{1/4} = \qty{226.6}{K} . $$
With $\alpha = 0.291$ the absorbed flux would be $\qty{2601.3}{W/m^2} \times 0.709/4 = \qty{461.1}{W/m^2}$, and $T_\mathrm{e} = \qty{300.3}{K}$.

*Check.* The fact sheet gives $\qty{226.6}{K}$ as the black-body temperature of Venus [@williams2024venus]. The two values of $T_\mathrm{e}$ stand in the ratio $(461.1/149.6)^{1/4} = 1.325$, and $1.325 \times \qty{226.6}{K} = \qty{300.2}{K}$, the same as $\qty{300.3}{K}$ to the rounding.
:::

Venus is closer to the Sun, yet its emission temperature is lower than that of the Earth. Its clouds send back 77 percent of the sunlight. A planet nearer the Sun is not always warmer at the top of its air.

## Mercury: no air, long days

Mercury has almost no air: the fact sheet gives the whole mass of its air as less than $\qty{10000}{kg}$ [@williams2024mercury]. Its day, from noon to noon, lasts 176 Earth days. It is like the Moon of @sec:ebl-balance, with more sunlight and longer days.

The fact sheet lists $\qty{440}{K}$ as the mean temperature of Mercury, within a kelvin of $T_\mathrm{e}$. This agreement tests nothing. Like the Moon, Mercury has nights far below $T_\mathrm{e}$ and noons far above it. By @eq:ebl-means the mean of $T$ then lies below $(\overline{T^4})^{1/4}$, which is $T_\mathrm{e}$ for a planet in balance. A true mean of the surface would lie well below $\qty{439.5}{K}$, so the $\qty{440}{K}$ must come from the balance itself.

The real test is the side that faces the Sun, where the fact sheet gives 590 to $\qty{725}{K}$. The model with no heat capacity of @sec:ebl-balance predicts this range. At the subsolar point $T_\text{ss} = [S(1-\alpha)/\sigma]^{1/4}$, and the orbit of Mercury is far from round. At the nearest point, 0.3075 au from the Sun, the flux is $\qty{1361}{W/m^2}/0.3075^2 = \qty{14390}{W/m^2}$, and $T_\text{ss} = \qty{697}{K}$. At the farthest point, 0.4667 au, the flux is $\qty{6249}{W/m^2}$, and $T_\text{ss} = \qty{566}{K}$. The model lies about $\qty{25}{K}$ below the fact sheet at both ends, with nearly the same width.

## Mars: thin air, close agreement

Mars has air, but little of it. The pressure at its surface is $\qty{6.36}{mbar}$, less than 1 percent of the pressure on the Earth [@williams2025mars]. Its day lasts 24.7 hours. The emission temperature, $\qty{209.8}{K}$, is about $\qty{4}{K}$ below the mean of the surface, near $\qty{214}{K}$. The day is short, but the swing is large. At the site of the Viking 1 lander the surface went from $\qty{184}{K}$ at night to $\qty{242}{K}$ by day. With so little air, Mars sits close to the simple balance.

## Venus and the Earth: the air adds warmth

Venus has the opposite air. Its pressure at the surface is 92 bar, and 96.5 percent of the air is carbon dioxide [@williams2024venus]. The surface is at $\qty{737}{K}$, hot enough to melt lead, by day and by night alike. That is $\qty{510}{K}$ above its emission temperature. The surface of Venus is hotter than the side of Mercury that faces the Sun, though Venus gets less than a third of its sunlight.

The Earth lies between the two. Its air has a pressure of about 1 bar at the ground, and its mean surface temperature is $\qty{288}{K}$, or $\qty{15}{°C}$ [@williams2024earth]. That is
$$ \qty{288}{K} - \qty{255.4}{K} = \qty{32.6}{K} $$
above the emission temperature. With the albedo of the fact sheet, 0.294, the emission temperature is $\qty{255.1}{K}$ and the gap is $\qty{32.9}{K}$. Either way the air of the Earth adds about $\qty{33}{K}$.

The pattern of the table is plain. The gap grows with the amount of air: about $\qty{4}{K}$ for Mars, $\qty{33}{K}$ for the Earth and $\qty{510}{K}$ for Venus. What counts is not the air as a whole but the gases in it that take in infrared, and Chapter 3 shows which they are. Air that takes in infrared lets the ground stay warmer than the top of the air, which sends the infrared to space. This is the greenhouse effect, and Chapter 3 builds it from layers of air. The opening figure of the chapter already showed its sign. The ground of the Earth sends up $\qty{398.8}{W/m^2}$, far more than the $\qty{240.5}{W/m^2}$ that leaves at the top.

::: check chk:ebl-planets
1. Mars is $\qty{206.65e6}{km}$ from the Sun at its nearest and $\qty{249.26e6}{km}$ at its farthest, and the Earth is $\qty{149.6e6}{km}$ on average. Find the flux at Mars at both points.
2. Explain in one sentence why Venus has a lower emission temperature than the Earth.
3. A planet has no air, an albedo of 0.1 and the flux $\qty{1361}{W/m^2}$. Find its emission temperature, and say whether its mean surface temperature is likely to be above or below it.
4. Find the gap between the surface and the emission temperature of the Earth with the albedo of the fact sheet, 0.294.
:::
