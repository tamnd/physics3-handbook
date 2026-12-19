---
title: Solutions
---

## Check yourself

::: answer chk:impulse-momentum
1. $v = J/m = \qty{4.0}{N s}/\qty{0.16}{kg} = \qty{25}{m/s}$.
2. Take $x$ away from the wall. Then $p_1 = (\qty{0.057}{kg})(-\qty{20}{m/s})$ and $p_2 = (\qty{0.057}{kg})(\qty{15}{m/s})$, so $J = p_2 - p_1 = (\qty{0.057}{kg})(\qty{35}{m/s}) = \qty{2.0}{N s}$, away from the wall.
3. The glass reaches the floor with the same speed, so the floor must give it the same impulse to stop it. The carpet gives way and stretches the stopping time, so the average force is smaller and does not break the glass.
:::

::: answer chk:momentum-conservation
1. $(\qty{2.0}{kg})(\qty{3.0}{m/s}) = (\qty{3.0}{kg})\,v$, so $v = \qty{2.0}{m/s}$.
2. Throw something away from the shore, such as a shoe or a glove. Your momentum is then equal and opposite to that of the shoe, so you slide toward the shore. You keep that velocity, because the ice gives no horizontal force.
3. No: the weight of the stone is an external force on it, so its momentum grows. Yes, nearly: the stone and the Earth pull on each other with equal and opposite forces, so their total momentum is constant. Only the small pull of the Sun and the Moon on both changes it.
:::

::: answer chk:centre-of-mass
1. $X = (\qty{4.0}{kg})(\qty{5.0}{m})/5.0\ \mathrm{kg} = \qty{4.0}{m}$.
2. No. A half circle has $\alpha = \pi/2$, so the centre of mass lies on the axis at $R\sin(\pi/2)/(\pi/2) = 2R/\pi \approx 0.64R$ from the centre. That point is in the empty space inside the half circle.
3. No. During the fall only the weight acts on the cat (and a little air drag), and the turn uses internal forces. The centre of mass follows the same parabola, here a straight vertical line, whatever the cat does.
:::

## Exercises

::: answer exr:force-graph
$J = \qty{2.4}{N s}$, $v = \qty{40}{m/s}$, $F_\text{avg} = \qty{300}{N}$.
:::

::: solution exr:force-graph
The impulse is the area under the graph: two triangles of base $\qty{2}{ms}$ and height $\qty{400}{N}$, and a rectangle of $\qty{4}{ms}$ by $\qty{400}{N}$. So $J = 2 \cdot \tfrac12 (\qty{0.002}{s})(\qty{400}{N}) + (\qty{0.004}{s})(\qty{400}{N}) = \qty{0.8}{N s} + \qty{1.6}{N s} = \qty{2.4}{N s}$. The ball starts at rest, so $v = J/m = \qty{2.4}{N s}/\qty{0.060}{kg} = \qty{40}{m/s}$. The average force is $J/\Delta t = \qty{2.4}{N s}/\qty{0.008}{s} = \qty{300}{N}$, lower than the peak of $\qty{400}{N}$, as it must be.
:::

::: answer exr:cannon-recoil
$\qty{1.6}{m/s}$ back along the track.
:::

::: solution exr:cannon-recoil
The track and gravity act on the cannon only vertically, so the horizontal component of the total momentum is conserved. It is zero before the shot. After it, $(\qty{10}{kg})(\qty{150}{m/s})\cos 30^\circ + (\qty{800}{kg})\,v_c = 0$, so $v_c = -\qty{1299}{kg m/s}/\qty{800}{kg} = -\qty{1.6}{m/s}$. The vertical component of the momentum of the ball after the shot is $(\qty{10}{kg})(\qty{150}{m/s})\sin 30^\circ = \qty{750}{kg m/s}$ upward, and the cannon cannot move down into the track. The track pushes up on the cannon with a large normal force during the shot, and the impulse of this external force supplies the vertical momentum.
:::

::: answer exr:three-masses
$\mathbf{R}_\mathrm{cm} = (\qty{1.33}{m}, \qty{1.50}{m})$; yes, it lies inside the triangle.
:::

