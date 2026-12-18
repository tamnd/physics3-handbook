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

(c) At the radius $r$, $v = L/(mr)$, so $T = mv^2/r = L^2/(mr^3)$. The puck moves inward, along the tension, so the tension does the positive work
$$ W = \int_{r_2}^{r_1} \frac{L^2}{mr^3}\,\mathrm{d}r = \frac{L^2}{2m}\left(\frac{1}{r_2^2} - \frac{1}{r_1^2}\right) . $$
With $L = 0.20\times0.40\times2.0\ \mathrm{kg\,m^2/s} = \qty{0.16}{kg m^2/s}$, $W = (0.16^2/0.40)\times(100 - 6.25)\ \mathrm{J} = \qty{6.0}{J}$, which is $K_2 - K_1$. Your hand gives this energy.

(d) $T = 0.20\times8.0^2/0.10\ \mathrm{N} = \qty{128}{N}$, about $\qty{1.3e2}{N}$: 64 times the $\qty{2.0}{N}$ at the start.
:::

::: answer exr:hurricane-l
(a) About $\qty{2e15}{kg}$ and $\qty{6e21}{kg m^2/s}$. (b) About $\qty{1e-7}{s}$, too small to measure.
:::

::: solution exr:hurricane-l
(a) $M = \rho\pi R^2h \approx 1\times\pi\times(2.5\times10^{5})^2\times10^{4}\ \mathrm{kg} \approx \qty{2e15}{kg}$. A uniform disc that turns as a rigid body has $L = \tfrac12 MR^2\omega = \tfrac12 MRv \approx \tfrac12\times2\times10^{15}\times2.5\times10^{5}\times25\ \mathrm{kg\,m^2/s} \approx \qty{6e21}{kg m^2/s}$.

(b) The spin of the Earth has $\qty{5.9e33}{kg m^2/s}$, so the storm takes about $1\times10^{-12}$ of it. The moment of inertia of the solid Earth stays the same, so $\omega$ falls by the same fraction, and the day becomes longer by $10^{-12}\times86\,164\ \mathrm{s} \approx \qty{1e-7}{s}$. The best measurements of the length of the day have an uncertainty of about $10^{-5}\ \mathrm{s}$, a hundred times larger. The whole atmosphere is another matter: the changes of its winds change the day by up to about a millisecond in the course of a year.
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

(b) $K = \tfrac12\times30\times4.0^2\ \mathrm{J} = \qty{240}{J}$ before and $L^2/(2I) = 240^2/840\ \mathrm{J} = \qty{69}{J}$ after. The landing is an inelastic collision: $\qty{171}{J}$ goes into heat and into the legs of the child.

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
