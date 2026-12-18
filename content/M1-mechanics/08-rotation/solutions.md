---
title: Solutions
---

## Check yourself

::: answer chk:rotation-ready
1. $a = v^2/r = 3.0^2/2.0\,\mathrm{m/s^2} = 4.5\,\mathrm{m/s^2}$, toward the centre of the circle.
2. $x_\mathrm{cm} = (1.0 \times 0 + 3.0 \times 2.0)/4.0\,\mathrm{m} = 1.5\,\mathrm{m}$.
3. $K = \tfrac12 \times 2.0 \times 3.0^2\,\mathrm{J} = 9.0\,\mathrm{J}$.
4. $\mathbf{a}\times\mathbf{b} = (0, 0, 1)$. The size is $2 \times 3 \times \sin 30^\circ = 3$.
5. $\int_0^R 2\pi r^3\,\mathrm{d}r = \pi R^4/2$. The thin ring has the area $2\pi r\,\mathrm{d}r$.
:::

::: answer chk:angular-quantities
1. $\theta = 3.0 \times 2\pi\,\mathrm{rad} = 18.8\,\mathrm{rad}$. The point moves $s = r\theta = 0.30 \times 18.8\,\mathrm{m} = 5.7\,\mathrm{m}$.
2. $\omega = 3000 \times 2\pi/60\,\mathrm{rad/s} = 314\,\mathrm{rad/s}$.
3. The angular velocities are equal. The point at 10 cm has twice the speed and twice the acceleration toward the axis, because $v = \omega r$ and $a_\perp = \omega^2 r$.
4. Yes. It has the acceleration $\omega^2 r$ toward the axis, although its speed does not change.
5. Down, by the right-hand rule.
:::

::: answer chk:moment-of-inertia
1. $I = 2 \times 0.50 \times 0.30^2\,\mathrm{kg\,m^2} = 0.090\,\mathrm{kg\,m^2}$.
2. $I = \tfrac12 \times 2.0 \times 0.10^2\,\mathrm{kg\,m^2} = 0.010\,\mathrm{kg\,m^2}$, so $K = \tfrac12 \times 0.010 \times 100^2\,\mathrm{J} = 50\,\mathrm{J}$.
3. The ring, by a factor of 2: $MR^2$ against $\tfrac12 MR^2$.
4. $I = \tfrac25 \times 5.0 \times 0.10^2\,\mathrm{kg\,m^2} = 0.020\,\mathrm{kg\,m^2}$, and $k = \sqrt{0.4} \times 0.10\,\mathrm{m} = 0.063\,\mathrm{m}$.
5. The hollow ball, $\tfrac23 MR^2$ against $\tfrac25 MR^2$. All its mass is at the distance $R$ from the centre, while much of the mass of the solid ball is nearer to the axis.
:::

::: answer chk:axis-theorems
1. $I = \tfrac12 MR^2 + MR^2 = \tfrac32 \times 2.0 \times 0.20^2\,\mathrm{kg\,m^2} = 0.12\,\mathrm{kg\,m^2}$.
2. $I_\mathrm{cm} = I - Md^2 = (0.50 - 2.0 \times 0.30^2)\,\mathrm{kg\,m^2} = 0.32\,\mathrm{kg\,m^2}$.
3. No. $I = I_\mathrm{cm} + Md^2$, and $Md^2$ is never negative.
4. No. The theorem needs a flat body. In a cube, the distances from the axes in a face contain $z^2$ too.
5. $I = \tfrac1{12}M(a^2 + a^2) = \tfrac16 Ma^2$.
:::

