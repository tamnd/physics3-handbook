---
title: Solutions
---

## Check yourself

::: answer chk:bol-ready
1. The weight is $\qty{2.0}{kg} \times \qty{9.81}{m/s^2} = \qty{19.6}{N}$, so $p = \qty{19.6}{N}/\qty{0.050}{m^2} = \qty{392}{Pa}$.
2. $\rho = pM/(RT) = \qty{101300}{Pa} \times \qty{0.0290}{kg/mol}/(\qty{8.314}{J/(mol K)} \times \qty{288.15}{K}) = \qty{1.226}{kg/m^3}$.
3. $Q = mL_\mathrm{f} = \qty{0.20}{kg} \times \qty{334}{kJ/kg} = \qty{66.8}{kJ}$.
4. $x = -\ln 0.68 = 0.386$, and $\ln 2 = 0.693$.
5. $Q = \qty{0.50}{kg} \times \qty{4184}{J/(kg K)} \times \qty{80}{K} = \qty{1.67e5}{J} = \qty{167}{kJ}$.
:::

::: answer chk:bol-pressure
1. By @eq:bol-hydrostatic with a constant density, $\Delta p = \rho g d = \qty{1000}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{2.0}{m} = \qty{19.6}{kPa}$.
2. In the warm air of Hanoi. The scale height grows in proportion to $T$. Warm air is less dense at the same pressure, so a metre of it weighs less, and the pressure falls more slowly with the height.
3. The pressure falls by $\qty{120}{Pa}$. At $\qty{12.0}{Pa}$ for each metre, the top floor is $\qty{10}{m}$ higher.
:::

::: answer chk:bol-phase-changes
1. The burner gives $\qty{1500}{W} \times \qty{600}{s} = \qty{900}{kJ}$. This boils away $\qty{900}{kJ}/(\qty{2256}{kJ/kg}) = \qty{0.399}{kg}$.
2. Water evaporates from the shirt, and each kilogram takes its latent heat from the shirt and the skin under it. The wind carries the vapour away, so more water can leave each second, and the shirt cools further.
3. At $\qty{34}{°C}$. The graph gives about $\qty{2420}{kJ/kg}$ there, against $\qty{2256}{kJ/kg}$ at $\qty{100}{°C}$. That is 7.3 percent more.
:::

::: answer chk:bol-boiling-point
1. The curve passes $\qty{47.4}{kPa}$ at $\qty{80}{°C}$, so water boils at $\qty{80}{°C}$ under this pressure.
2. Near the hot bottom the water is above the boiling point, and bubbles of vapour can form there. As a bubble rises, it meets water at $\qty{98}{°C}$, where $p_\mathrm{s} = \qty{94.4}{kPa}$ is less than the pressure of $\qty{101}{kPa}$ around it. The vapour turns back into water, and the bubble shrinks and vanishes.
3. $\qty{99.97}{°C} - \qty{3.3}{K/km} \times \qty{0.60}{km} = \qty{98.0}{°C}$.
:::

## Problems

::: answer exr:bol-lift
(a) $\qty{3.6}{kPa}$. (b) 3.6 percent. (c) $\qty{0.23}{N}$.
:::

::: solution exr:bol-lift
(a) By @eq:bol-hydrostatic, $\Delta p = \rho g\,\Delta z = \qty{1.225}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{300}{m} = \qty{3605}{Pa}$, or $\qty{3.6}{kPa}$.

(b) $\qty{3605}{Pa}/\qty{101325}{Pa} = 0.036$, so 3.6 percent.

(c) The air in the middle ear keeps the pressure of the ground for a while. The difference pushes on the eardrum with $F = \qty{3605}{Pa} \times \qty{0.65e-4}{m^2} = \qty{0.23}{N}$. The ear pops when the tube to the throat opens and the two pressures become equal.
:::

::: answer exr:bol-bag
(a) $\qty{0.96}{L}$. (b) $\qty{0.93}{L}$. (c) The height.
:::

::: solution exr:bol-bag
(a) At a fixed temperature $pV$ stays the same for a fixed amount of gas. So $V = \qty{0.80}{L} \times 101.20/84.56 = \qty{0.957}{L}$, or $\qty{0.96}{L}$.