::: solution exr:three-masses
$M = \qty{6.0}{kg}$. $X = [(\qty{2.0}{kg})(\qty{4.0}{m})]/\qty{6.0}{kg} = \qty{1.33}{m}$ and $Y = [(\qty{3.0}{kg})(\qty{3.0}{m})]/\qty{6.0}{kg} = \qty{1.50}{m}$. The long side of the triangle is the line $x/4 + y/3 = 1$, with $x$ and $y$ in metres. At the centre of mass $1.33/4 + 1.50/3 = 0.83 < 1$, so the point is on the side of the origin, inside the triangle. The centre of mass of particles always lies inside the smallest convex shape that holds them, because it is a weighted average with positive weights.
:::

::: answer exr:ice-push
$\qty{1.0}{m/s}$ in the opposite direction; the centre of mass stays where it was.
:::

::: solution exr:ice-push
The total momentum stays zero: $(\qty{50}{kg})(\qty{1.5}{m/s}) + (\qty{75}{kg})\,v = 0$, so $v = -\qty{1.0}{m/s}$. The centre of mass was at rest, and the system is isolated, so by @der:cm-motion it stays at rest. After $\qty{2}{s}$ the skaters are $\qty{3.0}{m}$ and $\qty{2.0}{m}$ from it, on opposite sides; check that $(\qty{50}{kg})(\qty{3.0}{m}) = (\qty{75}{kg})(\qty{2.0}{m})$.
:::

::: answer exr:punch-impulse
Of the order of $\qty{30}{N s}$ and $\qty{3}{kN}$.
:::

::: solution exr:punch-impulse
The fist and the forearm move fast, the upper arm more slowly, and the body behind them pushes too. Take an effective mass of about $\qty{3}{kg}$ at about $\qty{10}{m/s}$. The bag stops the fist in about $\qty{10}{ms}$. The impulse is then about $(\qty{3}{kg})(\qty{10}{m/s}) = \qty{30}{N s}$, and the average force about $\qty{30}{N s}/\qty{0.01}{s} = \qty{3}{kN}$. Any value of the impulse from $\qty{10}{N s}$ to $\qty{100}{N s}$ is a fair estimate, if the assumptions are stated.
:::

::: answer exr:boat-walk
$\qty{1.33}{m}$, opposite to the walk; the answer does not depend on the speed.
:::

::: solution exr:boat-walk
The person and the boat form an isolated system in the horizontal direction, at rest at the start, so their centre of mass does not move. Let the boat move by $\Delta x$ while the person moves $\qty{4.0}{m}$ along the boat, so the person moves $\qty{4.0}{m} + \Delta x$ relative to the water. The centre of mass stays: $(\qty{70}{kg})(\qty{4.0}{m} + \Delta x) + (\qty{140}{kg})\,\Delta x = 0$. This gives $\Delta x = -(\qty{280}{kg m})/210\ \mathrm{kg} = -\qty{1.33}{m}$. The boat moves $\qty{1.33}{m}$ backward, and the person $\qty{2.67}{m}$ forward relative to the water. Only the positions at the start and the end enter, so the speed of the walk does not matter. With the drag of the water the boat drifts a little after the person stops.
:::

::: answer exr:bullet-block
$\qty{2.0}{m/s}$ and $d = \qty{0.51}{m}$.
:::

::: solution exr:bullet-block
During the hit, the bullet and the block form a system whose horizontal momentum is conserved: $(\qty{0.010}{kg})(\qty{400}{m/s}) = (\qty{2.00}{kg})\,v$, so $v = \qty{2.0}{m/s}$. After the hit, friction slows the block at $a = \mu_k g = 0.40 \times \const{g} = \qty{3.92}{m/s^2}$, so it slides $d = v^2/(2a) = (\qty{2.0}{m/s})^2/(\qty{7.85}{m/s^2}) = \qty{0.51}{m}$. The hit lasts well under a millisecond, and the impulse of friction in that time is tiny next to the $\qty{4.0}{N s}$ that the bullet gives. The slide lasts $v/a = \qty{0.51}{s}$, so there friction takes all the momentum.
:::

::: answer exr:cone-cm
$Y = h/4$ above the base.
:::

::: solution exr:cone-cm
Put the base at $y = 0$ and the tip at $y = h$. The disc at height $y$ has the radius $R(1 - y/h)$ and the volume $\pi R^2 (1 - y/h)^2\,\mathrm{d}y$. With the density $\rho$,
$$ Y = \frac{\int_0^h y\,(1 - y/h)^2\,\mathrm{d}y}{\int_0^h (1 - y/h)^2\,\mathrm{d}y}. $$
Put $u = 1 - y/h$, so $y = h(1 - u)$ and $\mathrm{d}y = -h\,\mathrm{d}u$. The denominator is $h\int_0^1 u^2\,\mathrm{d}u = h/3$. The numerator is $h^2\int_0^1 (1 - u)u^2\,\mathrm{d}u = h^2(1/3 - 1/4) = h^2/12$. So $Y = (h^2/12)/(h/3) = h/4$. The cone has much more mass near its base than a triangle has, so its centre of mass is lower than the $h/3$ of a triangle.
:::

