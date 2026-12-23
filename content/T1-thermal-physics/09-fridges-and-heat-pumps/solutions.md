---
title: Solutions
---

## Check yourself

::: answer chk:frg-ready
1. By the first law over a cycle, $120 - 50 = \qty{70}{J}$.
2. By @eq:sdl-fridge-limit, $255/40 = 6.4$ joules of heat for each joule.
3. $0.20 \times 2.26 = \qty{0.452}{MJ}$.
4. $0.10 \times 3.6 \times 10^6 = \qty{3.6e5}{J}$, or \qty{360}{kJ}.
5. $600/300 = \qty{2.0}{J/K}$.
:::

::: answer chk:frg-backward
1. $K_\mathrm{hp} = 3.6/1.0 = 3.6$. From outside it takes $3.6 - 1.0 = \qty{2.6}{kJ}$, so $K_\mathrm{fr} = 2.6$, one less.
2. The power is $60/1.2 = \qty{50}{W}$, and the room gets $60 + 50 = \qty{110}{W}$.
3. An efficiency compares the work out with the heat in, and the work is part of that heat. A coefficient compares a heat with the work in, and the heat that a machine moves is not made from the work.
4. The air conditioner gives its heat to the street, so the heat leaves the room. The open fridge gives the heat back to the same room, with its work on top.
:::

::: answer chk:frg-carnot-limits
1. At \qty{0}{°C}, $293.15/20 = 14.7$. At \qty{-20}{°C}, $293.15/40 = 7.33$.
2. $253.15/40 = 6.33$.
3. Heat flows by itself only from a warmer body to a colder one. To take heat from the air, the coils must be colder than the air.
4. The limit is $T_\mathrm{h}/(T_\mathrm{h} - T_\mathrm{c})$. With $T_\mathrm{c} > 0$, the bottom is less than the top, so the ratio is more than 1.
:::

::: answer chk:frg-vapour-compression
1. A boiling fluid keeps one temperature at a fixed pressure while it takes in a large heat for each kilogram. So it takes and gives its heat nearly at two fixed temperatures, as the Carnot cycle does.
2. $x = (271.24 - 177.40)/(540.93 - 177.40) = 0.258$.
3. In a flow, the fluid behind does the work $p_1 v_1$ on each kilogram, and the kilogram does $p_2 v_2$ on the fluid ahead. With no heat and no shaft work, @eq:frg-steady-flow keeps $u + pv = h$, not $u$.
4. The throttle. A reversible turbine in its place, which takes the work of the expansion, would remove the loss.
:::

::: answer chk:frg-real
1. $12000/3500 = 3.43$. From the air it took $12000 - 3500 = \qty{8500}{kW.h}$.
2. The owners on the site chose to measure and share, and many of them designed and tuned their systems with care. The project took a wide mix of homes and installers.
3. The air was coldest, and the water flowed warmest to meet the largest need. The lift was largest, so the Carnot limit and the coefficient were lowest.
4. Water at \qty{14}{°C} with air at about \qty{23}{°C} needs a small lift. A freezer at \qty{-18}{°C} in a kitchen at \qty{22}{°C} needs \qty{40}{K}, before the gaps of the coils.
:::

::: answer chk:frg-fridge-lab
1. The fridge uses energy with no load at all, since heat leaks into the box through its walls and seals. Without the base use, that energy would count as work on the water.
2. The water lost $9.0 \times 4186 \times 14.2 = \qty{0.535}{MJ} = \qty{0.149}{kW.h}$. The meter read \qty{0.14}{kW.h}, and the base use for two hours is $0.60 \times 2/24 = \qty{0.05}{kW.h}$. So the extra was \qty{0.09}{kW.h}.
3. The kitchen gets all \qty{0.84}{kW.h} of electrical energy and the \qty{0.376}{kW.h} that left the water, \qty{1.22}{kW.h} in all.
4. Smaller. More heat leaks into the box, so the base use rises during the test. The extra reading then holds some of that rise, and $K_\mathrm{fr}$ comes out low.
:::

## Exercises

::: answer exr:frg-label
(a) 4.0. (b) \qty{6.0}{kW}. (c) 3.0.
:::

