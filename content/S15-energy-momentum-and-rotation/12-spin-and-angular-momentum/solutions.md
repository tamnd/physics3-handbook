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

(c) Now the net torque is $-\qty{0.050}{N m}$, and $\Delta L = 0 - \qty{3.0}{kg m^2/s}$. So $\Delta t = \qty{3.0}{kg m^2/s}/\qty{0.050}{N m} = \qty{60}{s}$. The friction torque is a twelfth of the torque of the motor, so the stop takes twelve times as long as the start.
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
