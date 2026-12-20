---
title: Solutions
---

## Check yourself

::: answer chk:ready-angular-momentum
1. $\mathbf{a}\times\mathbf{b} = (0\times0 - 0\times3,\ 0\times1 - 2\times0,\ 2\times3 - 0\times1) = (0, 0, 6)$. The area of the parallelogram is the length of the cross product, 6.
2. $\dfrac{\mathrm{d}}{\mathrm{d}t}(\mathbf{a}\times\mathbf{b}) = \dot{\mathbf{a}}\times\mathbf{b} + \mathbf{a}\times\dot{\mathbf{b}}$. The order matters: $\mathbf{b}\times\mathbf{a} = -\mathbf{a}\times\mathbf{b}$, so each factor must stay in its place.
3. $\tau = rF = 0.80 \times 20\ \mathrm{N\,m} = \qty{16}{N m}$.
4. $I = \tfrac12 MR^2 = \tfrac12 \times 2.0 \times 0.30^2\ \mathrm{kg\,m^2} = \qty{0.090}{kg m^2}$.
5. The total momentum stays zero, so $60v = 2.0 \times 5.0$, and $v = \qty{0.17}{m/s}$.
:::

::: answer chk:l-particle
1. $\mathbf{L} = \mathbf{r}\times m\mathbf{v} = (x, 2.0, 0)\times(0.60, 0, 0) = (0, 0, -1.2)\ \mathrm{kg\,m^2/s}$, the same for each $x$: the ball goes clockwise about the origin. About the point $(0, 2.0\ \mathrm{m}, 0)$, $\mathbf{r}$ is parallel to $\mathbf{v}$, so $\mathbf{L} = \mathbf{0}$.
2. About the centre, $\mathbf{r}$ is at right angles to $\mathbf{v}$, so $L = mrv$. About a point on the circle, the particle at the opposite end of the diameter is at the distance $2r$, at right angles to $\mathbf{v}$, so $L = 2mrv$.
3. The string pulls toward the nail, so the angular momentum about the nail is constant: $mrv$ stays the same. Half the radius gives twice the speed.
4. $\qty{1}{J s} = \qty{1}{N m s} = 1\ (\mathrm{kg\,m/s^2})\,\mathrm{m\,s} = \qty{1}{kg m^2/s}$.
:::

::: answer chk:conservation-of-l
1. $I$ falls as $r^2$, by a factor of 4, so $\omega$ grows by a factor of 4.
2. $I\omega$ is constant and $I \propto R^2$, so the period goes as $R^2$: $T = \qty{25}{d}\times(\qty{10}{km}/\const[2]{R_sun})^2 = \qty{4.4e-4}{s}$. The neutron star turns more than 2000 times each second.
3. The two forces of each pair must also lie on the line that joins the two particles. Then they have the same lever arm about any point, and their torques cancel.
4. The spin part, $\mathbf{L}_{\text{cm}}$. Gravity acts as if at the centre of mass and gives no torque about it. The orbital part changes, because gravity gives a torque about the hand.
:::

::: answer chk:l-and-energy
1. $L = I\omega = 0.50 \times 10\ \mathrm{kg\,m^2/s} = \qty{5.0}{kg m^2/s}$ and $K = \tfrac12 I\omega^2 = \qty{25}{J}$.
2. $L$ stays $\qty{5.0}{kg m^2/s}$ and $I$ doubles, so $\omega = \qty{5.0}{rad/s}$. $K = L^2/(2I)$ halves: half of it remains, $\qty{12.5}{J}$.
3. Slower. The angular momentum $mvd$ is $\qty{1.2}{kg m^2/s}$ in place of $3.2$, and the moment of inertia is almost the same, so $\omega = \qty{0.22}{rad/s}$.
4. Negative work. Her arms move out while they pull in toward her body. $K$ falls, and the energy goes back into her muscles, which turn it into heat.
:::

## Problems

::: answer exr:l-two-points
(a) $\qty{5.5}{kg m^2/s}$, counterclockwise. (b) $\qty{4.0}{kg m^2/s}$. (c) The points of the line of motion, $x + 2y = \qty{11}{m}$.
:::

::: solution exr:l-two-points
In the plane, $L_z = m(xv_y - yv_x)$.

