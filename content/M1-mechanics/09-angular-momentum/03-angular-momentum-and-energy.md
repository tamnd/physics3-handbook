---
title: Angular momentum and energy
---

The skater of Section 9.2 turns faster when she pulls her arms in, and her angular momentum stays the same. Her kinetic energy does not. It grows by the same factor as her angular velocity. Where does the energy come from? A bullet that hits a door and stays in it gives the opposite case. The angular momentum about the hinge stays the same, but nearly all the kinetic energy is lost. This section puts the angular momentum next to energy and momentum, from Chapters 6 and 5, and shows which of the three each problem keeps.

## Kinetic energy of turning

A rigid body that turns at $\omega$ about a fixed axis has the kinetic energy $K = \tfrac12 I\omega^2$, as Chapter 8 shows. With @eq:l-i-omega, $\omega = L_z/I$, so
$$ K = \tfrac12 I\omega^2 = \frac{L_z^2}{2I} . $$ {#eq:k-rot-l}
This is the turning form of $K = p^2/(2m)$ for a particle. When $L_z$ is fixed and $I$ falls, $K$ grows. The energy does not come from nowhere. The skater does work with her muscles to pull her arms in, because her hands, on their circle, need a force toward the axis to move inward. That force is internal, so it gives no net torque. But it acts along the path of her hands, so it does work. Internal forces cannot change the total angular momentum, but they can change the kinetic energy.

::: example ex:skater-energy (The work of a skater's arms)
Take the skater of @ex:skater-spin: $I_1 = \qty{3.5}{kg m^2}$ at $f_1 = \qty{1.5}{Hz}$, then $I_2 = \qty{1.2}{kg m^2}$. Find her kinetic energy before and after, and the work of her muscles.

*Estimate.* $L$ is fixed and $I$ falls by about 3, so $K$ grows by about 3. $\omega_1 \approx \qty{9}{rad/s}$, so $K_1 \approx \tfrac12\times\qty{3.5}{kg m^2}\times(\qty{9}{rad/s})^2 \approx \qty{140}{J}$, and the work is about $\qty{300}{J}$.

*Solution.* $\omega_1 = 2\pi f_1 = \qty{9.425}{rad/s}$ and $L = I_1\omega_1 = \qty{32.99}{kg m^2/s}$. By @eq:k-rot-l,
$$ K_1 = \frac{L^2}{2I_1} = \frac{(\qty{32.99}{kg m^2/s})^2}{2\times\qty{3.5}{kg m^2}} = \qty{155}{J}, \qquad K_2 = \frac{L^2}{2I_2} = \frac{(\qty{32.99}{kg m^2/s})^2}{2\times\qty{1.2}{kg m^2}} = \qty{453}{J} . $$
Her muscles do the work $W = K_2 - K_1 = \qty{298}{J}$.

*Check.* $K_2/K_1 = 2.92 = I_1/I_2$, as @eq:k-rot-l says. If she pulls in during $\qty{0.5}{s}$, the mean power is $\qty{600}{W}$: a hard but short effort, like a fast run up stairs. When she opens her arms again, the energy goes back into her muscles and turns to heat.
:::

@fig:skater-energy shows $\omega$ and $K$ against $I$ at a fixed $L$. The two curves are $\omega = L/I$ and $K = L^2/(2I)$: both grow as $I$ falls.

::: figure fig:skater-energy {fig=m1-09-skater-energy width=1}
The skater of @ex:skater-energy, with $L = \qty{33.0}{kg m^2/s}$ fixed. (a) Her angular velocity $\omega = L/I$ against her moment of inertia. (b) Her kinetic energy $K = L^2/(2I)$. As she pulls in from $I_1$ to $I_2$, her muscles give the energy $K_2 - K_1 = \qty{298}{J}$, the brace.
:::

## Collisions with a pivot

[A bullet]{.idx key="collision!with a pivot"} of $\qty{10}{g}$ flies at $\qty{400}{m/s}$ into a door, at right angles to it, and stays in the wood. The door turns on its hinges. How fast does it turn? @fig:bullet-rod shows the door from above.

::: figure fig:bullet-rod {fig=m1-09-bullet-rod width=1}
A door seen from above, with the hinge at $O$. (a) A bullet of mass $m$ hits the door at the distance $d$ from the hinge. (b) After the hit the door and the bullet turn together at $\omega$. During the short hit the hinge pushes on the door with a large force $\mathbf{F}_{\text{h}}$. That force goes through $O$, so it gives no torque about $O$, and the angular momentum about $O$ is the same before and after.
:::

During the hit, the bullet and the door push on each other with large forces, but these are internal. The hinge also pushes on the door, and that force is external and large too. So the momentum of the bullet and the door is not conserved. But the hinge force acts at $O$, so its torque about $O$ is zero. Gravity and the other forces are small and the hit is short, so they change $\mathbf{L}$ only a little. The angular momentum about the hinge is the same before and after.

::: example ex:bullet-door (A bullet hits a door)
The bullet of mass $m = \qty{0.010}{kg}$ moves at $v = \qty{400}{m/s}$ and hits the door at $d = \qty{0.80}{m}$ from the hinge. The door has the mass $M = \qty{20}{kg}$ and the width $\ell = \qty{0.90}{m}$. Find $\omega$ after the hit and the fraction of the kinetic energy that remains.

*Estimate.* The door is a thin plate on its edge, so $I \approx \tfrac13 M\ell^2 \approx \qty{5}{kg m^2}$. The angular momentum is $L = mvd \approx \qty{3}{kg m^2/s}$, so $\omega \approx L/I \approx \qty{0.6}{rad/s}$.

*Solution.* The door turns about its edge, so $I_{\text{door}} = \tfrac13 M\ell^2 = \qty{5.40}{kg m^2}$. The bullet in the door adds $md^2 = \qty{0.0064}{kg m^2}$. The angular momentum about the hinge before the hit is $mvd = \qty{3.20}{kg m^2/s}$. After the hit,
$$ \omega = \frac{mvd}{I_{\text{door}} + md^2} = \frac{\qty{3.20}{kg m^2/s}}{\qty{5.406}{kg m^2}} = \qty{0.592}{rad/s} . $$
The kinetic energy is $\tfrac12mv^2 = \qty{800}{J}$ before and $\tfrac12(I_{\text{door}} + md^2)\omega^2 = \qty{0.95}{J}$ after. Only $0.12$ percent of it remains. The rest goes into heat and into the damage to the wood.

*Check.* The momentum is not conserved: it is $mv = \qty{4.0}{kg m/s}$ before. After the hit the centre of mass of the door moves at $\tfrac12\ell\omega = \qty{0.27}{m/s}$, which gives $\qty{5.3}{kg m/s}$. The hinge gave the difference, an impulse of $\qty{1.3}{N s}$.
:::

The hit is a perfectly inelastic collision of the kind of Chapter 7, with the hinge in the place of a free body. The angular momentum about the hinge plays the part that the momentum played there. For a door that is free, on ice, both the momentum and the angular momentum about the centre of mass would be conserved; @exr:rod-hit-end uses both.

## Two bodies that push on each other

A heavy [turntable]{.idx} can turn on a vertical axis with little friction. A person stands on its edge, and at first both are at rest. The person starts to walk along the edge. As @fig:turntable-walker shows, the turntable turns the other way. Person and table push on each other through the friction of the shoes, and these forces are internal. The axle gives no torque about the axis. So the total $L_z$ stays at zero: the angular momentum of the walker in one sense is equal and opposite to that of the table.

::: figure fig:turntable-walker {fig=m1-09-turntable-walker width=1}
A person walks counterclockwise along the edge of a turntable that is at first at rest. (a) The turntable turns clockwise, so the total angular momentum stays zero. (b) The angle turned by the walker and by the table against time, relative to the ground: their angular momenta are equal and opposite at every instant. After one lap relative to the table, the walker has gone only two thirds of a lap relative to the ground.
:::

::: example ex:turntable-walker (A walker on a turntable)
The turntable is a uniform disc of mass $M = \qty{200}{kg}$ and radius $R = \qty{1.5}{m}$. A person of mass $m = \qty{50}{kg}$ walks along its edge at $u = \qty{1.0}{m/s}$ relative to the table. Find the angular velocity of the table and the speed of the person relative to the ground.

*Estimate.* The disc has $I = \tfrac12 MR^2 = \qty{225}{kg m^2}$, twice $mR^2 \approx \qty{110}{kg m^2}$ of the walker. So the table takes about one third of the motion: $\omega \approx -\tfrac13 u/R \approx -\qty{0.2}{rad/s}$.

*Solution.* Let the table turn at $\omega$ (positive counterclockwise). The speed of the person relative to the ground is $u + \omega R$. The total angular momentum about the axis is zero:
$$ mR(u + \omega R) + I\omega = 0, \qquad \omega = -\frac{mRu}{I + mR^2} = -\frac{\qty{75}{kg m^2/s}}{\qty{337.5}{kg m^2}} = -\qty{0.222}{rad/s} . $$
The speed of the person relative to the ground is $u + \omega R = \qty{1.0}{m/s} - \qty{0.333}{m/s} = \qty{0.67}{m/s}$.

*Check.* The angular momenta are $mR(u + \omega R) = \qty{50}{kg m^2/s}$ for the person and $I\omega = -\qty{50}{kg m^2/s}$ for the table: their sum is zero. The ratio $0.67/1.0 = 2/3$ is the fraction of a lap of @fig:turntable-walker.
:::

When the person stops walking, the table stops too: the total is still zero. So the table has turned by a fixed angle, and so has the person, with no torque from outside. A body can change the direction in which it faces with zero angular momentum, if its parts move in turn. A cat that falls from its back uses this to land on its feet.

## Which quantities are conserved

The three conservation laws of this volume have three conditions. The momentum is conserved when the net external force is zero (Chapter 5). The angular momentum about a point is conserved when the net external torque about that point is zero. The mechanical energy is conserved when the forces that do work are conservative (Chapter 6). The table shows the cases of this section.

| Case | Momentum | Angular momentum | Mechanical energy |
| --- | --- | --- | --- |
| Skater pulls her arms in | conserved | conserved | grows: the muscles do work |
| Bullet into a door on hinges | not conserved: the hinge pushes | conserved about the hinge | almost all lost |
| Bullet into a free rod on ice | conserved | conserved about the centre of mass | partly lost |
| Walker on a turntable | not conserved: the axle pushes | conserved about the axis | grows: the walker does work |
| Comet on its orbit | not conserved: the Sun pulls | conserved about the Sun | conserved |

The momentum and the angular momentum are vectors, and each can be conserved in one direction and not in another. Energy is a single number. Internal forces cancel in pairs in the momentum and the angular momentum, but they can still do work and change the energy. When you set up a problem, ask the three questions in turn.

::: check chk:l-and-energy
1. A wheel with $I = \qty{0.50}{kg m^2}$ turns at $\qty{10}{rad/s}$. Find $L$ and $K$.
2. A second wheel, at rest, with the same $I$ on the same axle, drops onto the first and the two stick together. Find $\omega$ after, and the fraction of $K$ that remains.
3. In @ex:bullet-door, the bullet hits the door at $\qty{0.30}{m}$ from the hinge in place of $\qty{0.80}{m}$. Does the door turn faster or slower?
4. When the skater opens her arms again, does she do positive or negative work? Where does the energy go?
:::
