---
title: Solutions
---

## Check yourself

::: answer chk:frc-ready
1. $F_g = m g = \qty{5.0}{kg} \times \const{g} = \qty{49}{N}$. The box is at rest, so the normal force balances the weight: $F_N = \qty{49}{N}$, up.
2. Zero. The sled moves at a steady speed in a straight line, so it is in equilibrium. The friction of the snow pulls back with \qty{40}{N}.
3. $a = F_\text{net} / m = \qty{3.0}{N} / \qty{2.0}{kg} = \qty{1.5}{m/s^2}$.
4. $\sqrt{(\qty{0.60}{m})^2 + (\qty{0.80}{m})^2} = \qty{1.0}{m}$.
5. A box with four arrows. The pull of the Earth points down, and the push of the floor points up. The push of the hand points forward, and the friction of the floor points backward.
:::

::: answer chk:frc-friction
1. The crate does not move, so the friction balances the push: \qty{50}{N}, against the push. It is less than the limit of question 2.
2. $F_N = m g = \qty{196.2}{N}$, so the push must reach $\mu_s F_N = 0.6 \times \qty{196.2}{N} = \qty{118}{N}$.
3. At a steady speed the push balances kinetic friction: $\mu_k F_N = 0.4 \times \qty{196.2}{N} = \qty{78}{N}$.
4. At rest, static friction can grow up to $\mu_s F_N$. Once the box slides, the friction falls to $\mu_k F_N$, which is smaller. The push is still near the limit, so a net force acts, and the box speeds up at once.
5. Zero. Nothing pushes the book along the table, so it needs no friction to stay at rest (@mis:frc-static-max).
:::

::: answer chk:frc-slope-parts
1. $d = \sqrt{L^2 - h^2} = \sqrt{(\qty{5.0}{m})^2 - (\qty{3.0}{m})^2} = \qty{4.0}{m}$.
2. The height $h$ matches the part along the slope. The length $L$ matches the weight.
3. $F_\parallel = \qty{50}{N} \times 3.0 / 5.0 = \qty{30}{N}$ and $F_\perp = \qty{50}{N} \times 4.0 / 5.0 = \qty{40}{N}$.
4. On a level floor $h = 0$ and $d = L$. So $F_\parallel = 0$ and $F_\perp = F_g$.
5. A steeper board has a larger $h/L$ and a smaller $d/L$. So $F_\parallel$ grows, and $F_\perp$ shrinks.
:::

::: answer chk:frc-on-a-slope
1. The box is at rest, so the friction balances the part of the weight along the slope: $\qty{10}{N} \times 0.60 = \qty{6.0}{N}$, up the slope. The normal force balances the other part: $\qty{10}{N} \times 0.80 = \qty{8.0}{N}$.
2. By @eq:frc-slip, $\mu_s = h/d = \qty{0.30}{m} / \qty{0.60}{m} = 0.50$.
3. At the same tilt, $h/d = 0.50$. The mass is not in @eq:frc-slip (@mis:frc-heavy-slides).
4. At a steady speed the net force is zero, so $\mu_k F_g d/L = F_g h/L$. Then $\mu_k = h/d = 0.25$.
5. Friction opposes the sliding of the crate on the ramp. When the crate is pushed up, friction points down the slope. When it slides down, friction points up the slope.
:::

::: answer chk:frc-roads
1. The top moves at \qty{10}{m/s}, twice the speed of the bicycle. The axle moves at \qty{5.0}{m/s}. The point that touches the road is at rest.
2. Forward while she pedals hard, and backward while she brakes.
3. Locked wheels slide, so the friction is kinetic, $\mu_k F_N$. With ABS the wheels keep rolling near the static limit $\mu_s F_N$, which is larger. A larger friction gives a larger deceleration and a shorter distance.
4. $a/g = \qty{5.0}{m/s^2} / \const{g} = 0.51$. Yes. Twice the mass gives twice the normal force and twice the friction, so the deceleration $\mu g$ stays the same.
5. The braking distance $v^2/(2 \mu g)$ doubles. The thinking distance depends only on the speed and on the time to react, so it stays the same.
:::

