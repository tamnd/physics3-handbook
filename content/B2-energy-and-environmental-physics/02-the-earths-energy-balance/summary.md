---
title: Summary
---

- Sunlight. The total solar irradiance $S_0$ is the flux of all the light of the Sun at 1 au, above the air. From the power of the Sun, $S_0 = L_\odot/(4\pi d^2) = \qty{1361}{W/m^2}$. It changes by 0.08 percent over the solar cycle, and by about 3.4 percent each way over the orbit. The Earth takes in sunlight on its disc and shares it over its sphere, so the mean insolation is $S_0/4 = \qty{340}{W/m^2}$ (@eq:ebl-quarter). The whole Earth intercepts $\qty{1.735e17}{W}$, nine thousand times the primary power of the world. The daily insolation at each latitude and day follows from the declination and the length of the day (@eq:ebl-daily). On 21 June the North Pole gets more than the equator, but over a year the poles get about 0.40 of the equator (@sec:ebl-sunlight).
- Albedo. The albedo is the share of the sunlight that a surface sends back, $\alpha = F_\text{back}/F_\text{in}$ (@eq:ebl-albedo). It runs from 0.05 for the open ocean and 0.12 for a forest to about 0.8 for an ice sheet. CERES gives the Earth an albedo of 0.291 for 2001 to 2022, so it takes in $\qty{241.5}{W/m^2}$. The ground sends back less than a quarter of the light that leaves. Clouds send back most of the rest, $\qty{45.7}{W/m^2}$ more than a cloudless Earth would (@sec:ebl-albedo).
- Energy balance. A planet in energy balance sends out as infrared the power of the sunlight that it absorbs, $(S_0/4)(1-\alpha) = F_\text{out}$ (@eq:ebl-balance). The emission temperature is the temperature of a black body that sends out the same flux, $T_\mathrm{e} = [S_0(1-\alpha)/(4\sigma)]^{1/4}$ (@eq:ebl-te). For the Earth it is $\qty{255.4}{K}$, or $-\qty{17.8}{°C}$. The balance is stable. The CERES record leaves a gap of about $\qty{1.0}{W/m^2}$ (@sec:ebl-balance).
- Changes of $T_\mathrm{e}$. A change of the absorbed flux by the share $\Delta F/F$ changes $T_\mathrm{e}$ by a quarter of that share (@eq:ebl-sensitivity). A rise of $\qty{1}{W/m^2}$ raises $T_\mathrm{e}$ by $\qty{0.26}{K}$, and a rise of 0.01 in the albedo lowers it by $\qty{0.9}{K}$.
- Means. The balance fixes the mean of $T^4$, not the mean of $T$, and $\bar T \le (\overline{T^4})^{1/4}$ (@eq:ebl-means). The equator of the Moon has a mean of $\qty{217.0}{K}$ and a fourth root of the mean of $T^4$ of $\qty{290.3}{K}$. A model with no heat capacity gives $\qty{287.2}{K}$ for the second and fails for the first. An Earth without air, with the albedo of its ground, would have $T_\mathrm{e} = \qty{269.2}{K}$, and a lower mean.
- Balance by latitude. The tropics absorb more sunlight than they send out as infrared, and the high latitudes less. The curves cross near $\qty{37}{°}$ S and $\qty{36}{°}$ N. The air and the ocean carry up to $\qty{5.8}{PW}$ towards the poles.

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
