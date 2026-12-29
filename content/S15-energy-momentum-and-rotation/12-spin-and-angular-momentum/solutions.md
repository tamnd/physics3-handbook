---
title: Solutions
---

## Check yourself

::: answer chk:amo-ready
1. The force acts at right angles, so its lever arm is the whole \qty{0.40}{m}. By @eq:trq-torque, $\tau = \qty{20}{N} \times \qty{0.40}{m} = \qty{8.0}{N m}$.
2. 60 rpm is one turn each second, and one turn is $2\pi$ rad. So $\omega = 2\pi \times \qty{1}{s^{-1}} = \qty{6.28}{rad/s}$, @eq:rot-period.
3. By @tbl:moi-shapes, $I = \frac{1}{2} \times \qty{4.0}{kg} \times (\qty{0.10}{m})^2 = \qty{0.020}{kg m^2}$. By @eq:moi-krot, $K_\text{rot} = \frac{1}{2} \times \qty{0.020}{kg m^2} \times (\qty{10}{rad/s})^2 = \qty{1.0}{J}$.
4. By @eq:imp-momentum, $p = \qty{0.50}{kg} \times \qty{2.0}{m/s} = \qty{1.0}{kg m/s}$. The two carts keep this momentum, so their speed is $\qty{1.0}{kg m/s}/\qty{1.00}{kg} = \qty{1.0}{m/s}$.
5. The force acts along the motion, so $W = \qty{30}{N} \times \qty{0.40}{m} = \qty{12}{J}$.
:::

::: answer chk:amo-angular-momentum
1. By @eq:amo-l, $L = \qty{0.40}{kg m^2} \times \qty{5.0}{rad/s} = \qty{2.0}{kg m^2/s}$.
2. From @eq:amo-point, $L = \qty{0.10}{kg} \times \qty{4.0}{m/s} \times \qty{0.80}{m} = \qty{0.32}{kg m^2/s}$. The other way, $I = m r^2 = \qty{0.064}{kg m^2}$ and $\omega = v/r = \qty{5.0}{rad/s}$, so $I\omega = \qty{0.32}{kg m^2/s}$ again.
3. By @eq:amo-point, $L = \qty{0.50}{kg} \times \qty{2.0}{m/s} \times \qty{0.30}{m} = \qty{0.30}{kg m^2/s}$. It does not change, because $v$ and $r_\perp$ stay the same as the puck moves on.
4. The fan gains $\Delta L = \qty{0.010}{kg m^2} \times \qty{50}{rad/s} = \qty{0.50}{kg m^2/s}$, so by @eq:amo-torque, $\tau_\text{net} = \qty{0.50}{kg m^2/s}/\qty{2.0}{s} = \qty{0.25}{N m}$.
5. A clockwise turn has a negative $L$. So $L = -(\qty{0.20}{kg m^2} \times \qty{3.0}{rad/s}) = -\qty{0.60}{kg m^2/s}$.
:::

::: answer chk:amo-conservation
1. By @eq:amo-conservation, $\omega_2 = \qty{2.0}{kg m^2} \times \qty{4.0}{rad/s}/\qty{0.80}{kg m^2} = \qty{10}{rad/s}$.
2. The first disc has $L = \qty{0.030}{kg m^2} \times \qty{12}{rad/s} = \qty{0.36}{kg m^2/s}$. The axle is smooth, and the torques between the discs are internal. So $\omega = \qty{0.36}{kg m^2/s}/\qty{0.040}{kg m^2} = \qty{9.0}{rad/s}$.
3. The friction of the ice on the blade and the push of the air give a small outside torque against the turn. Over many turns, this torque takes away the angular momentum.
4. The angular velocity becomes three times as large. The condition is that no outside net torque acts about the axis. In the air, the weight gives no torque about the centre of mass.
5. $L = 0$ at the landing, as at the start. The cat turned its two halves in opposite directions. The half with the legs tucked in had a small $I$ and turned far. The half with the legs out had a large $I$ and turned a little the other way. Then the cat swapped the legs, so the total stayed zero.
:::

