---
title: Solutions
---

## Check yourself

::: answer chk:flu-ready
1. By @eq:wgt-weight, the weight of the bag is $F_g = \qty{2.0}{kg} \times \const{g} = \qty{19.6}{N}$.
2. The rectangle has the area $\qty{0.30}{m} \times \qty{0.20}{m} = \qty{0.060}{m^2}$, and the circle has $\pi \times (\qty{0.10}{m})^2 = \qty{0.0314}{m^2}$.
3. By @eq:kpe-kinetic, $K = \frac{1}{2} \times \qty{0.50}{kg} \times (\qty{4.0}{m/s})^2 = \qty{4.0}{J}$. By @eq:kpe-gravity, the gain in potential energy is $\qty{0.50}{kg} \times \const{g} \times \qty{2.0}{m} = \qty{9.81}{J}$.
4. The lost potential energy $m g h$ becomes the kinetic energy $\frac{1}{2} m v^2$, and the mass cancels. So $v = \sqrt{2 g h} = \sqrt{2 \times \const{g} \times \qty{5.0}{m}} = \qty{9.90}{m/s}$.
5. By @eq:ffa-fall-time, the fall takes $t = \sqrt{2 \times \qty{0.80}{m}/\const{g}} = \qty{0.404}{s}$. In that time the ball moves $\qty{2.0}{m/s} \times \qty{0.404}{s} = \qty{0.81}{m}$ from the table, by @eq:tdm-range.
6. The positive roots are $x = 0.70$ for the first equation and $x = 4.43$ for the second.
:::

::: answer chk:flu-pressure
1. By @eq:flu-pressure, the pressure on the thumb is $\qty{20}{N}/\qty{1.0e-4}{m^2} = \qty{2.0e5}{Pa}$. Under the point the pressure is $\qty{20}{N}/\qty{1.0e-7}{m^2} = \qty{2.0e8}{Pa}$, a thousand times as large.
2. The water adds $\qty{1000}{kg/m^3} \times \const{g} \times \qty{2.0}{m} = \qty{19.6}{kPa}$. By @eq:flu-depth, the total pressure at the bottom is $\qty{101}{kPa} + \qty{19.6}{kPa} = \qty{121}{kPa}$.
3. For $p = 3 p_0$ the water must add $2 p_0$, so $h = 2 \times \qty{101}{kPa}/(\qty{1000}{kg/m^3} \times \const{g}) = \qty{20.6}{m}$.
4. The two pressures are equal, both $p_0 + \qty{4.9}{kPa}$. By @eq:flu-depth, the pressure depends only on the depth, not on the width of the vessel.
:::

::: answer chk:flu-buoyancy
1. The bottle has $V = \qty{2.0e-3}{m^3}$, so by @eq:flu-buoyancy, $F_B = \qty{1000}{kg/m^3} \times \qty{2.0e-3}{m^3} \times \const{g} = \qty{19.6}{N}$.
2. The block floats, so the buoyant force equals its weight. With $V_\text{under}$ for the volume under the surface, $\rho V_\text{under} g = \rho_\text{body} V g$, so $V_\text{under}/V = 600/1000 = 0.60$.
3. The buoyant force is the drop in the reading, $\qty{2.70}{N} - \qty{1.70}{N} = \qty{1.00}{N}$. The density is then $\qty{1000}{kg/m^3} \times \qty{2.70}{N}/\qty{1.00}{N} = \qty{2700}{kg/m^3}$.
4. The density decides, not the weight: a body sinks when it is denser than water and floats when it is less dense. The log is less dense than water, while the coin is denser.
5. The reading does not change, because $F_B = \rho V g$ does not contain the depth. Deeper down, the pressures on the top and on the bottom grow by the same amount, so their difference stays the same.
:::

::: answer chk:flu-continuity
1. By @eq:flu-continuity, $v_2 = \qty{5.0}{cm^2} \times \qty{0.80}{m/s}/\qty{2.0}{cm^2} = \qty{2.0}{m/s}$, and the unit of area cancels.
2. The wide part has $A = \qty{5.0e-4}{m^2}$, so $Q = \qty{5.0e-4}{m^2} \times \qty{0.80}{m/s} = \qty{4.0e-4}{m^3/s}$. Multiply by 1000 litres and by 60 seconds to get \qty{24}{L/min}.
3. The area grows as the square of the diameter, so it becomes nine times as large. The speed falls to a ninth of its first value.
4. Ten litres are \qty{10e-3}{m^3}, so $Q = \qty{10e-3}{m^3}/\qty{40}{s} = \qty{2.5e-4}{m^3/s}$.
5. The water speeds up as it falls, and the same volume passes each level each second. So $A v$ stays the same, and the faster water fills a smaller area.
:::