::: solution exr:frg-label
(a) By @eq:frg-cop, $K_\mathrm{hp} = 8.0/2.0 = 4.0$. (b) By @eq:frg-first-law, the air gives $8.0 - 2.0 = \qty{6.0}{kW}$. (c) Backward, the unit takes heat from the cold side with the same work, and by @eq:frg-plus-one, $K_\mathrm{fr} = 4.0 - 1 = 3.0$.
:::

::: answer exr:frg-claims
(a) 4.0, 10 and 4.5. (b) Claim (c). (c) Claim (b). (d) Claim (a).
:::

::: solution exr:frg-claims
(a) $K_\mathrm{hp} = 400/100 = 4.0$, $1000/100 = 10$ and $450/100 = 4.5$. (b) In (c), $400 + 100 = 500$, not 450, so \qty{50}{J} vanish in each cycle, against @eq:frg-first-law. (c) The limit of @eq:frg-hp-limit is $315/35 = 9.0$. Claim (b) passes the first law but has 10, above the limit. (d) Claim (a) obeys both laws, at \qty{44}{\%} of the limit.
:::

::: answer exr:frg-ice
(a) \qty{418}{kJ}. (b) \qty{209}{kJ}, or \qty{0.058}{kW.h}. (c) \qty{627}{kJ}.
:::

::: solution exr:frg-ice
(a) To cool the water to \qty{0}{°C}, $1.0 \times 4186 \times 20 = \qty{83.7}{kJ}$. To freeze it, $1.0 \times 334 = \qty{334}{kJ}$. In all, $Q_\mathrm{c} = \qty{417.7}{kJ}$. (b) $W_\mathrm{in} = 417.7/2.0 = \qty{208.9}{kJ}$, and $208.9 \times 10^3/(3.6 \times 10^6) = \qty{0.058}{kW.h}$. (c) $Q_\mathrm{h} = 417.7 + 208.9 = \qty{626.6}{kJ}$.
:::

::: answer exr:frg-limits-table
(a) 29.3, 14.7, 9.77 and 7.33. (b) 28.3, 13.7, 8.77 and 6.33. (c) Both fall, and the limit of the heat pump stays above 1.
:::

::: solution exr:frg-limits-table
(a) With $T_\mathrm{h} = \qty{293.15}{K}$, the lifts are \qty{10}{K}, \qty{20}{K}, \qty{30}{K} and \qty{40}{K}. By @eq:frg-hp-limit, $293.15/10 = 29.3$, $293.15/20 = 14.7$, $293.15/30 = 9.77$ and $293.15/40 = 7.33$. (b) Each limit of a fridge is one less, by @eq:frg-plus-one. (c) Both fall as the lift grows. The limit of a heat pump tends to 1 only as $T_\mathrm{c}$ tends to zero. The limit of a fridge falls below 1 once the lift is larger than $T_\mathrm{c}$.
:::

::: answer exr:frg-limit-derive
(a) $K_\mathrm{hp} \le T_\mathrm{h}/(T_\mathrm{h} - T_\mathrm{c})$. (b) The difference is $(T_\mathrm{h} - T_\mathrm{c})/(T_\mathrm{h} - T_\mathrm{c}) = 1$. (c) It grows without bound, and it tends to 1.
:::

::: solution exr:frg-limit-derive
(a) By @eq:frg-first-law, $W_\mathrm{in} = Q_\mathrm{h} - Q_\mathrm{c} = Q_\mathrm{h}(1 - T_\mathrm{c}/T_\mathrm{h})$. So $Q_\mathrm{h}/W_\mathrm{in} = 1/(1 - T_\mathrm{c}/T_\mathrm{h}) = T_\mathrm{h}/(T_\mathrm{h} - T_\mathrm{c})$. A real machine does worse, by the theorem of Carnot. (b) $T_\mathrm{h}/(T_\mathrm{h} - T_\mathrm{c}) - T_\mathrm{c}/(T_\mathrm{h} - T_\mathrm{c}) = 1$. (c) As $T_\mathrm{c}$ tends to $T_\mathrm{h}$, the bottom tends to zero and the limit grows without bound. As $T_\mathrm{c}$ tends to zero, the ratio tends to $T_\mathrm{h}/T_\mathrm{h} = 1$, the electric heater.
:::

