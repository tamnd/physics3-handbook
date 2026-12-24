---
title: Water, air and the scales of temperature
---

The labs and the examples of this book use water and air again and again. This page gathers their properties at one state, \qty{20}{°C} and \qty{101.325}{kPa}, and says how well each value is known. For water and air the uncertainty is the one that the source states, with the coverage factor $k = 2$, which covers about \qty{95}{\%} of the cases.

## Water

| Property | Value at \qty{20}{°C} | Uncertainty | Source |
| --- | --- | --- | --- |
| density $\rho$ | \qty{998.207}{kg/m^3} | \qty{0.001}{kg/m^3} | [@lemmon2026; @patek2009] |
| specific heat capacity $c_p$ | \qty{4184}{J/(kg.K)} | \qty{0.1}{\%} | [@lemmon2026; @patek2009] |
| speed of sound | \qty{1482.3}{m/s} | \qty{0.005}{\%} | [@lemmon2026; @patek2009] |
| thermal conductivity $k$ | \qty{0.598}{W/(m.K)} | \qty{0.7}{\%} | [@lemmon2026; @iapws2011cond] |
| volume expansivity $\alpha_V$ | \qty{2.07e-4}{K^{-1}} | not stated | slope of the density [@lemmon2026] |
| compressibility $\kappa_T$ | \qty{4.59e-10}{Pa^{-1}} | not stated | slope of the density [@lemmon2026] |
| vapour pressure | \qty{2.339}{kPa} | below \qty{0.02}{\%} | [@lemmon2026; @iapws2018] |
| latent heat of vaporisation $L_\mathrm{v}$ | \qty{2453.5}{kJ/kg} | \qty{0.4}{kJ/kg} | [@lemmon2026; @iapws2003unc] |

The heat capacity changes a little with the temperature. Most examples of the book take \qty{4186}{J/(kg.K)}, the value near \qty{17}{°C}, which differs from the table by \qty{0.05}{\%}. Chapter 5 takes the conductivity at \qty{300}{K}, where it is \qty{0.613}{W/(m.K)} [@bergman2011].

Some properties belong to another state:

- Ice melts at \qty{0}{°C} and \qty{101.325}{kPa} with $L_\mathrm{f} = \qty{333.4(2)}{kJ/kg}$, and each kilogram gains the entropy \qty{1.2207(7)}{kJ/(kg.K)} [@feistel2006]. The digits in brackets are the standard uncertainty [@iapws2009ice].
- At \qty{100}{°C}, $L_\mathrm{v} = \qty{2256.4}{kJ/kg}$, again within \qty{0.4}{kJ/kg} [@lemmon2026; @iapws2003unc].
- The triple point lies at \qty{273.16}{K} and \qty{611.657}{Pa}, and the critical point at \qty{647.096}{K} and \qty{22.064}{MPa} [@wagner2002].

## Dry air

| Property | Value at \qty{20}{°C} | Uncertainty | Source |
| --- | --- | --- | --- |
| density $\rho$ | \qty{1.204}{kg/m^3} | \qty{0.1}{\%} | [@lemmon2000] |
| specific heat capacity $c_p$ | \qty{1006}{J/(kg.K)} | \qty{1}{\%} | [@lemmon2000] |
| specific heat capacity $c_V$ | \qty{718}{J/(kg.K)} | \qty{1}{\%} | [@lemmon2000] |
| ratio $\gamma = c_p/c_V$ | 1.40 | not stated | from the two values above |
| speed of sound | \qty{343.4}{m/s} | \qty{0.2}{\%} | [@lemmon2000; @cramer1993] |
| thermal conductivity $k$ | \qty{0.0259}{W/(m.K)} | below \qty{3}{\%} | [@huber2011gases] |
| molar mass $M$ | \qty{28.96}{g/mol} | below the last digit | [@lemmon2000] |
| molecules in a cubic metre | \qty{2.50e25}{m^{-3}} | below the last digit | $p/(k_\mathrm{B}T)$ |
| root-mean-square speed | \qty{502}{m/s} | below the last digit | @eq:gas-rms-speed |

The chapters round some of these values, as \qty{1005}{J/(kg.K)} and \qty{343}{m/s}, by less than the uncertainty in the table. The air of a room also holds water vapour. A molecule of water is lighter than the mean molecule of air, so moist air is less dense. At \qty{20}{°C} the difference is \qty{0.9}{\%} at most.

## The scales of temperature

Let $T$ be the temperature in kelvins, $\theta$ the reading in °C and $\theta_\mathrm{F}$ the reading in degrees Fahrenheit. Then
$$ \theta = T - \qty{273.15}{K} , \qquad \theta_\mathrm{F} = 1.8\,\theta + 32 , \qquad \theta = \frac{\theta_\mathrm{F} - 32}{1.8} . $$ {#eq:t1-scales}
Here $\theta$ stands for its number in degrees Celsius. A *difference* of \qty{1}{K} is a difference of \qty{1}{°C} and of 1.8 degrees Fahrenheit. Some engineers in the United States use the Rankine scale. It starts at absolute zero and counts in steps of the Fahrenheit size, so its reading is $1.8\,T$.

| | K | °C | °F |
| --- | --- | --- | --- |
| absolute zero | 0 | −273.15 | −459.67 |
| nitrogen boils | 77.36 | −195.79 | −320.4 |
| the Celsius and Fahrenheit readings agree | 233.15 | −40 | −40 |
| ice melts | 273.15 | 0 | 32 |
| a room | 293.15 | 20 | 68 |
| a human body | 310.15 | 37 | 98.6 |
| water boils | 373.12 | 99.97 | 211.95 |

The two changes of phase and the boiling of nitrogen are at \qty{101.325}{kPa}. The definition of the Celsius scale is exact, and so are the factor 1.8 and the number 32 (@sec:tem-absolute-zero).
