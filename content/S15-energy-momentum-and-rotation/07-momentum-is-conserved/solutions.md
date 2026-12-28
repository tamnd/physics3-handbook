---
title: Solutions
---

## Check yourself

::: answer chk:mom-ready
1. The ball moves to the left, so its velocity is \qty{-0.80}{m/s}, and $p = \qty{0.50}{kg} \times (\qty{-0.80}{m/s}) = \qty{-0.40}{kg m/s}$.
2. By @eq:imp-theorem, $J = \Delta p = \qty{-1.0}{kg m/s} - \qty{2.0}{kg m/s} = \qty{-3.0}{N s}$.
3. By the third law, B pushes A with \qty{6.0}{N} to the left.
4. $K = \tfrac12 \times \qty{1.5}{kg} \times (\qty{2.0}{m/s})^2 = \qty{3.0}{J}$.
5. The first equation gives $y = 7 - x$. Put this into the second: $2x + 7 - x = 10$, so $x = 3$ and then $y = 4$.
:::

::: answer chk:mom-two-carts
1. The internal forces are the pushes of each cart on the other. The external forces are the weights of the carts, the pushes of the track and the small friction of the track. The weights and the pushes of the track balance.
2. The two changes add to zero, so cart 2 changes its momentum by \qty{0.60}{kg m/s}.
3. $p_\text{total} = \qty{1.0}{kg} \times \qty{0.50}{m/s} + \qty{2.0}{kg} \times (\qty{-0.25}{m/s}) = 0$. After the hit, cart B has $0 - \qty{1.0}{kg} \times (\qty{-0.30}{m/s}) = \qty{0.30}{kg m/s}$, so its velocity is $\qty{0.30}{kg m/s} / \qty{2.0}{kg} = \qty{0.15}{m/s}$, to the right.
4. No. The weight is an external force on the ball, so its momentum grows as it falls. The ball and the Earth together form a closed system.
5. The impulse of friction is $\qty{0.20}{N} \times \qty{0.010}{s} = \qty{0.0020}{N s}$, less than 1 percent of \qty{0.30}{kg m/s}. So we can leave friction out during the hit.
:::

::: answer chk:mom-sticky
1. By @eq:mom-sticky, $v' = \qty{2.0}{kg m/s} / \qty{2.0}{kg} = \qty{1.0}{m/s}$. Then $K = \tfrac12 \times \qty{1.0}{kg} \times (\qty{2.0}{m/s})^2 = \qty{2.0}{J}$ and $K' = \tfrac12 \times \qty{2.0}{kg} \times (\qty{1.0}{m/s})^2 = \qty{1.0}{J}$, so half of the kinetic energy is lost.
2. The total momentum is $\qty{1.0}{kg m/s} - \qty{1.0}{kg m/s} = 0$, so $v' = 0$ and both carts stop. All of the \qty{1.0}{J} is lost. It becomes internal energy of the squashed Velcro or clay, and a little of it leaves as sound.
3. $v' = \qty{0.020}{kg} \times \qty{5.0}{m/s} / \qty{0.50}{kg} = \qty{0.20}{m/s}$. The share that stays is $0.020 / 0.50 = 0.040$, so only 4 percent of the kinetic energy stays.
4. False. The momentum of a closed system is always conserved. It is the kinetic energy that becomes internal energy and sound, and momentum, a vector, cannot turn into heat.
5. The total momentum is $\qty{0.60}{kg m/s} + \qty{0.10}{kg m/s} = \qty{0.70}{kg m/s}$, so $v' = \qty{0.70}{kg m/s} / \qty{2.0}{kg} = \qty{0.35}{m/s}$.
:::

## Problems

::: answer exr:mom-gliders
(a) \qty{0.18}{kg m/s}; (b) \qty{0.60}{m/s}, to the right; (c) \qty{-0.24}{kg m/s} and \qty{0.24}{kg m/s}; (d) \qty{0.081}{J} before and after: the hit keeps all of its kinetic energy.
:::

::: solution exr:mom-gliders
(a) Glider 2 is at rest, so $p_\text{total} = \qty{0.20}{kg} \times \qty{0.90}{m/s} = \qty{0.18}{kg m/s}$.

