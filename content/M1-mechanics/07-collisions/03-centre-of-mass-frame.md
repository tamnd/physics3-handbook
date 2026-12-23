---
title: The centre-of-mass frame
---

In @ex:elastic-two-carts a cart of \qty{2.0}{kg} at \qty{3.0}{m/s} hits a cart of \qty{1.0}{kg} at rest, and the result is not easy to guess. Now walk along the track at \qty{2.0}{m/s}, as fast as the centre of mass of the two carts. You see the heavy cart come from behind at \qty{1.0}{m/s} and the light one from the front at \qty{2.0}{m/s}. After the collision each cart goes back the way it came, with the speed it came with. For you the collision is simple. This section uses such an observer to solve each collision on a line in a short way. The same observer also tells us how much kinetic energy a collision can turn into other forms. At the end the same idea turns the motion of two bodies into the motion of one.

## The frame of the centre of mass

::: definition def:centre-of-mass-frame (Centre-of-mass frame)
The **centre-of-mass frame** of a system is the frame that moves with the velocity $\mathbf{v}_\mathrm{cm}$ of its centre of mass (@eq:cm-motion). The velocity of a body in this frame is
$$ \mathbf{v}' = \mathbf{v} - \mathbf{v}_\mathrm{cm} . $$ {#eq:cm-frame-velocity}
:::

This is a [[galilean-transformation>]] with the velocity $\mathbf{v}_\mathrm{cm}$. A prime marks a velocity in the centre-of-mass frame. When no external force acts, $\mathbf{v}_\mathrm{cm}$ is constant, so the centre-of-mass frame is an inertial frame, and the laws of motion hold in it. In it the centre of mass is at rest, so the total momentum is zero:
$$ m_1\mathbf{v}_1' + m_2\mathbf{v}_2' = \mathbf{0} . $$
So the two bodies always have equal and opposite momenta in the centre-of-mass frame, before, during and after a collision. @fig:lab-to-cm-frame shows the carts of @ex:elastic-two-carts in both frames.

::: figure fig:lab-to-cm-frame {fig=m1-07-lab-to-cm-frame width=1 interactive=lab-to-cm-frame}
The elastic collision of @ex:elastic-two-carts in two frames. Top, in the lab: the cart of \qty{2.0}{kg} moves at \qty{3.0}{m/s} toward the cart of \qty{1.0}{kg} at rest. After the collision they move at \qty{1.0}{m/s} and \qty{4.0}{m/s}. The centre of mass moves at \qty{2.0}{m/s} all the time. Bottom, in the frame of the centre of mass: before the collision the carts move toward it at \qty{1.0}{m/s} and \qty{2.0}{m/s}. After it they move away at the same speeds. Their momenta are $\pm \qty{2.0}{kg m/s}$.
:::

How large are the momenta? Use the relative velocity $\mathbf{v}_\text{rel} = \mathbf{v}_1 - \mathbf{v}_2$. It is the same in both frames, because the velocity of the frame cancels in the difference.