::: answer chk:torque
1. $\tau = 0.50 \times 20\,\mathrm{N\,m} = 10\,\mathrm{N\,m}$. A force that points at the axis has no torque.
2. $\boldsymbol{\tau} = (0, 0, 6)\,\mathrm{N\,m}$.
3. $\alpha = 2.0/0.40\,\mathrm{rad/s^2} = 5.0\,\mathrm{rad/s^2}$. It reaches 50 rad/s after $50/5.0\,\mathrm{s} = 10\,\mathrm{s}$.
4. At the centre of mass, the middle of the rod, at the lever arm $L/2$.
5. The pulley has a moment of inertia. It speeds up only if the torque of the two tensions is not zero, so $F_{T2} - F_{T1} = \tfrac12 Ma$. For a light pulley, $M = 0$ and the tensions are equal.
:::

## Problems

::: answer exr:wheel-spin-up
(a) $50\,\mathrm{rad/s^2}$. (b) 6.3 s. (c) 160 turns. (d) 490 J.
:::

::: solution exr:wheel-spin-up
(a) $I = \tfrac12 MR^2 = \tfrac12 \times 2.0 \times 0.10^2\,\mathrm{kg\,m^2} = 0.010\,\mathrm{kg\,m^2}$. By @eq:tau-i-alpha, $\alpha = \tau/I = 0.50/0.010\,\mathrm{rad/s^2} = 50\,\mathrm{rad/s^2}$.

(b) 3000 rpm is $\omega = 3000 \times 2\pi/60\,\mathrm{rad/s} = 314\,\mathrm{rad/s}$. With @eq:constant-alpha, $t = \omega/\alpha = 314/50\,\mathrm{s} = 6.3\,\mathrm{s}$.

(c) $\theta = \tfrac12\alpha t^2 = \tfrac12 \times 50 \times 6.28^2\,\mathrm{rad} = 987\,\mathrm{rad}$, which is $987/(2\pi) = 157$ turns, or about 160.

(d) $K = \tfrac12 I\omega^2 = \tfrac12 \times 0.010 \times 314^2\,\mathrm{J} = 493\,\mathrm{J}$, about 490 J.
:::

::: answer exr:three-masses-rod
(a) $3.5\,\mathrm{kg\,m^2}$. (b) $1.0\,\mathrm{kg\,m^2}$. (c) The centre of mass is 0.67 m from the left end, and $I_\mathrm{cm} = 0.83\,\mathrm{kg\,m^2}$.
:::

::: solution exr:three-masses-rod
(a) The ball at A adds nothing. $I_A = 2.0 \times 0.50^2 + 3.0 \times 1.0^2 = 3.5\,\mathrm{kg\,m^2}$.

(b) The ball at B adds nothing. $I_B = 1.0 \times 0.50^2 + 3.0 \times 0.50^2 = 1.0\,\mathrm{kg\,m^2}$.

(c) The total mass is 6.0 kg, and $x_\mathrm{cm} = (2.0 \times 0.50 + 3.0 \times 1.0)/6.0\,\mathrm{m} = 0.667\,\mathrm{m}$ from A. By @eq:parallel-axis from A, $I_\mathrm{cm} = 3.5 - 6.0 \times 0.667^2 = 0.833\,\mathrm{kg\,m^2}$. B is $0.167\,\mathrm{m}$ from the centre of mass, so $I_B = 0.833 + 6.0 \times 0.167^2 = 1.0\,\mathrm{kg\,m^2}$, as in (b). Note that you cannot go from A to B in one step: neither axis passes through the centre of mass.
:::

::: answer exr:earth-rotation-energy
$K_\text{rot} \approx 2 \times 10^{29}\,\mathrm{J}$. The orbital kinetic energy, $2.7 \times 10^{33}\,\mathrm{J}$, is about 12000 times larger. The rotation holds the energy that people use in about $4 \times 10^8$ years.
:::

::: solution exr:earth-rotation-energy
$I = 0.331 \times 5.97 \times 10^{24} \times (6.37 \times 10^6)^2\,\mathrm{kg\,m^2} = 8.0 \times 10^{37}\,\mathrm{kg\,m^2}$. One turn in 23.93 h gives $\omega = 2\pi/86150\,\mathrm{s} = 7.29 \times 10^{-5}\,\mathrm{rad/s}$. So $K_\text{rot} = \tfrac12 I\omega^2 = 2.1 \times 10^{29}\,\mathrm{J}$.