::: answer chk:amo-spin-energy
1. By @eq:amo-krot, $K_\text{rot} = (\qty{2.0}{kg m^2/s})^2/(2 \times \qty{0.40}{kg m^2}) = \qty{5.0}{J}$.
2. $L$ stays the same, so by @eq:amo-krot $K_\text{rot}$ grows by the factor $4.0/2.0 = 2$.
3. Wheel B has twice as much, because with the same $L$, @eq:amo-krot gives the larger $K_\text{rot}$ to the smaller $I$.
4. The pull acts along the arm, toward the axis. It is an internal force, so it gives no net torque, and $L$ stays the same. But the hands move partly along the pull, at an angle of less than 90°. So the pull does positive work, and $K_\text{rot}$ grows.
5. $L$ stays the same and $I$ becomes three times as large, so $K_\text{rot} = \qty{100}{J}/3 = \qty{33}{J}$. The work of the pull is $\qty{33}{J} - \qty{100}{J} = -\qty{67}{J}$. It is negative: the arms hold the hands back, and the energy becomes heat in the muscles.
:::

::: answer chk:amo-earth
1. Shorter, by about 1 %. $L$ stays the same and $I$ falls by 1 %, so $\omega$ grows by about 1 %. The day becomes about $0.01 \times \qty{86164}{s} = \qty{862}{s}$ shorter, about 14 minutes.
2. In 1000 years the Moon moves $1000 \times \qty{38.3}{mm} = \qty{38.3}{m}$.
3. The day needs $\qty{9}{ms}/(\qty{1.8}{ms} \text{ per century}) = 5$ centuries, or 500 years.
4. The pull points straight at the Sun, so it has no lever arm about the Sun. It gives no torque, and $L$ about the Sun stays the same.
5. By @eq:amo-kepler, $v_2 = \qty{51}{km/s} \times \qty{1.0e8}{km}/\qty{5.0e9}{km} = \qty{1.02}{km/s}$, about \qty{1.0}{km/s}.
:::

::: answer chk:amo-chair-lab
1. Every part of a rigid body turns with the same angular velocity. So the gyroscope reads the same rate in rad/s wherever it lies on the body. It must lie flat, with its z axis along the axis of the chair.
2. The ratio is $2.20/1.48 = 1.49$, and $L$ stays the same, so $I$ falls to $1.48/2.20 = 0.673$ of its value, about two thirds.
3. $B_\text{out} - B_\text{in} = 2 \times \qty{0.52}{kg} \times \left((\qty{0.70}{m})^2 - (\qty{0.20}{m})^2\right) = \qty{0.47}{kg m^2}$.
4. Friction takes $L$ away all the time, so a longer gap gives a lower second reading and a lower ratio. In the model, friction takes \qty{0.10}{kg m^2/s} each second. In \qty{0.8}{s} this is about 1 % of $L$.
5. By @eq:amo-krot, $K_\text{rot} = L^2/(2I) = \frac{1}{2}L\omega$. $L$ stays the same, so $K_\text{rot}$ grows in step with $\omega$, by a factor of $2.3/1.5 = 1.53$.
:::

## Problems

::: answer exr:amo-car-post
(a) \qty{18000}{kg m/s}; $+\qty{1.4e5}{kg m^2/s}$; (b) \qty{60.5}{m}; the same, $+\qty{1.4e5}{kg m^2/s}$; (c) zero.
:::

::: solution exr:amo-car-post
(a) The momentum is $p = \qty{1200}{kg} \times \qty{15}{m/s} = \qty{18000}{kg m/s}$. The lever arm about the post is $r_\perp = \qty{8.0}{m}$. By @eq:amo-point,
$$ L = m v r_\perp = \qty{1200}{kg} \times \qty{15}{m/s} \times \qty{8.0}{m} = \qty{1.44e5}{kg m^2/s} , $$
or about \qty{1.4e5}{kg m^2/s}. The car passes the post counterclockwise, so $L$ is positive.

(b) The car is \qty{60}{m} along the road and \qty{8.0}{m} to the side. By the theorem of Pythagoras, its distance from the post is $\sqrt{60^2 + 8.0^2} = \qty{60.5}{m}$. The lever arm is still the distance from the post to the line of the road, \qty{8.0}{m}. The speed has not changed either, so $L$ is still \qty{1.4e5}{kg m^2/s}.

