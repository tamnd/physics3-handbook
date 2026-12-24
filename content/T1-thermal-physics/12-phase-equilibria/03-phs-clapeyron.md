---
title: The Clausius-Clapeyron equation
---

B1 took the slope of the curve of the vapour pressure as given, in @eq:bol-cc-slope, and left its derivation to this book. The condition @eq:phs-equal-g now gives it in a few lines, for any line of the phase diagram and with no model of the vapour. This section derives it, tests it on water from \qty{1}{°C} to near the critical point, and integrates it to find the boiling point on Everest.

## The slope of a line

How steep is each line of the map? On a line of the phase diagram, $\mu_1 = \mu_2$ at every point. Step along the line from $(T, p)$ to $(T + \mathrm{d}T, p + \mathrm{d}p)$. The two potentials are still equal at the new point, so they changed by the same amount.

::: derivation der:phs-clapeyron (The slope of the line between two phases)
By @eq:phs-dmu, the equal changes $\mathrm{d}\mu_1 = \mathrm{d}\mu_2$ read
$$ -S_{\mathrm{m}1}\,\mathrm{d}T + V_{\mathrm{m}1}\,\mathrm{d}p = -S_{\mathrm{m}2}\,\mathrm{d}T + V_{\mathrm{m}2}\,\mathrm{d}p . $$
Collect the terms in $\mathrm{d}p$ on one side and those in $\mathrm{d}T$ on the other:
$$ \frac{\mathrm{d}p}{\mathrm{d}T} = \frac{S_{\mathrm{m}2} - S_{\mathrm{m}1}}{V_{\mathrm{m}2} - V_{\mathrm{m}1}} = \frac{\Delta s}{\Delta v} , $$
where the last form divides the top and the bottom by the molar mass. So $\Delta s$ and $\Delta v$ are the changes of the entropy and the volume of a kilogram. A kilogram that goes from phase 1 to phase 2 at the temperature $T$ takes in the latent heat $L$, so $\Delta s = L/T$ by @eq:ent-melting. Hence
$$ \frac{\mathrm{d}p}{\mathrm{d}T} = \frac{L}{T\,\Delta v} . $$ {#eq:phs-clapeyron}
:::

::: lean der:phs-clapeyron
Lean checks this derivation for two phases with different volumes. Along the line the two chemical potentials are equal, by assumption. With the chain rule of Mathlib it finds both forms of the slope. Lean also checks @der:phs-cc-linear: it integrates the slope for an ideal vapour and a latent heat that falls along a line.
:::

This is the **Clausius-Clapeyron equation**. It holds on every line of a phase diagram, with $L$ the latent heat of a kilogram and $\Delta v = v_2 - v_1$ the change of its volume. Nothing in it is approximate. B1 gave two forms of it: @eq:bol-clapeyron, which turns it upside down for melting, and @eq:bol-cc-slope, which drops the liquid and treats the vapour as ideal.

The signs explain the shapes of @fig:phs-water-diagram and @fig:phs-co2-diagram. Melting, boiling and sublimation all take in heat, so $L > 0$. Boiling and sublimation make a much larger volume, so their lines rise steeply to the right. When ice Ih melts, the volume shrinks, $\Delta v < 0$, and its line leans to the left. When dry ice melts, the volume grows, and its line leans to the right.

The equation also follows from a Maxwell relation. Hold a cylinder of liquid and vapour at a fixed temperature, and pull its piston out by $\mathrm{d}V$. A mass $\mathrm{d}V/\Delta v$ evaporates, and the entropy grows by $\Delta s\,\mathrm{d}V/\Delta v$, so $(\partial S/\partial V)_T = \Delta s/\Delta v$. The pressure stays at $p_\mathrm{s}(T)$ for any volume, so $(\partial p/\partial T)_V = \mathrm{d}p_\mathrm{s}/\mathrm{d}T$. The relation $(\partial S/\partial V)_T = (\partial p/\partial T)_V$ of @eq:mxr-maxwell-ft makes the two equal, which is @eq:phs-clapeyron again.

## A test on water

::: example ex:phs-slope-100 (The slope at the normal boiling point)
At \qty{373.15}{K}, the NIST data give $h_\mathrm{v} - h_\mathrm{l} = 2675.6 - 419.17 = \qty{2256.43}{kJ/kg}$, a vapour of \qty{0.59817}{kg/m^3} and a liquid of \qty{958.35}{kg/m^3} [@lemmon2026]. Find the slope of the curve of the vapour pressure from @eq:phs-clapeyron, and compare it with the slope of the data and with @eq:bol-cc-slope.

*Solve.* A kilogram of vapour fills $1/0.59817 = \qty{1.67177}{m^3}$ and a kilogram of liquid $1/958.35 = \qty{0.00104}{m^3}$. So $\Delta v = \qty{1.67072}{m^3/kg}$, and
$$ \frac{\mathrm{d}p}{\mathrm{d}T} = \frac{2256430}{373.15 \times 1.67072} = \qty{3619.4}{Pa/K} . $$

*Check.* The data give \qty{0.097852}{MPa} at \qty{372.15}{K} and \qty{0.10509}{MPa} at \qty{374.15}{K}. Their slope is $(105090 - 97852)/2 = \qty{3619}{Pa/K}$, the same to four figures. With the ideal vapour and no liquid volume, B1 found \qty{3.56}{kPa/K}, 1.6 percent too low. Steam at \qty{100}{°C} takes 1.55 percent less room than an ideal gas, and the liquid takes away another 0.06 percent of $\Delta v$.
:::

@fig:phs-slope repeats the test along the whole line. Over the range from \qty{275}{K} to \qty{645}{K} the two slopes never differ by more than 0.30 percent. The small gaps come from the rounding of the data. The figure also shows how the ideal form fails. It is 1.6 percent low at \qty{100}{°C}, 10 percent low at \qty{200}{°C} and 34 percent low at \qty{300}{°C}. Near the critical point it gives a ninth of the true slope, because there the vapour is almost as dense as the liquid.

::: figure fig:phs-slope {fig=t1-12-slope width=1}
The slope of the curve of the vapour pressure of water, from the NIST data [@lemmon2026]. (a) The slope from @eq:phs-clapeyron with the latent heat and the two densities, as a line, on a scale of powers of ten. The dots are the slopes of the pressures between neighbouring rows. (b) The slope of the ideal form @eq:bol-cc-slope divided by the true one, $pM\,\Delta v/(RT)$.
:::

The NIST values all come from one equation of state for water, and any such equation obeys @eq:phs-clapeyron by its construction. So this test checks the derivation and our arithmetic, not water itself. Its use runs the other way: from a table of vapour pressures and densities, the equation gives the latent heat with no calorimeter.

## A latent heat that changes

B1 integrated the ideal form with a fixed latent heat, @eq:bol-cc. The line from \qty{100}{°C} was 21 percent too high at \qty{20}{°C}. Most of that error comes from the latent heat, which is \qty{2453.5}{kJ/kg} at \qty{20}{°C} and \qty{2256.4}{kJ/kg} at \qty{100}{°C}. Over the range of a kitchen it falls along a line that is nearly straight. The data give \qty{2307.99}{kJ/kg} at \qty{80}{°C} and \qty{2202.09}{kJ/kg} at \qty{120}{°C}, so its slope is $\lambda = (2202.09 - 2307.99)/40 = \qty{-2.65}{kJ/(kg.K)}$.

::: derivation der:phs-cc-linear (The curve with a latent heat that falls)
Keep the vapour ideal and drop the volume of the liquid, as in B1, but let the latent heat change as $L = L_0 + \lambda(T - T_0)$. Then @eq:phs-clapeyron becomes
$$ \frac{\mathrm{d}\ln p}{\mathrm{d}T} = \frac{M L}{R T^2} = \frac{M}{R}\left(\frac{L_0 - \lambda T_0}{T^2} + \frac{\lambda}{T}\right) . $$
Integrate from the point $(T_0, p_0)$ of the curve to $(T, p)$:
$$ \ln\frac{p}{p_0} = \frac{M}{R}\left[(L_0 - \lambda T_0)\left(\frac{1}{T_0} - \frac{1}{T}\right) + \lambda\ln\frac{T}{T_0}\right] . $$ {#eq:phs-cc-linear}
With $\lambda = 0$ this is @eq:bol-cc.
:::

Start from the normal boiling point, $T_0 = \qty{373.124}{K}$ and $p_0 = \qty{101.325}{kPa}$, with $L_0 = \qty{2256.4}{kJ/kg}$. @fig:phs-curve compares both forms with the data. At \qty{20}{°C} the fixed latent heat gives a pressure 21.4 percent too high, and @eq:phs-cc-linear 1.3 percent. Down to \qty{1}{°C}, and up to \qty{120}{°C}, the new form stays within 1.6 percent. The error that is left comes from the vapour, which is not an ideal gas. Above \qty{150}{°C} it also comes from the latent heat, which falls faster than a line.

::: figure fig:phs-curve {fig=t1-12-curve width=1}
The saturation vapour pressure of water from the integrated forms, against the NIST data [@lemmon2026]. Both start at the normal boiling point. (a) The pressure of the data (dots) and of the two forms (lines), from \qty{1}{°C} to \qty{200}{°C}, on a scale of powers of ten. (b) The error of each form in percent: @eq:bol-cc with $L_0 = \qty{2256.4}{kJ/kg}$, dashed, and @eq:phs-cc-linear with $\lambda = \qty{-2.65}{kJ/(kg.K)}$, solid.
:::

::: simulation sim:phs-clapeyron (The curve of the vapour pressure, step by step) {sim=clapeyron}
How sure can we be that the ideal vapour is to blame for the error that is left? The program `sims/T1/clapeyron` integrates the equation in small steps, so it needs no closed form. It starts from the same point, \qty{373.124}{K} and \qty{101.325}{kPa}. With a latent heat that is fixed, or that falls along a line, it gives back the two curves of @fig:phs-curve. Then it takes $L$ and $\Delta v$ at each temperature from the table of the data, with no ideal gas and no line. This third curve stays within about 0.2 percent of the data from \qty{1}{°C} to \qty{100}{°C}. The curve with the falling latent heat errs by up to 1.6 percent, and the fixed one by up to 36 percent. So @eq:phs-clapeyron holds, and the errors come from the two models. The 1.6 percent comes mostly from the ideal vapour. The program also turns the curve round and lists the boiling point for pressures from 20 to \qty{200}{kPa}: at \qty{70}{kPa} water boils at \qty{89.8}{°C}. Change the slope $\lambda$ with the flag `-slope`.
:::

Read the other way, two points of the curve give the latent heat. That is how latent heats are often measured: a manometer and a thermometer are easier to use than a calorimeter on a boiling liquid.

::: example ex:phs-latent-two (The latent heat from two pressures)
The NIST data give the vapour pressure of water as \qty{47.414}{kPa} at \qty{353.15}{K} and \qty{70.182}{kPa} at \qty{363.15}{K} [@lemmon2026]. Find the latent heat between them, first with the ideal form and then with @eq:phs-clapeyron and the volume $\Delta v = \qty{2.82478}{m^3/kg}$ at \qty{358.15}{K}.

*Solve.* With a fixed latent heat, @eq:bol-cc gives $L = (R/M)\ln(p_2/p_1)/(1/T_1 - 1/T_2)$. Here $\ln(70.182/47.414) = 0.39217$ and $1/353.15 - 1/363.15 = \qty{7.7975e-5}{K^{-1}}$, so
$$ L = \frac{461.52 \times 0.39217}{7.7975 \times 10^{-5}} = \qty{2.3212e6}{J/kg} . $$
With @eq:phs-clapeyron, the slope between the two points is $(70182 - 47414)/10 = \qty{2276.8}{Pa/K}$. At the middle temperature,
$$ L = T\,\Delta v\,\frac{\mathrm{d}p}{\mathrm{d}T} = 358.15 \times 2.82478 \times 2276.8 = \qty{2.3034e6}{J/kg} . $$

*Check.* The data give \qty{2295.29}{kJ/kg} at \qty{358.15}{K}. The ideal form is 1.1 percent high, because steam at \qty{85}{°C} is denser than an ideal gas. The exact form is 0.35 percent high. The curve bends upwards, so its chord over \qty{10}{K} is steeper than its slope at the middle.
:::

## The boiling point on Everest

Now the question of the chapter can be answered to a few tenths of a kelvin. In 1981 a team on the top of Everest measured the pressure of the air [@west1983]. It was \qty{33.7}{kPa}, higher than the \qty{31.5}{kPa} of the standard atmosphere.

::: example ex:phs-everest (Water on the top of Everest)
Find the boiling point of water at \qty{33.7}{kPa} from @eq:phs-cc-linear, with $T_0 = \qty{373.124}{K}$, $p_0 = \qty{101.325}{kPa}$, $L_0 = \qty{2256.4}{kJ/kg}$ and $\lambda = \qty{-2.65}{kJ/(kg.K)}$. Compare it with the fixed latent heat and with the data.

*Solve.* The boiling point is the $T$ at which $\ln(p/p_0) = \ln(33.7/101.325) = -1.10084$. @eq:phs-cc-linear cannot be solved for $T$ in closed form, but two trials find it. With $M/R = \qty{2.16674e-3}{kg.K/J}$ and $L_0 - \lambda T_0 = \qty{3.24518e6}{J/kg}$, it gives $-1.12241$ at \qty{344.15}{K} and $-1.07988$ at \qty{345.15}{K}. The target lies at the fraction $0.02157/0.04253 = 0.507$ of the step, so $T_\mathrm{b} = \qty{344.66}{K}$, or \qty{71.51}{°C}.

*Check.* The fixed latent heat, with @eq:bol-cc-boiling, gives \qty{71.06}{°C}. The data give \qty{71.79}{°C} [@lemmon2026]. The falling latent heat closes more than half of the gap, and the steam, which is not an ideal gas, explains most of the rest.
:::

@fig:phs-height draws the boiling point against the height in the standard atmosphere, with the five places of @fig:phs-opening. Near sea level, @eq:phs-clapeyron turned over gives $\mathrm{d}T/\mathrm{d}p = 1/3619.4 = \qty{0.276}{K/kPa}$. At sea level the air loses \qty{12.0}{Pa} in each metre of height, as B1 found, so the boiling point falls by $12.0 \times 0.276 = \qty{3.3}{K}$ for each kilometre. Higher up the air thins more slowly, but the curve of the vapour is flatter, and the two nearly cancel. On the top of Everest the rate is \qty{3.43}{K} for each kilometre, and from Hanoi to the top the fall is \qty{29.7}{K}.

::: figure fig:phs-height {fig=t1-12-height width=1 interactive=phs-mountain}
The boiling point of water against the height, at the pressure of the standard atmosphere [@ussa1976]. (a) The boiling point from the NIST data [@lemmon2026], with the five places of @fig:phs-opening. The open circle marks the pressure measured on Everest in 1981 [@west1983]. (b) The error of @eq:bol-cc-boiling, dashed, and of @eq:phs-cc-linear, solid, against the data.
:::

So the answer to the question has two parts. The boiling point falls because a lower pressure lowers the chemical potential of the vapour, by @eq:phs-mu-gas, while that of the liquid hardly moves. It falls by $T\,\Delta v/L$ for each pascal, about \qty{0.28}{K} for each kilopascal near sea level. On a mountain it falls faster, since the vapour is thinner and $\Delta v$ is larger.

::: check chk:phs-clapeyron
1. Use @eq:phs-clapeyron to explain why the line between ice and water leans to the left on @fig:phs-water-diagram.
2. At \qty{20}{°C}, water has $L = \qty{2453.5}{kJ/kg}$ and its vapour fills \qty{57.76}{m^3/kg}. Find the slope of the curve of the vapour pressure.
3. Why does the ideal form @eq:bol-cc-slope fail near the critical point?
4. Water boils at \qty{100.0}{°C} at sea level. Estimate its boiling point when the pressure falls by \qty{3}{kPa} before a storm.
:::