::: answer chk:frc-tilt-lab
1. $\sqrt{(\qty{0.400}{m})^2 + (\qty{0.916}{m})^2} = \qty{0.9995}{m}$, within \qty{1}{mm} of \qty{1.000}{m}, so the readings pass the check. Then $\mu_s = 0.400 / 0.916 = 0.437$.
2. The mean is $2.60 / 5 = 0.520$. The range is $0.55 - 0.49 = 0.06$, and half of it is 0.03. So $\mu_s = 0.52 \pm 0.03$.
3. $\sqrt{(\qty{0.35}{m})^2 + (\qty{0.90}{m})^2} = \qty{0.966}{m}$. This is \qty{34}{mm} short of \qty{1.000}{m}, far more than the error of a reading. So at least one reading is wrong.
4. Too large. The board rises a little past the slip each time, so each $h$ is too large and each $d$ too small. More slips do not help, because the error shifts every slip in the same way. It is a systematic error.
5. Twice the weight doubles the part along the slope and the normal force. So the limit of static friction doubles too. Their ratio stays the same, so the two books slip at the same $h/d$ as one book (@eq:frc-slip).
:::

## Problems

::: answer exr:frc-ice
(a) About \qty{440}{N} on wood and \qty{49}{N} on ice. (b) \qty{30}{N}, backward. (c) \qty{0.71}{m/s^2}, forward. (d) About \qty{8.8}{m/s^2} on wood and \qty{0.98}{m/s^2} on ice.
:::

::: solution exr:frc-ice
(a) The weight is $F_g = m g = \qty{50}{kg} \times \const{g} = \qty{490.5}{N}$. The floor is level, and the push is level, so $F_N = \qty{490.5}{N}$. The boy stays at rest while the push is at most the limit $\mu_s F_N$ of @eq:frc-static. On wood the limit is $0.9 \times \qty{490.5}{N} = \qty{441}{N}$, about \qty{440}{N}. On ice it is $0.1 \times \qty{490.5}{N} = \qty{49}{N}$.

(b) The push of \qty{30}{N} is less than the limit of \qty{49}{N}, so the boy stays at rest. The forces along the ice add to zero (@law:inr-first-law). So the friction of the ice on the shoes is \qty{30}{N}, backward, against the push. It is not the limit (@mis:frc-static-max).

(c) The push of \qty{60}{N} is more than the limit, so the boy slides. The friction is now kinetic: $\mu_k F_N = 0.05 \times \qty{490.5}{N} = \qty{24.5}{N}$, backward. The net force is $\qty{60}{N} - \qty{24.5}{N} = \qty{35.5}{N}$, forward. By @law:snd-second-law, $a = \qty{35.5}{N} / \qty{50}{kg} = \qty{0.71}{m/s^2}$, forward.

(d) The largest forward friction is $\mu_s m g$, so the largest acceleration is $\mu_s g$. On wood it is $0.9 \times \const{g} = \qty{8.8}{m/s^2}$. On ice it is $0.1 \times \const{g} = \qty{0.98}{m/s^2}$. A quick first step needs more than this. Then the shoe slides back over the ice, and the walker slips. On ice a walker must take short, slow steps.
:::

::: answer exr:frc-probe
(a) \qty{4.91}{N}, \qty{9.81}{N}, \qty{14.7}{N} and \qty{19.6}{N}. (b) $\mu_s$: 0.530, 0.489, 0.510 and 0.505. $\mu_k$: 0.285, 0.306, 0.299 and 0.296. (c) $\mu_s = 0.51 \pm 0.02$ and $\mu_k = 0.30 \pm 0.01$. (d) Yes. The table gives 0.5 and 0.3 for wood on wood. (e) No. It gives 0.50 and 0.30.
:::

::: solution exr:frc-probe
(a) The table is level, and the probe pushes along it. So the normal force balances the weight: $F_N = m g$. The four loads give \qty{4.905}{N}, \qty{9.81}{N}, \qty{14.715}{N} and \qty{19.62}{N}.

(b) At the largest push at rest, static friction is at its limit and balances the push. So $\mu_s$ is this push divided by $F_N$. For \qty{0.50}{kg}, $\mu_s = \qty{2.6}{N} / \qty{4.905}{N} = 0.530$. At a steady speed, kinetic friction balances the push. So $\mu_k = \qty{1.4}{N} / \qty{4.905}{N} = 0.285$. The other loads give $\mu_s$ = 0.489, 0.510 and 0.505, and $\mu_k$ = 0.306, 0.299 and 0.296.

