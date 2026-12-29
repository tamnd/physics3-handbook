---
title: Summary
---

- Where the heat goes. In a coal plant of $\qty{650}{MW}$ with steam at $\qty{566}{°C}$, 39 of each 100 units of the heat of the coal reach the grid. Another 48 go to the cooling water and 13 up the stack (@fig:pwp-opening).
- The Carnot limit. Steam at $\qty{565}{°C}$ and a river at $\qty{30}{°C}$ allow at most $\eta_\mathrm{C} = 1 - T_\mathrm{c}/T_\mathrm{h} = 0.638$ (@ex:pwp-carnot). The design plant reaches 38.6 percent, about 60 percent of such a limit.
- The flame. Carbon burnt in 20 percent more air than it needs, with no loss of heat, reaches about $\qty{2160}{K}$. Its Carnot limit, 0.86, holds only for the first joule. The gas cools as it gives up heat, and for all its heat down to $\qty{303}{K}$ the limit is about 0.68. Each joule that flows from the gas at $\qty{2160}{K}$ to steam at $\qty{838}{K}$ makes $\qty{7.30e-4}{J/K}$ of entropy and loses $\qty{0.221}{J}$ of work.
- The metal. Steel must last for decades at high temperature and pressure, so the steam stays far below the flame. Subcritical plants reach up to 38 percent, ultra-supercritical plants at $\qty{620}{°C}$ up to 45 percent, against the lower heating value.
- An engine that gives power. An endoreversible engine is reversible inside and takes in and gives out heat across finite differences of temperature. At the largest power its efficiency is $\eta_\mathrm{CA} = 1 - \sqrt{T_\mathrm{c}/T_\mathrm{h}}$ (@def:pwp-endoreversible), 0.399 for $\qty{838}{K}$ and $\qty{303}{K}$. Real coal plants lie a little below it (@tbl:pwp-plants).
- Two heating values. The higher heating value counts the latent heat of the water in the smoke, and the lower one does not. The same plant shows 38.6 percent against the first and 40.1 percent against the second.
- The Rankine cycle. A pump, a boiler, a turbine and a condenser each work in steady flow, with $q + w = h_\mathrm{out} - h_\mathrm{in}$. The efficiency is $\eta = [(h_3 - h_4) - (h_2 - h_1)]/(h_3 - h_2)$ (@eq:pwp-rankine).
- The pump. An ideal pump needs $w_\mathrm{p} = v(p_2 - p_1)$ (@eq:pwp-pump), $\qty{10.09}{kJ/kg}$ from $\qty{10}{kPa}$ to $\qty{10}{MPa}$. That is less than 1 percent of the work of the turbine, since the water is squeezed as a liquid.
- A simple cycle. Between $\qty{10}{MPa}$ and $\qty{10}{kPa}$, with steam at $\qty{500}{°C}$, the tables give $\eta = 0.402$ and a share of vapour $x_4 = 0.793$ at the turbine exit (@ex:pwp-rankine). A turbine that gives 85 percent of the ideal work cuts it to 0.341.
- The mean temperature. An ideal cycle has $\eta = 1 - T_\mathrm{c}/\bar T_\mathrm{h}$ with $q_\mathrm{in} = \bar T_\mathrm{h}(s_3 - s_2)$ (@eq:pwp-mean-temp). In the simple cycle $\bar T_\mathrm{h} = \qty{533.3}{K}$, though the steam reaches $\qty{773}{K}$. Of the heat in, 38 percent warms the liquid, 42 percent boils it and 20 percent superheats it.
- Better cycles. A colder condenser, hotter steam, reheat and supercritical steam raise the ideal efficiency, up to 0.463 at $\qty{25}{MPa}$ and $\qty{600}{°C}$ with reheat (@tbl:pwp-improve). Reheat and hotter steam also leave the exhaust drier. Supercritical steam by itself leaves it wetter, so such plants reheat. Feedwater heaters raise $\bar T_\mathrm{h}$ further.
- The plant. Boiler 0.881, steam cycle 0.463 and own use $650/687$ give the net 0.386 of the design. The coal plants of Vietnam in 2023 made about 0.33 of the heat of their coal into electricity, a rough figure.
- The Brayton cycle. A gas turbine squeezes air by the pressure ratio $r_p$, burns fuel in it at constant pressure and expands the hot gas. The ideal cycle gives $\eta = 1 - r_p^{(1-\gamma)/\gamma}$ (@eq:pwp-brayton), 0.575 for $r_p = 20$ and $\gamma = 1.4$ (@ex:pwp-brayton). A real machine with $r_p = 20.1$ reaches 41 percent.
- The hot gas. The compressor takes the share $T_2/T_3$ of the work of the turbine, 41 percent for $r_p = 20$ and gas at $\qty{1644}{K}$. With 10 percent lost in each machine, the efficiency falls to 0.453. The net work of each kilogram is largest at $r_p = (T_3/T_1)^{\gamma/(2(\gamma - 1))}$ (@eq:pwp-best-ratio), so a hotter gas allows a higher ratio.
- The exhaust. A gas turbine of $\qty{329}{MW}$ at 41 percent sends about $\qty{455}{MW}$ out in its exhaust. At $\qty{599}{°C}$, the exhaust is as hot as the steam of a coal plant.
- The combined cycle. A boiler on the exhaust of a gas turbine raises steam for a steam cycle, which burns no fuel of its own. With the share $r$ of the heat of the exhaust taken in, $\eta = \eta_1 + r\,\eta_2\,(1 - \eta_1)$ (@eq:pwp-combined). One OGT5-4000F gives $\qty{329}{MW}$, and its steam adds $\qty{156}{MW}$, so the pair reaches 0.604 with $r = 0.84$ and $\eta_2 = 0.39$ (@ex:pwp-combined).
- The pinch. The water boils at one temperature, and the gas must stay hotter than it at each point of the boiler. With one pressure of $\qty{10}{MPa}$ the gas leaves at $\qty{149}{°C}$. A lower pressure takes more heat but makes worse steam (@tbl:pwp-pressures), so real plants boil at three pressures.
- The limit of the pair. Gas at $\qty{1644}{K}$ and a condenser at $\qty{306}{K}$ allow 0.814. The burner takes in its heat at a mean of $\qty{1091}{K}$, which allows 0.72. The record is Keadby 2 at 64.18 percent. The gas plants of Vietnam made about 0.50 of the heat of their gas into electricity in 2023, a rough figure.
- The heat rate. The fuel for each kilowatt hour is $\mathrm{HR} = \qty{3600}{kJ/(kW h)}/\eta$ (@eq:pwp-heat-rate), $\qty{9000}{kJ/(kW h)}$ for 0.40. Compare heat rates only on the same heating value, and gross with gross or net with net.
- The cooling water. A coal plant of $\qty{1.0}{GW}$ at 38.6 percent sends $\qty{1.24}{GW}$ to its condenser. Once through, with water warmed by $\qty{8}{K}$, it needs $\dot m = \dot Q/(c\,\Delta T) = \qty{3.72e4}{kg/s}$ (@eq:pwp-cooling-flow), and a river of $\qty{500}{m^3/s}$ warms by $\qty{0.59}{K}$ (@ex:pwp-cooling). A cooling tower evaporates about $\qty{0.5}{t/s}$ instead, $\qty{1.8}{kg}$ for each kilowatt hour, and does not give it back.
- Combined heat and power. A turbine that stops at $\qty{0.1}{MPa}$ gives out its heat at $\qty{100}{°C}$, where a town can use it. The ideal cycle then makes 0.330 of its heat into work instead of 0.402. Counted with the work that the heat could still give, it reaches 0.48 against 0.46.
- Plants hour by hour. The efficiency of each hour is $\eta = 3.6P/H$ with $P$ in MW and $H$ in GJ (@eq:pwp-lab-eta). The fuel lies on a line $H = H_0 + bP$ (@eq:pwp-fuel-line), so the efficiency falls at part load. The coal unit Springerville 1 reaches 0.382 at full load and 0.361 at half load, the combined cycle West Phoenix CC5B 0.465 and 0.430, by the lines and against the higher heating value (@tbl:pwp-lab-fits). In the hours at $\qty{250}{MW}$ or more, the output of CC5B falls by $\qty{0.200}{MW}$ for each kelvin of the air, far less than the density of the air by itself would give.