::: answer exr:arc-cm
$Y = r\sin\alpha/\alpha$.
:::

::: solution exr:arc-cm
Measure the angle $\varphi$ from the $y$ axis, so the arc runs from $\varphi = -\alpha$ to $\varphi = \alpha$. A piece of the arc has the length $r\,\mathrm{d}\varphi$, a mass proportional to it, and the height $y = r\cos\varphi$. By symmetry $X = 0$, and
$$ Y = \frac{\int_{-\alpha}^{\alpha} r\cos\varphi\; r\,\mathrm{d}\varphi}{\int_{-\alpha}^{\alpha} r\,\mathrm{d}\varphi} = \frac{2r^2\sin\alpha}{2r\alpha} = \frac{r\sin\alpha}{\alpha}. $$
For $\alpha \to 0$, $\sin\alpha/\alpha \to 1$ and $Y \to r$: a short arc has its centre of mass on itself. For a full circle, $\alpha = \pi$ and $Y = 0$: the centre of mass is at the centre, as symmetry requires.
:::

::: answer exr:l-shape
$(\qty{2.2}{cm}, \qty{2.2}{cm})$; no, it is off the plate.
:::

::: solution exr:l-shape
The upright part is a rectangle of $\qty{2}{cm}$ by $\qty{6}{cm}$, with the area $\qty{12}{cm^2}$ and its centre at $(1, 3)$ in centimetres. The foot is a rectangle of $\qty{4}{cm}$ by $\qty{2}{cm}$, with the area $\qty{8}{cm^2}$ and its centre at $(4, 1)$. The thickness is uniform, so the mass of each part is proportional to its area:
$$ X = \frac{12 \cdot 1 + 8 \cdot 4}{20}\,\mathrm{cm}, \qquad Y = \frac{12 \cdot 3 + 8 \cdot 1}{20}\,\mathrm{cm}, $$
so $X = Y = \qty{2.2}{cm}$. The point $(2.2, 2.2)$ has $x > 2$, so it is not in the upright part, and $y > 2$, so it is not in the foot. The centre of mass lies in the corner outside the plate. You can still balance the plate on a pin there if you glue a light sheet across the corner.
:::

::: answer exr:seat-belt-airbag
The belt takes most of it: about $\qty{875}{N s}$ against about $\qty{170}{N s}$ for the airbag, with average forces of about $\qty{9}{kN}$ and $\qty{3}{kN}$.
:::

::: solution exr:seat-belt-airbag
The driver must lose $(\qty{75}{kg})(\qty{13.9}{m/s}) = \qty{1042}{kg m/s}$ in all. The belt holds the hips and the chest, and with them most of the body. The airbag stops what the belt does not hold: the head, the neck and part of the upper chest. Take $\qty{12}{kg}$ for these parts, and $\qty{63}{kg}$ for the rest. The airbag then takes $(\qty{12}{kg})(\qty{13.9}{m/s}) = \qty{167}{N s}$ and the belt $(\qty{63}{kg})(\qty{13.9}{m/s}) = \qty{875}{N s}$, which is about 84 percent. The belt stops the body in about $\qty{0.10}{s}$, an average force of $\qty{8.8}{kN}$. The airbag stops the head in about $\qty{60}{ms}$, an average force of $\qty{2.8}{kN}$. Other fair choices of the masses change the numbers, but the belt takes most of the impulse for any choice. The airbag protects the head, which is light but easily hurt.
:::

::: answer exr:rain-cart
(a) $\qty{0.33}{m/s}$ and $\qty{0.25}{m/s}$. (b) It stays at $\qty{0.25}{m/s}$. (c) $\qty{5.0}{mN}$.
:::