(c) The four values of $\mu_s$ add to 2.034, so their mean is 0.5085. Half their range is $(0.530 - 0.489)/2 = 0.0205$, which rounds to 0.02. So $\mu_s = 0.51 \pm 0.02$. For $\mu_k$ the sum is 1.186, and the mean is 0.2965. Half the range is $(0.306 - 0.285)/2 = 0.0105$, so $\mu_k = 0.30 \pm 0.01$.

(d) Yes. Each push grows in step with the normal force: four times the load needs about four times the push. So each ratio stays the same within its scatter, as @eq:frc-static and @eq:frc-kinetic say. Also $\mu_k < \mu_s$ for each load. The table of @sec:frc-friction gives 0.5 and 0.3 for wood on wood, inside both intervals.

(e) For \qty{1.00}{kg}, $F_N = \qty{9.81}{N}$. Then $\mu_s = \qty{4.9}{N} / \qty{9.81}{N} = 0.50$ and $\mu_k = \qty{2.9}{N} / \qty{9.81}{N} = 0.30$. Both lie inside the intervals of (c). So the smaller area does not change the friction, within the precision of the readings (@mis:frc-area).
:::

::: answer exr:frc-broom
(a) $F_N = \qty{177}{N}$, and the limit is \qty{70.9}{N}. The box does not move. The friction is \qty{50}{N}, backward. (b) $F_N = \qty{117}{N}$, and the limit is \qty{46.9}{N}, less than \qty{50}{N}. The acceleration is \qty{0.99}{m/s^2}, forward. (c) The pull up lowers the normal force and the limit of friction.
:::

::: solution exr:frc-broom
(a) The weight is $F_g = \qty{15}{kg} \times \const{g} = \qty{147.15}{N}$. The box does not move up or down. So the floor balances the weight and the downward part of the push: $F_N = \qty{147.15}{N} + \qty{30}{N} = \qty{177.15}{N}$, about \qty{177}{N}. The limit is $\mu_s F_N = 0.40 \times \qty{177.15}{N} = \qty{70.9}{N}$. The part along the floor, \qty{50}{N}, is below the limit, so the box stays at rest. The friction balances this part: \qty{50}{N}, backward.

(b) Now the upward part of the pull holds up some of the weight: $F_N = \qty{147.15}{N} - \qty{30}{N} = \qty{117.15}{N}$, about \qty{117}{N}. The limit is $0.40 \times \qty{117.15}{N} = \qty{46.9}{N}$. The part along the floor, \qty{50}{N}, is above it, so the box slides. Kinetic friction is $0.30 \times \qty{117.15}{N} = \qty{35.1}{N}$, backward. The net force is $\qty{50}{N} - \qty{35.1}{N} = \qty{14.9}{N}$. So $a = \qty{14.9}{N} / \qty{15}{kg} = \qty{0.99}{m/s^2}$, forward.

(c) The limit of friction grows with the normal force. A push that points down presses the box onto the floor and raises the limit. A pull that points up takes part of the weight off the floor and lowers the limit. The same forward part then has less friction to overcome.
:::

::: answer exr:frc-wheelchair
(a) \qty{6.02}{m}. (b) \qty{81.5}{N} along the ramp and \qty{978}{N} perpendicular to it. (c) \qty{981}{N}, the weight. (d) About \qty{81}{N}, up the ramp. (e) \qty{161}{N}, about twice the push of (d).
:::

::: solution exr:frc-wheelchair
(a) $L = \sqrt{h^2 + d^2} = \sqrt{(\qty{0.50}{m})^2 + (\qty{6.0}{m})^2} = \qty{6.02}{m}$.

(b) The weight is $F_g = \qty{100}{kg} \times \const{g} = \qty{981}{N}$. By @eq:frc-parts, $F_\parallel = \qty{981}{N} \times \qty{0.50}{m} / \qty{6.02}{m} = \qty{81.5}{N}$. Also $F_\perp = \qty{981}{N} \times \qty{6.0}{m} / \qty{6.02}{m} = \qty{978}{N}$. The ramp is gentle, so the perpendicular part is almost the whole weight.