(a) $L_z = 0.50\times(3.0\times1.0 - 4.0\times(-2.0))\ \mathrm{kg\,m^2/s} = \qty{5.5}{kg m^2/s}$. It is positive, so the ball goes counterclockwise about $O$.

(b) Relative to $A$ the ball is at $(2.0, 3.0)\ \mathrm{m}$, so $L_z = 0.50\times(2.0\times1.0 - 3.0\times(-2.0))\ \mathrm{kg\,m^2/s} = \qty{4.0}{kg m^2/s}$. The angular momentum depends on the point.

(c) $\mathbf{L}$ is zero when $\mathbf{r}$ is parallel to $\mathbf{v}$, so at the points of the line of motion, $(3.0 - 2.0s,\ 4.0 + 1.0s)\ \mathrm{m}$ for each number $s$. On this line $x + 2y = \qty{11}{m}$. The lever arm about these points is zero.
:::

::: answer exr:puck-hole
(b) $\qty{8.0}{m/s}$; $\qty{0.40}{J}$ before and $\qty{6.4}{J}$ after. (c) Both are $\qty{6.0}{J}$. (d) $\qty{1.3e2}{N}$.
:::

::: solution exr:puck-hole
(a) The table is smooth, and the weight and the normal force cancel. The only other force is the tension, which points at the hole. Its torque about the hole is zero, so $L = mrv$ about the hole is constant.

(b) $v_2 = r_1v_1/r_2 = 0.40\times2.0/0.10\ \mathrm{m/s} = \qty{8.0}{m/s}$. $K_1 = \tfrac12\times0.20\times2.0^2\ \mathrm{J} = \qty{0.40}{J}$ and $K_2 = \tfrac12\times0.20\times8.0^2\ \mathrm{J} = \qty{6.4}{J}$.

(c) At the radius $r$, $v = L/(mr)$, so $F_T = mv^2/r = L^2/(mr^3)$. The puck moves inward, along the tension, so the tension does the positive work
$$ W = \int_{r_2}^{r_1} \frac{L^2}{mr^3}\,\mathrm{d}r = \frac{L^2}{2m}\left(\frac{1}{r_2^2} - \frac{1}{r_1^2}\right) . $$
With $L = 0.20\times0.40\times2.0\ \mathrm{kg\,m^2/s} = \qty{0.16}{kg m^2/s}$, $W = (0.16^2/0.40)\times(100 - 6.25)\ \mathrm{J} = \qty{6.0}{J}$, which is $K_2 - K_1$. Your hand gives this energy.

(d) $F_T = 0.20\times8.0^2/0.10\ \mathrm{N} = \qty{128}{N}$, about $\qty{1.3e2}{N}$: 64 times the $\qty{2.0}{N}$ at the start.
:::

::: answer exr:hurricane-l
(a) About $\qty{2e15}{kg}$ and $\qty{6e21}{kg m^2/s}$. (b) About $\qty{1e-7}{s}$, too small to measure.
:::

::: solution exr:hurricane-l
(a) $M = \rho\pi R^2h \approx 1\times\pi\times(2.5\times10^{5})^2\times10^{4}\ \mathrm{kg} \approx \qty{2e15}{kg}$. A uniform disc that turns as a rigid body has $L = \tfrac12 MR^2\omega = \tfrac12 MRv \approx \tfrac12\times2\times10^{15}\times2.5\times10^{5}\times25\ \mathrm{kg\,m^2/s} \approx \qty{6e21}{kg m^2/s}$.

(b) The spin of the Earth has $\qty{5.9e33}{kg m^2/s}$, so the storm takes about $1\times10^{-12}$ of it. The moment of inertia of the solid Earth stays the same, so $\omega$ falls by the same fraction, and the day becomes longer by $10^{-12}\times86\,164\ \mathrm{s} \approx \qty{1e-7}{s}$. The length of a single day is measured with an uncertainty of about $\qty{4e-5}{s}$ (@lab:length-of-day), several hundred times larger. The whole atmosphere is another matter: the changes of its winds change the day by up to about a millisecond in the course of a year.
:::

::: answer exr:disc-drop
(a) $56\ \mathrm{rev/min}$ ($55.6$). (b) $7.4$ percent.
:::