::: answer exr:frg-ground
(a) 3.71. (b) 2.76. (c) \qty{27.0}{kW.h} and \qty{36.2}{kW.h}.
:::

::: solution exr:frg-ground
(a) The hot side is at \qty{313.15}{K} and the cold side at \qty{2}{°C}, \qty{275.15}{K}. The limit is $313.15/38 = 8.24$, and $0.45 \times 8.24 = 3.71$. (b) The cold side is at \qty{-11}{°C}, \qty{262.15}{K}. The limit is $313.15/51 = 6.14$, and $0.45 \times 6.14 = 2.76$. (c) $100/3.71 = \qty{27.0}{kW.h}$ and $100/2.76 = \qty{36.2}{kW.h}$.
:::

::: answer exr:frg-box-and-fluid
(a) 17.3. (b) 6.58. (c) Heat must flow into the cold coils from the box, and out of the warm coils to the kitchen.
:::

::: solution exr:frg-box-and-fluid
(a) $277.15/16 = 17.3$. (b) $263.15/40 = 6.58$. (c) Heat flows only down a difference of temperature, and the flow grows with the difference (@def:htr-coefficient). Coils of a fair size need gaps of several kelvins to move tens of watts. Larger coils would let the gaps shrink, at a higher price.
:::

::: answer exr:frg-cycle-30
(a) $x_2 = 0.986$ and $h_2 = \qty{590.08}{kJ/kg}$. (b) $q_\mathrm{c} = \qty{269.69}{kJ/kg}$, $w = \qty{49.15}{kJ/kg}$ and $K_\mathrm{fr} = 5.49$. (c) The limit is 6.58, so the cycle reaches \qty{83}{\%} of it. (d) \qty{0.222}{g/s}.
:::

::: solution exr:frg-cycle-30
(a) The compressor keeps $s = \qty{2.2975}{kJ/(kg.K)}$. By @eq:frg-mix at \qty{30}{°C}, $x_2 = (2.2975 - 1.2458)/(2.3123 - 1.2458) = 0.98612$. Then $h_2 = 271.24 + 0.98612 \times 323.33 = \qty{590.08}{kJ/kg}$. (b) The fluid leaves the condenser as liquid with $h_3 = \qty{271.24}{kJ/kg}$, and the throttle keeps it, by @eq:frg-throttle. So $q_\mathrm{c} = 540.93 - 271.24 = \qty{269.69}{kJ/kg}$ and $w = 590.08 - 540.93 = \qty{49.15}{kJ/kg}$. Then $K_\mathrm{fr} = 269.69/49.15 = 5.49$. (c) $263.15/40 = 6.58$, and $5.49/6.58 = 0.83$. (d) $60/269.69 = \qty{0.222}{g/s}$.
:::

::: answer exr:frg-throttle-loss
(a) $x_4 = 0.258$ and $s_4 = \qty{1.2726}{kJ/(kg.K)}$. (b) \qty{0.0268}{kJ/(kg.K)}, and \qty{7.06}{kJ/kg} of cooling. (c) 6.57, the Carnot limit within the rounding of the tables.
:::

::: solution exr:frg-throttle-loss
(a) By @eq:frg-mix with $h_4 = 271.24$, $x_4 = (271.24 - 177.40)/363.53 = 0.25814$. Then $s_4 = 0.91601 + 0.25814 \times 1.38149 = \qty{1.27262}{kJ/(kg.K)}$. (b) The liquid entered with $s_3 = 1.2458$, so the throttle makes $1.27262 - 1.2458 = \qty{0.0268}{kJ/(kg.K)}$. The cooling lost is $263.15 \times 0.02682 = \qty{7.06}{kJ/kg}$. (c) A reversible turbine keeps $s = 1.2458$, so $x = (1.2458 - 0.91601)/1.38149 = 0.23872$ and $h = 177.40 + 0.23872 \times 363.53 = \qty{264.18}{kJ/kg}$. The cooling is $540.93 - 264.18 = \qty{276.75}{kJ/kg}$. The turbine gives back $271.24 - 264.18 = \qty{7.06}{kJ/kg}$, so the net work is $49.15 - 7.06 = \qty{42.09}{kJ/kg}$. Then $K_\mathrm{fr} = 276.75/42.09 = 6.57$, the limit 6.58 of @exr:frg-cycle-30.
:::