(c) $\sqrt{(\qty{81.47}{N})^2 + (\qty{977.6}{N})^2} = \qty{981.0}{N}$, the weight. The two parts and the weight form a right triangle, as in @der:frc-slope-parts. The rounded parts of (b) give \qty{981.4}{N}, and the small difference comes from the rounding.

(d) At a steady speed the net force is zero. Along the ramp, the push balances the part of the weight down the ramp. So the push is \qty{81.47}{N}, about \qty{81}{N}, up the ramp.

(e) The old ramp has $L = \sqrt{(\qty{0.50}{m})^2 + (\qty{3.0}{m})^2} = \qty{3.04}{m}$. So $F_\parallel = \qty{981}{N} \times \qty{0.50}{m} / \qty{3.04}{m} = \qty{161}{N}$. This is 1.98 times the push of (d), about twice. Half the base gives about twice the push, so a long, gentle ramp is easier to use.
:::

::: answer exr:frc-parked-car
(a) $L = \qty{5.10}{m}$. The parts are \qty{2.31}{kN} along the street and \qty{11.5}{kN} perpendicular to it. (b) Static friction, \qty{2.31}{kN}, up the street. (c) 0.20. (d) No. (e) No. The limit is \qty{1.73}{kN}, less than \qty{2.31}{kN}, so the car slides.
:::

::: solution exr:frc-parked-car
(a) $L = \sqrt{(\qty{1.0}{m})^2 + (\qty{5.0}{m})^2} = \qty{5.099}{m}$, about \qty{5.10}{m}. The weight is $F_g = \qty{1200}{kg} \times \const{g} = \qty{11772}{N}$. By @eq:frc-parts, $F_\parallel = \qty{11772}{N} \times \qty{1.0}{m} / \qty{5.099}{m} = \qty{2309}{N}$, about \qty{2.31}{kN}. Also $F_\perp = \qty{11772}{N} \times \qty{5.0}{m} / \qty{5.099}{m} = \qty{11543}{N}$, about \qty{11.5}{kN}.

(b) The locked wheels do not slide over the street, so the friction is static. The car is at rest, so the friction balances the part of the weight along the street. It is \qty{2.31}{kN}, up the street.

(c) The car stays at rest only if $F_\parallel \le \mu_s F_N$, with $F_N = F_\perp$. So $\mu_s \ge F_\parallel / F_\perp = h/d = 1.0 / 5.0 = 0.20$.

(d) No. The mass is not in $h/d$. A heavier van needs more friction, but it also presses harder on the street. So the limit grows in the same way (@mis:frc-heavy-slides).

(e) The limit is $0.15 \times \qty{11543}{N} = \qty{1732}{N}$, about \qty{1.73}{kN}. This is less than the \qty{2.31}{kN} that the car needs, so the car slides down the street. In short, $\mu_s = 0.15$ is less than $h/d = 0.20$.
:::

::: answer exr:frc-slide
(a) \qty{2.35}{m/s^2}. (b) \qty{4.0}{m/s}. (c) 0.26. (d) \qty{4.62}{m/s^2}, about twice the acceleration of (a). (e) \qty{1.35}{s} and \qty{5.1}{m/s}.
:::

::: solution exr:frc-slide
(a) The child starts from rest, so @eq:acc-x gives $L = \frac12 a t^2$. Then $a = 2L/t^2 = 2 \times \qty{3.4}{m} / (\qty{1.70}{s})^2 = \qty{2.35}{m/s^2}$.

(b) By @eq:acc-v, $v = a t = \qty{2.353}{m/s^2} \times \qty{1.70}{s} = \qty{4.0}{m/s}$.

(c) Along the slide, the part of the weight $m g h/L$ points down the slide. Kinetic friction $\mu_k m g d/L$ points up the slide. So $m a = m g (h - \mu_k d)/L$, as in @sec:frc-on-a-slope. The mass cancels, and $\mu_k = (h - aL/g)/d$. Here $aL/g = \qty{2.353}{m/s^2} \times \qty{3.4}{m} / \const{g} = \qty{0.8155}{m}$. So $\mu_k = (\qty{1.6}{m} - \qty{0.8155}{m}) / \qty{3.0}{m} = 0.26$.