(c) The line of this car passes through the post, so $r_\perp = 0$ and $L = 0$. A large momentum does not mean a large angular momentum: the lever arm counts too.
:::

::: answer exr:amo-grinder
(a) \qty{0.010}{kg m^2}; \qty{3.0}{kg m^2/s}; (b) \qty{5.0}{s}; (c) \qty{60}{s}.
:::

::: solution exr:amo-grinder
(a) By @tbl:moi-shapes, $I = \frac{1}{2} \times \qty{2.0}{kg} \times (\qty{0.10}{m})^2 = \qty{0.010}{kg m^2}$, and by @eq:amo-l, $L = \qty{0.010}{kg m^2} \times \qty{300}{rad/s} = \qty{3.0}{kg m^2/s}$.

(b) The wheel starts at rest, so $\Delta L = \qty{3.0}{kg m^2/s}$. By @eq:amo-torque, $\Delta t = \Delta L/\tau_\text{net}$:
$$ \Delta t = \frac{\qty{3.0}{kg m^2/s}}{\qty{0.60}{N m}} = \qty{5.0}{s} . $$
Check: by @eq:moi-second-law, $\alpha = \qty{0.60}{N m}/\qty{0.010}{kg m^2} = \qty{60}{rad/s^2}$. At this rate, \qty{300}{rad/s} takes $300/60 = \qty{5.0}{s}$, the same time.

(c) Now the net torque is $-\qty{0.050}{N m}$, and $\Delta L = 0 - \qty{3.0}{kg m^2/s}$. So $\Delta t = \qty{3.0}{kg m^2/s}/\qty{0.050}{N m} = \qty{60}{s}$. The friction torque is only 1/12 of the net torque during the start, so the stop takes 12 times as long as the start.
:::

::: answer exr:amo-merry-go-round
(a) \qty{269}{kg m^2} before, \qty{197}{kg m^2} after; (b) \qty{1.64}{rad/s}, with no outside net torque about the axle; (c) \qty{193.5}{J} and \qty{264.3}{J}; the gain of about \qty{71}{J} comes from the muscles of the child; (d) \qty{1.2}{rad/s}; $-\qty{71}{J}$.
:::

::: solution exr:amo-merry-go-round
(a) The disc has $I = \frac{1}{2} \times \qty{150}{kg} \times (\qty{1.6}{m})^2 = \qty{192}{kg m^2}$, by @tbl:moi-shapes. At the rim, the child adds $m r^2 = \qty{30}{kg} \times (\qty{1.6}{m})^2 = \qty{76.8}{kg m^2}$, @eq:moi-point. So $I_1 = \qty{268.8}{kg m^2}$, or about \qty{269}{kg m^2}. At \qty{0.40}{m}, the child adds only \qty{4.8}{kg m^2}, so $I_2 = \qty{196.8}{kg m^2}$, or about \qty{197}{kg m^2}.

(b) The axle turns freely, and the forces between the child and the disc are internal. So no outside net torque acts about the axle, and $L$ stays the same. $L = \qty{268.8}{kg m^2} \times \qty{1.2}{rad/s} = \qty{322.56}{kg m^2/s}$. By @eq:amo-conservation,
$$ \omega_2 = \frac{\qty{322.56}{kg m^2/s}}{\qty{196.8}{kg m^2}} = \qty{1.64}{rad/s} . $$

(c) By @eq:amo-krot, $K_1 = (\qty{322.56}{kg m^2/s})^2/(2 \times \qty{268.8}{kg m^2}) = \qty{193.5}{J}$. In the same way, $K_2 = (\qty{322.56}{kg m^2/s})^2/(2 \times \qty{196.8}{kg m^2}) = \qty{264.3}{J}$, so the energy grows by $\qty{264.3}{J} - \qty{193.5}{J} = \qty{70.8}{J}$, about \qty{71}{J}. The child must pull on the merry-go-round to move inward, and this pull does positive work. The muscles of the child supply the energy, as the arms of a skater do in @sec:amo-spin-energy.

