---
title: Solutions
---

## Check yourself

::: answer chk:drg-ready
1. $F_g = m g = \qty{2.5}{kg} \times \const{g} = \qty{24.5}{N}$.
2. Zero. The car moves at a steady speed in a straight line, so it is in equilibrium.
3. $a = F_\text{net} / m = \qty{0.20}{N} / \qty{0.050}{kg} = \qty{4.0}{m/s^2}$.
4. $\Delta v = a \, \Delta t = \qty{2.0}{m/s^2} \times \qty{0.10}{s} = \qty{0.20}{m/s}$.
5. A dot with two arrows. The pull of the Earth points down. A smaller push of the air, the drag, points up.
:::

::: answer chk:drg-air-pushes
1. To the right. The drag points against the velocity of the ball relative to the air.
2. The speed grows by a factor of 3, so the drag grows by a factor of $3^2 = 9$.
3. $F_D = b v^2 = \qty{0.0020}{kg/m} \times (\qty{20}{m/s})^2 = \qty{0.80}{N}$.
4. She can crouch low over the handlebars. She can also wear tight clothes and a smooth helmet.
5. The air moves toward her at \qty{2}{m/s}, so she moves at $\qty{8}{m/s} + \qty{2}{m/s} = \qty{10}{m/s}$ relative to the air.
:::

::: answer chk:drg-terminal
1. The net force is zero, and so is the acceleration. The drag balances the weight.
2. The drag balances the weight: $F_D = m g = \qty{0.20}{kg} \times \const{g} = \qty{1.96}{N}$.
3. $v_t = \sqrt{m g / b} = \sqrt{\qty{0.981}{N} / \qty{0.010}{kg/m}} = \qty{9.90}{m/s}$.
4. By @eq:drg-terminal, the terminal speed grows with the square root of the mass. So the heavier ball falls $\sqrt{4} = 2$ times as fast.
5. The drag grows during each step, so the acceleration shrinks. A step uses the acceleration at its start for the whole step. In a shorter step the acceleration changes less, so the error is smaller.
:::

::: answer chk:drg-raindrops
1. The balls have the same $b$, so $v_t$ grows with $\sqrt{m}$. The heavier ball falls $\sqrt{9} = 3$ times as fast.
2. Large drops flatten as they fall, so they meet more air than a ball of the same mass. Their $b$ is larger than the model of a ball gives. The largest drops also wobble and break up.
3. The net force points up, because the drag is now larger than the weight. She still moves down, but more and more slowly.
4. $v_t = \sqrt{m g / b} = \sqrt{\qty{588.6}{N} / \qty{25}{kg/m}} = \qty{4.85}{m/s}$.
5. About twice. For a slow, small body the drag is proportional to the speed (@mis:drg-linear).
:::

::: answer chk:drg-cases-lab
1. The stack starts from rest, so the drag is small at first, and the stack speeds up. The drag grows with the speed until it equals the weight. After that the speed is steady, and the graph is a straight line.
2. Nine times the mass gives $\sqrt{9} = 3$ times the speed: $3 \times \qty{0.996}{m/s} = \qty{2.99}{m/s}$, about \qty{3.0}{m/s}. But the stack needs a fall of about \qty{1.8}{m} to reach 99 percent of this speed. That is more than the drop of \qty{1.50}{m}, so it lands slower.
3. By @eq:drg-terminal, $v_t^2 = (g/b) \, m$. So $v_t^2$ against $m$ is a straight line through the origin, with the slope $g/b$. A graph of $v_t$ against $m$ is a curve, and a straight line is easier to test.
4. $b = m g / v_t^2 = \qty{5.886e-3}{N} / (\qty{1.10}{m/s})^2 = \qty{0.0049}{kg/m}$.
5. Too small. The stack is nearer the phone than the stick, so it looks larger, and every speed comes out too large. Then $b = m g / v_t^2$ comes out too small.
:::

## Problems

::: answer exr:drg-wind
(a) \qty{16.2}{N}, backward. (b) \qty{12.0}{m/s} and \qty{28.8}{N}, 1.78 times as large. (c) \qty{7.2}{N}, backward. (d) \qty{1.8}{N}, forward.
:::