::: answer chk:flu-bernoulli
1. The pipe is level, so the terms $\rho g h$ cancel. Then $p_1 - p_2 = \frac{1}{2} \times \qty{1000}{kg/m^3} \times ((\qty{3.0}{m/s})^2 - (\qty{1.0}{m/s})^2) = \qty{4000}{Pa}$.
2. With $v = 0$ it becomes $p_1 + \rho g h_1 = p_2 + \rho g h_2$. Put point 1 at the surface, a height $h$ above point 2, and it gives $p_2 = p_0 + \rho g h$, which is @eq:flu-depth.
3. By @eq:flu-torricelli, the jet leaves at $v = \sqrt{2 \times \const{g} \times \qty{0.80}{m}} = \qty{3.96}{m/s}$.
4. The speed grows as the square root of the depth, so a jet twice as fast needs a hole four times as deep.
5. The flow is steady, the fluid has no friction (no viscosity), the fluid does not compress, and the two points lie on one streamline.
:::

::: answer chk:flu-bottle-lab
1. With the cap on, the air above the water spreads out as the level falls, and its pressure drops below $p_0$. The jets then slow down and may stop. With the cap off, the surface stays at $p_0$, as the result $v = \sqrt{2gh}$ needs.
2. By @eq:flu-torricelli, $v = \sqrt{2 \times \const{g} \times \qty{0.10}{m}} = \qty{1.40}{m/s}$. The range from theory is $R = 2\sqrt{\qty{0.10}{m} \times \qty{0.25}{m}} = \qty{0.316}{m}$, or \qty{31.6}{cm}.
3. The ratio is $30.4/31.6 = 0.96$, so the jet falls about 4 per cent short.
4. At the start $h = \qty{12}{cm}$, and $R = 2\sqrt{\qty{12}{cm} \times \qty{19}{cm}} = \qty{30.2}{cm}$. At the end $h = \qty{10}{cm}$, and $R = \qty{27.6}{cm}$. The range changes by \qty{2.6}{cm}, or about 9 per cent. So read $R$ in the frame where the level passes the mark.
5. For the top hole, \qty{3}{mm} is 6 per cent of its depth of \qty{5}{cm}. For the bottom hole, it is 1.8 per cent of \qty{17}{cm}. The range from theory changes by half of each share, 3 per cent against 0.9 per cent.
:::

## Problems

::: answer exr:flu-heel
(a) The heel gives \qty{3.6e6}{Pa} and the feet give \qty{1.02e5}{Pa}. (b) The heel gives about 35 times the pressure of the feet, and the feet press with about the air pressure. The heel is more likely to dent the floor.
:::

::: solution exr:flu-heel
(a) The person weighs $\qty{55}{kg} \times \const{g} = \qty{540}{N}$, and the heel has the area \qty{1.5e-4}{m^2}, since a square centimetre is \qty{1e-4}{m^2}. By @eq:flu-pressure, the pressure under the heel is
$$ p = \frac{\qty{540}{N}}{\qty{1.5e-4}{m^2}} = \qty{3.6e6}{Pa} . $$
The elephant weighs $\qty{5000}{kg} \times \const{g} = \qty{4.9e4}{N}$, and its four feet have $4 \times \qty{0.12}{m^2} = \qty{0.48}{m^2}$ in all. So the pressure under its feet is $\qty{4.9e4}{N}/\qty{0.48}{m^2} = \qty{1.02e5}{Pa}$.

(b) The ratio of the two pressures is $\qty{3.6e6}{Pa}/\qty{1.02e5}{Pa} = 35$. The feet press with about \qty{102}{kPa}, which is close to the air pressure of \qty{101}{kPa}. The elephant weighs far more, but its weight spreads over a much larger area. So the heel is more likely to dent the floor.
:::