::: derivation der:cm-momenta (The momenta in the centre-of-mass frame)
With $M = m_1 + m_2$, the velocity of the centre of mass is $\mathbf{v}_\mathrm{cm} = (m_1\mathbf{v}_1 + m_2\mathbf{v}_2)/M$. Then
$$ \mathbf{v}_1' = \mathbf{v}_1 - \mathbf{v}_\mathrm{cm} = \frac{m_2 (\mathbf{v}_1 - \mathbf{v}_2)}{M} , \qquad \mathbf{v}_2' = \mathbf{v}_2 - \mathbf{v}_\mathrm{cm} = -\frac{m_1 (\mathbf{v}_1 - \mathbf{v}_2)}{M} . $$
Multiply by the masses:
$$ \mathbf{p}_1' = \frac{m_1 m_2}{m_1 + m_2}\,\mathbf{v}_\text{rel} , \qquad \mathbf{p}_2' = -\frac{m_1 m_2}{m_1 + m_2}\,\mathbf{v}_\text{rel} . $$ {#eq:cm-momenta}
:::

The combination of the masses in @eq:cm-momenta comes back again and again, so it has a name.

::: definition def:reduced-mass (Reduced mass)
The **reduced mass** of two bodies of masses $m_1$ and $m_2$ is
$$ \mu = \frac{m_1 m_2}{m_1 + m_2} , \qquad \text{or} \qquad \frac{1}{\mu} = \frac{1}{m_1} + \frac{1}{m_2} . $$ {#eq:reduced-mass}
:::

The reduced mass is smaller than each of the two masses. For two equal masses $m$ it is $m/2$. When one mass is much larger, $\mu$ is close to the smaller mass. For a ball of \qty{0.1}{kg} and the Earth, $\mu$ is the mass of the ball to 2 parts in $10^{26}$. In the centre-of-mass frame each body has the momentum $\mu v_\text{rel}$ in size.

## The kinetic energy in two parts

Chapter 6 split the kinetic energy of a system into the part of its centre of mass and the part of the motion relative to it (@eq:k-cm-rel). For two bodies the second part has a short form.

::: derivation der:k-cm-mu (The kinetic energy of two bodies)
By @eq:cm-momenta both bodies have the momentum $\mu v_\text{rel}$ in size in the centre-of-mass frame. With $K = p^2/(2m)$ for each body,
$$ K_\text{rel} = \frac{\mu^2 v_\text{rel}^2}{2m_1} + \frac{\mu^2 v_\text{rel}^2}{2m_2} = \tfrac12 \mu^2 v_\text{rel}^2 \left( \frac{1}{m_1} + \frac{1}{m_2} \right) = \tfrac12 \mu v_\text{rel}^2 . $$
With @eq:k-cm-rel, the kinetic energy of the two bodies in the lab is
$$ K = \tfrac12 M v_\mathrm{cm}^2 + \tfrac12 \mu v_\text{rel}^2 . $$ {#eq:k-cm-mu}
:::

::: lean der:k-cm-mu
Lean checks @eq:k-cm-mu for velocities in a space of any dimension, with $M = m_1 + m_2 \ne 0$, $\mathbf{v}_\mathrm{cm} = (m_1\mathbf{v}_1 + m_2\mathbf{v}_2)/M$, $\mu = m_1m_2/M$ and $v_\text{rel} = \lvert\mathbf{v}_1 - \mathbf{v}_2\rvert$. Each kinetic energy is $\tfrac12 m\lvert\mathbf{v}\rvert^2$, as in @def:kinetic-energy. Lean does not go through the centre-of-mass frame: it writes each square as a dot product and expands it.
:::

For the carts of @ex:elastic-two-carts, $\mu = 2.0 \times 1.0/3.0\,\mathrm{kg} = \qty{0.667}{kg}$ and $v_\text{rel} = \qty{3.0}{m/s}$. So $K_\text{rel} = \tfrac12 \times 0.667 \times 3.0^2\,\mathrm{J} = \qty{3.0}{J}$, and $K_\mathrm{cm} = \tfrac12 \times 3.0 \times 2.0^2\,\mathrm{J} = \qty{6.0}{J}$. The sum is the \qty{9.0}{J} of the example.

## Collisions seen from the centre of mass

In a collision with no external force, $\mathbf{v}_\mathrm{cm}$ does not change, so $K_\mathrm{cm}$ does not change either. Only $K_\text{rel}$ can change. In the centre-of-mass frame each collision on a line is simple, because the two momenta stay equal and opposite. @fig:cm-frame-collision shows the three cases.

- *Elastic.* $K_\text{rel}$ stays the same, so $v_\text{rel}$ keeps its size. Each body leaves with the speed it came with, in the opposite direction: $v_1'$ becomes $-v_1'$ and $v_2'$ becomes $-v_2'$.
- *With the coefficient of restitution $e$.* By @eq:restitution the relative velocity becomes $-e$ times what it was. Each velocity in the centre-of-mass frame becomes $-e$ times what it was.
- *Perfectly inelastic.* Both bodies stop in the centre-of-mass frame. In the lab they move on together with $\mathbf{v}_\mathrm{cm}$.

::: figure fig:cm-frame-collision {fig=m1-07-cm-frame-collision width=1}
The same collision on a line, seen from the centre of mass, for three values of $e$. Before the collision (left) the bodies come together with equal and opposite momenta. After it (right) the momenta are still equal and opposite. For $e = 1$ they have the same size as before; for $e = 0.5$ they have half the size; for $e = 0$ both bodies are at rest. The bars show $K_\text{rel}$, which falls by the factor $e^2$.
:::

The elastic case gives a quick way to solve @eq:elastic-1d. Go to the centre-of-mass frame, reverse each velocity, and go back. With $v_1' = v_{1\mathrm{i}} - v_\mathrm{cm}$,
$$ v_{1\mathrm{f}} = v_\mathrm{cm} - (v_{1\mathrm{i}} - v_\mathrm{cm}) = 2v_\mathrm{cm} - v_{1\mathrm{i}} , \qquad v_{2\mathrm{f}} = 2v_\mathrm{cm} - v_{2\mathrm{i}} . $$ {#eq:elastic-cm}
For the carts of @ex:elastic-two-carts, $v_\mathrm{cm} = \qty{2.0}{m/s}$, so $v_{1\mathrm{f}} = (4.0 - 3.0)\,\mathrm{m/s} = \qty{1.0}{m/s}$ and $v_{2\mathrm{f}} = (4.0 - 0)\,\mathrm{m/s} = \qty{4.0}{m/s}$, as before.

With the coefficient of restitution, $v_\text{rel}$ becomes $e$ times as large in size, and $K_\text{rel}$ becomes $e^2$ times as large. The collision turns the kinetic energy
$$ \Delta K_\text{lost} = (1 - e^2)\,\tfrac12 \mu v_\text{rel}^2 $$ {#eq:energy-loss-e}
into other forms. For the carts of @fig:collision-1d-cases with $e = 0.5$: $\mu = \qty{0.50}{kg}$ and $v_\text{rel} = \qty{2.0}{m/s}$, so $\Delta K_\text{lost} = 0.75 \times \tfrac12 \times 0.50 \times 2.0^2\,\mathrm{J} = \qty{0.75}{J}$. This agrees with the \qty{2.0}{J} and \qty{1.25}{J} of @sec:restitution.

## The energy that a collision can use

The largest loss is at $e = 0$, the sticky collision: it turns all of $K_\text{rel}$ into other forms. The part $K_\mathrm{cm}$ must stay as kinetic energy, because the momentum must stay. So $K_\text{rel} = \tfrac12 \mu v_\text{rel}^2$ is the energy that is available to a collision: to bend metal, to break a bond or to make new particles. For the cars of @ex:sticky-cars, $\mu = 1200 \times 1500/2700\,\mathrm{kg} = \qty{667}{kg}$ and $v_\text{rel} = \qty{15.0}{m/s}$, so $K_\text{rel} = \tfrac12 \times 667 \times 15.0^2\,\mathrm{J} = \qty{75.0}{kJ}$. This is the \qty{75.0}{kJ} of the example, without the step through $v_\mathrm{f}$.

When body 2 is at rest, $v_\text{rel} = v_{1\mathrm{i}}$, and the [available fraction of the kinetic energy]{.idx key="kinetic energy!available in a collision"} is
$$ \frac{K_\text{rel}}{K} = \frac{\mu}{m_1} = \frac{m_2}{m_1 + m_2} , $$
which is @eq:sticky-energy-ratio again. @fig:available-energy shows how it depends on the masses. Physicists who smash particles together meet this limit. To hit a heavy target at rest wastes little energy. But two equal particles, one of them at rest, can use only half of the kinetic energy. Two beams that meet head on, with equal and opposite momenta, are already in the centre-of-mass frame and can use all of it. The particles of a collider move close to the speed of light, and the rule is then stronger (volume R1), but the idea is the same.

::: figure fig:available-energy {fig=m1-07-available-energy width=1}
Body 1 hits body 2 at rest. Its kinetic energy is split into $K_\mathrm{cm}$, which no collision can change, and $K_\text{rel}$, which a collision can turn into other forms. The bars are for the mass ratios $m_2/m_1 = 0.25$, 1 and 4, with the same $K$. The heavier the target, the larger the part that the collision can use: 20, 50 and 80 percent.
:::

::: example ex:head-on-vs-wall (Head on or into a wall?)
Two equal cars, each of mass $m$, drive toward each other at \qty{50}{km/h}, collide head on and stop. Is this like one car that hits a rigid wall at \qty{50}{km/h}, or at \qty{100}{km/h}?

*Estimate.* The relative speed is \qty{100}{km/h}, and that sounds bad. But each car has only its own kinetic energy to lose.

*Solution.* The total momentum is zero, so the lab is the centre-of-mass frame, and after the collision both cars are at rest. With $\mu = m/2$ and $v_\text{rel} = 2v$, where $v = \qty{50}{km/h}$, the collision turns
$$ K_\text{rel} = \tfrac12 \cdot \frac{m}{2} \cdot (2v)^2 = 2 \times \tfrac12 m v^2 $$
into other forms. That is the kinetic energy of each car at \qty{50}{km/h}, twice. Each car stops from \qty{50}{km/h} in a short distance, as it does at a rigid wall. So the [head-on collision]{.idx} is like a hit on a rigid wall at \qty{50}{km/h}, for each car.

*Check.* A car that hits a wall at \qty{100}{km/h} has $\tfrac12 m (2v)^2 = 4 \times \tfrac12 m v^2$ to lose, four times as much. [Crash tests]{.idx key="crash test"} of cars against a rigid barrier at \qty{50}{km/h} model the head-on collision of two equal cars at \qty{50}{km/h} each. @fig:head-on-vs-wall shows the three cases.
:::

::: figure fig:head-on-vs-wall {fig=m1-07-head-on-vs-wall width=1}
(a) Two equal cars at \qty{50}{km/h} each collide head on and stop. (b) One car hits a rigid wall at \qty{50}{km/h}. (c) One car hits a rigid wall at \qty{100}{km/h}. The bars give the kinetic energy that each car must lose, in units of $\tfrac12 mv^2$ at \qty{50}{km/h}: 1, 1 and 4. A wall that does not move acts like the mirror image of the car.
:::

In the head-on collision of two equal cars, the middle plane between them does not move, by symmetry, and no part of either car crosses it. So each car meets something like a rigid wall at the middle plane. This argument is only as good as the symmetry. When the cars differ, the lighter one gets the larger change of velocity, and the softer one bends more.

## Two bodies as one

The Moon pulls on the Earth as hard as the Earth pulls on the Moon, so both of them move. It looks as if you must follow two bodies at once. The reduced mass saves you this work. [Two bodies that pull or push on each other]{.idx key="two-body problem"} with a force that depends only on their separation move like one body of mass $\mu$.

::: derivation der:two-body-reduction (The motion of two bodies as one body)
Two bodies at $\mathbf{r}_1$ and $\mathbf{r}_2$ act on each other and on nothing else. Body 2 pulls on body 1 with the force $\mathbf{F}(\mathbf{r})$, which depends on the separation $\mathbf{r} = \mathbf{r}_1 - \mathbf{r}_2$. By the third law body 1 pulls on body 2 with $-\mathbf{F}$. The second law for each body gives
$$ \ddot{\mathbf{r}}_1 = \frac{\mathbf{F}}{m_1} , \qquad \ddot{\mathbf{r}}_2 = -\frac{\mathbf{F}}{m_2} . $$
Subtract the second equation from the first:
$$ \ddot{\mathbf{r}} = \left( \frac{1}{m_1} + \frac{1}{m_2} \right) \mathbf{F} , \qquad \text{so} \qquad \mu\,\ddot{\mathbf{r}} = \mathbf{F}(\mathbf{r}) . $$ {#eq:two-body}
The separation moves like one body of mass $\mu$ under the force $\mathbf{F}$ of a fixed centre. The centre of mass moves at a constant velocity.
:::

@fig:two-body-reduction shows the two problems side by side. To find how the two bodies move, solve @eq:two-body for $\mathbf{r}(t)$, as for one body. Then put the two bodies back with $\mathbf{r}_1 = \mathbf{R} + (m_2/M)\,\mathbf{r}$ and $\mathbf{r}_2 = \mathbf{R} - (m_1/M)\,\mathbf{r}$, where $\mathbf{R}$ is the position of the centre of mass.

::: figure fig:two-body-reduction {fig=m1-07-two-body-reduction width=1}
(a) Two bodies of masses $m_1$ and $m_2$ pull on each other with equal and opposite forces, and move about their centre of mass. (b) The same motion as one body of mass $\mu$ that moves about a fixed centre, at the separation $\mathbf{r} = \mathbf{r}_1 - \mathbf{r}_2$. The paths of the two bodies in (a) are copies of the path in (b), made smaller by the factors $m_2/M$ and $m_1/M$.
:::

For the two argon atoms of @ex:lennard-jones-frequency, both of mass $m = \qty{6.63e-26}{kg}$, the reduced mass is $m/2 = \qty{3.32e-26}{kg}$. That is the mass that Chapter 6 used for the vibration of the pair. The spring of the bond acts on the separation of the atoms, and the separation moves like a body of mass $m/2$ on that spring.

::: example ex:earth-moon-reduced-mass (The Earth and the Moon as one body)
The ratio of the mass of the Moon to that of the Earth is $m_M/M_E = 0.0123000371$ [@pitjeva2009], and their mean distance is $r = \qty{384400}{km}$ [@williams2024], as in @ex:earth-moon-cm. With $GM_E = \const{GM_E}$ and $G = \const[4]{G}$, the mass of the Earth is $M_E = \qty{5.972e24}{kg}$. Find the reduced mass of the pair. What period of the Moon around the Earth follows from @eq:two-body, for a circular orbit?

*Estimate.* The Moon is about 1 percent of the mass of the Earth, so $\mu$ is about 1 percent less than the mass of the Moon. The period changes by about half of that.

*Solution.* $m_M = 0.0123000371\,M_E = \qty{7.346e22}{kg}$, and
$$ \mu = \frac{m_M}{1 + m_M/M_E} = \qty{7.26e22}{kg} , $$
1.2 percent less than $m_M$. Gravity gives $\mathbf{F} = -G M_E m_M\,\mathbf{r}/r^3$, and @eq:two-body divided by $\mu$ gives $\ddot{\mathbf{r}} = -G(M_E + m_M)\,\mathbf{r}/r^3$. On a circle of radius $r$ the acceleration is $4\pi^2 r/T^2$ toward the centre (@sec:circular-motion), so
$$ T = 2\pi\sqrt{\frac{r^3}{G M_E (1 + m_M/M_E)}} = \qty{2.357e6}{s} . $$

*Check.* The result is \qty{27.28}{d}. The measured period of the Moon relative to the stars is \qty{27.32}{d}. A model that keeps the Earth fixed, with only $GM_E$, gives \qty{27.45}{d}. The motion of the Earth about the centre of mass brings the model to within 0.15 percent of the measurement. The pull of the Sun accounts for most of the rest. Chapter 12 uses the same step for the planets.
:::

::: check chk:centre-of-mass-frame
1. A ball of \qty{3.0}{kg} at \qty{2.0}{m/s} moves toward a ball of \qty{1.0}{kg} at rest. Find $v_\mathrm{cm}$ and the velocities of both balls in the centre-of-mass frame.
2. Find the reduced mass of a proton and an electron. Their masses are $\const[4]{m_p}$ and $\const[4]{m_e}$.
3. Two balls of \qty{2.0}{kg} move toward each other, each at \qty{3.0}{m/s}, and collide with $e = 0.60$. How much kinetic energy does the collision turn into other forms?
4. Use @eq:elastic-cm for an elastic collision of a ball of \qty{1.0}{kg} at \qty{4.0}{m/s} with a ball of \qty{3.0}{kg} at rest.
:::
