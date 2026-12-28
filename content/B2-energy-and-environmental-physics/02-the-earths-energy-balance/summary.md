---
title: Summary
---

- Sunlight. The total solar irradiance $S_0$ is the flux of all the light of the Sun at 1 au, above the air. From the power of the Sun, $S_0 = L_\odot/(4\pi d^2) = \qty{1361}{W/m^2}$. It changes by 0.08 percent over the solar cycle, and by about 3.4 percent each way over the orbit. The Earth takes in sunlight on its disc and shares it over its sphere, so the mean insolation is $S_0/4 = \qty{340}{W/m^2}$ (@eq:ebl-quarter). The whole Earth intercepts $\qty{1.735e17}{W}$, nine thousand times the primary power of the world. The daily insolation at each latitude and day follows from the declination and the length of the day (@eq:ebl-daily). On 21 June the North Pole gets more than the equator, but over a year the poles get about 0.40 of the equator (@sec:ebl-sunlight).
- Albedo. The albedo is the share of the sunlight that a surface sends back, $\alpha = F_\text{back}/F_\text{in}$ (@eq:ebl-albedo). It runs from 0.05 for the open ocean and 0.12 for a forest to about 0.8 for an ice sheet. CERES gives the Earth an albedo of 0.291 for 2001 to 2022, so it takes in $\qty{241.5}{W/m^2}$. The ground sends back less than a quarter of the light that leaves. Clouds send back most of the rest, $\qty{45.7}{W/m^2}$ more than a cloudless Earth would (@sec:ebl-albedo).
- Energy balance. A planet in energy balance sends out as infrared the power of the sunlight that it absorbs, $(S_0/4)(1-\alpha) = F_\text{out}$ (@eq:ebl-balance). The emission temperature is the temperature of a black body that sends out the same flux, $T_\mathrm{e} = [S_0(1-\alpha)/(4\sigma)]^{1/4}$ (@eq:ebl-te). For the Earth it is $\qty{255.4}{K}$, or $-\qty{17.8}{°C}$. The balance is stable. The CERES record leaves a gap of about $\qty{1.0}{W/m^2}$ (@sec:ebl-balance).
- Changes of $T_\mathrm{e}$. A change of the absorbed flux by the share $\Delta F/F$ changes $T_\mathrm{e}$ by a quarter of that share (@eq:ebl-sensitivity). A rise of $\qty{1}{W/m^2}$ raises $T_\mathrm{e}$ by $\qty{0.26}{K}$, and a rise of 0.01 in the albedo lowers it by $\qty{0.9}{K}$.
- Means. The balance fixes the mean of $T^4$, not the mean of $T$, and $\bar T \le (\overline{T^4})^{1/4}$ (@eq:ebl-means). The equator of the Moon has a mean of $\qty{217.0}{K}$ and a fourth root of the mean of $T^4$ of $\qty{290.3}{K}$. A model with no heat capacity gives $\qty{287.2}{K}$ for the second and fails for the first. An Earth without air, with the albedo of its ground, would have $T_\mathrm{e} = \qty{269.2}{K}$, and a lower mean.
- Balance by latitude. The tropics absorb more sunlight than they send out as infrared, and the high latitudes less. The curves cross near $\qty{37}{°}$ S and $\qty{36}{°}$ N. The air and the ocean carry up to $\qty{5.8}{PW}$ towards the poles.
- Other planets. With the NASA fact sheets, @eq:ebl-te gives $\qty{439.5}{K}$ for Mercury, $\qty{226.6}{K}$ for Venus and $\qty{209.8}{K}$ for Mars (@tbl:ebl-planets). Mars, with thin air, lies close to its emission temperature. The mean of Mercury in the fact sheet comes from the balance itself. The real test is its sunward side, 590 to $\qty{725}{K}$, and the simple model gives 566 to $\qty{697}{K}$. The surface of the Earth, at $\qty{288}{K}$, is $\qty{33}{K}$ above its emission temperature, and that of Venus, at $\qty{737}{K}$, is $\qty{510}{K}$ above it. The gap grows with the gases in the air that take in infrared, and Chapter 3 explains it (@sec:ebl-planets).
- Heat capacity. A planet out of balance warms as $c_\mathrm{a}\,\mathrm{d}T/\mathrm{d}t = F_\text{in} - F_\text{out}$ (@eq:ebl-warming). A mixed layer of $\qty{70}{m}$ has $c_\mathrm{a} = \qty{2.93e8}{J/(m^2 K)}$, and a gap of $\qty{1}{W/m^2}$ warms it by $\qty{0.108}{K}$ a year. Near $T_\mathrm{e}$ the output rises by $\lambda_\mathrm{c} = 4\sigma T_\mathrm{e}^3 = \qty{3.78}{W/(m^2 K)}$ for each kelvin. After a step the temperature relaxes as $T_\infty + (T_0 - T_\infty)e^{-t/\tau}$ with $\tau = c_\mathrm{a}/\lambda_\mathrm{c} = \qty{2.46}{yr}$ (@eq:ebl-relax).
- The imbalance. CERES finds that the Earth took in $\qty{1.05}{W/m^2}$ more than it sent out over 2001 to 2022, with a mean of $\qty{0.77}{W/m^2}$ for 2001 to 2011 and $\qty{1.33}{W/m^2}$ for 2012 to 2022. From 1971 to 2020 the Earth gained $\qty{381}{ZJ}$: 89 percent went into the ocean, 6 percent into the land, 4 percent into melting ice and 1 percent into the air (@sec:ebl-imbalance).
- The lab. The difference of the warming rates of a black can in the sun and one in the shade gives the direct sunlight, $S = m c\,(r_\text{sun} - r_\text{shade})/(a A)$ (@eq:ebl-can). On a model clear day it gives $\qty{931}{W/m^2}$ at noon, and runs at five heights of the Sun extrapolate to $\qty{1270}{W/m^2}$ with no air (@sec:ebl-can-lab).