::: solution exr:disc-drop
(a) The wheel has $I = \tfrac12\times8.0\times0.25^2\ \mathrm{kg\,m^2} = \qty{0.25}{kg m^2}$. The clay falls straight down, so before it lands its angular momentum about the vertical axis is zero. After, $I' = 0.25 + 2.0\times0.10^2 = \qty{0.27}{kg m^2}$. $I\omega$ is constant, so the rate becomes $60\times0.25/0.27\ \mathrm{rev/min} = 56\ \mathrm{rev/min}$.

(b) $K = L^2/(2I)$ with the same $L$, so $K'/K = I/I' = 0.926$. The lost fraction is $1 - 0.926 = 0.074$, or $7.4$ percent. The clay slides on the wheel before it sticks, and friction turns this energy into heat. The kinetic energy of the fall goes too, but that is a separate loss.
:::

::: answer exr:merry-go-round-child
(a) $\qty{0.57}{rad/s}$. (b) $\qty{171}{J}$, from $\qty{240}{J}$ to $\qty{69}{J}$. (c) $\qty{0.78}{rad/s}$; the child does $\qty{25}{J}$.
:::

::: solution exr:merry-go-round-child
(a) Take the angular momentum about the axis. The bearing is smooth and the forces at the axle pass through it, so $L$ is constant. Before the jump, $L = mvR = 30\times4.0\times2.0\ \mathrm{kg\,m^2/s} = \qty{240}{kg m^2/s}$. After, $I = \tfrac12\times150\times2.0^2 + 30\times2.0^2 = 300 + 120 = \qty{420}{kg m^2}$, so $\omega = 240/420\ \mathrm{rad/s} = \qty{0.57}{rad/s}$.

(b) $K = \tfrac12\times30\times4.0^2\ \mathrm{J} = \qty{240}{J}$ before and $L^2/(2I) = 240^2/840\ \mathrm{J} = \qty{69}{J}$ after. The landing is a perfectly inelastic collision: $\qty{171}{J}$ goes into heat and into the legs of the child.

(c) $I = 300 + 30\times0.50^2 = \qty{307.5}{kg m^2}$, so $\omega = 240/307.5\ \mathrm{rad/s} = \qty{0.78}{rad/s}$, and $K = 240^2/615\ \mathrm{J} = \qty{93.7}{J}$. The child does the work $93.7 - 68.6 = \qty{25}{J}$. To move on a smaller circle she must pull herself toward the axis, and she moves in the direction of that pull, so her work is positive.
:::

::: answer exr:rod-hit-end
(a) $\qty{0.45}{m/s}$ ($0.455$), in the direction of the puck. (b) $\qty{2.1}{rad/s}$ ($2.14$). (c) $71$ percent.
:::

::: solution exr:rod-hit-end
(a) No horizontal external force acts, so the momentum is conserved: $V = mv/(M + m) = 0.10\times5.0/1.10\ \mathrm{m/s} = \qty{0.455}{m/s}$.

(b) The centre of mass of the rod and the puck is at $x_{\text{cm}} = 0.10\times0.50/1.10\ \mathrm{m} = \qty{0.0455}{m}$ from the centre of the rod, toward the end that is hit. Before the hit, the puck passes at $0.50 - 0.0455 = \qty{0.4545}{m}$ from this point, so the angular momentum about it is $0.10\times5.0\times0.4545\ \mathrm{kg\,m^2/s} = \qty{0.227}{kg m^2/s}$. No external torque acts, so this is the spin angular momentum after the hit. The moment of inertia about the centre of mass is
$$ I_{\text{cm}} = \tfrac{1}{12}\times1.0\times1.0^2 + 1.0\times0.0455^2 + 0.10\times0.4545^2 = \qty{0.106}{kg m^2} , $$
by the parallel-axis theorem for the rod. So $\omega = 0.227/0.106\ \mathrm{rad/s} = \qty{2.14}{rad/s}$.

(c) Before, $K = \tfrac12\times0.10\times5.0^2\ \mathrm{J} = \qty{1.25}{J}$. After, $K = \tfrac12\times1.10\times0.455^2 + \tfrac12\times0.106\times2.14^2 = 0.114 + 0.243 = \qty{0.357}{J}$. The fraction lost is $1 - 0.357/1.25 = 0.71$.
:::

::: answer exr:helicopter-tail
(a) $\qty{2.0e4}{N m}$. (b) It turns the other way from the rotor. (c) $\qty{2.7}{kN}$.
:::

