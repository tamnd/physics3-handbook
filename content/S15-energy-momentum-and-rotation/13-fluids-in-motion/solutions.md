---
title: Solutions
---

## Check yourself

::: answer chk:flu-ready
1. By @eq:wgt-weight, $F_g = \qty{2.0}{kg} \times \const{g} = \qty{19.6}{N}$.
2. The rectangle has $A = \qty{0.30}{m} \times \qty{0.20}{m} = \qty{0.060}{m^2}$. The circle has $A = \pi \times (\qty{0.10}{m})^2 = \qty{0.0314}{m^2}$.
3. By @eq:kpe-kinetic, $K = \frac{1}{2} \times \qty{0.50}{kg} \times (\qty{4.0}{m/s})^2 = \qty{4.0}{J}$. By @eq:kpe-gravity, the gain is $\qty{0.50}{kg} \times \const{g} \times \qty{2.0}{m} = \qty{9.81}{J}$.
4. The lost potential energy $m g h$ becomes the kinetic energy $\frac{1}{2} m v^2$. The mass cancels, so $v = \sqrt{2 g h} = \sqrt{2 \times \const{g} \times \qty{5.0}{m}} = \qty{9.90}{m/s}$.
5. The fall takes $t = \sqrt{2 \times \qty{0.80}{m}/\const{g}} = \qty{0.404}{s}$, by @eq:ffa-fall-time. In that time the ball moves $\qty{2.0}{m/s} \times \qty{0.404}{s} = \qty{0.81}{m}$ from the table, by @eq:tdm-range.
6. $x = 0.70$ and $x = 4.43$.
:::

::: answer chk:flu-pressure
1. By @eq:flu-pressure, the thumb feels $\qty{20}{N}/\qty{1.0e-4}{m^2} = \qty{2.0e5}{Pa}$. Under the point, the pressure is $\qty{20}{N}/\qty{1.0e-7}{m^2} = \qty{2.0e8}{Pa}$, a thousand times as large.
2. The water adds $\qty{1000}{kg/m^3} \times \const{g} \times \qty{2.0}{m} = \qty{19.6}{kPa}$. By @eq:flu-depth, the total is $\qty{101}{kPa} + \qty{19.6}{kPa} = \qty{121}{kPa}$.
3. For $p = 3 p_0$, the water must add $2 p_0$. So $h = 2 \times \qty{101}{kPa}/(\qty{1000}{kg/m^3} \times \const{g}) = \qty{20.6}{m}$.
4. The two pressures are equal, $p_0 + \qty{4.9}{kPa}$. By @eq:flu-depth, the pressure depends only on the depth, not on the width of the vessel.
:::

::: answer chk:flu-buoyancy
1. The bottle has $V = \qty{2.0}{L} = \qty{2.0e-3}{m^3}$. By @eq:flu-buoyancy, $F_B = \qty{1000}{kg/m^3} \times \qty{2.0e-3}{m^3} \times \const{g} = \qty{19.6}{N}$.
2. The block floats, so the buoyant force equals its weight. With $V_\text{under}$ for the volume under the surface, $\rho V_\text{under} g = \rho_\text{body} V g$. So $V_\text{under}/V = \rho_\text{body}/\rho = 600/1000 = 0.60$.
3. The buoyant force is the drop in the reading, $\qty{2.70}{N} - \qty{1.70}{N} = \qty{1.00}{N}$. The density is $\qty{1000}{kg/m^3} \times \qty{2.70}{N}/\qty{1.00}{N} = \qty{2700}{kg/m^3}$.
4. The density decides, not the weight. A body sinks when it is denser than water and floats when it is less dense. The wood of the log is less dense than water, and the metal of the coin is denser.
5. The reading does not change. $F_B = \rho V g$ does not contain the depth. Deeper down, the pressure on the top and on the bottom grows by the same amount, so their difference stays the same.
:::

::: answer chk:flu-continuity
1. By @eq:flu-continuity, $v_2 = \qty{5.0}{cm^2} \times \qty{0.80}{m/s}/\qty{2.0}{cm^2} = \qty{2.0}{m/s}$. The unit of area cancels, so cm² can stay.
2. The wide part has $A = \qty{5.0}{cm^2} = \qty{5.0e-4}{m^2}$. So $Q = \qty{5.0e-4}{m^2} \times \qty{0.80}{m/s} = \qty{4.0e-4}{m^3/s}$. Multiply by 1000 litres and by 60 seconds to get \qty{24}{L/min}.
3. The area grows as the square of the diameter, so it becomes nine times as large. The speed falls to a ninth of its first value.
4. $Q = \qty{10e-3}{m^3}/\qty{40}{s} = \qty{2.5e-4}{m^3/s}$.
5. The water speeds up as it falls. The same volume passes each level each second, so $A v$ stays the same. Faster water then fills a smaller area.
:::