::: solution exr:rain-cart
(a) The rain brings no horizontal momentum, and the track gives no horizontal force. So the horizontal momentum of the cart and its water stays at $m_0 v_0 = (\qty{2.0}{kg})(\qty{0.50}{m/s}) = \qty{1.0}{kg m/s}$. After $\qty{100}{s}$ the mass is $\qty{3.0}{kg}$, so $v = \qty{0.33}{m/s}$. After $\qty{200}{s}$ it is $\qty{4.0}{kg}$, so $v = \qty{0.25}{m/s}$.

(b) Each drop leaves with the velocity of the cart, so $\mathbf{w} = \mathbf{v}$ in @eq:changing-mass, and $m\,\mathrm{d}v/\mathrm{d}t = 0$. The speed stays at $\qty{0.25}{m/s}$.

(c) With $v$ constant and $w = 0$ along the track, @eq:changing-mass gives $0 = F - v\,\mathrm{d}m/\mathrm{d}t$, as for the conveyor belt. So $F = (\qty{0.010}{kg/s})(\qty{0.50}{m/s}) = \qty{5.0}{mN}$.
:::

::: answer exr:rocket-gravity
(b) $\qty{2.1}{km/s}$. (c) $\qty{3.8}{kg/s}$.
:::

::: solution exr:rocket-gravity
(a) Take up as positive. The external force is the weight, $F_\text{ext} = -m g$. @eq:rocket-motion gives $m\,\mathrm{d}v/\mathrm{d}t = -m g - u\,\mathrm{d}m/\mathrm{d}t$. Divide by $m$ and multiply by $\mathrm{d}t$:
$$ \mathrm{d}v = -u\frac{\mathrm{d}m}{m} - g\,\mathrm{d}t. $$
Integrate over the burn. The first term gives $u\ln(m_0/m_1)$, as in free space, and the second gives $-g t_b$. This is @eq:rocket-gravity.

(b) $\Delta v = (\qty{2.6}{km/s})\ln 4 - (\const{g})(\qty{150}{s}) = \qty{3.60}{km/s} - \qty{1.47}{km/s} = \qty{2.13}{km/s}$.

(c) The rocket lifts off when the thrust is larger than the weight, $u\,\lvert\mathrm{d}m/\mathrm{d}t\rvert > m_0 g$. So the burn rate must pass $m_0 g/u = (\qty{1000}{kg})(\const{g})/(\qty{2600}{m/s}) = \qty{3.8}{kg/s}$.
:::

::: answer exr:two-stages
(a) $\qty{5.06}{km/s}$, $\qty{5.89}{km/s}$ and $\qty{6.28}{km/s}$. (b) A first stage of about $\qty{16.4}{t}$ gives $\qty{6.32}{km/s}$.
:::

::: solution exr:two-stages
(a) One stage burns $\qty{18}{t}$ of fuel, from $\qty{21}{t}$ to $\qty{3}{t}$: $\Delta v = (\qty{2.6}{km/s})\ln 7 = \qty{5.06}{km/s}$. Two stages of $\qty{10}{t}$: the first burns from $\qty{21}{t}$ to $\qty{12}{t}$ and drops $\qty{1}{t}$; the second burns from $\qty{11}{t}$ to $\qty{2}{t}$. Then $\Delta v = (\qty{2.6}{km/s})(\ln 1.75 + \ln 5.5) = \qty{5.89}{km/s}$. The stages of $\qty{15}{t}$ and $\qty{5}{t}$ give $\qty{6.28}{km/s}$, as in @fig:staging.

(b) Let the first stage have the mass $s$ in tonnes. It burns from $21$ to $21 - 0.9 s$ and drops $0.1 s$. The second stage, of mass $20 - s$, burns from $21 - s$ to $21 - s - 0.9(20 - s)$. Add the two terms $u\ln(m_0/m_1)$ and try values of $s$ from 1 to 19 in steps of 0.1. The largest speed, $\qty{6.32}{km/s}$, comes at $s = \qty{16.4}{t}$. The best first stage is much larger than the second, as in real rockets.
:::

::: answer exr:saturn-v-stage
(a) About $\qty{1.1}{km/s}$. (b) About $\qty{2.8}{km/s}$, 7 percent more than at sea level.
:::