(d) With no friction, $a = g h/L = \const{g} \times 1.6 / 3.4 = \qty{4.62}{m/s^2}$. This is about twice the acceleration of (a). Friction takes away about half of it.

(e) Now $a = g(h - \mu_k d)/L = \const{g} \times (\qty{1.6}{m} - 0.10 \times \qty{3.0}{m}) / \qty{3.4}{m} = \qty{3.75}{m/s^2}$. Then $t = \sqrt{2L/a} = \sqrt{2 \times \qty{3.4}{m} / \qty{3.751}{m/s^2}} = \qty{1.35}{s}$. The speed at the foot is $v = a t = \qty{5.1}{m/s}$.
:::

::: answer exr:frc-van
(a) \qty{331}{N}, up the plank. (b) \qty{6.62}{m/s^2}, and \qty{1.9}{cm}. Yes, it stays, because $h/d = 0.44$ is less than $\mu_s = 0.5$. (c) \qty{61}{N}, up the plank.
:::

::: solution exr:frc-van
(a) The base is $d = \sqrt{(\qty{2.0}{m})^2 - (\qty{0.80}{m})^2} = \qty{1.833}{m}$. The weight is $F_g = \qty{50}{kg} \times \const{g} = \qty{490.5}{N}$. By @eq:frc-parts, $F_\parallel = \qty{490.5}{N} \times 0.80 / 2.0 = \qty{196.2}{N}$. The normal force is $F_\perp = \qty{490.5}{N} \times \qty{1.833}{m} / \qty{2.0}{m} = \qty{449.6}{N}$. The box slides up, so kinetic friction points down the plank: $0.3 \times \qty{449.6}{N} = \qty{134.9}{N}$. At a steady speed the push balances both: $\qty{196.2}{N} + \qty{134.9}{N} = \qty{331}{N}$, up the plank.

(b) Without the push, both forces along the plank point down it. The net force is \qty{331.1}{N}, so the deceleration is $\qty{331.1}{N} / \qty{50}{kg} = \qty{6.62}{m/s^2}$. By @eq:acc-v2 with $v = 0$, the box moves $v_0^2/(2a) = (\qty{0.50}{m/s})^2 / (2 \times \qty{6.62}{m/s^2}) = \qty{0.019}{m}$, about \qty{1.9}{cm}. Then it is at rest, and static friction can hold it with up to $0.5 \times \qty{449.6}{N} = \qty{224.8}{N}$. The part of the weight along the plank, \qty{196.2}{N}, is less, so the box stays. In short, $h/d = 0.80 / 1.833 = 0.44$ is less than $\mu_s = 0.5$.

(c) Now the box slides down, so kinetic friction points up the plank, with \qty{134.9}{N}. The part of the weight, \qty{196.2}{N}, is larger, because $h/d > \mu_k$. Without a push the box would speed up. At a steady speed the worker must hold it back with $\qty{196.2}{N} - \qty{134.9}{N} = \qty{61}{N}$, up the plank.
:::

::: answer exr:frc-bike
(a) \qty{5.4}{m/s^2}. (b) 0.55. (c) About \qty{14}{m}. (d) \qty{1.7}{s} on the dry road and \qty{3.1}{s} on the wet road.
:::

::: solution exr:frc-bike
(a) By @eq:acc-v2 with $v = 0$, $a = v_0^2/(2\Delta x) = (\qty{9.0}{m/s})^2 / (2 \times \qty{7.5}{m}) = \qty{5.4}{m/s^2}$.

(b) The wheels roll, so the friction of the road on the tyres is static. It is the only force along the road, so it must be $m a$. It can be at most $\mu_s m g$. So $\mu_s \ge a/g = \qty{5.4}{m/s^2} / \const{g} = 0.55$, as in @eq:frc-braking.

(c) The best braking on the wet road is $a = 0.30 \times \const{g} = \qty{2.94}{m/s^2}$. So $\Delta x = (\qty{9.0}{m/s})^2 / (2 \times \qty{2.943}{m/s^2}) = \qty{13.8}{m}$, about \qty{14}{m}.