::: answer exr:flu-tower
(a) \qty{245}{kPa} above the air pressure and \qty{346}{kPa} in total. (b) \qty{157}{kPa} above the air pressure and \qty{258}{kPa} in total, which is \qty{88}{kPa} less. (c) The surface must stand at least \qty{15.3}{m} above the tap.
:::

::: solution exr:flu-tower
The water in the tower and in the pipes is at rest and has one density. So @eq:flu-depth holds, with $h$ the depth below the surface in the tower, whatever the path of the pipes.

(a) The water adds $\rho g h = \qty{1000}{kg/m^3} \times \const{g} \times \qty{25}{m} = \qty{245}{kPa}$. The total pressure is $\qty{101}{kPa} + \qty{245}{kPa} = \qty{346}{kPa}$.

(b) The upper tap is $\qty{25}{m} - \qty{9.0}{m} = \qty{16}{m}$ below the surface, so the water adds \qty{157}{kPa}. The total there is \qty{258}{kPa}, which is \qty{88}{kPa} less than at the ground floor.

(c) Solve $\rho g h = \qty{150}{kPa}$ for the depth $h$:
$$ h = \frac{\qty{150e3}{Pa}}{\qty{1000}{kg/m^3} \times \const{g}} = \qty{15.3}{m} . $$
When a tap is open, the water moves, and by @eq:flu-bernoulli the pressure at the tap is then lower than these values.
:::

::: answer exr:flu-iceberg
(a) A part of 0.895 of the volume is under the surface, so about a tenth stands above it. (b) The mass is \qty{1.83e7}{kg} and the weight \qty{1.80e8}{N}, with \qty{1.79e4}{m^3} under the surface and \qty{2.1e3}{m^3} above it. (c) A part of 0.917 is under the surface, so the ice floats lower than in the sea.
:::

::: solution exr:flu-iceberg
(a) The iceberg floats, so $F_B = F_g$, and with $V_\text{under}$ for the volume under the surface, @eq:flu-buoyancy gives
$$ \rho_\text{sea} V_\text{under} g = \rho_\text{ice} V g . $$
Divide both sides by $\rho_\text{sea} V g$ to get $V_\text{under}/V = \rho_\text{ice}/\rho_\text{sea} = 917/1025 = 0.895$. The shape of the iceberg does not matter, since only the two densities enter.

(b) The mass is $\qty{917}{kg/m^3} \times \qty{2.0e4}{m^3} = \qty{1.83e7}{kg}$, and the weight is $\qty{1.83e7}{kg} \times \const{g} = \qty{1.80e8}{N}$. The buoyant force equals this weight, so the volume under the surface is
$$ V_\text{under} = \frac{\qty{1.80e8}{N}}{\qty{1025}{kg/m^3} \times \const{g}} = \qty{1.79e4}{m^3} . $$
This agrees with $0.895 \times \qty{2.0e4}{m^3}$, and the rest, $\qty{2.0e4}{m^3} - \qty{1.79e4}{m^3} = \qty{2.1e3}{m^3}$, stands above the water.

(c) In fresh water the part under the surface is $917/1000 = 0.917$. Fresh water is less dense than sea water, so the ice must push aside a larger volume to carry its weight, and it floats lower.
:::

::: answer exr:flu-statue
(a) The buoyant force is \qty{0.25}{N}, the density \qty{1.9e4}{kg/m^3} and the volume \qty{2.5e-5}{m^3}, or \qty{25}{cm^3}. (b) Within the error of the reading, the density lies between \qty{1.86e4}{kg/m^3} and \qty{2.01e4}{kg/m^3}. (c) A copper statue would read \qty{4.28}{N}, so the readings agree with gold but cannot rule out a small share of another metal.
:::

::: solution exr:flu-statue
(a) The buoyant force is the drop in the reading, $\qty{4.83}{N} - \qty{4.58}{N} = \qty{0.25}{N}$. The two readings and $\rho_\text{body}/\rho = F_g/F_B$ give the density of the statue:
$$ \rho_\text{body} = \qty{1000}{kg/m^3} \times \frac{\qty{4.83}{N}}{\qty{0.25}{N}} = \qty{1.9e4}{kg/m^3} . $$
The buoyant force has only two significant figures, so the density has two as well. By @eq:flu-buoyancy, the volume is $V = F_B/(\rho g) = \qty{0.25}{N}/(\qty{1000}{kg/m^3} \times \const{g}) = \qty{2.5e-5}{m^3}$, or \qty{25}{cm^3}.