(d) The child returns to the rim, so $I$ is again \qty{268.8}{kg m^2}. $L$ is still the same, so $\omega$ is again \qty{1.2}{rad/s}, and $K_\text{rot}$ is again \qty{193.5}{J}. The work of the child is $\qty{193.5}{J} - \qty{264.3}{J} = -\qty{70.8}{J}$, about $-\qty{71}{J}$. On the way out, friction from the merry-go-round pulls the child inward, toward the axle, while the child moves outward. So this work is negative.
:::

::: answer exr:amo-clay-ring
(a) \qty{0.040}{kg m^2}; (b) \qty{2.4}{rad/s}; (c) \qty{0.48}{J} before, \qty{0.29}{J} after, 40 % lost; (d) the friction between ring and turntable is internal; it turns energy into heat.
:::

::: solution exr:amo-clay-ring
(a) All the mass of a thin ring is at its radius, so $I = m r^2 = \qty{1.0}{kg} \times (\qty{0.20}{m})^2 = \qty{0.040}{kg m^2}$.

(b) The axle is smooth, and the ring falls straight down onto the turntable. So no outside net torque acts about the axle. The turntable has $L = \qty{0.060}{kg m^2} \times \qty{4.0}{rad/s} = \qty{0.24}{kg m^2/s}$, and the ring has none. Together they have $I = \qty{0.100}{kg m^2}$, so by @eq:amo-conservation
$$ \omega_2 = \frac{\qty{0.24}{kg m^2/s}}{\qty{0.100}{kg m^2}} = \qty{2.4}{rad/s} . $$

(c) Before the drop, $K_1 = \frac{1}{2} \times \qty{0.060}{kg m^2} \times (\qty{4.0}{rad/s})^2 = \qty{0.48}{J}$, by @eq:moi-krot. After it, $K_2 = \frac{1}{2} \times \qty{0.100}{kg m^2} \times (\qty{2.4}{rad/s})^2 = \qty{0.288}{J}$, or about \qty{0.29}{J}. The loss is \qty{0.19}{J}, and $0.192/0.48 = 0.40$, so 40 % of the energy is lost. Check: with $L$ fixed, @eq:amo-krot says that $K_\text{rot}$ falls by the factor $0.060/0.100 = 0.60$, the same result.

(d) While the ring slips, friction acts between the ring and the turntable. These forces are internal, so their torques add to zero and $L$ stays the same. But the surfaces slide over each other, and the friction turns kinetic energy into heat. This is a sticky collision of turning bodies, like those of @sec:mom-sticky.
:::

::: answer exr:amo-one-second
(a) About 556 centuries, or about 56 000 years; (b) about 435 centuries, or about 43 000 years; (c) about \qty{1.1}{s}; about one leap second each year.
:::

::: solution exr:amo-one-second
(a) One second is \qty{1000}{ms}, so at \qty{1.8}{ms} per century it takes $1000/1.8 = 556$ centuries. This is about 56 000 years, or $5.6 \times 10^{4}$ years.

(b) At \qty{2.3}{ms} per century, it takes $1000/2.3 = 435$ centuries, about 43 000 years, or $4.3 \times 10^{4}$ years.

(c) Each day adds \qty{3.1}{ms} to the lag. In 365 days the lag becomes $365 \times \qty{3.1}{ms} = \qty{1.13}{s}$, or about \qty{1.1}{s}. So the clocks needed about one leap second each year. The day does not have to grow for this: the lag adds up because the same small excess comes back every day.
:::

::: answer exr:amo-powers
(a) About $10^{34}$ kg m²/s; (b) about \qty{75}{kg m^2/s}, or $10^2$ kg m²/s; (c) about $10^{32}$ wheels; (d) about \qty{1.6e26}{kg m^2/s} in a century, and a torque of about \qty{5e16}{N m}.
:::

::: solution exr:amo-powers
(a) \qty{5.85e33}{kg m^2/s} lies between $10^{33}$ and $10^{34}$. On a scale of powers of ten, the point halfway between them is $\sqrt{10} \times 10^{33} = 3.16 \times 10^{33}$. The number lies above it, so it is nearer to $10^{34}$.