::: solution exr:helicopter-tail
(a) The power is $P = \tau\omega$, so $\tau = P/\omega = 600\,000/30\ \mathrm{N\,m} = \qty{2.0e4}{N m}$. In steady flight the drag of the air on the blades gives an equal torque the other way, and $\omega$ is constant.

(b) The engine pushes on the rotor and, by the third law, on the body with the opposite torque. The air gives almost no torque on the body about the vertical axis, so the body would turn the other way from the rotor. The total angular momentum of the rotor and the body about the vertical axis would stay zero.

(c) The tail rotor must give a torque of $\qty{2.0e4}{N m}$ about the axis of the main rotor: $F = \tau/d = 2.0\times10^{4}/7.5\ \mathrm{N} = \qty{2.7}{kN}$. The pilot changes this force with the pedals to turn the helicopter to the left or to the right.
:::

::: answer exr:cm-torque-derivation
$\mathrm{d}\mathbf{L}_{\text{cm}}/\mathrm{d}t = \sum_i \mathbf{r}_i'\times\mathbf{F}_i^{\text{ext}}$, the external torque about the centre of mass.
:::

::: hint exr:cm-torque-derivation
Differentiate the orbital part: $\mathrm{d}(\mathbf{R}_\mathrm{cm}\times M\mathbf{v}_\mathrm{cm})/\mathrm{d}t = \mathbf{v}_\mathrm{cm}\times M\mathbf{v}_\mathrm{cm} + \mathbf{R}_\mathrm{cm}\times M\dot{\mathbf{v}}_\mathrm{cm} = \mathbf{R}_\mathrm{cm}\times\mathbf{F}^{\text{ext}}$. Split the external torque about $O$ with $\mathbf{r}_i = \mathbf{R}_\mathrm{cm} + \mathbf{r}_i'$: $\sum_i \mathbf{r}_i\times\mathbf{F}_i^{\text{ext}} = \mathbf{R}_\mathrm{cm}\times\mathbf{F}^{\text{ext}} + \sum_i \mathbf{r}_i'\times\mathbf{F}_i^{\text{ext}}$. Subtract the first equation from @eq:torque-angular-momentum-system. Only the positions and the velocities relative to the centre of mass remain, and the point $O$ and the acceleration of the centre of mass have dropped out.
:::

::: answer exr:top-precession
(a) $\Omega = \qty{2.34}{rad/s}$; one turn takes $\qty{2.7}{s}$. (b) Yes: $\Omega/\omega = 0.015$. (c) Nothing. (d) It becomes faster.
:::

::: solution exr:top-precession
(a) The spin is $\omega = 2\pi f = \qty{157}{rad/s}$, so $L = I\omega = \qty{0.0251}{kg m^2/s}$. The torque of the weight about the tip is $Mgd\sin\theta$, and the part of $\mathbf{L}$ that turns is $L\sin\theta$. So, as in @sec:precession,
$$ \Omega = \frac{Mgd}{I\omega} = \frac{0.20\times9.81\times0.030}{1.6\times10^{-4}\times157}\ \mathrm{rad/s} = \qty{2.34}{rad/s} , $$
and one turn of the axis takes $2\pi/\Omega = \qty{2.7}{s}$.

(b) $\Omega/\omega = 2.34/157 = 0.015$, much less than 1, so the formula holds.

(c) Nothing. The factor $\sin\theta$ is in the torque and in the turning part of $\mathbf{L}$, so it cancels.

(d) $\Omega$ is proportional to $1/\omega$, so the precession becomes faster as the spin falls. When $\Omega$ is no longer small next to $\omega$, the top wobbles and falls.
:::

::: answer exr:gyro-hands
(a) $\qty{5.7}{N m}$, level and pointing back toward you. (b) $\qty{19}{N}$; the right hand pushes up and the left hand pushes down. (c) The right hand pushes up with $\qty{29}{N}$ and the left hand pulls down with $\qty{9.0}{N}$. (d) The forces change places.
:::

::: solution exr:gyro-hands
(a) The axle turns about the vertical, so $\mathbf{L}$ turns too. Its tip moves on a circle of radius $L$ at the rate $\Omega$, so $|\mathrm{d}\mathbf{L}/\mathrm{d}t| = \Omega L = 0.50\times11.3\ \mathrm{N\,m} = \qty{5.7}{N m}$. Your turn to the left is counterclockwise, seen from above, so the tip of $\mathbf{L}$ moves from your left toward your back. By the angular momentum theorem, your hands must give this torque, level and pointing back toward you.