::: answer chk:flu-bernoulli
1. The pipe is level, so the terms $\rho g h$ cancel. Then $p_1 - p_2 = \frac{1}{2} \times \qty{1000}{kg/m^3} \times ((\qty{3.0}{m/s})^2 - (\qty{1.0}{m/s})^2) = \qty{4000}{Pa}$.
2. With $v = 0$, it becomes $p_1 + \rho g h_1 = p_2 + \rho g h_2$. Put point 1 at the surface, a height $h$ above point 2. Then $p_2 = p_0 + \rho g h$, which is @eq:flu-depth.
3. By @eq:flu-torricelli, $v = \sqrt{2 \times \const{g} \times \qty{0.80}{m}} = \qty{3.96}{m/s}$.
4. The speed grows as the square root of the depth. A jet twice as fast needs a hole four times as deep.
5. The flow is steady; the fluid has no friction (no viscosity); the fluid does not compress; and the two points lie on one streamline.
:::

## Problems

::: answer exr:flu-heel
(a) \qty{3.6e6}{Pa}. (b) \qty{1.02e5}{Pa}. (c) The heel gives about 35 times the pressure of the feet. The feet press with about the air pressure. The heel is more likely to dent the floor.
:::

::: solution exr:flu-heel
(a) The weight is $\qty{55}{kg} \times \const{g} = \qty{540}{N}$. A square centimetre is \qty{1e-4}{m^2}, so the heel has $A = \qty{1.5e-4}{m^2}$. By @eq:flu-pressure,
$$ p = \frac{\qty{540}{N}}{\qty{1.5e-4}{m^2}} = \qty{3.6e6}{Pa} . $$
(b) The elephant weighs $\qty{5000}{kg} \times \const{g} = \qty{4.9e4}{N}$. Its four feet have $4 \times \qty{0.12}{m^2} = \qty{0.48}{m^2}$ in all. So $p = \qty{4.9e4}{N}/\qty{0.48}{m^2} = \qty{1.02e5}{Pa}$.

(c) The ratio is $\qty{3.6e6}{Pa}/\qty{1.02e5}{Pa} = 35$. The feet press with about \qty{102}{kPa}, close to the air pressure of \qty{101}{kPa}. The elephant weighs far more, but its weight spreads over a large area. The heel is more likely to dent the floor.
:::

::: answer exr:flu-tower
(a) \qty{245}{kPa} above the air pressure, \qty{346}{kPa} in total. (b) \qty{157}{kPa} and \qty{258}{kPa}. (c) \qty{15.3}{m}.
:::

::: solution exr:flu-tower
The water in the tower and the pipes is at rest and has one density. So @eq:flu-depth holds, with $h$ the depth below the surface in the tower. The path of the pipes does not matter.

(a) $\rho g h = \qty{1000}{kg/m^3} \times \const{g} \times \qty{25}{m} = \qty{245}{kPa}$. The total is $\qty{101}{kPa} + \qty{245}{kPa} = \qty{346}{kPa}$.

(b) The upper tap is $\qty{25}{m} - \qty{9.0}{m} = \qty{16}{m}$ below the surface. So $\rho g h = \qty{157}{kPa}$, and the total is \qty{258}{kPa}. This is \qty{88}{kPa} less than at the ground floor.

(c) Solve $\rho g h = \qty{150}{kPa}$ for $h$:
$$ h = \frac{\qty{150e3}{Pa}}{\qty{1000}{kg/m^3} \times \const{g}} = \qty{15.3}{m} . $$
With a tap open, the water moves. By @eq:flu-bernoulli, the pressure at the tap is then lower than these values.
:::

::: answer exr:flu-iceberg
(a) 0.895 of the volume is under the surface. (b) \qty{1.83e7}{kg}, \qty{1.80e8}{N}; \qty{1.79e4}{m^3} under and \qty{2.1e3}{m^3} above. (c) 0.917 under, so it floats lower.
:::

::: solution exr:flu-iceberg
(a) The iceberg floats, so $F_B = F_g$. With $V_\text{under}$ for the volume under the surface, @eq:flu-buoyancy gives
$$ \rho_\text{sea} V_\text{under} g = \rho_\text{ice} V g . $$
Divide by $\rho_\text{sea} V g$: $V_\text{under}/V = \rho_\text{ice}/\rho_\text{sea} = 917/1025 = 0.895$. The shape of the iceberg does not matter. About a tenth of it stands above the water.