::: solution exr:drg-wind
(a) In still air her speed relative to the air is \qty{9.0}{m/s}. By @eq:drg-quadratic, $F_D = b v^2 = \qty{0.20}{kg/m} \times (\qty{9.0}{m/s})^2 = \qty{16.2}{N}$. It points backward, against her velocity.

(b) The air moves toward her at \qty{3.0}{m/s}. So she moves through the air at $\qty{9.0}{m/s} + \qty{3.0}{m/s} = \qty{12.0}{m/s}$. The drag is $\qty{0.20}{kg/m} \times (\qty{12.0}{m/s})^2 = \qty{28.8}{N}$, backward. The factor is $\qty{28.8}{N} / \qty{16.2}{N} = 1.78$, the square of $12.0/9.0$.

(c) The air now moves with her at \qty{3.0}{m/s}. Her speed relative to the air is $\qty{9.0}{m/s} - \qty{3.0}{m/s} = \qty{6.0}{m/s}$. The drag is $\qty{0.20}{kg/m} \times (\qty{6.0}{m/s})^2 = \qty{7.2}{N}$, backward. That is 0.44 times the drag in still air.

(d) The wind is faster than she is. Relative to the air, she moves backward at $\qty{12}{m/s} - \qty{9.0}{m/s} = \qty{3.0}{m/s}$. The drag points against this velocity, so it points forward. Its size is $\qty{0.20}{kg/m} \times (\qty{3.0}{m/s})^2 = \qty{1.8}{N}$. The wind pushes her along the road.
:::

::: answer exr:drg-tunnel
(a) \qty{0.00622}{kg/m}. (b) \qty{3.89}{N}. (c) \qty{20.6}{m/s}. A ball that falls from a great height reaches this terminal speed. (d) The drag depends on the velocity of the ball relative to the air.
:::

::: solution exr:drg-tunnel
(a) The ball is at rest, so the probe holds it against the drag, and the reading is the drag. By @eq:drg-quadratic, $b = F_D / v^2 = \qty{1.40}{N} / (\qty{15.0}{m/s})^2 = \qty{0.00622}{kg/m}$.

(b) $F_D = b v^2 = \qty{0.006222}{kg/m} \times (\qty{25}{m/s})^2 = \qty{3.89}{N}$. Check: the speed grows by a factor of $25/15.0$, so the drag grows by a factor of $(25/15.0)^2 = 2.78$. Then $\qty{1.40}{N} \times 2.78 = \qty{3.89}{N}$.

(c) The weight is $m g = \qty{0.27}{kg} \times \const{g} = \qty{2.649}{N}$. The drag equals it when $v = \sqrt{m g / b} = \sqrt{\qty{2.649}{N} / \qty{0.006222}{kg/m}} = \qty{20.6}{m/s}$. This is the terminal speed of the ball (@eq:drg-terminal). A ball dropped from a great height speeds up to about \qty{20.6}{m/s} and then falls at that speed.

(d) The air moves past the ball at \qty{15.0}{m/s}, so the ball moves at \qty{15.0}{m/s} relative to the air. The drag depends only on this relative velocity (@sec:drg-air-pushes). A ball that flies at \qty{15.0}{m/s} through still air has the same velocity relative to the air. So it feels the same drag, and the tunnel measures it with a ball that stays still.
:::

::: answer exr:drg-table-tennis
(a) \qty{26.49}{mN} and \qty{8.35}{m/s}. (b) \qty{6.62}{mN}, \qty{19.87}{mN} down and \qty{7.36}{m/s^2} down. (c) \qty{54.72}{mN}, \qty{28.23}{mN} up and \qty{10.5}{m/s^2} up. (d) The ball slows down toward its terminal speed.
:::

::: solution exr:drg-table-tennis
(a) The weight is $m g = \qty{0.0027}{kg} \times \const{g} = \qty{0.02649}{N} = \qty{26.49}{mN}$. By @eq:drg-terminal, $v_t = \sqrt{m g / b} = \sqrt{\qty{0.02649}{N} / \qty{3.8e-4}{kg/m}} = \qty{8.35}{m/s}$.