(b) With \qty{0.26}{N}, the density is $\qty{1000}{kg/m^3} \times \qty{4.83}{N}/\qty{0.26}{N} = \qty{1.86e4}{kg/m^3}$, and with \qty{0.24}{N}, the same steps give \qty{2.01e4}{kg/m^3}.

(c) A copper statue of the same weight would feel $F_B = \qty{4.83}{N} \times 1000/8800 = \qty{0.549}{N}$. Under water the scale would then read $\qty{4.83}{N} - \qty{0.549}{N} = \qty{4.28}{N}$, far below the measured \qty{4.58}{N}. The density of gold lies inside the range of (b), so the readings agree with the claim of the seller. The range is wide, though, so the readings cannot rule out a small share of another metal.
:::

::: answer exr:flu-nozzle
(a) The flow rate is \qty{2.41e-4}{m^3/s}, or \qty{14.5}{L/min}; (b) the water leaves the nozzle at \qty{12.3}{m/s}; (c) the can fills in \qty{33}{s}.
:::

::: solution exr:flu-nozzle
(a) The hose has the cross section $A_1 = \pi \times (\qty{0.016}{m})^2/4 = \qty{2.01e-4}{m^2}$. So $Q = \qty{2.01e-4}{m^2} \times \qty{1.2}{m/s} = \qty{2.41e-4}{m^3/s}$, and multiplying by 1000 and by 60 gives \qty{14.5}{L/min}.

(b) The opening has $A_2 = \pi \times (\qty{0.0050}{m})^2/4 = \qty{1.96e-5}{m^2}$. By @eq:flu-continuity, the water leaves the opening at the speed
$$ v_2 = \frac{Q}{A_2} = \frac{\qty{2.41e-4}{m^3/s}}{\qty{1.96e-5}{m^2}} = \qty{12.3}{m/s} . $$
As a check, the diameter falls by the factor 3.2, so the area falls by $3.2^2 = 10.24$. The speed grows by the same factor, and $\qty{1.2}{m/s} \times 10.24 = \qty{12.3}{m/s}$.

(c) The time is the volume divided by the flow rate, $\qty{8.0e-3}{m^3}/\qty{2.41e-4}{m^3/s} = \qty{33}{s}$.
:::

::: answer exr:flu-stream
(a) The flow rate is \qty{4.52e-5}{m^3/s}, or \qty{2.71}{L/min}. (b) At \qty{5.0}{cm} the water moves at \qty{1.07}{m/s} in a stream \qty{0.73}{cm} across, and at \qty{20}{cm} at \qty{2.02}{m/s} in a stream \qty{0.53}{cm} across. (c) The stream narrows by \qty{0.47}{cm} in the first \qty{5.0}{cm} and by \qty{0.20}{cm} in the next \qty{15}{cm}.
:::

::: solution exr:flu-stream
(a) At the tap, the cross section is $A_0 = \pi \times (\qty{0.012}{m})^2/4 = \qty{1.13e-4}{m^2}$. So $Q = \qty{1.13e-4}{m^2} \times \qty{0.40}{m/s} = \qty{4.52e-5}{m^3/s}$, or \qty{2.71}{L/min}.

(b) The water falls freely, so S14's @eq:acc-v2 gives $v^2 = v_0^2 + 2 g h$, where $h$ is the fall. After \qty{5.0}{cm}, $v^2 = (\qty{0.40}{m/s})^2 + 2 \times \const{g} \times \qty{0.050}{m} = \qty{1.141}{m^2/s^2}$, so $v = \qty{1.07}{m/s}$. After \qty{20}{cm}, the same steps give $v^2 = \qty{4.084}{m^2/s^2}$ and $v = \qty{2.02}{m/s}$. The product $A v$ stays the same, so $A/A_0 = v_0/v$, and the width goes as the square root of the area. At \qty{5.0}{cm} the width is $\qty{1.2}{cm} \times \sqrt{0.40/1.07} = \qty{0.73}{cm}$, and at \qty{20}{cm} it is $\qty{1.2}{cm} \times \sqrt{0.40/2.02} = \qty{0.53}{cm}$.