(b) At a fixed pressure $V$ grows in proportion to $T$. So $V = \qty{0.957}{L} \times \qty{293}{K}/\qty{303}{K} = \qty{0.926}{L}$, or $\qty{0.93}{L}$.

(c) The lower pressure makes the air 20 percent larger, and the cooling makes it 3.3 percent smaller. The height matters about six times as much.
:::

::: answer exr:bol-scale-height
(a) $\qty{8.85}{km}$ over Hanoi and $\qty{7.10}{km}$ over Siberia. (b) $\qty{10.7}{km}$. (c) See the solution.
:::

::: solution exr:bol-scale-height
(a) By @eq:bol-scale-height, $H = RT/(Mg) = \qty{8.314}{J/(mol K)} \times \qty{303}{K}/(\qty{0.0290}{kg/mol} \times \qty{9.81}{m/s^2}) = \qty{8855}{m}$ over Hanoi. At $\qty{243}{K}$ it is $\qty{7101}{m}$.

(b) $H = \qty{8.314}{J/(mol K)} \times \qty{210}{K}/(\qty{0.0440}{kg/mol} \times \qty{3.71}{m/s^2}) = \qty{1.07e4}{m}$, or $\qty{10.7}{km}$. The weak gravity of Mars more than makes up for its cold, heavy gas.

(c) At the same pressure, cold air is denser. A layer of cold air one metre thick weighs more, so by @eq:bol-hydrostatic the pressure falls faster with the height. The air reaches a given fraction of its pressure at the ground sooner.
:::

::: answer exr:bol-trip
(a) $\qty{8263}{m}$. (b) $\qty{8293}{m}$; the air of the layer is colder than $\qty{288.15}{K}$. (c) About 0.8 percent; a day of low pressure. (d) No.
:::

::: solution exr:bol-trip
(a) By @eq:bol-isothermal, $\ln(p_1/p_2) = (z_2 - z_1)/H$. So $H = \qty{1500}{m}/\ln(100.54/83.85) = \qty{1500}{m}/0.18153 = \qty{8263}{m}$.

(b) $H = \qty{1500}{m}/\ln(101.325/84.56) = \qty{8293}{m}$. The scale height $\qty{8435}{m}$ holds for air at $\qty{288.15}{K}$. In the standard the layer cools by $\qty{6.5}{K}$ for each kilometre, so its mean temperature is $\qty{283.3}{K}$. The scale height of this colder air is $\qty{8435}{m} \times 283.3/288.15 = \qty{8293}{m}$.

(c) Each reading divided by the standard pressure gives 0.991 to 0.993, so the readings are about 0.8 percent low at every height. The whole column of air weighs a little less than the mean. The pressure at the coast was about $\qty{100.5}{kPa}$ that day, a day of low pressure. The scale heights of (a) and (b) are close. A fall by the same fraction at all heights leaves the ratio of two readings the same.

(d) No. In the standard atmosphere, $\qty{83.85}{kPa}$ is the pressure at $\qty{1569}{m}$, about $\qty{70}{m}$ above the true height. The weather moves the pressure by more than the noise of the phone. The phone can give a change of height over a short time, or a height if it knows the pressure at the coast that day.
:::

::: answer exr:bol-meter
(a) $\qty{5.54e5}{J}$ and $\qty{0.229}{kg}$. (b) $\qty{2420}{kJ/kg}$, 7.3 percent above $\qty{2256}{kJ/kg}$. (c) $\qty{126}{W}$. (d) See the solution.
:::

::: solution exr:bol-meter
(a) $E = \qty{0.154}{kW.h} \times \qty{3.6e6}{J/(kW.h)} = \qty{5.544e5}{J}$, and the mass that boiled away is $\qty{1.712}{kg} - \qty{1.483}{kg} = \qty{0.229}{kg}$.

(b) $L_\mathrm{v} = \qty{5.544e5}{J}/\qty{0.229}{kg} = \qty{2.42e6}{J/kg}$, or $\qty{2420}{kJ/kg}$. This is 7.3 percent above $\qty{2256}{kJ/kg}$.