(b) At half the terminal speed, the drag is $(1/2)^2 = 1/4$ of the drag at $v_t$. That is a quarter of the weight, $\qty{26.49}{mN} / 4 = \qty{6.62}{mN}$, up. The net force is $\qty{26.49}{mN} - \qty{6.62}{mN} = \qty{19.87}{mN}$, down. By @law:snd-second-law, $a = \qty{19.87}{mN} / \qty{2.7}{g} = \qty{7.36}{m/s^2}$, down. That is three quarters of $g$.

(c) The drag is $b v^2 = \qty{3.8e-4}{kg/m} \times (\qty{12}{m/s})^2 = \qty{0.05472}{N} = \qty{54.72}{mN}$, up. It is larger than the weight. The net force is $\qty{54.72}{mN} - \qty{26.49}{mN} = \qty{28.23}{mN}$, up. So $a = \qty{28.23}{mN} / \qty{2.7}{g} = \qty{10.5}{m/s^2}$, up.

(d) Each diagram has the weight of \qty{26.49}{mN} down and the drag up. At $v_t$ the two arrows have the same length. At half $v_t$ the drag arrow is a quarter as long as the weight arrow. In (c) it is about twice as long. In (c) the net force points up while the ball moves down, so the ball slows down. As it slows, the drag shrinks. The ball comes closer and closer to \qty{8.35}{m/s} from above.
:::

::: answer exr:drg-steps-ball
(a) The speeds at the ends of the steps are 1.96, 3.81, 5.36 and \qty{6.51}{m/s}. (b) \qty{6.51}{m/s} is higher than both values. (c) \qty{7.85}{m/s}. (d) About 74 percent.
:::

::: solution exr:drg-steps-ball
(a) Each step starts with the speed $v$. The drag is $b v^2$, and the net force is $\qty{26.49}{mN} - b v^2$. The acceleration is the net force divided by \qty{2.7}{g}, and the speed at the end is $v + a \, \Delta t$. A newton for each kilogram is a metre per second squared, so mN divided by g also gives m/s². The first step starts at rest: $F_D = 0$, $a = \const{g}$, and $v = \qty{9.81}{m/s^2} \times \qty{0.2}{s} = \qty{1.96}{m/s}$. The second step has $F_D = \qty{3.8e-4}{kg/m} \times (\qty{1.96}{m/s})^2 = \qty{1.46}{mN}$.

| $t$ (s) | $v$ at start (m/s) | $F_D$ (mN) | $F_\text{net}$ (mN) | $a$ (m/s²) | $v$ at end (m/s) |
| --- | --- | --- | --- | --- | --- |
| 0.0 | 0.00 | 0.00 | 26.49 | 9.81 | 1.96 |
| 0.2 | 1.96 | 1.46 | 25.03 | 9.27 | 3.81 |
| 0.4 | 3.81 | 5.52 | 20.97 | 7.77 | 5.36 |
| 0.6 | 5.36 | 10.92 | 15.57 | 5.77 | 6.51 |

(b) The four points lie above the curve, and the gap grows from step to step. At \qty{0.8}{s} the steps of \qty{0.2}{s} give \qty{6.51}{m/s}, against \qty{6.32}{m/s} and \qty{6.14}{m/s}. Each step uses the acceleration at its start for the whole step. That is the largest acceleration in the step, because the drag grows as the ball speeds up. So each step adds too much speed, and a longer step adds more of this error.

(c) With no air, $v = g t = \const{g} \times \qty{0.8}{s} = \qty{7.85}{m/s}$.

(d) The curve gives \qty{6.14}{m/s} at \qty{0.8}{s}. The fraction is $\qty{6.14}{m/s} / \qty{8.35}{m/s} = 0.735$, about 74 percent.
:::

::: answer exr:drg-formation
(a) \qty{46.5}{m/s} for A and \qty{57.8}{m/s} for B. No. (b) \qty{0.386}{kg/m}. (c) \qty{0.162}{kg/m}. She can also carry extra mass, such as a weight belt. (d) A weight of \qty{834}{N} down and a drag of \qty{834}{N} up. (e) \qty{294}{N} down and \qty{3.46}{m/s^2} down. B drops away below A.
:::

::: solution exr:drg-formation
(a) By @eq:drg-terminal, A falls at $\sqrt{\qty{55}{kg} \times \const{g} / \qty{0.25}{kg/m}} = \qty{46.46}{m/s}$, about \qty{46.5}{m/s}. B falls at $\sqrt{\qty{85}{kg} \times \const{g} / \qty{0.25}{kg/m}} = \qty{57.8}{m/s}$. B falls faster, so she drops away below A. They cannot fall side by side in the same pose.