(c) In the first \qty{5.0}{cm}, the stream narrows by $\qty{1.2}{cm} - \qty{0.73}{cm} = \qty{0.47}{cm}$. In the next \qty{15}{cm}, it narrows by only $\qty{0.73}{cm} - \qty{0.53}{cm} = \qty{0.20}{cm}$. Near the tap the water is slow, so a small gain in speed is a large share of its speed. Lower down, the water is faster, and each gain in speed is a smaller share.
:::

::: answer exr:flu-artery
(a) The blood moves at \qty{1.2}{m/s} in the narrow part, where the pressure is \qty{709}{Pa}, about \qty{0.71}{kPa}, lower than in the wide part. (b) Blood breaks the condition of no friction in the fluid, so the real drop is larger.
:::

::: solution exr:flu-artery
(a) Half the diameter gives a quarter of the area. By @eq:flu-continuity, the blood then moves four times as fast, at $4 \times \qty{0.30}{m/s} = \qty{1.2}{m/s}$. The artery is level, so the terms $\rho g h$ in @eq:flu-bernoulli cancel, and the drop in pressure is
$$ p_1 - p_2 = \frac{1}{2} \times \qty{1050}{kg/m^3} \times \left( (\qty{1.2}{m/s})^2 - (\qty{0.30}{m/s})^2 \right) = \qty{709}{Pa} . $$

(b) Viscosity breaks the condition of no friction in the fluid. Friction turns some of the energy of the blood into thermal energy as it flows. So the pressure falls further than Bernoulli's equation says, and the real drop is larger than \qty{709}{Pa}.
:::

::: answer exr:flu-best-hole
(a) The jets reach \qty{0.87}{m}, \qty{1.00}{m} and \qty{0.87}{m} from the holes. (b) The hole at mid height, $H = D/2$, gives the furthest jet, with $R = D$. (c) The two holes have the same product $hH$, so their jets go equally far.
:::

::: hint exr:flu-best-hole
For (b), multiply out $(h + H)^2$ and $(h - H)^2$, and take one from the other. Then use the fact that a square is never negative. For (c), find the depth $h$ of the hole at the height $D - H$.
:::

::: solution exr:flu-best-hole
(a) The lowest hole has $H = \qty{0.25}{m}$ and $h = \qty{0.75}{m}$, so $R = 2\sqrt{\qty{0.75}{m} \times \qty{0.25}{m}} = \qty{0.87}{m}$. The middle hole gives $R = 2\sqrt{\qty{0.50}{m} \times \qty{0.50}{m}} = \qty{1.00}{m}$. The top hole has $h = \qty{0.25}{m}$ and $H = \qty{0.75}{m}$, so its jet also reaches \qty{0.87}{m}. For the check, @eq:flu-torricelli gives the middle jet $v = \sqrt{2 \times \const{g} \times \qty{0.50}{m}} = \qty{3.13}{m/s}$. Its fall takes $t = \sqrt{2 \times \qty{0.50}{m}/\const{g}} = \qty{0.319}{s}$, so $R = \qty{3.13}{m/s} \times \qty{0.319}{s} = \qty{1.00}{m}$.

(b) Multiply out the two squares and take one from the other:
$$ (h + H)^2 - (h - H)^2 = (h^2 + 2hH + H^2) - (h^2 - 2hH + H^2) = 4hH . $$
With $h + H = D$, this gives $4hH = D^2 - (h - H)^2$. The square $(h - H)^2$ is never negative, and it is zero only when $h = H$. So $4hH$ is largest, equal to $D^2$, when $h = H = D/2$. The range $R = \sqrt{4hH}$ is then $\sqrt{D^2} = D$. The hole at mid height throws its jet furthest, as far as the water is deep. In this tank that is the middle hole, with \qty{1.00}{m}.

(c) A hole at the height $D - H$ lies at the depth $D - (D - H) = H$ below the surface. So the two holes swap the values of $h$ and $H$, and the product $hH$ and the range $R$ stay the same. The higher jet is slower, but it falls for longer.
:::

