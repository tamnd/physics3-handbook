---
title: Conservation of angular momentum
---

A [skater]{.idx} turns slowly with her arms out. She pulls her arms in, and she turns three or four times faster. No one pushed her, and the ice gives almost no torque. A [diver]{.idx} leaves the board with a slow turn and tucks, and the turn becomes fast enough for two and a half somersaults. A skater is not one particle but a great many, and they pull and push on each other all the time. This section shows that all these internal forces drop out: only external torques can change the total angular momentum. When there are none, it stays the same, and the body can change its speed of turning only by changing its shape.

## Many particles

Take a system of $N$ particles. Particle $i$ has the mass $m_i$, the position $\mathbf{r}_i$ and the momentum $\mathbf{p}_i$, all relative to a point $O$ at rest in an inertial frame. The total angular momentum about $O$ is the sum
$$ \mathbf{L} = \sum_i \mathbf{r}_i\times\mathbf{p}_i . $$ {#eq:l-system}
As in Chapter 5, each particle feels external forces from bodies outside the system and internal forces from the other particles. Write $\mathbf{F}_i^{\text{ext}}$ for the net external force on particle $i$ and $\mathbf{F}_{ij}$ for the force of particle $j$ on particle $i$.

::: derivation der:angular-momentum-conservation-system (The angular momentum of a system)
Apply @eq:torque-angular-momentum to each particle and add:
$$ \frac{\mathrm{d}\mathbf{L}}{\mathrm{d}t} = \sum_i \mathbf{r}_i\times\mathbf{F}_i^{\text{ext}} + \sum_i\sum_{j\ne i} \mathbf{r}_i\times\mathbf{F}_{ij} . $$
The double sum has one term for each order of each pair. Collect the two terms of the pair $i$, $j$. By the third law, $\mathbf{F}_{ji} = -\mathbf{F}_{ij}$, so
$$ \mathbf{r}_i\times\mathbf{F}_{ij} + \mathbf{r}_j\times\mathbf{F}_{ji} = (\mathbf{r}_i - \mathbf{r}_j)\times\mathbf{F}_{ij} . $$
Now assume that the two forces of each pair lie on the line that joins the two particles. Then $\mathbf{F}_{ij}$ is parallel to $\mathbf{r}_i - \mathbf{r}_j$, and the cross product is zero. Each pair gives zero, so the double sum is zero:
$$ \frac{\mathrm{d}\mathbf{L}}{\mathrm{d}t} = \sum_i \mathbf{r}_i\times\mathbf{F}_i^{\text{ext}} = \boldsymbol{\tau}^{\text{ext}} . $$ {#eq:torque-angular-momentum-system}
The rate of change of the total angular momentum about $O$ is the net external torque about $O$. If the net external torque is zero, $\mathbf{L}$ is constant.
:::

::: lean der:angular-momentum-conservation-system
Lean checks the two parts for a system of a finite number of particles. Particle $i$ obeys the second law with the net force $\sum_j \mathbf{F}_{ij} + \mathbf{F}_i^{\text{ext}}$. The internal forces obey the third law, $\mathbf{F}_{ji} = -\mathbf{F}_{ij}$, and lie on the line that joins the two particles, $(\mathbf{r}_i - \mathbf{r}_j)\times\mathbf{F}_{ij} = \mathbf{0}$. Then the derivative of $\mathbf{L}$ at each time is $\sum_i \mathbf{r}_i\times\mathbf{F}_i^{\text{ext}}$. When all the external forces are zero, $\mathbf{L}$ at each time is equal to its value at $t = 0$.
:::

@fig:internal-forces-central shows the step that matters. The two internal forces of a pair have the same line, so they have the same lever arm about any point. Their torques are equal in size and opposite in direction, and they cancel. The forces of gravity, of a stretched rod and of contact between two small bodies lie on the line that joins the bodies, as Section 3.4 says. For all the forces of this volume, the internal torques cancel.

::: figure fig:internal-forces-central {fig=m1-09-internal-forces-central width=1}
(a) Two particles pull on each other with $\mathbf{F}_{12}$ and $\mathbf{F}_{21} = -\mathbf{F}_{12}$, on the line that joins them. The two forces have the same lever arm $r_\perp$ about $O$, so their torques cancel. (b) If the two forces were equal and opposite but not on one line, they would form a couple. Their torques would not cancel, and the pair could spin itself up. No such forces between bodies are known in mechanics.
:::

This gives the law. The evidence for it is the swivel chair of @sec:angular-momentum-lab, and also every orbit, every spinning top and every satellite.

::: law law:conservation-of-angular-momentum (Conservation of angular momentum) {evidence=lab:swivel-chair lean="none: an empirical law; the derivation der:angular-momentum-conservation-system carries the Lean tie"}
When the net external torque on a system about a fixed point is zero, the total angular momentum of the system about that point is constant:
$$ \mathbf{L} = \sum_i \mathbf{r}_i\times\mathbf{p}_i = \text{constant} . $$ {#eq:l-conservation}
:::

This is the **conservation of angular momentum**. It is a law of the same kind as the conservation of momentum (Chapter 5). The internal forces can move the angular momentum from one part of a system to another, but they cannot change the total. The law is a vector law. If only one component of the external torque is zero, say $\tau_z^{\text{ext}} = 0$, then only $L_z$ is constant. The chair of the lab turns on a vertical axis with a good bearing. Gravity and the floor give torques about horizontal axes, but almost no torque about the vertical axis, so $L_z$ is constant.

## Orbital and spin angular momentum

A [spinning top]{.idx} that also slides across a table has two motions. Its centre of mass moves, and the top turns about its centre of mass. The angular momentum splits in the same way. Write the position of each particle as $\mathbf{r}_i = \mathbf{R}_\mathrm{cm} + \mathbf{r}_i'$, where $\mathbf{R}_\mathrm{cm}$ is the centre of mass of @eq:centre-of-mass and $\mathbf{r}_i'$ is the position relative to it. Then $\mathbf{v}_i = \mathbf{v}_\mathrm{cm} + \mathbf{v}_i'$. Put these in @eq:l-system:
$$ \mathbf{L} = \sum_i m_i(\mathbf{R}_\mathrm{cm} + \mathbf{r}_i')\times(\mathbf{v}_\mathrm{cm} + \mathbf{v}_i') . $$
Two of the four terms contain $\sum_i m_i\mathbf{r}_i'$ or $\sum_i m_i\mathbf{v}_i'$. These sums are zero, because the centre of mass is at $\mathbf{r}' = \mathbf{0}$ relative to itself and does not move relative to itself. With $M = \sum_i m_i$, what remains is
$$ \mathbf{L} = \mathbf{R}_\mathrm{cm}\times M\mathbf{v}_\mathrm{cm} + \sum_i \mathbf{r}_i'\times m_i\mathbf{v}_i' . $$ {#eq:l-orbital-spin}
The first term is the **orbital angular momentum**: the angular momentum of a single particle of mass $M$ at the centre of mass. It depends on the point $O$. The second term is the **spin angular momentum** $\mathbf{L}_{\text{cm}}$: the angular momentum of the motion relative to the centre of mass. It is the same for every point $O$. @fig:l-orbital-and-spin shows the two parts for the Earth.

::: figure fig:l-orbital-and-spin {fig=m1-09-l-orbital-and-spin width=1}
The angular momentum of the Earth about the Sun is the sum of two parts. The orbital part $\mathbf{R}_\mathrm{cm}\times M\mathbf{v}_\mathrm{cm}$ comes from the motion of the centre of the Earth round the Sun. The spin part $\mathbf{L}_{\text{cm}}$ comes from the turning of the Earth about its axis, which is tilted by $23.4^\circ$. The arrows are not to scale: the orbital part is $4.5\times10^{6}$ times larger.
:::

The spin part has its own theorem. @exr:cm-torque-derivation asks you to show that
$$ \frac{\mathrm{d}\mathbf{L}_{\text{cm}}}{\mathrm{d}t} = \boldsymbol{\tau}_{\text{cm}}^{\text{ext}} , $$ {#eq:torque-l-cm}
where the torque is taken about the centre of mass, even when the centre of mass accelerates. So a thrown body can be split into two easy problems. The centre of mass moves as one particle under the net external force (@der:cm-motion), and the spin changes only under the torque about the centre of mass. Gravity in a uniform field acts as if at the centre of mass and gives no torque about it. A diver, a cat or a thrown hammer keeps its spin angular momentum from the moment it leaves the ground to the moment it lands.

## A rigid body on a fixed axis

Chapter 8 describes the turning of a rigid body about a fixed axis with the [[angular-velocity>]] $\omega$ and the [[moment-of-inertia]] $I$. Take the axis as the $z$ axis. Particle $i$ is at the distance $d_i$ from the axis and moves on a circle with the speed $d_i\omega$, at right angles to the radius of the circle. Its angular momentum about the axis is $m_i d_i^2\omega$. Add over the particles:
$$ L_z = \left(\sum_i m_i d_i^2\right)\omega = I\omega . $$ {#eq:l-i-omega}
With @eq:torque-angular-momentum-system, $\tau_z^{\text{ext}} = \mathrm{d}L_z/\mathrm{d}t = I\,\mathrm{d}\omega/\mathrm{d}t$ when $I$ is constant. This is the law of turning of Chapter 8, now derived from the second law of the particles. @eq:l-i-omega gives only the $z$ part of $\mathbf{L}$. For a body that is symmetric about its axis, such as a wheel or a disc, the other parts are zero and $\mathbf{L} = I\boldsymbol{\omega}$. Section 9.5 shows a body for which they are not zero.

::: example ex:earth-spin-l (The spin angular momentum of the Earth)
The moment of inertia of the Earth about its axis is $I_\mathrm{E} = \qty{8.03e37}{kg m^2}$ [@yoder1995]. It turns once in a [sidereal day]{.idx}, $T = \qty{86164}{s}$. Find its spin angular momentum and compare it with the orbital angular momentum of @ex:earth-orbital-l.

*Estimate.* $\omega \approx 2\pi/\qty{9e4}{s} \approx \qty{7e-5}{rad/s}$, so $L_\mathrm{cm} \approx \qty{8e37}{kg m^2}\times\qty{7e-5}{rad/s} \approx \qty{6e33}{kg m^2/s}$.

*Solution.* $\omega = 2\pi/T = \qty{7.292e-5}{rad/s}$, and
$$ L_\mathrm{cm} = I_\mathrm{E}\omega = \qty{8.03e37}{kg m^2}\times\qty{7.292e-5}{rad/s} = \qty{5.86e33}{kg m^2/s} . $$
The ratio of the orbital to the spin angular momentum is
$$ \frac{\qty{2.66e40}{kg m^2/s}}{\qty{5.86e33}{kg m^2/s}} = 4.5\times10^{6} . $$

*Check.* A uniform ball of the same mass, $M_\mathrm{E} = \qty{5.97e24}{kg}$, and the same radius, $R_\mathrm{E} = \const[3]{R_E_mean}$, would have $\tfrac25 M_\mathrm{E} R_\mathrm{E}^2 = \qty{9.7e37}{kg m^2}$. The real Earth has less, $0.33\,M_\mathrm{E} R_\mathrm{E}^2$ in place of $0.40\,M_\mathrm{E} R_\mathrm{E}^2$, because its iron core puts more mass near the centre.
:::

## Turning faster without a torque

When the external torque about the axis is zero, $I\omega$ is constant. A body that changes its moment of inertia from $I_1$ to $I_2$ changes its angular velocity from $\omega_1$ to
$$ \omega_2 = \frac{I_1}{I_2}\,\omega_1 . $$ {#eq:i-omega-constant}
A smaller moment of inertia gives a faster turn, as @fig:skater-arms shows for the skater of the opening.

::: figure fig:skater-arms {fig=m1-09-skater-arms width=1 interactive=skater-arms}
A skater seen from above with her arms out (a) and in (b), and her angular velocity against time (c). She pulls her arms in between $t = \qty{1.0}{s}$ and $t = \qty{1.5}{s}$. Her moment of inertia falls from $\qty{3.5}{kg m^2}$ to $\qty{1.2}{kg m^2}$, and her angular velocity grows by the same factor. The product $I\omega$, the grey line, does not change. On the site you set the position of her arms, and $\omega$ follows.
:::

::: example ex:skater-spin (A skater pulls in her arms)
A skater turns at $f_1 = \qty{1.5}{Hz}$, one and a half turns each second, with her arms out. Her moment of inertia about the vertical axis is $I_1 = \qty{3.5}{kg m^2}$. She pulls her arms and a leg in, and her moment of inertia becomes $I_2 = \qty{1.2}{kg m^2}$. Find her new rate of turning.

*Estimate.* $I$ falls by a factor of about 3, so the rate grows to about 4.5 turns each second.

*Solution.* The ice gives almost no torque about the vertical axis, so $I_1\omega_1 = I_2\omega_2$. The angular velocity is $\omega = 2\pi f$, so the rates of turning obey the same rule:
$$ f_2 = \frac{I_1}{I_2}\,f_1 = \frac{\qty{3.5}{kg m^2}}{\qty{1.2}{kg m^2}}\times\qty{1.5}{Hz} = \qty{4.4}{Hz} . $$
*Check.* The rate grows when $I$ falls, as it must. The fastest skaters reach about 5 revolutions per second in a tight spin.
:::

A diver uses the same rule in the air, about the horizontal axis through her centre of mass. Gravity gives no torque about the centre of mass, so the spin angular momentum is fixed from the moment her feet leave the board. @fig:diver-tuck shows the result.

::: estimate est:diver-tuck (A diver in a tuck)
Model a straight diver of mass $m = \qty{60}{kg}$ and height $\ell = \qty{1.7}{m}$ as a thin rod. About a horizontal axis through the centre her moment of inertia is $I_1 = \tfrac{1}{12}m\ell^2 = \qty{14}{kg m^2}$. In a tight tuck she is a ball of radius about $r = \qty{0.38}{m}$, and her moment of inertia is about $I_2 = \tfrac25 m r^2 = \qty{3.5}{kg m^2}$. The tuck makes her turn about $I_1/I_2 = 4$ times faster. A dive that would give half a somersault straight gives two somersaults in the tuck.
:::

::: figure fig:diver-tuck {fig=m1-09-diver-tuck width=1}
A diver leaves the board with a slow turn, tucks, and opens again before she enters the water. Her centre of mass, the dot, moves on a parabola. (a) The flight; the diver is drawn at 0.4 of her size. (b) Her angular velocity is about four times larger in the tuck. Her spin angular momentum $I\omega$ stays the same in the whole flight.
:::

::: check chk:conservation-of-l
1. Two equal balls on a light rod turn about the centre of the rod. A spring pulls them from $\qty{0.40}{m}$ to $\qty{0.20}{m}$ from the centre. By what factor does $\omega$ change?
2. A star with the radius of the Sun, $\const[2]{R_sun}$, turns once in 25 days. It falls in to a neutron star of radius $\qty{10}{km}$ with no loss of mass. Treat both as uniform balls. What is the new period?
3. The internal forces of a system cancel in the momentum because of the third law. What more do they need to cancel in the angular momentum?
4. A thrown hammer turns about its centre of mass while the centre of mass moves on a parabola. Which part of its angular momentum about the thrower's hand is constant during the flight?
:::