(b) B must have $m g / b = v_t^2$ with the speed of A. So $b = \qty{85}{kg} \times \const{g} / (\qty{46.46}{m/s})^2 = \qty{0.386}{kg/m}$. The same follows from the ratio of the masses: $\qty{0.25}{kg/m} \times 85/55 = \qty{0.386}{kg/m}$.

(c) A must have $b = \qty{0.25}{kg/m} \times 55/85 = \qty{0.162}{kg/m}$, a more compact pose. A larger mass also raises her terminal speed. So she can wear a belt with extra mass on it.

(d) B falls at a steady speed, so the forces on her balance (@law:inr-first-law). Her weight is $\qty{85}{kg} \times \const{g} = \qty{834}{N}$, down. The drag of the air on her is \qty{834}{N}, up.

(e) At \qty{46.46}{m/s} the drag is now $\qty{0.25}{kg/m} \times (\qty{46.46}{m/s})^2 = \qty{539.6}{N}$, up. The net force is $\qty{834}{N} - \qty{539.6}{N} = \qty{294}{N}$, down. Her acceleration is $\qty{294}{N} / \qty{85}{kg} = \qty{3.46}{m/s^2}$, down. She speeds up and drops away below A, toward her own terminal speed of \qty{57.8}{m/s}.
:::

::: answer exr:drg-descent
(a) The drag grows until it balances the part of the weight along the road: $b v^2 = m g h / L$. (b) \qty{14.0}{m/s}, about \qty{50}{km/h}. (c) \qty{11.4}{m/s}, about \qty{41}{km/h}. (d) \qty{15.7}{m/s}, about \qty{56}{km/h}. The part of the weight along the road grows with the mass, but the drag factor does not.
:::

::: hint exr:drg-descent
(a) Split the weight into a part along the road and a part perpendicular to it, as in @sec:frc-slope-parts. The normal force balances the perpendicular part. Along the road, the part $m g h/L$ points down the hill, and the drag $b v^2$ points up the hill. The drag grows with the speed. Find the speed at which the two forces along the road balance (@law:inr-first-law). (b) The part along the road is $\qty{80}{kg} \times \const{g} \times 0.050 = \qty{39.24}{N}$. Divide it by $b$, and take the square root. To change m/s to km/h, multiply by 3.6. (c) Use the same part of the weight with the new $b$. (d) The part along the road is now $\qty{100}{kg} \times \const{g} \times 0.050$. Compare the top speed with the result of (b), and look at the ratio $m/b$.
:::

::: answer exr:drg-rain-data
(a) 4.67, 6.60, 8.08, 9.33 and \qty{10.44}{m/s}. (b) 16, 2, 0, 6 and 15 percent. The model fits best at \qty{2.0}{mm} and \qty{3.0}{mm}. (c) The mass grows 1.95 times, and the speed 1.029 times. (d) \qty{248}{s} and \qty{110}{s}.
:::

::: solution exr:drg-rain-data
(a) The model gives $\qty{6.60}{m/s} \times \sqrt{d / \qty{2.0}{mm}}$. For \qty{1.0}{mm} this is $\qty{6.60}{m/s} \times \sqrt{0.5} = \qty{4.67}{m/s}$. The other diameters give \qty{6.60}{m/s}, \qty{8.08}{m/s}, \qty{9.33}{m/s} and \qty{10.44}{m/s}.

(b) For \qty{1.0}{mm}, $\qty{4.67}{m/s} / \qty{4.03}{m/s} = 1.16$, so the model is 16 percent too high. The other diameters give 2, 0, 6 and 15 percent. The model fits best for drops of 2 to \qty{3}{mm}. Below and above, the drops fall more slowly than the model says.

(c) The mass grows as $d^3$, so by $(5.0/4.0)^3 = 1.95$. The measured speed grows by $9.09 / 8.83 = 1.029$, only 3 percent. The model says $\sqrt{5.0/4.0} = 1.118$, or 12 percent. Large drops flatten as they fall, and the largest wobble. A flat drop meets more air than a ball of the same mass, so its $b$ grows faster than $d^2$. So the terminal speed grows less than the model says (@sec:drg-raindrops).