::: answer exr:frg-compressor
\qty{37.7}{W}.
:::

::: solution exr:frg-compressor
Each second the fluid gains $0.30 \times 10^{-3} \times (640 - 520.99) \times 10^3 = \qty{35.7}{W}$ of enthalpy. By @eq:frg-steady-flow, $q + w = \qty{35.7}{W}$ with $q = \qty{-2}{W}$, so $w = 35.7 + 2 = \qty{37.7}{W}$.
:::

::: answer exr:frg-low-pressure
(a) Isobutane boils at \qty{-25}{°C} only at \qty{0.058}{MPa}. (b) Air flows in, and the fridge cools worse.
:::

::: solution exr:frg-low-pressure
(a) A fluid boils at one temperature for each pressure. For the evaporator to run at \qty{-25}{°C}, the isobutane must be at its boiling pressure there. By @tbl:frg-states that is \qty{0.058}{MPa}. (b) The air outside is at about \qty{0.10}{MPa}, so air and damp leak in, not isobutane out. The air does not condense, so it gathers in the condenser and raises the pressure there. The compressor then does more work for each kilogram, and the fridge cools worse. The damp can also freeze in the narrow throttle and block it.
:::

::: answer exr:frg-cycle-program
(a) From \qty{-30}{°C} to \qty{0}{°C}: 2.43, 2.75, 3.13, 3.57, 4.11, 4.78 and 5.61, against limits of 3.47, 3.82, 4.22, 4.69, 5.26, 5.96 and 6.83. (b) The share rises from \qty{70}{\%} to \qty{82}{\%}. (c) A smaller lift means a smaller fall across the throttle.
:::

::: solution exr:frg-cycle-program
(a) The function `Cycle` of `examples/T1/cycle/fridge.go` does each step:

```go file=examples/T1/cycle/fridge.go region=fridge
// Cycle takes isobutane round the ideal vapour-compression cycle, with the
// evaporator at c and the condenser at h. The vapour leaves the evaporator
// saturated, the compressor keeps its entropy, the liquid leaves the
// condenser saturated, and the throttle keeps its enthalpy. Cycle returns the
// heat from the box and the work, in kJ/kg, and their ratio K_fr.
func Cycle(c, h Sat) (qc, w, k float64) {
    x2 := (c.Sv - h.Sl) / (h.Sv - h.Sl) // vapour after the compressor
    h2 := h.Hl + x2*(h.Hv-h.Hl)
    qc = c.Hv - h.Hl // h1 - h4, with h4 = h3
    w = h2 - c.Hv    // h2 - h1
    return qc, w, qc / w
}

// Throttle returns the entropy that the throttle makes for each kilogram,
// in kJ/(kg K), and the cooling that it costs, T_c times that, in kJ/kg.
func Throttle(c, h Sat) (ds, lost float64) {
    x4 := (h.Hl - c.Hl) / (c.Hv - c.Hl)
    s4 := c.Sl + x4*(c.Sv-c.Sl)
    ds = s4 - h.Sl
    return ds, c.T * ds
}
```

For each evaporator temperature it takes $s_1 = s_\mathrm{v}$ and $h_1 = h_\mathrm{v}$ there. It finds $x_2$ and $h_2$ at \qty{40}{°C} with @eq:frg-mix, and $h_4 = h_\mathrm{l}$ at \qty{40}{°C}. The program gives the coefficients of the answer, with the Carnot limits $T_\mathrm{c}/(313.15 - T_\mathrm{c})$. (b) The shares are 0.70, 0.72, 0.74, 0.76, 0.78, 0.80 and 0.82. (c) The throttle drops the liquid through the whole lift, and part of it boils to cool the rest. That loss of cooling grows faster than the lift, so a small lift wastes less of the limit.
:::

::: answer exr:frg-coldest-day
(a) 2.59. (b) The limit is 6.53, and the heat pump reached \qty{40}{\%} of it.
:::