(d) By @eq:acc-v with $v = 0$, $t = v_0/a$. On the dry road, $t = \qty{9.0}{m/s} / \qty{5.4}{m/s^2} = \qty{1.7}{s}$. On the wet road, $t = \qty{9.0}{m/s} / \qty{2.943}{m/s^2} = \qty{3.1}{s}$.
:::

::: answer exr:frc-skid
(a) \qty{6.87}{m/s^2}. (b) \qty{21.0}{m/s}, or \qty{75}{km/h}. Yes. (c) \qty{70}{km/h} and \qty{81}{km/h}. No: the car was above the limit in each case. (d) The mass cancels. (e) \qty{22.4}{m}.
:::

::: solution exr:frc-skid
(a) The locked wheels slide, so the friction is kinetic. On a level road it is $\mu_k m g$, and the deceleration is $a = \mu_k g = 0.7 \times \const{g} = \qty{6.87}{m/s^2}$.

(b) By @eq:acc-v2 with $v = 0$, $v_0 = \sqrt{2 a \Delta x} = \sqrt{2 \times \qty{6.867}{m/s^2} \times \qty{32}{m}} = \qty{21.0}{m/s}$. Times 3.6, this is \qty{75}{km/h}. The limit is \qty{50}{km/h}, or \qty{13.9}{m/s}, so the car was well above it.

(c) With 0.6, $v_0 = \sqrt{2 \times 0.6 \times \const{g} \times \qty{32}{m}} = \qty{19.4}{m/s}$, or \qty{70}{km/h}. With 0.8, $v_0 = \qty{22.4}{m/s}$, or \qty{81}{km/h}. The speed changes less than the coefficient, because it grows as the square root of $\mu_k$. Even the low end is far above the limit.

(d) The friction $\mu_k m g$ and the product $m a$ both hold the mass, so it cancels. The deceleration $\mu_k g$ is the same for any car with these tyres on this road.

(e) With rolling wheels at the static limit, $a = \mu_s g = \qty{9.81}{m/s^2}$ (@eq:frc-braking). From \qty{20.96}{m/s}, $\Delta x = (\qty{20.96}{m/s})^2 / (2 \times \qty{9.81}{m/s^2}) = \qty{22.4}{m}$. This is \qty{9.6}{m} shorter than the skid. The ratio of the two distances is $\mu_k / \mu_s = 0.7$.
:::

::: answer exr:frc-downhill
(a) $a = g(\mu_s d - h)/L$. (b) \qty{34}{m} on the hill, against \qty{29}{m} on a level road. (c) For $h/d \ge \mu_s$, $\mu_s d - h \le 0$, so $a \le 0$. (d) The car keeps its speed: $h/d = 0.10 = \mu_s$, so $a = 0$.
:::

::: hint exr:frc-downhill
(a) The car moves down the hill, and the tyres would slide down the road. So the friction of the road on the tyres points up the hill. Its largest size is $\mu_s F_N$, with $F_N = F_g d/L$. The part of the weight along the hill, $F_g h/L$, points down the hill. Take up the hill as the positive direction, and use @law:snd-second-law. (b) Find $L$ for $h = \qty{1.0}{m}$ and $d = \qty{10}{m}$. Then use @eq:acc-v2 with $v = 0$. On the level road, $a = \mu_s g$ (@eq:frc-braking). (c) Look at the sign of $\mu_s d - h$. (d) Put $\mu_s = 0.10$ into your result of (a). The car keeps the speed that it had when the driver braked.
:::

::: answer exr:frc-drive
(a) Forward on the rear tyres, and about zero on the front tyres. (b) About \qty{8.1}{kN}, \qty{5.4}{m/s^2} and \qty{5.1}{s}. (c) About \qty{2.8}{s}. (d) About \qty{10}{s} with rear-wheel drive and \qty{5.7}{s} with four-wheel drive. (e) The forward friction is at most $\mu_s m g$, so $a \le \mu_s g$.
:::

::: hint exr:frc-drive
(a) Picture the road with no friction: the driven tyres would spin and slide back over it (@sec:frc-roads). A wheel that rolls freely needs almost no friction. (b) The normal force on the rear tyres is 55 % of $m g$, and the forward friction is at most $\mu_s$ times it. Change \qty{100}{km/h} to m/s, and use @eq:acc-v. (c) Now the driven tyres carry the whole weight, so $a = \mu_s g$. (d) Half the coefficient gives half the acceleration and twice the time. (e) Only the road pushes the car forward, and @eq:frc-static limits its push. For road tyres $\mu_s$ is about 1.0 at most, so no engine can raise $a$ much above $g$.
:::