| Quantity | Symbol | Formula | Unit |
| --- | --- | --- | --- |
| Carnot efficiency | $\eta_\mathrm{C}$ | $1 - T_\mathrm{c}/T_\mathrm{h}$ | 1 |
| endoreversible efficiency | $\eta_\mathrm{CA}$ | $1 - \sqrt{T_\mathrm{c}/T_\mathrm{h}}$ | 1 |
| work lost in a flow of heat | $W_\mathrm{lost}$ | $T_0 Q (1/T_2 - 1/T_1)$ | $\mathrm{J}$ |
| steady flow, per kilogram | $q + w$ | $h_\mathrm{out} - h_\mathrm{in}$ | $\mathrm{J/kg}$ |
| work of an ideal pump | $w_\mathrm{p}$ | $v(p_2 - p_1)$ | $\mathrm{J/kg}$ |
| share of vapour | $x$ | $(s - s_\mathrm{l})/(s_\mathrm{v} - s_\mathrm{l})$ | 1 |
| enthalpy of wet steam | $h$ | $h_\mathrm{l} + x(h_\mathrm{v} - h_\mathrm{l})$ | $\mathrm{J/kg}$ |
| efficiency of the Rankine cycle | $\eta$ | $[(h_3 - h_4) - (h_2 - h_1)]/(h_3 - h_2)$ | 1 |
| mean temperature of the heat input | $\bar T_\mathrm{h}$ | $q_\mathrm{in}/(s_3 - s_2)$ | $\mathrm{K}$ |
| efficiency of an ideal cycle | $\eta$ | $1 - T_\mathrm{c}/\bar T_\mathrm{h}$ | 1 |
| pressure ratio | $r_p$ | $p_2/p_1$ | 1 |
| temperature after an adiabatic compressor | $T_2$ | $T_1 r_p^{(\gamma-1)/\gamma}$ | $\mathrm{K}$ |
| efficiency of the Brayton cycle | $\eta$ | $1 - r_p^{(1-\gamma)/\gamma}$ | 1 |
| back work of the Brayton cycle | $w_\mathrm{c}/w_\mathrm{t}$ | $T_2/T_3$ | 1 |
| best pressure ratio | $r_p$ | $(T_3/T_1)^{\gamma/(2(\gamma-1))}$ | 1 |
| efficiency of a combined cycle | $\eta$ | $\eta_1 + r\,\eta_2\,(1 - \eta_1)$ | 1 |
| mean temperature at constant $c_p$ | $\bar T_\mathrm{h}$ | $(T_3 - T_2)/\ln(T_3/T_2)$ | $\mathrm{K}$ |
| heat rate | $\mathrm{HR}$ | $\qty{3600}{kJ/(kW h)}/\eta$ | $\mathrm{kJ/(kW\,h)}$ |
| flow of cooling water | $\dot m$ | $\dot Q/(c\,\Delta T)$ | $\mathrm{kg/s}$ |
| efficiency of one hour | $\eta$ | $3.6\,P/H$, $P$ in MW, $H$ in GJ | 1 |
| fuel line | $H$ | $H_0 + b\,P$ | $\mathrm{GJ}$ |