(b) The wheel has $I = \frac{1}{2} \times \qty{20}{kg} \times (\qty{0.30}{m})^2 = \qty{0.90}{kg m^2}$, by @tbl:moi-shapes. It rolls, so $\omega = v/r = \qty{25}{m/s}/\qty{0.30}{m} = \qty{83}{rad/s}$ by @eq:moi-rolling, and $L = I\omega = \qty{0.90}{kg m^2} \times \qty{83}{rad/s} = \qty{75}{kg m^2/s}$, about $10^2$ kg m²/s.

(c) The ratio is $5.85 \times 10^{33}/75 = 7.8 \times 10^{31}$, about $10^{32}$. A real wheel has much of its mass in the tyre, far from the axle, so its $I$ may be somewhat larger. That does not change the power of ten.

(d) The day grows by the share $\qty{2.3e-3}{s}/\qty{86400}{s} = 2.7 \times 10^{-8}$ in a century. So $\omega$ and $L$ fall by the same share: $\Delta L \approx 2.7 \times 10^{-8} \times \qty{5.85e33}{kg m^2/s} = \qty{1.6e26}{kg m^2/s}$. A century is $100 \times 365.25 \times \qty{86400}{s} = \qty{3.16e9}{s}$, so by @eq:amo-torque the torque is about $\qty{1.6e26}{kg m^2/s}/\qty{3.16e9}{s} = \qty{5e16}{N m}$, against the spin. It is a huge torque, but the Earth has an even larger angular momentum to lose.
:::

::: answer exr:amo-lod-years
(a) $-\qty{2.27}{ms}$, or about $-\qty{3.8}{ms}$ per century; (b) about \qty{1.1}{ms}; (c) 1995 to 2005, about $-\qty{19}{ms}$ per century, ten times the eclipse rate and of the opposite sign; (d) the liquid core, the oceans and the air.
:::

::: solution exr:amo-lod-years
(a) From 1965 to 2025 the excess length changes by $-0.07 - 2.20 = -\qty{2.27}{ms}$. The 60 years are 0.60 of a century, so the mean rate is $-2.27/0.60 = -\qty{3.8}{ms}$ per century. The day grew shorter on the whole, as in @sec:amo-earth.

(b) Over 0.60 of a century, the eclipse rate gives $0.60 \times \qty{1.8}{ms} = \qty{1.08}{ms}$, or about \qty{1.1}{ms} of growth.

(c) The changes between neighbouring years of the table are $+0.49$, $-1.24$, $+0.86$, $-1.87$, $+0.82$ and $-\qty{1.33}{ms}$. The largest fall is from 1995 to 2005, \qty{1.87}{ms} in 0.10 of a century. That is a rate of $-1.87/0.10 = -\qty{18.7}{ms}$ per century, about $-\qty{19}{ms}$. It is ten times as fast as the eclipse rate of \qty{1.8}{ms} per century, and of the opposite sign.

(d) A shorter day means a larger $\omega$. With $I$ fixed, the solid Earth then has a larger $L = I\omega$. No outside torque could act so fast, so the angular momentum came from other parts of the Earth. The liquid core, the oceans and the air lost the same amount that the solid Earth gained.
:::

::: answer exr:amo-mars-areas
(a) \qty{22.0}{km/s}; (b) \qty{2.37e20}{m^2} at both points; (c) \qty{0.0111}{rad} and \qty{0.00763}{rad}, a ratio of 1.45; (d) see the solution.
:::

::: hint exr:amo-mars-areas
For (b), the area of a triangle is half the base times the height. For (d), write each angle as $v\,\Delta t/r$ and divide one by the other. Then use @eq:amo-kepler to replace $v_1/v_2$.
:::

::: solution exr:amo-mars-areas
(a) By @eq:amo-kepler,
$$ v_2 = v_1 \frac{r_1}{r_2} = \qty{26.5}{km/s} \times \frac{\qty{2.07e11}{m}}{\qty{2.49e11}{m}} = \qty{22.0}{km/s} . $$
The speed falls in the same ratio as the distance grows.