::: solution exr:frg-coldest-day
(a) $142.1/54.8 = 2.59$. (b) The hot side is at $35.2 + 5 = \qty{40.2}{°C}$, \qty{313.35}{K}, and the cold side at $-1.8 - 6 = \qty{-7.8}{°C}$, \qty{265.35}{K}. The limit is $313.35/48.0 = 6.53$, and $2.59/6.53 = 0.40$.
:::

::: answer exr:frg-two-samples
(a) \qty{3046}{kW.h}. (b) \qty{4286}{kW.h}. (c) \qty{12000}{kW.h}. (d) See the solution.
:::

::: solution exr:frg-two-samples
(a) $12000/3.94 = \qty{3046}{kW.h}$. (b) $12000/2.80 = \qty{4286}{kW.h}$. (c) An electric heater has $K_\mathrm{hp} = 1$, so it needs \qty{12000}{kW.h}. (d) The owners chose to join, and many of them sized, set and tuned their systems with care, often with low flow temperatures. Their machines are also newer, and most use propane. The project took homes as they came, with the installers of the market, a few years earlier.
:::

::: answer exr:frg-air-con
(a) \qty{0.43}{kW}. (b) \qty{1.93}{kW}. (c) The lift is larger, and more heat leaks into the room.
:::

::: solution exr:frg-air-con
(a) $1.5/3.5 = \qty{0.43}{kW}$. (b) By @eq:frg-first-law, $1.5 + 0.43 = \qty{1.93}{kW}$. (c) On a hotter day the warm coils must run hotter, so the lift grows and the coefficient falls. More heat also comes in through the walls and the windows, so the unit must move more.
:::

::: answer exr:frg-cooling-data
(a) 5.20, close to the median. (b) 14.6. (c) About \qty{36}{\%}.
:::

::: solution exr:frg-cooling-data
(a) $79029/15204 = 5.20$. The systems that cool the most pull the sum slightly away from the median. (b) The cold side is at $14.3 - 5 = \qty{9.3}{°C}$, \qty{282.45}{K}, and the hot side at $22.6 + 6 = \qty{28.6}{°C}$, \qty{301.75}{K}. By @eq:sdl-fridge-limit, $282.45/19.3 = 14.6$. (c) $5.29/14.6 = 0.36$. The pumps, the fans and the stops and starts of a small load cost more of the limit than in winter.
:::

::: answer exr:frg-lab-cooler
(a) \qty{0.167}{kW.h}. (b) About \qty{0.10}{kW.h}. (c) The step of the meter is a smaller share of a larger reading.
:::

::: solution exr:frg-lab-cooler
(a) $9.0 \times 4186 \times 16 = \qty{0.603}{MJ} = \qty{0.167}{kW.h}$. (b) $0.167/1.6 = \qty{0.105}{kW.h}$, which the meter shows as about \qty{0.10}{kW.h}. (c) A step of \qty{0.01}{kW.h} is \qty{10}{\%} of \qty{0.10}{kW.h} but only \qty{4}{\%} of \qty{0.24}{kW.h}. The warmer water gives the fridge more heat to move, and the meter a larger reading.
:::

::: answer exr:frg-winter-model
(a) \qty{126}{kW.h}. (b) 3.06 and \qty{41.1}{kW.h}. (c) 2.60 and \qty{48.5}{kW.h}. (d) \qty{7.4}{kW.h}, about \qty{15}{\%}.
:::

::: solution exr:frg-winter-model
(a) $250 \times 21 \times 24 = \qty{126000}{W.h}$, or \qty{126}{kW.h}. (b) The hot side is at \qty{40}{°C}, \qty{313.15}{K}, and the cold side at \qty{-6}{°C}, \qty{267.15}{K}. The limit is $313.15/46 = 6.81$, so $K_\mathrm{hp} = 0.45 \times 6.81 = 3.06$. The day needs $126/3.06 = \qty{41.1}{kW.h}$. (c) The hot side is at \qty{323.15}{K}, the limit $323.15/56 = 5.77$ and $K_\mathrm{hp} = 2.60$. The day needs $126/2.60 = \qty{48.5}{kW.h}$. (d) $48.5 - 41.1 = \qty{7.4}{kW.h}$, which is \qty{15}{\%} of the larger use.
:::