(b) Two vertical forces $F$ and $-F$ at the two ends of the axle give the torque $F\times\qty{0.30}{m}$, level and along the line at right angles to the axle. So $F = \qty{5.65}{N m}/\qty{0.30}{m} = \qty{19}{N}$. Take $x$ to your right, $y$ forward and $z$ up. An upward force at your right hand, at $x = \qty{0.15}{m}$, gives a torque along $\hat{\mathbf{x}}\times\hat{\mathbf{z}} = -\hat{\mathbf{y}}$, toward you. So the right hand pushes up and the left hand pushes down.

(c) Each hand also carries half the weight, $\tfrac12\times2.0\times9.81\ \mathrm{N} = \qty{9.8}{N}$. The right hand pushes up with $9.8 + 18.8 = \qty{29}{N}$. The left hand gives $9.8 - 18.8 = \qty{-9.0}{N}$: it must pull down with $\qty{9.0}{N}$.

(d) The tip of $\mathbf{L}$ now moves forward, so the torque points away from you. The left hand must push up harder and the right hand must pull down. The wheel seems to twist in your hands, in a direction that you do not expect.
:::

::: answer exr:turntable-wheel
(a) $\qty{1.6}{rad/s}$, counterclockwise seen from above, the way the wheel first spun. (b) $\qty{3.8}{J}$, from the work of your arms. (c) $\qty{0.80}{rad/s}$. (d) The push of the wheel on your hands.
:::

::: solution exr:turntable-wheel
(a) The bearing of the stool gives no torque about its vertical axis, so the vertical part of the total angular momentum is constant. Take up as positive. At the start it is $I_\mathrm{w}\omega = 0.12\times20\ \mathrm{kg\,m^2/s} = \qty{2.4}{kg m^2/s}$. At the end the wheel has $-I_\mathrm{w}\omega$, and you, the stool and the wheel turn at $\Omega$:
$$ I\Omega - I_\mathrm{w}\omega = I_\mathrm{w}\omega , \qquad \Omega = \frac{2I_\mathrm{w}\omega}{I} = \frac{2\times2.4}{3.0}\ \mathrm{rad/s} = \qty{1.6}{rad/s} . $$
$\Omega$ is positive: you turn counterclockwise, seen from above, the way the wheel first spun.

(b) $K = \tfrac12 I\Omega^2 = \tfrac12\times3.0\times1.6^2\ \mathrm{J} = \qty{3.8}{J}$. The spin energy of the wheel is the same as at the start, so your arms did this work. While you turn the axle, the wheel pushes back on your hands, as in @exr:gyro-hands, and your arms move against this push.

(c) With the axle level, the spin of the wheel has no vertical part, so $I\Omega = I_\mathrm{w}\omega$ and $\Omega = 2.4/3.0\ \mathrm{rad/s} = \qty{0.80}{rad/s}$.

(d) To turn $\mathbf{L}$ of the wheel, your hands give it a torque. By the third law the wheel gives an opposite torque to your hands. That torque has a vertical part, and it turns you and the stool. For the whole system of you, the stool and the wheel these forces are internal, so the total angular momentum stays the same.
:::

::: answer exr:dumbbell-bearings
(a) $\qty{0.20}{kg m^2/s}$ along the shaft and $\qty{0.35}{kg m^2/s}$ at right angles to it. (b) $\qty{6.9}{N m}$. (c) $\qty{14}{N}$, in opposite directions, about 1.4 times the weight of the balls. (d) Zero at $\alpha = 0$ and $\alpha = \qty{90}{°}$, largest at $\alpha = \qty{45}{°}$. The torque is the same at $\alpha$ and at $\qty{90}{°} - \alpha$.
:::

::: hint exr:dumbbell-bearings
Write $\mathbf{L}$ of one ball as $m\,\mathbf{r}\times(\boldsymbol{\omega}\times\mathbf{r})$ and split it into a part along the shaft and a part at right angles to it. The second part is fixed to the rod and turns with it, so its tip moves on a circle at the rate $\omega$. The bearings must give the torque $\omega L_\perp$ with two opposite forces $2b$ apart.
:::