(b) One day is \qty{86400}{s}, so at the nearest point Mars moves $\qty{26.5e3}{m/s} \times \qty{86400}{s} = \qty{2.29e9}{m}$ in a day. The area of the triangle is
$$ \frac{1}{2} \times \qty{2.07e11}{m} \times \qty{2.29e9}{m} = \qty{2.37e20}{m^2} . $$
At the furthest point, Mars moves $\qty{22.0e3}{m/s} \times \qty{86400}{s} = \qty{1.90e9}{m}$. The area is $\frac{1}{2} \times \qty{2.49e11}{m} \times \qty{1.90e9}{m} = \qty{2.37e20}{m^2}$, the same as at the nearest point. This is Kepler's second law: equal times give equal areas.

(c) By @eq:rot-arc, the angle is the arc divided by the radius. At the nearest point it is $\qty{2.29e9}{m}/\qty{2.07e11}{m} = \qty{0.0111}{rad}$ each day. At the furthest point it is $\qty{1.90e9}{m}/\qty{2.49e11}{m} = \qty{0.00763}{rad}$. The ratio is $0.0111/0.00763 = 1.45$, so seen from the Sun, Mars turns 1.45 times as fast at its nearest point.

(d) In the same time $\Delta t$, the two angles are $v_1\,\Delta t/r_1$ and $v_2\,\Delta t/r_2$. Their ratio is
$$ \frac{v_1\,\Delta t/r_1}{v_2\,\Delta t/r_2} = \frac{v_1}{v_2} \times \frac{r_2}{r_1} . $$
By @eq:amo-kepler, $v_1/v_2 = r_2/r_1$, so the ratio is $(r_2/r_1)^2$. For Mars, $(2.49/2.07)^2 = 1.45$, as in (c). Check: the speed gains one factor $r_2/r_1$, and the shorter distance gives the second factor.
:::

::: answer exr:amo-lab-tilt
(a) \qty{1.93}{rad/s}; (b) \qty{1.50}{rad/s} and \qty{2.17}{rad/s}; (c) 1.45 in both cases.
:::

::: solution exr:amo-lab-tilt
(a) The reading is $\qty{2.0}{rad/s} \times \cos 15° = \qty{2.0}{rad/s} \times 0.966 = \qty{1.93}{rad/s}$, about 3 % low.

(b) Each true rate is the reading divided by $\cos 15°$. So the rates are $\qty{1.45}{rad/s}/0.966 = \qty{1.50}{rad/s}$ and $\qty{2.10}{rad/s}/0.966 = \qty{2.17}{rad/s}$.

(c) The readings give $2.10/1.45 = 1.45$, and the true rates give $2.17/1.50 = 1.45$. Both readings carry the same factor $\cos 15°$, and it cancels in the ratio. The lab uses only ratios, so a small tilt does no harm if the phone does not move on the lap.
:::

::: answer exr:amo-lab-friction
(a) \qty{6.40}{kg m^2/s}; \qty{2.46}{rad/s}; 1.54; (b) \qty{6.64}{kg m^2/s} and \qty{1.66}{rad/s}; \qty{6.10}{kg m^2/s} and \qty{2.35}{rad/s}; (c) 1.41, about 8 % low; (d) 1.52, about 1.3 % low.
:::

::: solution exr:amo-lab-friction
(a) By @eq:amo-l, $L = \qty{4.0}{kg m^2} \times \qty{1.60}{rad/s} = \qty{6.40}{kg m^2/s}$. With no friction, $L$ stays the same, so the rate with the arms in is $\qty{6.40}{kg m^2/s}/\qty{2.6}{kg m^2} = \qty{2.46}{rad/s}$. The ratio is $4.0/2.6 = 1.54$.

(b) By @eq:amo-torque, the friction torque changes $L$ by $\tau\,\Delta t$. In the \qty{2.0}{s} before the pull, friction takes away $\qty{0.12}{N m} \times \qty{2.0}{s} = \qty{0.24}{kg m^2/s}$. So $L$ is \qty{6.64}{kg m^2/s} at the first reading, and the reading is $6.64/4.0 = \qty{1.66}{rad/s}$. The second reading comes \qty{2.5}{s} after the pull starts. Friction takes away \qty{0.30}{kg m^2/s} in this time, so $L = \qty{6.10}{kg m^2/s}$, and the reading is $6.10/2.6 = \qty{2.35}{rad/s}$.

(c) The ratio is
$$ \frac{6.10/2.6}{6.64/4.0} = \frac{6.10}{6.64} \times \frac{4.0}{2.6} = 0.919 \times 1.54 = 1.41 . $$
The loss of $L$ makes the ratio about 8 % low.