(d) At a steady speed, $t = \qty{1000}{m} / v_t$. The drop of \qty{1.0}{mm} takes $\qty{1000}{m} / \qty{4.03}{m/s} = \qty{248}{s}$, about four minutes. The drop of \qty{5.0}{mm} takes $\qty{1000}{m} / \qty{9.09}{m/s} = \qty{110}{s}$.
:::

::: answer exr:drg-drizzle
(a) 1.48, 2.09 and \qty{3.30}{m/s}. The fractions are 0.18, 0.34 and 0.62. (b) 2.67 times measured, and 1.41 times in the model. (c) Larger, about 8.4 times. (d) \qty{694}{s} and about \qty{3.5}{km}. For \qty{2.0}{mm}, \qty{77}{s} and about \qty{385}{m}. (e) Dust falls far more slowly still, and the moving air of a room carries it along.
:::

::: solution exr:drg-drizzle
(a) The model gives $\qty{6.60}{m/s} \times \sqrt{d / \qty{2.0}{mm}}$. For \qty{0.1}{mm}, \qty{0.2}{mm} and \qty{0.5}{mm} it gives \qty{1.48}{m/s}, \qty{2.09}{m/s} and \qty{3.30}{m/s}. The measured speeds are $0.27/1.48 = 0.18$, $0.72/2.09 = 0.34$ and $2.06/3.30 = 0.62$ of these. The smaller the drop, the worse the model fits.

(b) The measured speed grows by $0.72 / 0.27 = 2.67$. The model gives $\sqrt{2} = 1.41$.

(c) The drop of \qty{0.2}{mm} falls at a steady \qty{0.72}{m/s}. So at that speed the true drag is as large as its weight (@law:inr-first-law). The model reaches the weight only at \qty{2.09}{m/s}. At \qty{0.72}{m/s} it gives $(0.72/2.09)^2 = 0.12$ of the weight. So the true drag is larger, by about $(2.09/0.72)^2 = 8.4$. For a slow, small body the drag grows in proportion to the speed (@sec:drg-raindrops). At low speeds this drag is larger than $b v^2$, so the drop falls more slowly.

(d) The drizzle takes $\qty{500}{m} / \qty{0.72}{m/s} = \qty{694}{s}$, about 12 minutes. In that time the wind carries it $\qty{5.0}{m/s} \times \qty{694}{s} = \qty{3470}{m}$, about \qty{3.5}{km}. The drop of \qty{2.0}{mm} takes $\qty{500}{m} / \qty{6.49}{m/s} = \qty{77}{s}$ and drifts about \qty{385}{m}.

(e) A grain of dust is smaller than the smallest drop of (a), so its terminal speed is smaller still. Air in a room moves gently up and down with the warmth of people and heaters. These currents are faster than the grain falls, so they keep it in the air for hours.
:::

::: answer exr:drg-cargo
(a) \qty{49.5}{m/s} and \qty{6.07}{m/s}. (b) \qty{1.88}{m}. (c) \qty{98.1}{kN}, 66.7 times the weight. (d) \qty{8.58}{m/s}, 1.41 times as large.
:::

::: solution exr:drg-cargo
(a) The weight is $\qty{150}{kg} \times \const{g} = \qty{1471.5}{N}$. By @eq:drg-terminal, before the canopy opens, $v_t = \sqrt{\qty{1471.5}{N} / \qty{0.60}{kg/m}} = \qty{49.5}{m/s}$. Under the canopy, $v_t = \sqrt{\qty{1471.5}{N} / \qty{40}{kg/m}} = \qty{6.07}{m/s}$.

(b) A fall from rest with no air gives $v^2 = 2 g h$ (@eq:acc-v2). So $h = v^2 / (2 g) = (\qty{6.07}{m/s})^2 / (2 \times \const{g}) = \qty{1.88}{m}$. The crate lands as if it fell from the roof of a low shed.