The orbital kinetic energy is $\tfrac12 Mv^2 = \tfrac12 \times 5.97 \times 10^{24} \times (2.98 \times 10^4)^2\,\mathrm{J} = 2.7 \times 10^{33}\,\mathrm{J}$, about 12000 times larger. The energy of the rotation equals the energy that all people use in $2.1 \times 10^{29}/(6 \times 10^{20}) \approx 4 \times 10^8$ years. We cannot use it: there is no machine that can take energy from the turn of the Earth on a large scale. The tides take some of it slowly, a subject of Chapter 9.
:::

::: answer exr:hollow-cylinder
$I = \tfrac12 M(R_1^2 + R_2^2)$. For $R_1 = 0$ it gives the disc, $\tfrac12 MR_2^2$; for $R_1 \to R_2$ it gives the thin pipe, $MR^2$.
:::

::: solution exr:hollow-cylinder
Cut the pipe into thin tubes of radius $r$ and thickness $\mathrm{d}r$, as in @ex:disc-inertia. The pipe has the length $\ell$ and the density $\rho_m = M/(\pi(R_2^2 - R_1^2)\ell)$. A tube has the mass $\mathrm{d}m = \rho_m\,2\pi r\ell\,\mathrm{d}r$, all at the distance $r$ from the axis. So
$$ I = \int_{R_1}^{R_2} r^2\,\rho_m\,2\pi r\ell\,\mathrm{d}r = \frac{\pi\rho_m\ell}{2}(R_2^4 - R_1^4) = \frac{M}{2}\,\frac{(R_2^2 - R_1^2)(R_2^2 + R_1^2)}{R_2^2 - R_1^2} = \frac12M(R_1^2 + R_2^2) . $$
For $R_1 = 0$, $I = \tfrac12 MR_2^2$, the solid cylinder. For $R_1 \to R_2 = R$, $I \to MR^2$, the thin pipe. The length drops out, as for a disc.

You can also take a solid cylinder of radius $R_2$ and subtract a solid cylinder of radius $R_1$ with the same density: $\tfrac12 M_2R_2^2 - \tfrac12 M_1R_1^2$ with $M_2 - M_1 = M$ gives the same result.
:::

::: answer exr:centrifuge
(a) About 3000 rpm ($313\,\mathrm{rad/s}$). (b) $3.1\,\mathrm{m/s^2}$ along the circle, about 3000 times less than $1000g$. (c) About $550g$.
:::

::: solution exr:centrifuge
(a) $a_\perp = \omega^2 r$, so $\omega = \sqrt{1000 \times \const[3]{g_n}/0.10\,\mathrm{m}} = 313\,\mathrm{rad/s}$, which is $313 \times 60/(2\pi) = 2990$ rpm, about 3000 rpm.

(b) $\alpha = 313/10\,\mathrm{rad/s^2} = 31.3\,\mathrm{rad/s^2}$, so $a_\parallel = \alpha r = 3.1\,\mathrm{m/s^2}$. At the end, the part toward the axis is $9810\,\mathrm{m/s^2}$, about 3000 times larger. The sample feels almost only the push of the wall of its tube toward the axis.

(c) $\omega = 1400 \times 2\pi/60\,\mathrm{rad/s} = 147\,\mathrm{rad/s}$, and $a_\perp = 147^2 \times 0.25\,\mathrm{m/s^2} = 5.4 \times 10^3\,\mathrm{m/s^2}$, about $550g$. The water leaves the clothes through the holes of the drum, because the wall pushes on the clothes but not on the water at a hole.
:::

::: answer exr:cone-inertia
$I = \tfrac3{10}MR^2$. It does not depend on $H$.
:::