::: answer exr:frc-lab-phone
(a) $d$ = 0.707, 0.703, 0.711, 0.701 and \qty{0.706}{m}. $h/d$ = 0.529, 0.542, 0.515, 0.551 and 0.534. (b) $0.53 \pm 0.02$. (c) $0.51 \pm 0.02$. (d) Systematic. No. (e) The book slides, and the phone stays at rest.
:::

::: solution exr:frc-lab-phone
(a) For the first slip, $d = \sqrt{(\qty{0.800}{m})^2 - (\qty{0.374}{m})^2} = \qty{0.7072}{m}$, and $h/d = 0.374 / 0.7072 = 0.529$. The other slips give $d$ = 0.7034, 0.7114, 0.7007 and \qty{0.7056}{m}. Their ratios are 0.542, 0.515, 0.551 and 0.534.

(b) The five ratios add to 2.670, so their mean is 0.534. The range is $0.551 - 0.515 = 0.036$. Half of it is 0.018, which rounds to 0.02. So $\mu_s = 0.53 \pm 0.02$.

(c) The true heights are \qty{16}{mm} less: 0.358, 0.365, 0.350, 0.370 and \qty{0.361}{m}. Then $d$ = 0.7154, 0.7119, 0.7194, 0.7093 and \qty{0.7139}{m}. The ratios are 0.500, 0.513, 0.487, 0.522 and 0.506. Their sum is 2.527, so their mean is 0.505. Half the range is $(0.5216 - 0.4865)/2 = 0.0176$, which rounds to 0.02. So $\mu_s = 0.51 \pm 0.02$.

(d) It is systematic. It makes every reading of $h$ too large by the same amount, so every ratio is too large. Ten more slips would carry the same error, and their mean would stay too large. The two means, 0.534 and 0.505, differ by about 0.03, more than the uncertainty, so the error matters. The check of step 4 could not find it, because she found $d$ from $L$. A tape reading of $d$ would have shown it: the first slip would give $\sqrt{(\qty{0.374}{m})^2 + (\qty{0.7154}{m})^2} = \qty{0.807}{m}$, not \qty{0.800}{m}.

(e) The book on wood holds up to $h/d = 0.35 \pm 0.02$, so at most 0.37. The board is at 0.40, above this, so the book slides. The phone holds up to $0.51 \pm 0.02$, so at least 0.49. It stays at rest. Even the wrong result of (b) gives the same answer.
:::

::: answer exr:frc-claims
(a) The friction of the track on her shoes points forward (@mis:frc-opposes-motion). (b) The friction is zero, and $\mu_s m g$ is only its limit (@mis:frc-static-max). (c) The full suitcase slides at the same tilt (@mis:frc-heavy-slides). (d) Locked wheels slide, and $\mu_k < \mu_s$ (@sec:frc-roads).
:::

::: solution exr:frc-claims
(a) Her shoe pushes back on the track. With no friction, the shoe would slide back. So the friction of the track on the shoe points forward, and this force speeds her up. Friction opposes the sliding of two surfaces on each other, not the motion of the body (@mis:frc-opposes-motion).

(b) The street is level, and nothing pushes the car along it. So the forces along the street add to zero with no friction at all, and the friction is zero. The value $\mu_s m g = \qty{11.8}{kN}$ is only the limit, the largest friction that the road can give (@mis:frc-static-max).

(c) The books make the suitcase heavier, so the part of its weight along the ramp grows. The normal force and the limit of friction grow by the same factor. The tilt at the slip is $h/d = \mu_s$, with no mass in it (@eq:frc-slip). So the full suitcase slides at the same tilt, if the same cloth lies on the same ramp (@mis:frc-heavy-slides).

(d) Locked wheels slide over the road, so the friction is kinetic, $\mu_k F_N$. Rolling wheels at the limit get static friction, up to $\mu_s F_N$, which is larger. For rubber on dry concrete these coefficients are 0.7 and 1.0. So locked wheels stop the car in a longer distance (@sec:frc-roads).
:::