(c) At the first terminal speed, $v_t^2 = \qty{1471.5}{N} / \qty{0.60}{kg/m} = \qty{2452.5}{m^2/s^2}$. The drag would be $\qty{40}{kg/m} \times \qty{2452.5}{m^2/s^2} = \qty{98.1}{kN}$. At the first terminal speed the drag equals the weight with $b = \qty{0.60}{kg/m}$. So the new drag is $40 / 0.60 = 66.7$ times the weight. The straps and the crate would take this force in a moment, and they could tear. A canopy that fills over a few seconds lets the crate slow down while $b$ grows. For the skydiver of @sec:drg-raindrops the drag reaches only about 7.6 times her weight.

(d) $v_t = \sqrt{\qty{300}{kg} \times \const{g} / \qty{40}{kg/m}} = \qty{8.58}{m/s}$. Twice the mass gives $\sqrt{2} = 1.41$ times the terminal speed.
:::

::: answer exr:drg-scale
(a) $v_t^2 = m g / b$ grows as $k^3 / k^2 = k$. (b) \qty{19.8}{m/s} and \qty{28.0}{m/s}. (c) \qty{17.7}{m/s}. (d) A scale of about 1/125, so a height of about \qty{1.4}{cm}. Small bodies have small terminal speeds.
:::

::: hint exr:drg-scale
(a) The mass is the density times the volume, and each length of the volume grows by $k$. The drag factor grows with the area that meets the air, as in @ex:drg-raindrop. Put both into @eq:drg-terminal. (b) For \qty{2.0}{cm}, the mass is $\qty{900}{kg/m^3} \times \pi (\qty{0.020}{m})^3/6 = \qty{3.77e-3}{kg}$. The cross-section is $\pi (\qty{0.020}{m})^2/4$, and $b = \qty{9.42e-5}{kg/m}$. The hailstone of \qty{4.0}{cm} has $k = 2$. For the check, the hailstone is 10 times the size of the raindrop of \qty{2.0}{mm}, with 0.9 times its density. (c) Use (a) with $k = 1/10$ and the terminal speed of \qty{56.0}{m/s}. (d) Find $k$ from $\sqrt{k} = \qty{5.0}{m/s} / \qty{56.0}{m/s}$. An ant is much smaller than this body.
:::

::: answer exr:drg-filters
(a) $\qty{1.32}{g} \pm \qty{0.01}{g}$. The stacks have 1.32, 2.64, 3.96 and \qty{5.28}{g}. (b) $v_t^2$: 1.3225, 2.56, 3.9204 and \qty{5.1529}{m^2/s^2}. Uncertainties: 0.069, 0.128, 0.198 and \qty{0.227}{m^2/s^2}. (c) $b = \qty{0.0100}{kg/m} \pm \qty{0.0004}{kg/m}$. (d) \qty{0.00979}{kg/m}. Yes. (e) \qty{3.22}{m/s}. The stack of eight is still speeding up when it lands.
:::

::: solution exr:drg-filters
(a) One filter has $\qty{132}{g} / 100 = \qty{1.32}{g}$. The scale reads to \qty{1}{g}, so the uncertainty of one filter is $\qty{1}{g}/100 = \qty{0.01}{g}$. The stacks have \qty{1.32}{g}, \qty{2.64}{g}, \qty{3.96}{g} and \qty{5.28}{g}.

(b) For one filter, $v_t^2 = (\qty{1.15}{m/s})^2 = \qty{1.3225}{m^2/s^2}$, and $2 v_t \Delta v = 2 \times \qty{1.15}{m/s} \times \qty{0.03}{m/s} = \qty{0.069}{m^2/s^2}$. The other stacks give $v_t^2$ = 2.56, 3.9204 and \qty{5.1529}{m^2/s^2}, with 0.128, 0.198 and \qty{0.227}{m^2/s^2}.

(c) The best line through the origin has a slope of about \qty{980}{m^2/(s^2 kg)}. The steepest line passes the top of the bar of two filters: $\qty{2.688}{m^2/s^2} / \qty{0.00264}{kg} = \qty{1018}{m^2/(s^2 kg)}$. The least steep line passes the bottom of the bar of one filter: $\qty{1.2535}{m^2/s^2} / \qty{0.00132}{kg} = \qty{950}{m^2/(s^2 kg)}$. As in @ex:drg-lab-slope, $b = g / \text{slope}$. The best line gives $\const{g} / \qty{980}{m^2/(s^2 kg)} = \qty{0.0100}{kg/m}$. The other two lines give \qty{0.0096}{kg/m} and \qty{0.0103}{kg/m}. Half their difference is \qty{0.00035}{kg/m}, so $b = \qty{0.0100}{kg/m} \pm \qty{0.0004}{kg/m}$.