| Quantity | Symbol | Formula | Unit |
| --- | --- | --- | --- |
| total solar irradiance | $S_0$ | $L_\odot/(4\pi d^2)$ | $\mathrm{W/m^2}$ |
| mean insolation | $\bar Q_\text{global}$ | $S_0/4$ | $\mathrm{W/m^2}$ |
| insolation on level ground | $Q$ | $S\cos\theta_\mathrm{z}$ | $\mathrm{W/m^2}$ |
| albedo | $\alpha$ | $F_\text{back}/F_\text{in}$ | $1$ |
| energy balance | | $(S_0/4)(1-\alpha) = F_\text{out}$ | $\mathrm{W/m^2}$ |
| emission temperature | $T_\mathrm{e}$ | $[S_0(1-\alpha)/(4\sigma)]^{1/4}$ | $\mathrm{K}$ |
| change of $T_\mathrm{e}$ | $\Delta T_\mathrm{e}$ | $T_\mathrm{e}\,\Delta F/(4F)$ | $\mathrm{K}$ |
| subsolar temperature with no heat capacity | $T_\text{ss}$ | $[S_0(1-\alpha)/\sigma]^{1/4}$ | $\mathrm{K}$ |
| climate heat capacity | $c_\mathrm{a}$ | $\rho c H$ | $\mathrm{J/(m^2 K)}$ |
| warming of a planet | | $c_\mathrm{a}\,\mathrm{d}T/\mathrm{d}t = F_\text{in} - F_\text{out}$ | $\mathrm{W/m^2}$ |
| slope of the output | $\lambda_\mathrm{c}$ | $4\sigma T_\mathrm{e}^3$ | $\mathrm{W/(m^2 K)}$ |
| relaxation time | $\tau$ | $c_\mathrm{a}/\lambda_\mathrm{c}$ | $\mathrm{s}$ |
| Earth's energy imbalance | $F_\text{net}$ | $F_\text{in} - F_\text{out}$ | $\mathrm{W/m^2}$ |
| direct sunlight from the can | $S$ | $m c\,(r_\text{sun} - r_\text{shade})/(a A)$ | $\mathrm{W/m^2}$ |