(b) The mass is $\qty{917}{kg/m^3} \times \qty{2.0e4}{m^3} = \qty{1.83e7}{kg}$. The weight is $\qty{1.83e7}{kg} \times \const{g} = \qty{1.80e8}{N}$. The buoyant force equals this weight, so
$$ V_\text{under} = \frac{\qty{1.80e8}{N}}{\qty{1025}{kg/m^3} \times \const{g}} = \qty{1.79e4}{m^3} . $$
This agrees with $0.895 \times \qty{2.0e4}{m^3}$. Above the water are $\qty{2.0e4}{m^3} - \qty{1.79e4}{m^3} = \qty{2.1e3}{m^3}$.

(c) In fresh water the part under is $917/1000 = 0.917$. Fresh water is less dense, so the ice must push aside a larger volume to carry its weight. It floats lower.
:::

::: answer exr:flu-statue
(a) \qty{0.25}{N} and \qty{1.9e4}{kg/m^3}. (b) \qty{2.5e-5}{m^3}, or \qty{25}{cm^3}. (c) From \qty{1.86e4}{kg/m^3} to \qty{2.01e4}{kg/m^3}. (d) \qty{4.28}{N}. The readings agree with gold.
:::

::: solution exr:flu-statue
(a) The buoyant force is the drop in the reading, $\qty{4.83}{N} - \qty{4.58}{N} = \qty{0.25}{N}$. By $\rho_\text{body}/\rho = F_g/F_B$,
$$ \rho_\text{body} = \qty{1000}{kg/m^3} \times \frac{\qty{4.83}{N}}{\qty{0.25}{N}} = \qty{1.9e4}{kg/m^3} . $$
The buoyant force has only two significant figures, so the density has two as well.

(b) By @eq:flu-buoyancy, $V = F_B/(\rho g) = \qty{0.25}{N}/(\qty{1000}{kg/m^3} \times \const{g}) = \qty{2.5e-5}{m^3}$. This is \qty{25}{cm^3}.

(c) With \qty{0.26}{N}, the density is $\qty{1000}{kg/m^3} \times \qty{4.83}{N}/\qty{0.26}{N} = \qty{1.86e4}{kg/m^3}$. With \qty{0.24}{N}, it is \qty{2.01e4}{kg/m^3}.

(d) A copper statue of the same weight would feel $F_B = \qty{4.83}{N} \times 1000/8800 = \qty{0.549}{N}$. The scale would read $\qty{4.83}{N} - \qty{0.549}{N} = \qty{4.28}{N}$ under water. The measured \qty{4.58}{N} is far from this value. The density of gold lies inside the range of (c), so the readings agree with gold. They cannot rule out a small share of another metal, because the range is wide.
:::

::: answer exr:flu-nozzle
(a) \qty{2.41e-4}{m^3/s}, or \qty{14.5}{L/min}. (b) \qty{12.3}{m/s}. (c) \qty{33}{s}.
:::

::: solution exr:flu-nozzle
(a) The hose has $A_1 = \pi \times (\qty{0.016}{m})^2/4 = \qty{2.01e-4}{m^2}$. So $Q = \qty{2.01e-4}{m^2} \times \qty{1.2}{m/s} = \qty{2.41e-4}{m^3/s}$. Multiply by 1000 and by 60 to get \qty{14.5}{L/min}.

(b) The opening has $A_2 = \pi \times (\qty{0.0050}{m})^2/4 = \qty{1.96e-5}{m^2}$. By @eq:flu-continuity,
$$ v_2 = \frac{Q}{A_2} = \frac{\qty{2.41e-4}{m^3/s}}{\qty{1.96e-5}{m^2}} = \qty{12.3}{m/s} . $$
Check: the diameter falls by the factor 3.2, so the area falls by $3.2^2 = 10.24$. The speed grows by the same factor, and $\qty{1.2}{m/s} \times 10.24 = \qty{12.3}{m/s}$.

(c) The time is $V/Q = \qty{8.0e-3}{m^3}/\qty{2.41e-4}{m^3/s} = \qty{33}{s}$.
:::

::: answer exr:flu-stream
(a) \qty{4.52e-5}{m^3/s}, or \qty{2.71}{L/min}. (b) \qty{1.07}{m/s} and \qty{2.02}{m/s}. (c) \qty{0.73}{cm} and \qty{0.53}{cm}. (d) \qty{0.47}{cm} in the first \qty{5.0}{cm}, and \qty{0.20}{cm} in the next \qty{15}{cm}.
:::

::: solution exr:flu-stream
(a) At the tap, $A_0 = \pi \times (\qty{0.012}{m})^2/4 = \qty{1.13e-4}{m^2}$. So $Q = \qty{1.13e-4}{m^2} \times \qty{0.40}{m/s} = \qty{4.52e-5}{m^3/s}$, or \qty{2.71}{L/min}.