(d) Now $L$ is \qty{6.412}{kg m^2/s} at the first reading and \qty{6.328}{kg m^2/s} at the second, so the readings are \qty{1.60}{rad/s} and \qty{2.43}{rad/s}. The ratio is $0.987 \times 1.54 = 1.52$, only about 1.3 % low. This is why the lab takes readings immediately before and after the pull.
:::

::: answer exr:amo-lab-second
(a) \qty{0.44}{kg m^2} and \qty{0.042}{kg m^2}; (b) 1.53, 1.56, 1.65, 1.38, 1.39, 1.51; $k_\text{b} = 1.58$, $k_0 = 1.43$; (c) \qty{2.5}{kg m^2}; (d) from about 1.9 to \qty{3.7}{kg m^2}; (e) \qty{0.64}{kg m^2}.
:::

::: solution exr:amo-lab-second
(a) $B_\text{out} = 2 \times \qty{0.52}{kg} \times (\qty{0.65}{m})^2 = \qty{0.44}{kg m^2}$, and $B_\text{in} = 2 \times \qty{0.52}{kg} \times (\qty{0.20}{m})^2 = \qty{0.042}{kg m^2}$.

(b) The ratios of the runs with bottles are 1.53, 1.56 and 1.65, with a mean $k_\text{b} = 1.58$. The ratios without bottles are 1.38, 1.39 and 1.51, with a mean $k_0 = 1.43$.

(c) By @eq:amo-chair-i,
$$ I = \frac{B_\text{out} - k_\text{b} B_\text{in}}{k_\text{b} - k_0} = \frac{0.44 - 1.58 \times 0.042}{1.58 - 1.43}\ \unit{kg m^2} = \frac{0.37}{0.15}\ \unit{kg m^2} = \qty{2.5}{kg m^2} . $$

(d) The difference 0.15 is good to about 0.05, so it lies anywhere from 0.10 to 0.20. Then $I$ lies anywhere from $0.37/0.20$ to $0.37/0.10$, or from about 1.9 to \qty{3.7}{kg m^2}. The range is not even about 2.5, because a small bottom makes the fraction grow fast. The model behind the simulation used \qty{2.4}{kg m^2}, inside this range.

(e) The method that leaves out the arms solves $I + B_\text{out} = k_\text{b}(I + B_\text{in})$. It gives $I = 0.37/(1.58 - 1)\ \unit{kg m^2} = \qty{0.64}{kg m^2}$. This method gives all of the rise in the rate to the bottles. Most of the rise comes from the arms, so the method finds $I$ far too small.
:::

::: answer exr:amo-lab-one-bottle
(a) See the solution; (b) 0.148 for two bottles and 0.075 for one; (c) 0.34 and 0.67; (d) \qty{1.8}{kg}.
:::

::: hint exr:amo-lab-one-bottle
For (a), take $k_0(I + B_\text{in})$ away from both sides. For (d), write $B_\text{out} = 2m \times (\qty{0.70}{m})^2$ and $B_\text{in} = 2m \times (\qty{0.20}{m})^2$, and solve for $m$.
:::

::: solution exr:amo-lab-one-bottle
(a) Take $k_0(I + B_\text{in})$ away from both sides of $k_0 I + B_\text{out} = k_\text{b}(I + B_\text{in})$. This gives
$$ (k_\text{b} - k_0)(I + B_\text{in}) = B_\text{out} - k_0 B_\text{in} . $$
Divide both sides by $I + B_\text{in}$.

(b) For two bottles, $k_\text{b} - k_0 = (0.51 - 1.40 \times 0.042)/(3.0 + 0.042) = 0.451/3.04 = 0.148$. One bottle has half the moment of inertia, so $B_\text{out} = \qty{0.255}{kg m^2}$ and $B_\text{in} = \qty{0.021}{kg m^2}$. Then $k_\text{b} - k_0 = 0.226/3.02 = 0.075$, about half as large.

(c) The share is $0.05/0.148 = 0.34$ with two bottles and $0.05/0.075 = 0.67$ with one, about a third and two thirds. One bottle makes the result twice as uncertain.