::: answer exr:flu-lab-ratio
(a) The jet leaves at \qty{1.72}{m/s} and falls for \qty{0.202}{s}. (b) The range from theory is \qty{34.6}{cm}, and the product gives \qty{34.7}{cm}, the same within rounding. (c) The mean range is \qty{33.3}{cm}, and the ratio is 0.96.
:::

::: solution exr:flu-lab-ratio
(a) By @eq:flu-torricelli, the jet leaves at $v = \sqrt{2 \times \const{g} \times \qty{0.15}{m}} = \qty{1.72}{m/s}$. It leaves level, so it falls \qty{0.20}{m} from rest. This takes the time $t = \sqrt{2 \times \qty{0.20}{m}/\const{g}} = \qty{0.202}{s}$.

(b) The range from theory is $R = 2\sqrt{\qty{0.15}{m} \times \qty{0.20}{m}} = \qty{0.346}{m}$, or \qty{34.6}{cm}. As a check, $v t = \qty{1.72}{m/s} \times \qty{0.202}{s} = \qty{0.347}{m}$. The two results differ only because $v$ and $t$ are rounded.

(c) The mean of the runs is $(\qty{33.0}{cm} + \qty{33.6}{cm} + \qty{33.2}{cm})/3 = \qty{33.3}{cm}$. Its ratio to the range from theory is $33.3/34.6 = 0.96$. The jet falls about 4 per cent short, as the jets of @sec:flu-bottle-lab do.
:::

::: answer exr:flu-lab-level
(a) The jet leaves at \qty{1.98}{m/s}, and the flow rate is \qty{2.49e-5}{m^3/s}, or \qty{1.49}{L/min}. (b) The level falls at \qty{3.2}{mm/s}, so a fall of \qty{2.0}{cm} takes \qty{6.3}{s}. (c) The range from theory is \qty{31.0}{cm} at the start and \qty{29.4}{cm} after the fall. (d) The learner gets 0.95 and wrongly concludes that the jet loses 5 per cent of its range.
:::

::: solution exr:flu-lab-level
(a) By @eq:flu-torricelli, the jet leaves at $v = \sqrt{2 \times \const{g} \times \qty{0.20}{m}} = \qty{1.98}{m/s}$. The hole has the area $\pi \times (\qty{0.0040}{m})^2/4 = \qty{1.26e-5}{m^2}$. So $Q = A v = \qty{1.26e-5}{m^2} \times \qty{1.98}{m/s} = \qty{2.49e-5}{m^3/s}$. Multiply by 1000 litres and by 60 seconds to get \qty{1.49}{L/min}.

(b) The bottle has the area $\pi \times (\qty{0.100}{m})^2/4 = \qty{7.85e-3}{m^2}$. The water that leaves each second comes from the top. So the level falls at $Q/A = \qty{2.49e-5}{m^3/s}/\qty{7.85e-3}{m^2} = \qty{3.17e-3}{m/s}$, about \qty{3.2}{mm/s}. A fall of \qty{2.0}{cm} then takes $\qty{0.020}{m}/\qty{3.17e-3}{m/s} = \qty{6.3}{s}$.

(c) At the start, $R = 2\sqrt{\qty{0.20}{m} \times \qty{0.12}{m}} = \qty{0.310}{m}$. After the fall, $h = \qty{0.18}{m}$, and $R = 2\sqrt{\qty{0.18}{m} \times \qty{0.12}{m}} = \qty{0.294}{m}$. The hole stays at the same height, so $H$ does not change.

(d) The learner divides the range at the end by the range from theory at the start. For a jet with no loss, this gives $29.4/31.0 = 0.95$, which is also $\sqrt{0.18/0.20}$. The learner then concludes that the jet loses 5 per cent of its range at the hole. But this jet loses nothing, and the shortfall comes from the way of reading. So read $h$ and $R$ in the same frame of the video.
:::

::: answer exr:flu-lab-tall
(a) The holes have $h = \qty{23}{cm}$, \qty{15}{cm} and \qty{7}{cm}, and $H = \qty{13}{cm}$, \qty{21}{cm} and \qty{29}{cm}. (b) The ranges from theory are \qty{34.6}{cm}, \qty{35.5}{cm} and \qty{28.5}{cm}, and the means are \qty{33.5}{cm}, \qty{34.1}{cm} and \qty{26.8}{cm}. (c) The ratios are 0.97, 0.96 and 0.94. (d) The errors are about 3, 3 and 5 per cent. The jets reach 94 to 97 per cent of the range from theory, within 3 to 5 per cent.
:::