::: solution exr:dumbbell-bearings
(a) Take $z$ along the shaft, and the rod in the $xz$ plane at this moment. One ball is at $\mathbf{r} = a(\sin\alpha, 0, \cos\alpha)$ and moves with $\mathbf{v} = \boldsymbol{\omega}\times\mathbf{r} = a\omega\sin\alpha\,\hat{\mathbf{y}}$. Then
$$ m\,\mathbf{r}\times\mathbf{v} = ma^2\omega\sin\alpha\,(-\cos\alpha, 0, \sin\alpha) . $$
The other ball is at $-\mathbf{r}$ with $-\mathbf{v}$ and gives the same vector. So $L_z = 2ma^2\omega\sin^2\alpha = 2\times0.50\times0.20^2\times20\times0.25\ \mathrm{kg\,m^2/s} = \qty{0.20}{kg m^2/s}$. The part at right angles to the shaft is $L_\perp = 2ma^2\omega\sin\alpha\cos\alpha = \qty{0.35}{kg m^2/s}$, in the plane of the rod and the shaft. $\mathbf{L}$ is not along $\boldsymbol{\omega}$, as in @sec:l-not-parallel-to-omega.

(b) The rod turns about $z$, and $\mathbf{L}$ is fixed to the rod, so its perpendicular part turns at $\omega$. Its tip moves on a circle of radius $L_\perp$, so
$$ \tau = \omega L_\perp = 2ma^2\omega^2\sin\alpha\cos\alpha = 20\times0.346\ \mathrm{N\,m} = \qty{6.9}{N m} . $$
The torque is at right angles to the shaft and to the plane of the rod, and it turns with the rod.

(c) The two bearings give equal and opposite forces $F$ at the distance $2b$ apart, so $F = \tau/(2b) = 6.93/0.50\ \mathrm{N} = \qty{14}{N}$. The shaft pushes on each bearing with the opposite force, which turns with the rod and shakes the bearing at the rate of the shaft. The weight of the balls is $2\times0.50\times9.81\ \mathrm{N} = \qty{9.8}{N}$, so the force is about 1.4 times the weight, and it grows as $\omega^2$.

(d) The torque is proportional to $\sin\alpha\cos\alpha = \tfrac12\sin2\alpha$. This is zero at $\alpha = 0$ and at $\alpha = \qty{90}{°}$, where $L_\perp = 0$. It is largest at $\alpha = \qty{45}{°}$, where $\tau = ma^2\omega^2 = \qty{8.0}{N m}$. It has the same value at $\alpha$ and at $\qty{90}{°} - \alpha$, so the dumbbell of @ex:tilted-dumbbell at $\qty{60}{°}$ needs the same torque, $\qty{6.93}{N m}$, as this one at $\qty{30}{°}$. A wheel whose mass is balanced about the axle, so that it stays where you put it at rest, can still have $\mathbf{L}$ not parallel to $\boldsymbol{\omega}$. Then the axle needs a turning torque at each turn, and the wheel shakes at speed. A dynamic balance adds small masses so that $\mathbf{L}$ lies along the axle.
:::

::: answer exr:bicycle-upright
(a) $\qty{2.0}{kg m^2/s}$. (b) $\qty{68}{N m}$; $\qty{17}{rad/s}$, which is not plausible. (c) $\qty{2.0}{N m}$, about 3 percent of (b). (d) $\qty{29}{m}$ and $\qty{2.0}{°}$. (e) A small part: they help the front wheel steer into the lean.
:::

::: solution exr:bicycle-upright
(a) The rim gives $I = mr^2 = 1.2\times0.34^2\ \mathrm{kg\,m^2} = \qty{0.139}{kg m^2}$. The wheel rolls, so $\omega = v/r = \qty{14.7}{rad/s}$, and $L = I\omega = \qty{2.0}{kg m^2/s}$.

(b) $\tau = Mgh\sin\qty{5}{°} = \qty{80}{kg}\times\const[3]{g_n}\times\qty{1.0}{m}\times0.0872 = \qty{68}{N m}$. If the two wheels took this torque, they would precess at $\Omega = \tau/(2L) = \qty{17}{rad/s}$, nearly three turns each second. No bicycle does this. The gyroscopes are much too weak to hold the lean.

(c) To turn the axle of the front wheel at $\qty{1.0}{rad/s}$, the handlebar must give $\tau = L\Omega = \qty{2.0}{N m}$. That is about 3 percent of the torque of gravity in (b).