::: solution exr:saturn-v-stage
(a) On each part, $\gamma$ is a straight line in $t$, and $\gamma$ falls by $\lvert\Delta\gamma\rvert$ in the time $\Delta t$. Then $\int\sin\gamma\,\mathrm{d}t = (\Delta t/\lvert\Delta\gamma\rvert)(\cos\gamma_\text{end} - \cos\gamma_\text{start})$, with the angles in radians. The first part lasts $\qty{134.9}{s}$ and turns through $\qty{1.170}{rad}$; it gives $\qty{106.16}{s}$. The second lasts $\qty{26.4}{s}$ and turns through $\qty{0.0671}{rad}$; it gives $\qty{9.47}{s}$. The loss is $(\const{g})(\qty{115.6}{s}) = \qty{1.13}{km/s}$, less than the bound $g t = \qty{1.58}{km/s}$.

(b) The measured gain is $\qty{2764.1}{m/s} - \qty{408}{m/s} = \qty{2356}{m/s}$. With the gravity loss, the rocket equation must give $2356 + 1134 = \qty{3490}{m/s}$. The logarithm of the mass ratio is 1.254, so $u = \qty{3490}{m/s}/1.254 = \qty{2.78}{km/s}$. This is 7 percent more than at sea level: in thin air the F-1 gives more thrust for each kilogram of gas, as if it threw its gas faster. The drag, which we left out, would make the needed $u$ a little larger still.
:::

::: answer exr:lab-run-one
(a) $-\qty{0.050}{kg m/s}$ for car A and $+\qty{0.043}{kg m/s}$ for car B; they cancel within one combined uncertainty. (b) About $\qty{4}{N}$. (c) About 52 percent.
:::

::: solution exr:lab-run-one
(a) $\Delta p_A = (\qty{0.152}{kg})(0.32 - 0.65)\ \mathrm{m/s} = -\qty{0.050}{kg m/s}$ and $\Delta p_B = (\qty{0.148}{kg})(0.32 - 0.03)\ \mathrm{m/s} = +\qty{0.043}{kg m/s}$. Their sum, $-\qty{0.007}{kg m/s}$, is the total momentum after minus the total before, $0.096 - 0.103$ in the table of the lab. The uncertainty of that difference is $\sqrt{0.004^2 + 0.006^2} = \qty{0.007}{kg m/s}$. So the two changes are equal and opposite within one combined uncertainty, as the third law says.

(b) The mean force on each car is its change of momentum divided by the time. With the mean of the two sizes, $F \approx (\qty{0.046}{kg m/s})/(\qty{0.012}{s}) = \qty{3.9}{N}$, about $\qty{4}{N}$. That is the weight of $\qty{0.4}{kg}$, more than the weight of both cars together.

(c) Before: $\tfrac12(\qty{0.152}{kg})(\qty{0.65}{m/s})^2 + \tfrac12(\qty{0.148}{kg})(\qty{0.03}{m/s})^2 = \qty{0.0322}{J}$. After: $\tfrac12(\qty{0.300}{kg})(\qty{0.32}{m/s})^2 = \qty{0.0154}{J}$. The cars lose $\qty{0.0168}{J}$, 52 percent of their energy of motion. It goes into the clay, which stays bent, and into heat.
:::

::: answer exr:best-burn-rate
(c) About $\qty{660}{km}$ in this model.
:::

::: hint exr:best-burn-rate
For (a), write the mass as $m = m_0 - b t$ with $b = (m_0 - m_1)/t_b$, and integrate $v(t) = u\ln(m_0/m) - g t$ over the burn. The substitution $m = m_0 - b t$ turns the integral of $\ln(m_0/m)$ into a standard one. For (b), the coast adds $v_1^2/2g$, where $v_1 = u\ln R - g t_b$. Add it to $h_b$: the terms in $t_b^2$ cancel, and the term in $t_b$ has the factor $-u[R\ln R/(R - 1) - 1]$, which is negative for every $R > 1$. With $t_b \to 0$ the height is $(u\ln R)^2/2g$. For the last part, think of the acceleration that the rocket and its crew can stand, of the drag at high speed in thick air, and of $g$ at a height of hundreds of kilometres.
:::

::: answer exr:falling-chain
An instant before the last link lands the scale reads $3 M g$; an instant after, $M g$.
:::

::: hint exr:falling-chain
The links above the pan are in free fall, so after a fall of $x$ they move at $v = \sqrt{2 g x}$. Let $\lambda = M/L$. In a time $\mathrm{d}t$ a length $v\,\mathrm{d}t$ lands and stops, so the pan takes away the momentum $\lambda v\,\mathrm{d}t \cdot v$. This needs the force $\lambda v^2 = 2\lambda g x$, as for the jet of @eq:jet-force. Add the weight $\lambda g x$ of the chain that already lies on the pan.
:::