::: solution exr:flu-lab-tall
(a) The depth below the mark is $h = \qty{28}{cm}$ less the height of the hole in the jar. The height above the tray is $H = \qty{8}{cm}$ plus that height. So the bottom hole has $h = \qty{23}{cm}$ and $H = \qty{13}{cm}$. The middle hole has \qty{15}{cm} and \qty{21}{cm}, and the top hole \qty{7}{cm} and \qty{29}{cm}.

(b) For the bottom hole, $2\sqrt{hH} = 2\sqrt{\qty{23}{cm} \times \qty{13}{cm}} = \qty{34.6}{cm}$. The middle and top holes give \qty{35.5}{cm} and \qty{28.5}{cm}. The means of the runs are \qty{33.5}{cm}, \qty{34.1}{cm} and \qty{26.8}{cm}.

(c) The ratios are $33.5/34.6 = 0.97$, $34.1/35.5 = 0.96$ and $26.8/28.5 = 0.94$.

(d) As in @sec:flu-bottle-lab, add the shares. For the bottom hole, \qty{0.5}{cm} is 1.5 per cent of \qty{33.5}{cm}. An error of \qty{0.3}{cm} in $h$ is 1.3 per cent of \qty{23}{cm}, and $2\sqrt{hH}$ changes by half that, 0.7 per cent. In the same way, $H$ adds 1.2 per cent, so the total is about 3 per cent. The middle hole also gives about 3 per cent. The top hole gives about 5 per cent, because \qty{0.3}{cm} is a large share of its depth of \qty{7}{cm}. So the group can claim that the jets reach 94 to 97 per cent of the range from theory, within 3 to 5 per cent. All three holes fall short, and the top hole falls shortest, as in @sec:flu-bottle-lab.
:::

::: answer exr:flu-lab-tilt
(a) and (b) See the solution. (c) A slant of \qty{2}{°} lengthens the jets by about 4.0, 2.7 and 1.6 per cent. The bottom jet then reaches \qty{30.9}{cm}, as the exact range gives. (d) The bottom hole needs the most care.
:::

::: hint exr:flu-lab-tilt
For (a), the height of the jet above the tray is $H + v\theta t - \frac{1}{2} g t^2$, and it is zero when the jet lands. Put $t = t_0 + \delta$, and drop the small terms in $\theta\delta$ and $\delta^2$. For (b), use $v t_0 = 2\sqrt{hH}$ and $v^2/g = 2h$.
:::

::: solution exr:flu-lab-tilt
(a) The jet starts with the speed $v\theta$ upward and the speed $v$ across. Its height above the tray is $H + v\theta t - \frac{1}{2} g t^2$, which is zero when it lands. Put $t = t_0 + \delta$, where $\delta$ is small:
$$ H + v\theta (t_0 + \delta) - \tfrac{1}{2} g \left( t_0^2 + 2 t_0 \delta + \delta^2 \right) = 0 . $$
The level jet has $H = \frac{1}{2} g t_0^2$, so these two terms cancel. The terms $v\theta\delta$ and $\frac{1}{2} g \delta^2$ are products of two small numbers, so drop them. What is left is $v\theta t_0 - g t_0 \delta = 0$. So $\delta = v\theta/g$, and $t \approx t_0 + v\theta/g$.

(b) Across, the jet moves at $v\cos\theta \approx v$, so $R \approx v t_0 + v^2\theta/g$. Here $v t_0 = \sqrt{2gh}\sqrt{2H/g} = 2\sqrt{hH}$, and $v^2/g = 2h$. So
$$ R \approx 2\sqrt{hH} + 2h\theta = 2\sqrt{hH}\left(1 + \theta\sqrt{h/H}\right) . $$

(c) In radians, \qty{2}{°} is $2 \times \pi/180 = 0.0349$. The factors $\sqrt{h/H}$ are 1.144, 0.761 and 0.447 for the bottom, middle and top holes. So the jets grow by $0.0349 \times 1.144 = 0.040$, by 0.027 and by 0.016. These are 4.0, 2.7 and 1.6 per cent. For the bottom hole, $\qty{29.7}{cm} \times 1.040 = \qty{30.9}{cm}$, the same as the exact range.