(b) After the hit, glider 1 has $\qty{0.20}{kg} \times (\qty{-0.30}{m/s}) = \qty{-0.060}{kg m/s}$. By @eq:mom-conservation, glider 2 has $\qty{0.18}{kg m/s} - (\qty{-0.060}{kg m/s}) = \qty{0.24}{kg m/s}$, so $v_2' = \qty{0.24}{kg m/s} / \qty{0.40}{kg} = \qty{0.60}{m/s}$, to the right.

(c) Glider 1 goes from \qty{0.18}{kg m/s} to \qty{-0.060}{kg m/s}, so $\Delta p_1 = \qty{-0.24}{kg m/s}$. Glider 2 goes from 0 to \qty{0.24}{kg m/s}, so $\Delta p_2 = \qty{0.24}{kg m/s}$. The two changes are equal and opposite.

(d) Before the hit, $K = \tfrac12 \times \qty{0.20}{kg} \times (\qty{0.90}{m/s})^2 = \qty{0.081}{J}$. After it, $K' = \tfrac12 \times \qty{0.20}{kg} \times (\qty{0.30}{m/s})^2 + \tfrac12 \times \qty{0.40}{kg} \times (\qty{0.60}{m/s})^2 = \qty{0.009}{J} + \qty{0.072}{J} = \qty{0.081}{J}$. This hit keeps all of its kinetic energy, unlike a sticky one. The air track leaves out nearly all friction.
:::

::: answer exr:mom-ball-earth
(a) \qty{4.9}{kg m/s}, down; (b) \qty{4.9}{kg m/s} up, and about \qty{8.2e-25}{m/s}; (c) the weight is external to the ball but internal to the system of the ball and the Earth.
:::

::: solution exr:mom-ball-earth
(a) The weight is the only force on the ball. Its impulse is $J = m g\,\Delta t = \qty{0.50}{kg} \times \const{g} \times \qty{1.0}{s} = \qty{4.9}{N s}$. The ball starts at rest, so by @eq:imp-theorem its momentum is \qty{4.9}{kg m/s}, down.

(b) The ball pulls the Earth up with a force as large as its weight, for the same time. So the Earth gains \qty{4.9}{kg m/s} upward, or \qty{-4.9}{kg m/s} with down as positive, and the total stays at zero. The Earth gains a speed of $\qty{4.9}{kg m/s} / \qty{5.97e24}{kg} = \qty{8.2e-25}{m/s}$, far too small to notice.

(c) For the ball by itself, the pull of the Earth is an external force, so the momentum of the ball changes. For the ball and the Earth together, the two pulls are internal forces, equal and opposite, so the total momentum stays the same.
:::

::: answer exr:mom-wagons
(a) \qty{1.2}{m/s}; (b) \qty{60}{kJ} before, \qty{36}{kJ} after, \qty{24}{kJ} lost; (c) $m_1/(m_1 + m_2) = 0.60$, the same as $36/60$; (d) the bent and warmed metal of the couplings and buffers, and sound.
:::

::: solution exr:mom-wagons
(a) By @eq:mom-sticky, $v' = \qty{30000}{kg} \times \qty{2.0}{m/s} / \qty{50000}{kg} = \qty{1.2}{m/s}$.

(b) Before the hit, $K = \tfrac12 \times \qty{30000}{kg} \times (\qty{2.0}{m/s})^2 = \qty{60000}{J}$, or \qty{60}{kJ}. After it, $K' = \tfrac12 \times \qty{50000}{kg} \times (\qty{1.2}{m/s})^2 = \qty{36000}{J}$, or \qty{36}{kJ}. The hit takes \qty{24}{kJ}.

(c) The second wagon is at rest, so the share that stays is $m_1/(m_1 + m_2) = 30000/50000 = 0.60$. This agrees with $\qty{36}{kJ} / \qty{60}{kJ} = 0.60$.

(d) The lost kinetic energy warms the metal of the couplings and the buffers as they squash, and a little leaves as the sound of the hit. The answers leave out the friction of the rails over the short time of the hit.
:::

::: answer exr:mom-head-on
(a) \qty{0.18}{kg m/s}; (b) \qty{0.18}{m/s}, to the right; (c) \qty{0.093}{J} before and \qty{0.016}{J} after, so 17 percent stays; (d) the rule holds only when the second cart is at rest before the hit.
:::

::: solution exr:mom-head-on
(a) Cart B moves to the left, so $v_B = \qty{-0.30}{m/s}$. Then $p_\text{total} = \qty{0.60}{kg} \times \qty{0.50}{m/s} + \qty{0.40}{kg} \times (\qty{-0.30}{m/s}) = \qty{0.30}{kg m/s} - \qty{0.12}{kg m/s} = \qty{0.18}{kg m/s}$.