(d) In a turn of radius $R$ the bicycle balances when the friction of the road gives the centripetal force, so $\tan\phi = v^2/(gR)$, and
$$ R = \frac{v^2}{g\tan\phi} = \frac{(\qty{5.0}{m/s})^2}{\const[3]{g_n}\times0.0875} = \qty{29}{m} . $$
The steering angle is about $\qty{1.0}{m}/R = \qty{0.0343}{rad} = \qty{2.0}{°}$. A small turn of the handlebar is enough.

(e) The bicycle stays up because the rider, and the shape of the fork, steer the front wheel into the lean. The gyroscopes help a little. When the bicycle leans to the right, the torque of gravity turns $\mathbf{L}$ of the front wheel, and the wheel steers to the right, into the lean. A bicycle with an extra wheel that cancels the angular momentum of the front wheel can still be ridden [@jones1970], so the gyroscopes are not necessary.
:::

::: answer exr:greenland-day
(b) $\qty{6.0e31}{kg m^2}$. (c) $\qty{0.065}{s}$ longer. (d) The rise of the land under the ice and the uneven oceans.
:::

::: hint exr:greenland-day
The moment of inertia of a mass $m$ is $m\langle r_\perp^2\rangle$, with $r_\perp$ the distance from the axis. Compare $r_\perp^2$ of the ice at its latitude with the mean $\tfrac23R_\mathrm{E}^2$ of the water spread over the globe. No external torque acts, so $I\omega$ stays the same and $\Delta T/T = \Delta I/I_\mathrm{E}$.
:::

::: solution exr:greenland-day
(a) A point at the angle $\theta$ from the axis has $r_\perp = R_\mathrm{E}\sin\theta$. The area of a band of the sphere is $2\pi R_\mathrm{E}^2\sin\theta\,\mathrm{d}\theta$, so the mean is
$$ \langle r_\perp^2\rangle = \frac{R_\mathrm{E}^2}{4\pi}\int_0^{\pi} 2\pi\sin^3\theta\,\mathrm{d}\theta = \frac{R_\mathrm{E}^2}{2}\times\frac43 = \frac23 R_\mathrm{E}^2 . $$

(b) At the latitude $\lambda$ the ice has $r_\perp = R_\mathrm{E}\cos\lambda$, and $\cos^2\qty{72}{°} = 0.095$. So
$$ \Delta I = MR_\mathrm{E}^2\left(\tfrac23 - \cos^2\lambda\right) = 2.6\times10^{18}\times(6.371\times10^{6})^2\times0.571\ \mathrm{kg\,m^2} = \qty{6.0e31}{kg m^2} . $$
The water moves away from the axis, so $I$ grows.

(c) No external torque acts, so $I\omega$ is constant and the length of the day is proportional to $I$. Then
$$ \frac{\Delta T}{T} = \frac{\Delta I}{I_\mathrm{E}} = \frac{6.0\times10^{31}}{8.03\times10^{37}} = 7.5\times10^{-7} , $$
and $\Delta T = 7.5\times10^{-7}\times\qty{86164}{s} = \qty{0.065}{s}$. The day grows longer by about 65 ms. The length of the day is measured to about $\qty{0.04}{ms}$ (@lab:length-of-day), so this change is large.

(d) The rock under Greenland rises slowly when the weight of the ice is gone, which moves mass back toward the axis. The oceans are not even over the globe, and the water does not spread evenly: the sea falls near Greenland, because the ice no longer pulls on it. These effects change the answer by perhaps a third, but not its sign or its size.
:::

::: answer exr:chair-lab-result
(a) $k = 2.07$. (b) $\qty{7.2}{J}$ before and $\qty{14.0}{J}$ after. (c) $\qty{6.8}{J}$, from the chemical energy of the muscles.
:::

::: solution exr:chair-lab-result
(a) The bottles add $I_\mathrm{b,out} = 2\times1.0\times0.70^2 = \qty{0.98}{kg m^2}$ and $I_\mathrm{b,in} = 2\times1.0\times0.20^2 = \qty{0.080}{kg m^2}$. So $k = (I_0 + I_\mathrm{a} + I_\mathrm{b,out})/(I_0 + I_\mathrm{b,in}) = (2.30 + 1.64 + 0.98)/(2.30 + 0.080) = 2.07$.