(d) The bottom hole has the deepest water above it and the lowest place, so its factor $\sqrt{h/H}$ is largest. A slant of \qty{1}{°} up already lengthens its jet by 2 per cent. That is about as large as the error of a reading of $R$. So drill the bottom hole with the most care.
:::

::: answer exr:flu-mis-hose
(a) The jet moves at \qty{7.35}{m/s}, and the flow rate is \qty{17.0}{L/min}. (b) The pressure in the hose is \qty{128}{kPa}. (c) The pressure at the middle of the patch is also about \qty{128}{kPa}. (d) The learner is right that the stopped water presses hard on the hand. The learner is wrong about the jet itself: it has the pressure of the air, lower than in the hose.
:::

::: solution exr:flu-mis-hose
(a) By @eq:flu-continuity, the jet moves at $\qty{0.90}{m/s} \times (2.0/0.70)^2 = \qty{7.35}{m/s}$. The hose has the area $\pi \times (\qty{0.020}{m})^2/4 = \qty{3.14e-4}{m^2}$. So $Q = \qty{3.14e-4}{m^2} \times \qty{0.90}{m/s} = \qty{2.83e-4}{m^3/s}$, or \qty{17.0}{L/min}.

(b) The nozzle is level, so the terms $\rho g h$ cancel. By @eq:flu-bernoulli, the pressure in the hose is larger than in the jet by
$$ \tfrac{1}{2} \times \qty{1000}{kg/m^3} \times \left( (\qty{7.35}{m/s})^2 - (\qty{0.90}{m/s})^2 \right) = \qty{26.6}{kPa} . $$
So the hose has $\qty{101}{kPa} + \qty{26.6}{kPa} = \qty{128}{kPa}$.

(c) At the middle of the patch the water comes to rest. Bernoulli's equation from the jet to that point gives $p = p_0 + \frac{1}{2}\rho v^2 = \qty{101}{kPa} + \qty{27.0}{kPa} = \qty{128}{kPa}$. This is the pressure in the hose plus the small term $\frac{1}{2}\rho (\qty{0.90}{m/s})^2 = \qty{405}{Pa}$.

(d) The learner is right that the water presses hard on the hand, with about \qty{27}{kPa} above the air pressure. But that pressure comes from stopping the water. The moving jet has the pressure of the air, \qty{101}{kPa}, which is lower than in the hose. The water in the hose speeds up only because the pressure behind it is higher.
:::

::: answer exr:flu-mis-flask
(a) The water adds \qty{1.77}{kPa} at each bottom. (b) The force on each bottom is \qty{35.3}{N}. The water in the can weighs \qty{35.3}{N}, and the water in the flask weighs \qty{17.7}{N}. (c) The sloping walls of the flask push down on the water. (d) Each jet leaves at \qty{1.88}{m/s}.
:::

::: solution exr:flu-mis-flask
(a) By @eq:flu-depth, the water adds $\rho g h = \qty{1000}{kg/m^3} \times \const{g} \times \qty{0.18}{m} = \qty{1766}{Pa}$, or \qty{1.77}{kPa}, at each bottom. The depth is the same, so the pressure is the same, whatever the shape.

(b) By @eq:flu-pressure, the force on each bottom is $F = pA = \qty{1766}{Pa} \times \qty{0.020}{m^2} = \qty{35.3}{N}$. The can holds \qty{3.6}{kg} of water, which weighs $\qty{3.6}{kg} \times \const{g} = \qty{35.3}{N}$. The flask holds \qty{1.8}{kg}, which weighs \qty{17.7}{N}.

(c) The water presses on the sloping walls at right angles to them. By the third law, the walls push back on the water, and this push has a part that points down. Together, these parts push down on the water with $\qty{35.3}{N} - \qty{17.7}{N} = \qty{17.6}{N}$. The bottom carries the weight of the water and this push. The walls of the can stand upright, so they push only across.

(d) By @eq:flu-torricelli, each jet leaves at $v = \sqrt{2 \times \const{g} \times \qty{0.18}{m}} = \qty{1.88}{m/s}$. The speed depends on the depth and not on the shape, so the idea of the learner fails here too.
:::