(b) By @eq:mom-sticky, $v' = \qty{0.18}{kg m/s} / \qty{1.0}{kg} = \qty{0.18}{m/s}$. It is positive, so the joined carts move to the right, the way the cart with more momentum moved.

(c) Before the hit, $K = \tfrac12 \times \qty{0.60}{kg} \times (\qty{0.50}{m/s})^2 + \tfrac12 \times \qty{0.40}{kg} \times (\qty{0.30}{m/s})^2 = \qty{0.075}{J} + \qty{0.018}{J} = \qty{0.093}{J}$. After it, $K' = \tfrac12 \times \qty{1.0}{kg} \times (\qty{0.18}{m/s})^2 = \qty{0.0162}{J}$, about \qty{0.016}{J}. The share that stays is $0.0162/0.093 = 0.17$, so the hit takes 83 percent of the kinetic energy.

(d) The rule $K'/K = m_A/(m_A + m_B)$ comes from a case with the second body at rest. Here cart B moves toward cart A, so the momenta partly cancel, and much more of the kinetic energy is lost.
:::

::: answer exr:mom-rear-end
(a) \qty{10.5}{m/s}, or about \qty{38}{km/h}; (b) about \qty{28}{kJ} of \qty{66}{kJ}; (c) \qty{700}{N s}, about 6 percent of \qty{12600}{kg m/s}, so the speed of (a) is up to about 6 percent too low.
:::

::: solution exr:mom-rear-end
(a) After the crash, $p_\text{total}' = \qty{2100}{kg} \times \qty{6.0}{m/s} = \qty{12600}{kg m/s}$. The waiting car was at rest, so by @eq:mom-conservation the first car had $v_1 = \qty{12600}{kg m/s} / \qty{1200}{kg} = \qty{10.5}{m/s}$, which is $10.5 \times 3.6 = \qty{37.8}{km/h}$, about \qty{38}{km/h}.

(b) Before the crash, $K = \tfrac12 \times \qty{1200}{kg} \times (\qty{10.5}{m/s})^2 = \qty{66150}{J}$. After it, $K' = \tfrac12 \times \qty{2100}{kg} \times (\qty{6.0}{m/s})^2 = \qty{37800}{J}$. The crash takes \qty{28350}{J}, about \qty{28}{kJ}, or 43 percent.

(c) The impulse of the road on the braked car is at most $\qty{7.0}{kN} \times \qty{0.10}{s} = \qty{700}{N s}$, about 6 percent of \qty{12600}{kg m/s}. The force points backward, so it takes momentum away during the crash. The first car must then have had up to $\qty{13300}{kg m/s}$ before the crash, which gives \qty{11.1}{m/s}, or about \qty{40}{km/h}. So the speed of (a) is up to about 6 percent too low, which is small next to the uncertainty of the marks on the road.
:::

::: answer exr:mom-k-share
(b) One half, and four fifths; (c) all of it, because $m_2/(m_1 + m_2)$ is nearly 1.
:::

::: hint exr:mom-k-share
Start from @eq:mom-sticky with $v_2 = 0$, and write $K'$ in terms of $K = \tfrac12 m_1 v_1^2$. Then take $K$ away from $K'$.
:::

::: solution exr:mom-k-share
(a) By @eq:mom-sticky with $v_2 = 0$, $v' = m_1 v_1/(m_1 + m_2)$. Then
$$ K' = \tfrac12 (m_1 + m_2)\,v'^2 = \frac{m_1}{m_1 + m_2} \times \tfrac12 m_1 v_1^2 = \frac{m_1}{m_1 + m_2}\,K , $$
so $\Delta K = K' - K = -K\,(m_1 + m_2 - m_1)/(m_1 + m_2) = -K\,m_2/(m_1 + m_2)$.

(b) With $m_2 = m_1$, the hit takes $m_1/(2m_1) = \tfrac12$ of the kinetic energy. With $m_2 = 4m_1$, it takes $4m_1/(5m_1) = \tfrac45$.

(c) The mass of the wall and the Earth is far larger than the mass of the clay, so $m_2/(m_1 + m_2)$ is nearly 1. Nearly all of the kinetic energy of the clay is lost, and it warms the clay and the wall. The Earth takes the momentum of the clay, but with a speed too small to notice.
:::