(d) $b = m g / v_t^2 = \qty{0.00132}{kg} \times \const{g} / \qty{1.3225}{m^2/s^2} = \qty{0.00979}{kg/m}$. This lies inside the interval of (c), so the two values agree.

(e) Eight filters have \qty{10.56}{g}. The line gives $v_t^2 = \qty{980}{m^2/(s^2 kg)} \times \qty{0.01056}{kg} = \qty{10.35}{m^2/s^2}$, so $v_t = \qty{3.22}{m/s}$. The reading of \qty{2.98}{m/s} is too low. The stack needs a fall of about $2 \times \qty{0.01056}{kg} / \qty{0.0100}{kg/m} = \qty{2.1}{m}$ to reach 99 percent of its terminal speed. That is more than the whole drop of \qty{1.50}{m}. So the stack is still speeding up below the mark, and its mean speed there is below $v_t$. This error shifts the reading one way, so it is systematic. A smaller stack, dropped from the same height, avoids it.
:::

::: answer exr:drg-frame-rate
(a) 8 times too long. Yes. (b) \qty{0.1245}{m/s} and \qty{0.246}{m/s}. (c) \qty{0.316}{kg/m}, 64 times too large. (d) Every $v_t^2$ is 64 times too small. The error is systematic. (e) Time a drop with a stopwatch, and compare it with the times of Tracker. Then set the frame rate to 240 in Tracker.
:::

::: solution exr:drg-frame-rate
(a) The phone takes a frame each $1/240$ of a second. Tracker takes a frame each $1/30$ of a second, which is $240/30 = 8$ times as long. So each time in her table is 8 times too long. The distances come from the metre stick in the picture, so they are right.

(b) Each speed is a distance divided by a time that is 8 times too long. So each speed is 8 times too small. One case gives $\qty{0.996}{m/s} / 8 = \qty{0.1245}{m/s}$, and four cases give $\qty{1.970}{m/s} / 8 = \qty{0.246}{m/s}$.

(c) $b = m g / v_t^2 = \qty{4.905e-3}{N} / (\qty{0.1245}{m/s})^2 = \qty{0.316}{kg/m}$. This is $8^2 = 64$ times the true value of \qty{0.00494}{kg/m}.

(d) Every speed shrinks by the same factor 8, so every $v_t^2$ shrinks by 64. The points move down together, so they still lie on a straight line through the origin. Only the slope is 64 times too small. An error that shifts every reading in the same way is systematic, and more drops do not remove it.

(e) One case falls the \qty{1.50}{m} at a speed near \qty{1}{m/s}, so the fall lasts about \qty{1.5}{s}. A stopwatch shows this. On the clock of Tracker the fall lasts 8 times as long, about \qty{12}{s}. To fix the fault, set the frame rate of the clip to 240 frames per second in Tracker.
:::

::: answer exr:drg-claims
(a) The weight and the drag act on the drop and balance. (b) The steel ball has the larger terminal speed. (c) The drag grows four times. (d) The friend still moves down; she only slows down.
:::

::: solution exr:drg-claims
(a) Two forces act on the raindrop. The Earth pulls it down, and the air pushes it up with the drag. At a steady speed the two have the same size, so the net force is zero (@law:inr-first-law, @mis:drg-no-forces).

(b) The balls have the same size and shape, so they have the same $b$. The steel ball has the larger mass, and so the larger weight. By @eq:drg-terminal, $v_t = \sqrt{m g / b}$, so the steel ball reaches the larger terminal speed and lands first (@mis:drg-same-speed). Bodies fall alike only with no air.

(c) For a car the drag is $b v^2$, so twice the speed gives $2^2 = 4$ times the drag (@sec:drg-air-pushes). A drag in proportion to the speed holds only for slow, small bodies such as dust (@mis:drg-linear).

(d) The camera falls with the skydiver at about her terminal speed. When the friend opens her parachute, the drag on her grows above her weight. The net force on her points up, so she slows down, but she still moves down. Relative to the camera, which falls faster, she moves up (@sec:vel-relative, @mis:drg-parachute-up).
:::