(b) The water falls freely, so S14's @eq:acc-v2 gives $v^2 = v_0^2 + 2 g h$, with $h$ the fall. After \qty{5.0}{cm},
$$ v^2 = (\qty{0.40}{m/s})^2 + 2 \times \const{g} \times \qty{0.050}{m} = \qty{1.141}{m^2/s^2} , $$
so $v = \qty{1.07}{m/s}$. After \qty{20}{cm}, $v^2 = \qty{4.084}{m^2/s^2}$ and $v = \qty{2.02}{m/s}$.

(c) $A v$ stays the same, so $A/A_0 = v_0/v$. The width goes as the square root of the area. At \qty{5.0}{cm}, the width is $\qty{1.2}{cm} \times \sqrt{0.40/1.07} = \qty{0.73}{cm}$. At \qty{20}{cm}, it is $\qty{1.2}{cm} \times \sqrt{0.40/2.02} = \qty{0.53}{cm}$.

(d) The stream narrows by $\qty{1.2}{cm} - \qty{0.73}{cm} = \qty{0.47}{cm}$ in the first \qty{5.0}{cm}. It narrows by $\qty{0.73}{cm} - \qty{0.53}{cm} = \qty{0.20}{cm}$ in the next \qty{15}{cm}. Near the tap the water is slow, so its speed grows by a large share. Lower down, the same gain in speed is a smaller share.
:::

::: answer exr:flu-artery
(a) \qty{1.2}{m/s}. (b) \qty{709}{Pa}, about \qty{0.71}{kPa}. (c) No friction in the fluid; the real drop is larger.
:::

::: solution exr:flu-artery
(a) Half the diameter gives a quarter of the area. By @eq:flu-continuity, the blood moves four times as fast, $4 \times \qty{0.30}{m/s} = \qty{1.2}{m/s}$.

(b) The artery is level, so the terms $\rho g h$ in @eq:flu-bernoulli cancel. The drop is
$$ p_1 - p_2 = \frac{1}{2} \times \qty{1050}{kg/m^3} \times \left( (\qty{1.2}{m/s})^2 - (\qty{0.30}{m/s})^2 \right) = \qty{709}{Pa} . $$
(c) Viscosity breaks the condition of no friction in the fluid. Friction turns some energy of the blood into thermal energy. So the pressure falls further than Bernoulli's equation says, and the real drop is larger than \qty{709}{Pa}.
:::

::: answer exr:flu-best-hole
(a) \qty{0.87}{m}, \qty{1.00}{m} and \qty{0.87}{m}. (b) The hole at mid height, $H = D/2$, gives the furthest jet, with $R = D$. (c) The two holes have the same product $hH$.
:::

::: hint exr:flu-best-hole
For (b), multiply out $(h + H)^2$ and $(h - H)^2$, and take one from the other. A square is never negative. For (c), find $h$ for the hole at the height $D - H$.
:::

::: solution exr:flu-best-hole
(a) The lowest hole has $H = \qty{0.25}{m}$ and $h = \qty{0.75}{m}$. So $R = 2\sqrt{\qty{0.75}{m} \times \qty{0.25}{m}} = \qty{0.87}{m}$. The middle hole gives $R = 2\sqrt{\qty{0.50}{m} \times \qty{0.50}{m}} = \qty{1.00}{m}$. The top hole has $h = \qty{0.25}{m}$ and $H = \qty{0.75}{m}$, so it gives \qty{0.87}{m} too. Check for the middle hole: $v = \sqrt{2 \times \const{g} \times \qty{0.50}{m}} = \qty{3.13}{m/s}$, by @eq:flu-torricelli. The fall takes $t = \sqrt{2 \times \qty{0.50}{m}/\const{g}} = \qty{0.319}{s}$. So $R = \qty{3.13}{m/s} \times \qty{0.319}{s} = \qty{1.00}{m}$.

(b) Multiply out the squares:
$$ (h + H)^2 - (h - H)^2 = (h^2 + 2hH + H^2) - (h^2 - 2hH + H^2) = 4hH . $$
With $h + H = D$, this gives $4hH = D^2 - (h - H)^2$. The square $(h - H)^2$ is never negative, and it is zero only for $h = H$. So $4hH$ is largest, equal to $D^2$, when $h = H = D/2$. The range $R = \sqrt{4hH}$ is then $\sqrt{D^2} = D$. The hole at mid height throws the jet furthest, as far as the water is deep. For this tank, that is the middle hole, with \qty{1.00}{m}.

(c) A hole at the height $D - H$ lies at the depth $D - (D - H) = H$. So the two holes swap the values of $h$ and $H$. The product $hH$ stays the same, and so does $R$. The higher jet is slower, but it falls for longer.
:::