(b) With the bottles of $\qty{0.50}{kg}$, $I_{\text{out}} = 2.30 + 1.64 + 0.563 = \qty{4.50}{kg m^2}$ and $I_{\text{in}} = 2.30 + 0.040 = \qty{2.34}{kg m^2}$. $K_1 = \tfrac12\times4.50\times1.792^2\ \mathrm{J} = \qty{7.2}{J}$ and $K_2 = \tfrac12\times2.34\times3.457^2\ \mathrm{J} = \qty{14.0}{J}$.

(c) $W = K_2 - K_1 = \qty{6.8}{J}$. Your arms pull the bottles inward while the bottles move inward, so the work is positive. The energy comes from your muscles, as in @ex:skater-energy. The angular momentum is almost the same before and after: $I_{\text{out}}\omega_1 = 8.07$ and $I_{\text{in}}\omega_2 = \qty{8.09}{kg m^2/s}$.
:::

::: answer exr:spinup-program
(a) $k = 2.343$, $2.332$, $2.299$ and $2.243$. (b) The formula gives the same values. (c) About $0.9$ percent.
:::

::: solution exr:spinup-program
(a) A loop with a step of $\qty{1e-4}{s}$ gives $k = 2.343$ for $T = \qty{0.2}{s}$, $2.332$ for $\qty{0.4}{s}$, $2.299$ for $\qty{1.0}{s}$ and $2.243$ for $\qty{2.0}{s}$. With no friction, $k$ would be $5.65/2.40 = 2.354$.

(b) The torque is constant, so $L$ falls in a straight line whatever $I(t)$ does: $L(\qty{4.0}{s} + T) = L_4 - \tau_f T$. Then $\omega(\qty{4.0}{s}) = L_4/I_{\text{out}}$ and $\omega(\qty{4.0}{s} + T) = (L_4 - \tau_f T)/I_{\text{in}}$, and their ratio is the formula. Here $L_4 = 5.65\times2.05 - 0.25\times4.0 = \qty{10.58}{kg m^2/s}$. The formula gives the same four values as the program.

(c) $\tau_f T/L_4 = 0.25\times0.4/10.58 = 0.0095$, so friction lowers the ratio by about $0.9$ percent. That is about the size of the spread of the runs in the lab, so a quick pull matters.
:::

::: answer exr:lod-seasons
(a) Longest in April, shortest in July; the range is $\qty{1.08}{ms}$. (b) $\qty{7.3e25}{kg m^2/s}$. (c) $\qty{5.3e-7}{rad/s}$, or $\qty{3.4}{m/s}$ at the equator. (d) In the northern winter and spring.
:::

::: solution exr:lod-seasons
(a) The largest excess is $\qty{0.37}{ms}$ in April, with March almost the same, and the smallest is $\qty{-0.71}{ms}$ in July. The range is $\Delta T = \qty{1.08}{ms}$.

(b) $L = I_\mathrm{E}\omega$ with $\omega = 2\pi/T$, so a small change of the day gives $\Delta L/L = \Delta T/T$. With $L = \qty{5.86e33}{kg m^2/s}$ from @ex:earth-spin-l,
$$ \Delta L = L\,\frac{\Delta T}{T} = 5.86\times10^{33}\times\frac{1.08\times10^{-3}}{86400}\ \mathrm{kg\,m^2/s} = \qty{7.3e25}{kg m^2/s} . $$
The solid Earth turns slowest in March and April, so it has given this angular momentum to the air.

(c) $I_\mathrm{a} = \tfrac23\times5.1\times10^{18}\times(6.371\times10^{6})^2\ \mathrm{kg\,m^2} = \qty{1.38e32}{kg m^2}$. Then $\Delta\omega_\mathrm{a} = \Delta L/I_\mathrm{a} = \qty{5.3e-7}{rad/s}$. At the equator, $\Delta u = R_\mathrm{E}\Delta\omega_\mathrm{a} = \qty{3.4}{m/s}$. A change of the mean wind of a few metres each second, over the whole globe, is enough.

(d) The air has the most angular momentum, in the direction of the turn of the Earth, when the solid Earth has the least. That is when the day is longest: in the northern winter and spring. Then the strong winds from the west in the northern half of the globe carry the extra angular momentum.
:::