(c) The steam takes $\qty{0.229}{kg} \times \qty{2256}{kJ/kg} = \qty{516.6}{kJ}$. The rest, $\qty{37.8}{kJ}$ over $\qty{300}{s}$, is a loss of $\qty{126}{W}$ to the room.

(d) While the water boils, its temperature stays the same, so the energy does not warm the water. The energy that does not leave as loss goes into the steam. Water that is hot but not boiling still takes energy to warm up, and little of it leaves as vapour.
:::

::: answer exr:bol-iced-tea
(a) $\qty{0.088}{kg}$, or $\qty{88}{g}$. (b) $\qty{1.5}{kg}$. (c) See the solution.
:::

::: solution exr:bol-iced-tea
(a) The tea gives $\qty{0.30}{kg} \times \qty{4184}{J/(kg K)} \times \qty{25}{K} = \qty{31.4}{kJ}$. Each kilogram of ice takes $\qty{334}{kJ}$ to melt and $\qty{4184}{J/(kg K)} \times \qty{5}{K} = \qty{20.9}{kJ}$ to warm to $\qty{5}{°C}$, so $\qty{354.9}{kJ}$ in all. The mass of ice is $\qty{31.4}{kJ}/(\qty{354.9}{kJ/kg}) = \qty{0.088}{kg}$.

(b) Water at $\qty{0}{°C}$ takes only $\qty{20.9}{kJ/kg}$ to reach $\qty{5}{°C}$. The mass is $\qty{31.4}{kJ}/(\qty{20.9}{kJ/kg}) = \qty{1.5}{kg}$, five times the tea.

(c) Melting takes 16 times as much energy as warming the melted water by $\qty{5}{K}$. A small mass of ice takes a large amount of heat from the tea and stays at $\qty{0}{°C}$ while it does.
:::

::: answer exr:bol-sweat
(a) $\qty{672}{W}$. (b) $\qty{403}{W}$. (c) See the solution.
:::

::: solution exr:bol-sweat
(a) $P = \qty{1.0}{kg} \times \qty{2420}{kJ/kg}/\qty{3600}{s} = \qty{672}{W}$.

(b) Only 60 percent evaporates, so $P = 0.60 \times \qty{672}{W} = \qty{403}{W}$.

(c) The latent heat goes to the molecules that leave as vapour. A drop that falls off takes only a little heat with it, since it is about as warm as the skin. It cools the body only through the small heat that warmed it, not through the latent heat.
:::

::: answer exr:bol-puddle
(a) $\qty{2.0}{kg}$. (b) $\qty{4.9}{MJ}$. (c) $\qty{450}{W/m^2}$. (d) See the solution.
:::

::: solution exr:bol-puddle
(a) The volume is $\qty{1.0}{m^2} \times \qty{0.0020}{m} = \qty{2.0e-3}{m^3}$, and the mass is $\qty{2.0}{kg}$.

(b) $Q = \qty{2.0}{kg} \times \qty{2430}{kJ/kg} = \qty{4860}{kJ}$, or $\qty{4.9}{MJ}$.

(c) $P = \qty{4.86e6}{J}/(\qty{3.0}{h} \times \qty{3600}{s/h}) = \qty{450}{W}$ on a square metre.

(d) Sunlight on the puddle and on the road under it, and heat from the warm air and the warm road. In the shade the puddle would take longer.
:::

::: answer exr:bol-town
(a) $\qty{96.59}{°C}$. (b) $\qty{0.06}{K}$ below the data. (c) $\qty{96.7}{°C}$.
:::

::: solution exr:bol-town
(a) With $R/(L_\mathrm{v}M) = \qty{8.314}{J/(mol K)}/(\qty{2.256e6}{J/kg} \times \qty{0.018015}{kg/mol}) = \qty{2.0457e-4}{K^{-1}}$ and $\ln(89.88/101.325) = -0.11986$, @eq:bol-cc-boiling gives
$$ \frac{1}{T_\mathrm{b}} = \qty{2.68010e-3}{K^{-1}} + \qty{2.0457e-4}{K^{-1}} \times 0.11986 = \qty{2.70462e-3}{K^{-1}} , $$
so $T_\mathrm{b} = \qty{369.74}{K} = \qty{96.59}{°C}$.