::: hint exr:cone-inertia
Put the tip at $z = 0$. Cut the cone into thin discs of thickness $\mathrm{d}z$. The disc at the height $z$ has the radius $\rho = Rz/H$ and the mass $\rho_m\pi\rho^2\,\mathrm{d}z$, and by @eq:i-disc it adds $\tfrac12\rho^2\,\mathrm{d}m$. Find $M$ with the same cut, and divide.
:::

::: answer exr:parallel-axis-3d
$I = I_\mathrm{cm} + M(a^2 + b^2)$, because $\int x\,\mathrm{d}m = \int y\,\mathrm{d}m = 0$.
:::

::: solution exr:parallel-axis-3d
The distance of the piece from the $z$ axis is $\sqrt{x^2 + y^2}$, and its distance from the parallel axis is $\sqrt{(x - a)^2 + (y - b)^2}$. The coordinate $z$ does not enter either distance. So
$$ I = \int\big((x - a)^2 + (y - b)^2\big)\,\mathrm{d}m = \int(x^2 + y^2)\,\mathrm{d}m - 2a\int x\,\mathrm{d}m - 2b\int y\,\mathrm{d}m + (a^2 + b^2)\int\mathrm{d}m . $$
The first integral is $I_\mathrm{cm}$, and the last is $M$. The centre of mass is at the origin, so by @def:centre-of-mass, $\int x\,\mathrm{d}m = MX_\mathrm{cm} = 0$ and $\int y\,\mathrm{d}m = 0$. We use this property in the two middle terms. So $I = I_\mathrm{cm} + Md^2$ with $d^2 = a^2 + b^2$.
:::

::: answer exr:bolt-torque
(a) 200 N. (b) 230 N.
:::

::: solution exr:bolt-torque
(a) At right angles, $\tau = rF$, so $F = 40/0.20\,\mathrm{N} = 200\,\mathrm{N}$, about the weight of 20 kg.

(b) At $60^\circ$, $\tau = rF\sin 60^\circ$, so $F = 200/\sin 60^\circ\,\mathrm{N} = 231\,\mathrm{N}$, about 230 N. To push less, push at right angles or use a longer handle.
:::

::: answer exr:measure-wheel-inertia
(a) $a = 0.125\,\mathrm{m/s^2}$, $F_T = 4.84\,\mathrm{N}$. (b) $I = 0.015\,\mathrm{kg\,m^2}$. (c) Both are 4.9 J.
:::

::: solution exr:measure-wheel-inertia
(a) From rest, $h = \tfrac12 at^2$, so $a = 2h/t^2 = 2 \times 1.00/4.0^2\,\mathrm{m/s^2} = 0.125\,\mathrm{m/s^2}$. The second law for the block, down positive, is $mg - F_T = ma$, so $F_T = m(g - a) = 0.50 \times 9.685\,\mathrm{N} = 4.84\,\mathrm{N}$.

(b) The cord does not slip on the hub, so $\alpha = a/r = 0.125/0.020\,\mathrm{rad/s^2} = 6.25\,\mathrm{rad/s^2}$. The torque of the cord is $F_Tr = 4.84 \times 0.020\,\mathrm{N\,m} = 0.0969\,\mathrm{N\,m}$. By @eq:tau-i-alpha, $I = 0.0969/6.25\,\mathrm{kg\,m^2} = 0.0155\,\mathrm{kg\,m^2}$. In one formula, $I = mr^2(g/a - 1)$.

(c) After 1.00 m, $v = at = 0.50\,\mathrm{m/s}$ and $\omega = v/r = 25\,\mathrm{rad/s}$. The block loses $mgh = 4.905\,\mathrm{J}$. It gains $\tfrac12 mv^2 = 0.0625\,\mathrm{J}$, and the wheel gains $\tfrac12 I\omega^2 = 4.84\,\mathrm{J}$. The sum is 4.905 J, so the energy agrees. Most of the energy goes into the wheel. The friction of a real axle makes the measured $I$ too large, so a careful measurement also times the wheel as it slows down after the block lands.
:::
