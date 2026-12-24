---
title: The condition of equilibrium
---

In @ex:fre-ice a kilogram of ice and a kilogram of water had the same Gibbs energy at \qty{0}{°C}, and that made \qty{0}{°C} the melting point. The lines of @fig:phs-water-diagram are melting points and boiling points at every pressure. This section turns the result of Chapter 10 into a rule for any two phases, and the rule draws the lines.

## The chemical potential

A phase of a pure substance is the same all through. Twice as much of it, at the same temperature and pressure, has twice the Gibbs energy. So the Gibbs energy of a phase is the number of moles times a quantity that depends on $T$ and $p$ only.

::: definition def:phs-chemical-potential (Chemical potential)
The **chemical potential** $\mu$ of a pure substance in one phase is its Gibbs energy for each mole:
$$ \mu(T, p) = \frac{G}{n} = \left(\frac{\partial G}{\partial n}\right)_{T,p} . $$ {#eq:phs-mu}
It is measured in joules for each mole. The second form is the extra Gibbs energy of a system when one more mole joins it at a fixed temperature and pressure.
:::

Divide @eq:fre-dg by $n$. With $S_\mathrm{m} = S/n$ and $V_\mathrm{m} = V/n$, the entropy and the volume of one mole,
$$ \mathrm{d}\mu = -S_\mathrm{m}\,\mathrm{d}T + V_\mathrm{m}\,\mathrm{d}p . $$ {#eq:phs-dmu}
So $\mu$ falls as the temperature rises, faster for a phase of more entropy, and rises with the pressure, faster for one of more volume. For an ideal gas at a fixed temperature, $V_\mathrm{m} = RT/p$, and @eq:phs-dmu adds up to
$$ \mu(T, p) = \mu(T, p_0) + RT\ln\frac{p}{p_0} . $$ {#eq:phs-mu-gas}
A liquid has a small volume that hardly changes, so its $\mu$ grows by only $V_\mathrm{m}(p - p_0)$. For water, $V_\mathrm{m} = \qty{1.81e-5}{m^3/mol}$, and one more atmosphere adds less than \qty{2}{J/mol}.

## Which way matter goes

Why call it a potential? Heat goes from a high temperature to a low one, and a piston moves from a high pressure towards a low one. The chemical potential plays the same part for matter.

::: derivation der:phs-flow (Matter goes to the lower chemical potential)
Take $n_1$ moles of a substance in phase 1 and $n_2$ moles in phase 2, at the same temperature and pressure. A bath holds the temperature, and a piston holds the pressure. The Gibbs energy of the whole is
$$ G = n_1\mu_1(T, p) + n_2\mu_2(T, p) . $$
Now let $\mathrm{d}n$ moles go from phase 1 to phase 2. Then $n_1$ falls by $\mathrm{d}n$ and $n_2$ grows by $\mathrm{d}n$, while $T$ and $p$ stay fixed:
$$ \mathrm{d}G = (\mu_2 - \mu_1)\,\mathrm{d}n . $$
By @eq:fre-dg-rule the Gibbs energy can only fall, so $\mathrm{d}n$ has the sign of $\mu_1 - \mu_2$. Matter goes from the phase of the higher chemical potential to the phase of the lower one. It stops going either way only when
$$ \mu_1(T, p) = \mu_2(T, p) . $$ {#eq:phs-equal-g}
:::

::: lean der:phs-flow
Lean checks this derivation for any amount that moves, not only a small one. The two chemical potentials stay fixed. Lean shows that a fall of $G$ needs matter to move to the lower $\mu$. It also shows that $G$ stays the same for each amount exactly when $\mu_1 = \mu_2$.
:::

Two phases that meet this condition are in **phase equilibrium**. They can share a jar for any time, in any proportion, and moving heat in or out only turns one into the other. If the two potentials differ, the phase of the higher one shrinks until it is gone.

In a lake in winter, the ice on top has a lower $\mu$ than the water below it. The water freezes at the boundary, as fast as the cold air takes away the latent heat. In spring the order reverses, and the ice melts. The rule also sets the pressure of the vapour over a liquid. If the vapour has the higher $\mu$, it condenses; if lower, more liquid evaporates. With @eq:phs-mu-gas, that fixes its pressure at the value $p_\mathrm{s}(T)$ where the two are equal.

## Lines and points

Why does each pressure have its own boiling point? @eq:phs-equal-g is one equation in the two unknowns $T$ and $p$. Its solutions are not a region of the plane, nor a single point, but a line. Pick the temperature, and the pressure of the balance follows. This is why a boiling point belongs to each pressure, and why a cylinder of carbon dioxide has its pressure set by its temperature (@ex:phs-cylinder).

Three phases in balance need $\mu_1 = \mu_2$ and $\mu_2 = \mu_3$ together. Those are two equations in two unknowns, and in general they meet at one point: the triple point of @def:phs-triple-point. Four phases of one substance would need three equations in two unknowns, which in general have no solution. So a pure substance never has four phases in balance. Gibbs counted in the same way for mixtures [@gibbs1878]. A system of $C$ substances in $P$ phases is free to change $F = C - P + 2$ of its variables and stay in balance. For one substance, $F = 3 - P$: two for one phase, one for a line, none for a triple point.

## The two curves of water

@eq:phs-dmu says how each curve of $\mu$ bends. At a fixed pressure, the slope of $\mu$ against $T$ is $-S_\mathrm{m}$. A mole of steam at \qty{100}{°C} has $S_\mathrm{m} = \qty{132.5}{J/(mol.K)}$, and a mole of liquid water \qty{23.5}{J/(mol.K)}. So the curve of the vapour falls more than five times as steeply, and the two cross once, at the boiling point (@fig:phs-gibbs). Below it the liquid has the lower $\mu$ and is stable; above it the vapour is.

::: figure fig:phs-gibbs {fig=t1-12-gibbs width=0.9 interactive=phs-gibbs}
The chemical potential of liquid water and of its vapour against the temperature, from the NIST data [@lemmon2026]. Both are counted from the reference of the data, in which the liquid at the triple point has zero energy and zero entropy. The solid line of the vapour is at \qty{101.325}{kPa}, and the dashed one at \qty{33.7}{kPa}, the pressure on the top of Everest [@west1983]. The line of the liquid hardly moves. The crossings mark the boiling points, \qty{99.97}{°C} and \qty{71.8}{°C}.
:::

Lower the pressure, and @eq:phs-mu-gas moves the curve of the vapour down by $RT\ln(p/p_0)$. At \qty{33.7}{kPa} and near \qty{345}{K}, that is \qty{-3.16}{kJ/mol}, while the curve of the liquid moves by about a joule. The crossing slides to the left, to a lower temperature, and it slides far because the two curves meet at a shallow angle. Here is the first answer to the question of the chapter: on a mountain the vapour is cheaper, so the liquid gives way sooner. @sec:phs-clapeyron finds how far the crossing moves.

::: example ex:phs-steam-table (Equal potentials in the steam table)
At \qty{373.15}{K}, the NIST data give for the liquid $h_\mathrm{l} = \qty{419.17}{kJ/kg}$ and $s_\mathrm{l} = \qty{1.3072}{kJ/(kg.K)}$. For the vapour they give $h_\mathrm{v} = \qty{2675.6}{kJ/kg}$ and $s_\mathrm{v} = \qty{7.3541}{kJ/(kg.K)}$ [@lemmon2026]. Test @eq:phs-equal-g on these numbers.

*Solve.* The Gibbs energy of a kilogram is $h - Ts$. For the liquid it is $419.17 - 373.15 \times 1.3072 = \qty{-68.61}{kJ/kg}$. For the vapour it is $2675.6 - 373.15 \times 7.3541 = \qty{-68.58}{kJ/kg}$. For a mole of \qty{0.018015}{kg}, these are $\mu_\mathrm{l} = \qty{-1.2360}{kJ/mol}$ and $\mu_\mathrm{v} = \qty{-1.2355}{kJ/mol}$.

*Check.* The difference, \qty{0.03}{kJ/kg}, lies within the rounding of $h_\mathrm{v}$, which the table gives to a tenth. It is one part in 75000 of the latent heat. The equality also says that $h_\mathrm{v} - h_\mathrm{l} = T(s_\mathrm{v} - s_\mathrm{l})$, so the latent heat equals $T\,\Delta s$, as in @eq:ent-melting.
:::

## Why a puddle dries

Why does a puddle at \qty{25}{°C} dry in an afternoon, far below the boiling point? The rule of the chemical potential says why. The vapour that matters is the water in the air, with its own partial pressure, and it is an ideal gas mixed with the air. The liquid is in balance with vapour at $p_\mathrm{s}$. Vapour at a lower pressure has a lower $\mu$, by @eq:phs-mu-gas, so the liquid gives way to it.

::: example ex:phs-evaporation (The push of dry air)
At \qty{25}{°C} the saturation vapour pressure of water is \qty{3169.9}{Pa} [@lemmon2026]. The air of a room holds water vapour at half this pressure: its relative humidity is 50 percent. Find $\mu_\mathrm{v} - \mu_\mathrm{l}$ for the water of a puddle in this room.

*Solve.* By @eq:phs-mu-gas, the vapour at $p = 0.5\,p_\mathrm{s}$ lies below the vapour at $p_\mathrm{s}$ by
$$ RT\ln 0.5 = 8.314 \times 298.15 \times (-0.6931) = \qty{-1718}{J/mol} . $$
The vapour at $p_\mathrm{s}$ has the $\mu$ of the liquid. So the vapour of the room has a $\mu$ lower than the puddle by \qty{1718}{J/mol}, and water leaves the puddle.

*Check.* The liquid sits under the air at \qty{101.3}{kPa}, not at $p_\mathrm{s}$. That raises its $\mu$ by $V_\mathrm{m}(p - p_\mathrm{s}) = 1.81 \times 10^{-5} \times 98155 = \qty{1.78}{J/mol}$, a thousandth of the difference.
:::

At a relative humidity of 100 percent the difference is zero, and a puddle in the shade stays wet. Above it the vapour has the higher $\mu$, and water comes out of the air as dew on a cold glass. The speed of drying is another matter: it depends on how fast the vapour moves away from the surface, which is why wind helps. The chemical potential sets only the direction and the end.

::: check chk:phs-equilibrium
1. A cube of ice at \qty{-5}{°C} lies on a block of ice at \qty{-5}{°C}. Which has the higher $\mu$, and does anything happen?
2. Use @eq:phs-dmu to explain why the curve of $\mu$ of a vapour falls more steeply with $T$ than that of its liquid.
3. Why can a pure substance not have four phases in balance?
4. At what relative humidity does a puddle neither dry nor grow? Explain with @eq:phs-mu-gas.
:::