(d) Put $k_\text{b} - k_0 = 0.50$ into the result of (a):
$$ 2m\left(0.70^2 - 1.40 \times 0.20^2\right) = 0.50\left(3.0 + 2m \times 0.20^2\right) . $$
This gives $0.868\,m = 1.5 + 0.040\,m$, so $0.828\,m = 1.5$ and $m = \qty{1.8}{kg}$. Then $k_\text{b} = 1.90$, and a start at \qty{1.5}{rad/s} gives $1.5 \times 1.90 = \qty{2.85}{rad/s}$ with the arms in. This is close to one turn in \qty{2}{s}, or \qty{3.14}{rad/s}, the top rate in the safety rules. Bottles of \qty{1.8}{kg} are also hard to hold out at arm's length for a whole run.
:::

::: answer exr:amo-mis-skaters
(a) Zero; (b) \qty{90}{kg m^2/s} each, \qty{180}{kg m^2/s} in total; (c) \qty{2.67}{rad/s}; (d) \qty{6.0}{rad/s}; \qty{240}{J} and \qty{540}{J}.
:::

::: solution exr:amo-mis-skaters
(a) The two momenta have the same size and opposite directions, so the total momentum is zero.

(b) Each skater is \qty{0.75}{m} from the axis, and this is the lever arm. By @eq:amo-point, each has $L = \qty{60}{kg} \times \qty{2.0}{m/s} \times \qty{0.75}{m} = \qty{90}{kg m^2/s}$. Both skaters pass the axis in the same sense of turn, so the two values add to \qty{180}{kg m^2/s}. Bodies on straight lines can have angular momentum, even with a total momentum of zero.

(c) No outside torque acts, so $L$ stays \qty{180}{kg m^2/s}. Each skater keeps the speed \qty{2.0}{m/s} at \qty{0.75}{m} from the axis, so $\omega = 2.0/0.75 = \qty{2.67}{rad/s}$. Check: $I = 2 \times \qty{60}{kg} \times (\qty{0.75}{m})^2 = \qty{67.5}{kg m^2}$, and $I\omega = 67.5 \times 2.67 = \qty{180}{kg m^2/s}$.

(d) Now $I = 2 \times \qty{60}{kg} \times (\qty{0.50}{m})^2 = \qty{30}{kg m^2}$, and by @eq:amo-conservation, $\omega = 180/30 = \qty{6.0}{rad/s}$. Before the pull, $K = 2 \times \frac{1}{2} \times \qty{60}{kg} \times (\qty{2.0}{m/s})^2 = \qty{240}{J}$. After it, by @eq:amo-krot, $K_\text{rot} = 180^2/(2 \times 30)\ \unit{J} = \qty{540}{J}$. The arms of the skaters do \qty{300}{J} of work.
:::

::: answer exr:amo-mis-wheel
(a) \qty{1.2}{kg m^2/s}; \qty{-0.013}{N m}; (b) \qty{0.80}{kg m^2/s} and \qty{8.0}{rad/s}; (c) \qty{0.013}{N m}; zero; (d) see the solution.
:::

::: solution exr:amo-mis-wheel
(a) By @eq:amo-l, $L = \qty{0.10}{kg m^2} \times \qty{12}{rad/s} = \qty{1.2}{kg m^2/s}$. By @eq:amo-torque, the friction torque is $\Delta L/\Delta t = -\qty{1.2}{kg m^2/s}/\qty{90}{s} = -\qty{0.0133}{N m}$, about \qty{-0.013}{N m}.

(b) In \qty{30}{s}, friction takes away $\qty{0.0133}{N m} \times \qty{30}{s} = \qty{0.40}{kg m^2/s}$. So $L = \qty{0.80}{kg m^2/s}$, and $\omega = 0.80/0.10 = \qty{8.0}{rad/s}$.

(c) At a steady rate, $L$ does not change, so the net torque is zero. The motor must give $+\qty{0.013}{N m}$ to cancel the friction torque.

(d) The torque of the motor does not keep the wheel turning, because it only cancels the friction torque. With no friction, the wheel needs no torque at all and keeps its spin. A torque changes $L$; it is not needed to keep $L$.
:::
