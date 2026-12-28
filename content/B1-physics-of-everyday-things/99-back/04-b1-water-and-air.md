---
title: Water and air
---

Water and air come into almost every chapter of this book. This page gathers the values that the chapters use, with the chapters that use them and the source of each. The values hold at $\qty{20}{°C}$ and $\qty{101.325}{kPa}$ unless the row says otherwise. Each source states its own uncertainty. For the values here it is at most about 1 percent, well below the errors of a home lab.

## Water

| Property | Value | Chapters | Source |
| --- | --- | --- | --- |
| density $\rho$ | $\qty{998.2}{kg/m^3}$ | 6, 8 | [@lemmon2026; @wagner2002] |
| specific heat capacity $c_p$ | $\qty{4184}{J/(kg.K)}$ | 6, 7 | [@lemmon2026; @wagner2002] |
| thermal conductivity $k$ | $\qty{0.598}{W/(m.K)}$ | 6 | [@lemmon2026; @iapws2011cond] |
| thermal diffusivity $D = k/(\rho c_p)$ | $\qty{1.43e-7}{m^2/s}$ | 6 | from the three rows above |
| viscosity $\eta$ | $\qty{1.00e-3}{Pa.s}$ | 8 | [@huber2009] |
| surface tension $\gamma$ | $\qty{0.0727}{N/m}$ | 8 | [@iapws2014] |
| saturation vapour pressure $p_\mathrm{s}$ | $\qty{2.34}{kPa}$ | 4, 7, 11 | [@lemmon2026; @iapws2018] |
| latent heat of vaporisation $L_\mathrm{v}$ | $\qty{2454}{kJ/kg}$ | 8, 11 | [@lemmon2026; @iapws2003unc] |
| refractive index $n$, yellow light | 1.333 | 10 | [@daimon2007] |
| refractive index $n$, from $\qty{700}{nm}$ to $\qty{400}{nm}$ | 1.3305 to 1.3436 | 10 | [@daimon2007] |

Some values belong to another state.

- At $\qty{101.325}{kPa}$ water boils at $\qty{99.97}{°C}$. At $\qty{100}{°C}$, $L_\mathrm{v} = \qty{2256}{kJ/kg}$, $\gamma = \qty{0.0589}{N/m}$, and $p_\mathrm{s}$ grows by $\qty{3.62}{kPa}$ for each kelvin (Chapters 6 and 7) [@lemmon2026].
- Ice melts at $\qty{0}{°C}$ with $L_\mathrm{f} = \qty{333.4}{kJ/kg}$ [@feistel2006], which Chapter 7 rounds to $\qty{334}{kJ/kg}$. Ice at $\qty{0}{°C}$ has the density $\qty{916.7}{kg/m^3}$ [@haynes2016], and water at $\qty{0.01}{°C}$ has $\qty{999.79}{kg/m^3}$ [@lemmon2026].
- From $\qty{0}{°C}$ to $\qty{50}{°C}$ the formula of Magnus, $p_\mathrm{s} = \qty{6.1094}{hPa} \times \exp\bigl(17.625\,\theta/(243.04 + \theta)\bigr)$ with $\theta$ the reading in degrees Celsius, gives $p_\mathrm{s}$ within 0.26 percent (Chapter 11) [@alduchov1996].

The models of Chapters 6 and 7 round the density to $\qty{1000}{kg/m^3}$, by less than 0.2 percent.

## Air

| Property | Value | Chapters | Source |
| --- | --- | --- | --- |
| density $\rho$ of dry air | $\qty{1.204}{kg/m^3}$ | 1, 3, 4, 5, 8 | [@lemmon2000] |
| density at sea level in the standard atmosphere, $\qty{15}{°C}$ | $\qty{1.225}{kg/m^3}$ | 2, 7 | [@ussa1976] |
| molar mass $M$ of dry air | $\qty{28.96}{g/mol}$ | 7, 11 | [@lemmon2000] |
| specific heat capacity $c_p$ | $\qty{1006}{J/(kg.K)}$ | 4, 11 | [@lemmon2000] |
| speed of sound in dry air | $\qty{343.4}{m/s}$ | 9 | [@cramer1993] |
| refractive index $n$ | 1.0003 | 10 | [@edlen1966] |
| dry adiabatic lapse rate $g/c_p$ | $\qty{9.76}{K/km}$ | 11 | [@wallace2006] |
| lapse rate of the standard atmosphere | $\qty{6.5}{K/km}$ | 7 | [@ussa1976] |

The chapters round two of these values, to $\qty{1.2}{kg/m^3}$ and $\qty{343}{m/s}$. Chapter 11 takes $c_p = 7R/(2M) = \qty{1005}{J/(kg.K)}$, the value for an ideal gas of molecules with two atoms. Chapter 7 takes $M = \qty{0.0289644}{kg/mol}$, the value of the standard atmosphere [@ussa1976]. Air in a room also holds water vapour, and a molecule of water is lighter than the mean molecule of air. So moist air is a little less dense, by at most 0.9 percent at $\qty{20}{°C}$.