(b) $\qty{96.65}{°C} - \qty{96.59}{°C} = \qty{0.06}{K}$. The miss is smaller than on Fansipan, since $L_\mathrm{v}$ changes less over a smaller step of temperature.

(c) $\qty{99.97}{°C} - \qty{3.3}{K} = \qty{96.7}{°C}$. The rule is close to both.
:::

::: answer exr:bol-slope
(a) See the solution. (b) $\qty{0.281}{K/kPa}$. (c) $\qty{0.276}{K/kPa}$; see the solution.
:::

::: solution exr:bol-slope
(a) Along the curve, @eq:bol-cc-slope gives $\mathrm{d}p_\mathrm{s}/\mathrm{d}T = L_\mathrm{v}Mp_\mathrm{s}/(RT^2)$. The boiling point follows the curve, so for a small step $\Delta p \approx (L_\mathrm{v}Mp_1/(RT_1^2))\,\Delta T_\mathrm{b}$. Solve for $\Delta T_\mathrm{b}$: $\Delta T_\mathrm{b} = RT_1^2\,\Delta p/(L_\mathrm{v}Mp_1)$.

(b) $\dfrac{RT_1^2}{L_\mathrm{v}Mp_1} = \dfrac{\qty{8.314}{J/(mol K)} \times (\qty{373.12}{K})^2}{\qty{2.256e6}{J/kg} \times \qty{0.018015}{kg/mol} \times \qty{1.01325e5}{Pa}} = \qty{2.81e-4}{K/Pa} = \qty{0.281}{K/kPa}$.

(c) $1/(\qty{3.62}{kPa/K}) = \qty{0.276}{K/kPa}$. The equation gives a slope of the curve about 2 percent too small. The main cause is that the real vapour is 1.6 percent denser than an ideal gas. So it gives a change of the boiling point a little too large.
:::

::: answer exr:bol-tiny-bubble
(a) $\qty{1.16}{µm}$. (b) It must be above $\qty{120.6}{°C}$. (c) See the solution.
:::

::: solution exr:bol-tiny-bubble
(a) $r = 2\gamma/p = 2 \times \qty{0.0589}{N/m}/\qty{101325}{Pa} = \qty{1.16e-6}{m}$, or $\qty{1.16}{µm}$.

(b) The vapour in the bubble must push with one atmosphere for the air and one more for the surface. By @eq:bol-boiling, $p_\mathrm{s}$ reaches $\qty{202.65}{kPa}$ only at $\qty{120.63}{°C}$. So water must be heated to about $\qty{120.6}{°C}$ before a bubble this small can grow.

(c) The scratches hold pockets of air that are much larger than a micrometre. For them $2\gamma/r$ is small, and the vapour can push them open at a temperature close to $\qty{100}{°C}$.
:::

::: answer exr:bol-everest-tea
(a) $\qty{71.8}{°C}$. (b) $\qty{328}{kJ}$. (c) $\qty{437}{s}$, about $\qty{7.3}{min}$. (d) See the solution.
:::

::: solution exr:bol-everest-tea
(a) @sec:bol-boiling-point gives the boiling point $\qty{71.8}{°C}$ at $\qty{33.7}{kPa}$.

(b) Warming the snow to $\qty{0}{°C}$ takes $\qty{0.50}{kg} \times \qty{2100}{J/(kg K)} \times \qty{10}{K} = \qty{10.5}{kJ}$. Melting it takes $\qty{0.50}{kg} \times \qty{334}{kJ/kg} = \qty{167}{kJ}$. Warming the water to $\qty{71.8}{°C}$ takes $\qty{0.50}{kg} \times \qty{4184}{J/(kg K)} \times \qty{71.8}{K} = \qty{150.2}{kJ}$. The sum is $\qty{327.7}{kJ}$, or $\qty{328}{kJ}$.

(c) Half of $\qty{1.5}{kW}$ is $\qty{750}{W}$, so $t = \qty{327.7}{kJ}/\qty{0.750}{kW} = \qty{437}{s}$, about $\qty{7.3}{min}$.

(d) The taste comes out of the leaves faster in hotter water. At $\qty{71.8}{°C}$ it comes out slowly, so tea made in the same time is weak.
:::
