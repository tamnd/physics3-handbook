---
title: Solutions
---

## Check yourself

::: answer chk:noe-ready
1. $\mathcal{L} = \tfrac12 m(\dot r^2 + r^2\dot\phi^2)$, so $\partial\mathcal{L}/\partial\dot\phi = mr^2\dot\phi$.
2. $mvd = (\qty{0.10}{kg})(\qty{2.0}{m/s})(\qty{0.50}{m}) = \qty{0.10}{kg.m^2/s}$.
3. $P = \qty{2.0}{kg.m/s} - \qty{3.0}{kg.m/s} = \qty{-1.0}{kg.m/s}$, and $v_\mathrm{cm} = P/M = \qty{-0.25}{m/s}$.
4. $m\ddot x = -mg\sin\alpha$, the part of the weight along the slope.
5. Her angular momentum stays the same, so she spins at 6 turns a second. Her kinetic energy $L^2/(2I)$ triples; her muscles do the work as they pull her arms in.
:::

::: answer chk:noe-cyclic
1. $p_\theta = ml^2\dot\theta$, the angular momentum about the pivot. The angle $\theta$ appears in $\cos\theta$, so it is not cyclic.
2. $p_\phi = (\qty{5.0e-3}{kg})(\qty{0.10}{m})(\qty{0.80}{m/s}) = \qty{4.0e-4}{J.s}$. At \qty{0.050}{m} from the axis it goes round at \qty{1.6}{m/s}.
3. Near the bottom $\rho \to 0$, so $v_\phi = p_\phi/(m\rho)$ and the kinetic energy would grow without bound. The marble has a fixed energy, so it turns back first: $U_\mathrm{eff}$ rises without bound at $\theta = 0$.
4. It is closest at $r = \qty{0.50}{m}$, where $\dot\phi = (\qty{1.0}{m^2/s})/(\qty{0.50}{m})^2 = \qty{4.0}{rad/s}$.
:::

::: answer chk:noe-translations
1. Its potential energy depends only on $z$, so shifts along $x$ and $y$ leave $\mathcal{L}$ unchanged: $P_x$ and $P_y$ stay constant.
2. Their potential energy depends only on the difference of their places, so a shift of both leaves $\mathcal{L}$ unchanged. All of $\mathbf{P}$ is kept, and $\dot{\mathbf{R}} = \mathbf{P}/M$ stays constant.
3. $P_y = Mg\sin\alpha\,t = (\qty{0.50}{kg})(\qty{1.70}{m/s^2})(\qty{0.50}{s}) = \qty{0.43}{kg.m/s}$.
4. No. The term $\tfrac12 k'x_1^2$ ties mass 1 to a fixed point, so a shift changes it, and $\dot P = -k'x_1$. The spring between the masses does not matter.
:::

::: answer chk:noe-rotations
1. Only $L_z$: a turn about the $z$ axis leaves the distance from the axis unchanged, and a turn about any other axis does not.
2. $\mathbf{n}\times\mathbf{r} = (-y, x, 0)$, so $\mathbf{p}\cdot(\mathbf{n}\times\mathbf{r}) = xp_y - yp_x$, which is the $z$ part of $\mathbf{r}\times\mathbf{p}$.
3. Its speed is $\sqrt{gz_0}$, the speed for a level circle, so it goes round at \qty{0.10}{m} for ever.
4. A turn about any axis through the centre leaves $\mathcal{L}$ unchanged, so all of $\mathbf{L}$ is fixed. The place and the velocity stay at right angles to $\mathbf{L}$. So the orbit lies in the plane through the centre at right angles to $\mathbf{L}$.
:::

::: answer chk:noe-energy
1. $h = ml^2\dot\theta^2 - \mathcal{L} = \tfrac12 ml^2\dot\theta^2 - mgl\cos\theta$. Yes: the pivot is fixed, and $h = K + U$.
2. $h = \dot r\,m\dot r + \dot\phi\,mr^2\dot\phi - \mathcal{L} = \tfrac12 m(\dot r^2 + r^2\dot\phi^2) + U(r) = K + U$.
3. $h = U_\mathrm{eff}(\theta_\mathrm{b}) = \qty{-6.85}{mJ}$ and $E = h + mR^2\Omega^2\sin^2\theta_\mathrm{b} = \qty{0.17}{mJ}$. After a nudge, $h$ stays at its new value, while $E$ swings as the bead moves to and from the axis.
4. $K_1 = 0$, since the two parts of the velocity are at right angles. $K_0 = \tfrac12 mR^2\Omega^2\sin^2\theta$ is the kinetic energy the bead has because the hoop carries it round.
:::

## Exercises

::: answer exr:noe-bowl-circle
(b) \qty{1.49}{m/s}.
:::

::: solution exr:noe-bowl-circle
(a) With $p_\phi = mR\sin\theta\,v$, $\mathrm{d}U_\mathrm{eff}/\mathrm{d}\theta = -mv^2\cos\theta/\sin\theta + mgR\sin\theta = 0$, which gives $v^2 = gR\sin^2\theta/\cos\theta$. (b) At $60^\circ$, $v^2 = (\qty{9.81}{m/s^2})(\qty{0.15}{m})(0.75)/0.5$, so $v = \qty{1.49}{m/s}$. (c) The push $N$ of the bowl points to its centre, at $\theta$ from the vertical. Then $N\cos\theta = mg$ and $N\sin\theta = mv^2/(R\sin\theta)$. Divide: $\tan\theta = v^2/(gR\sin\theta)$, the same result.
:::

::: answer exr:noe-wrong-sign
(b) The term with $p_\phi^2$ has the opposite sign. (c) It would fall into the axis, faster and faster.
:::

::: solution exr:noe-wrong-sign
(a) $\tfrac12 mR^2\sin^2\theta\,\dot\phi^2 = p_\phi^2/(2mR^2\sin^2\theta)$. (b) $mR^2\ddot\theta = -p_\phi^2\cos\theta/(mR^2\sin^3\theta) - mgR\sin\theta$, while the true equation has $+p_\phi^2\cos\theta/(mR^2\sin^3\theta)$. (c) Both terms now pull toward the bottom, and the first grows without bound as $\theta \to 0$. The marble would slide into the axis and never come back. (d) The derivative $\partial\mathcal{L}/\partial\theta$ is taken with $\dot\phi$ held fixed. Writing $\dot\phi$ through $p_\phi$ makes it depend on $\theta$, and changes what is held fixed. The right function to use is $\mathcal{L} - p_\phi\dot\phi$, which has the sign of @eq:noe-bowl-ueff.
:::

::: answer exr:noe-hole
(b) \qty{2.43}{m/s}. (c) To \qty{0.163}{m}, at \qty{2.76}{m/s}.
:::

::: solution exr:noe-hole
(a) The block hangs $\ell - r$ below the table, for a string of length $\ell$, and moves at $\dot r$. So $\mathcal{L} = \tfrac12(m + M)\dot r^2 + \tfrac12 mr^2\dot\phi^2 - Mgr$, up to a constant. The angle $\phi$ is cyclic, and $p_\phi = mr^2\dot\phi$ is kept. (b) For a circle, the tension $Mg$ gives the centripetal force: $mv^2/r = Mg$, so $v = \sqrt{Mgr/m} = \qty{2.43}{m/s}$. (c) With $rv_\phi = \qty{0.45}{m^2/s}$, at the turning point $\tfrac12 m(\qty{0.45}{m^2/s})^2/r^2 + Mgr = \tfrac12 m(\qty{1.5}{m/s})^2 + Mg(\qty{0.30}{m})$. Divide out the root $r = \qty{0.30}{m}$, and the other root is $r = \qty{0.163}{m}$. There $v = \qty{0.45}{m^2/s}/\qty{0.163}{m} = \qty{2.76}{m/s}$.
:::

::: answer exr:noe-boat
(b) \qty{1.0}{m} backward.
:::

::: solution exr:noe-boat
(a) A shift of person and boat together along the water changes nothing, so the momentum along the water is kept. It was zero, so the centre of mass stays put. (b) If the boat moves $x$ forward, the person moves $3.0 + x$ in metres, and $\qty{70}{kg}\,(3.0 + x) + \qty{140}{kg}\,x = 0$. So $x = \qty{-1.0}{m}$: the boat moves \qty{1.0}{m} backward, and the person \qty{2.0}{m} forward over the water.
:::

::: answer exr:noe-helix
(b) No; $\ddot\phi = -gb/(a^2 + b^2)$. (c) The angle $\alpha$ with $\tan\alpha = b/a$.
:::

::: solution exr:noe-helix
(a) The screw $\delta\phi = \varepsilon$, $\delta z = b\varepsilon$ leaves $\phi - z/b$ and $\rho$ unchanged, and the speed too. So $\mathcal{L}$ is unchanged. In the coordinates $\rho$, $\psi = \phi - z/b$ and $z$, the screw changes only $z$, which is then cyclic. Its momentum is $\partial\mathcal{L}/\partial\dot z$ at fixed $\dot\psi$, which works out to $P_z + L_z/b$, so $L_z + bP_z$ is kept. (b) On the wire the speed is $\sqrt{a^2 + b^2}\,\dot\phi$, so $\mathcal{L} = \tfrac12 m(a^2 + b^2)\dot\phi^2 - mgb\phi$. The angle appears, so it is not cyclic, and $\ddot\phi = -gb/(a^2 + b^2)$. (c) Along the wire $s = \sqrt{a^2 + b^2}\,\phi$, and $\ddot s = -g\,b/\sqrt{a^2 + b^2} = -g\sin\alpha$, with $\tan\alpha = b/a$. The wire is a slope wound round a cylinder.
:::

::: answer exr:noe-comet
(b) The comet is 59.9 times faster at the near point.
:::

::: solution exr:noe-comet
(a) The gravity of the Sun is unchanged by turns about it. So $L = mrv$ is kept, and at the two points $\mathbf{v}$ is at right angles to $\mathbf{r}$. (b) $v_1/v_2 = r_2/r_1 = 35.1/0.586 = 59.9$. (c) No: for the same two distances, the ratio follows from $L$ and nothing else. A heavier Sun changes both speeds, not their ratio.
:::

::: answer exr:noe-cone-circle
(a) \qty{0.147}{m}.
:::

::: solution exr:noe-cone-circle
(a) A level circle needs $v^2 = gz$, so $z = (\qty{1.2}{m/s})^2/\qty{9.81}{m/s^2} = \qty{0.147}{m}$. (b) With $L_z$ fixed, the speed round grows as the bead goes down, as $z_0/z$. Its kinetic energy round the cone grows faster than gravity gives energy, so the bead slows in its motion down the cone and turns back. In the language of @sec:noe-cyclic, the circle sits at the minimum of $U_\mathrm{eff}$.
:::

::: answer exr:noe-euler-k
(c) $K_2 = \tfrac12 m(\dot x^2 + \dot y^2)$, $K_1 = mu\dot x$, $K_0 = \tfrac12 mu^2$.
:::

::: solution exr:noe-euler-k
(a) With $a_{jk} = a_{kj}$, $\partial K_2/\partial\dot q_j = \sum_k a_{jk}\dot q_k$, so $\sum_j\dot q_j\,\partial K_2/\partial\dot q_j = \sum_{jk}a_{jk}\dot q_j\dot q_k = 2K_2$. Also $\partial K_1/\partial\dot q_j = b_j$, so the sum is $K_1$. (b) If $U$ does not depend on the rates, $h = 2K_2 + K_1 - (K_2 + K_1 + K_0 - U) = K_2 - K_0 + U$. (c) The ground velocity is $(\dot x + u, \dot y)$, so $K = \tfrac12 m(\dot x^2 + \dot y^2) + mu\dot x + \tfrac12 mu^2$.
:::

::: answer exr:noe-rod
(a) $h = \qty{-0.156}{mJ}$ for all time; $E$ starts at \qty{0.156}{mJ}. (c) \qty{0.41}{s}, \qty{0.97}{m/s}, \qty{4.69}{mJ}.
:::

::: solution exr:noe-rod
(a) $\mathcal{L} = \tfrac12 m(\dot r^2 + r^2\Omega^2)$, with no $t$ in it, so $h = \tfrac12 m\dot r^2 - \tfrac12 mr^2\Omega^2$ is kept. At the start it is $-\tfrac12 mr_0^2\Omega^2 = \qty{-0.156}{mJ}$. The energy $E = \tfrac12 m(\dot r^2 + r^2\Omega^2) = h + mr^2\Omega^2$ is \qty{0.156}{mJ} at the start. (b) Lagrange's equation is $\ddot r = \Omega^2 r$, and $r_0\cosh\Omega t$ fits it with $\dot r = 0$ at the start. (c) $\cosh\Omega t = 4$ gives $t = \qty{0.41}{s}$. From $h$, $\dot r = \Omega\sqrt{r^2 - r_0^2} = \qty{0.97}{m/s}$. Then $E = h + mr^2\Omega^2 = \qty{4.84}{mJ}$, so the motor has done \qty{4.69}{mJ}.
:::

::: answer exr:noe-hoop-slow
(a) Below. (b) At $30^\circ$ on the other side. (c) \qty{-0.65}{mJ}: the bead does work on the motor.
:::

::: solution exr:noe-hoop-slow
(a) $\Omega_\mathrm{c} = \qty{9.04}{rad/s}$, so \qty{6.0}{rad/s} is below it. (b) Below $\Omega_\mathrm{c}$, $U_\mathrm{eff}$ has one minimum, at the bottom, and it takes the same value at $\theta$ and $-\theta$. So the bead swings to $30^\circ$ on the other side. (c) By @eq:noe-hoop-e-h, $E - h = mR^2\Omega^2\sin^2\theta$, which is \qty{0.648}{mJ} at $30^\circ$ and zero at the bottom. The energy of the bead falls by \qty{0.65}{mJ}. As it moves in toward the axis its $L_z$ falls, and it pushes the hoop forward, so the motor does negative work.
:::

::: answer exr:noe-rising-support
(b) $h = \tfrac12 ml^2\dot\theta^2 - \tfrac12 mu^2 + mg(ut - l\cos\theta)$ and $\mathrm{d}h/\mathrm{d}t = mgu$. (d) No.
:::

::: solution exr:noe-rising-support
(a) The bob moves at $(l\cos\theta\,\dot\theta,\ u + l\sin\theta\,\dot\theta)$, which gives $K$; and $U = mg(ut - l\cos\theta)$. (b) $\partial\mathcal{L}/\partial\dot\theta = ml^2\dot\theta + mul\sin\theta$, so $h = \tfrac12 ml^2\dot\theta^2 - \tfrac12 mu^2 + mg(ut - l\cos\theta)$, and $\mathrm{d}h/\mathrm{d}t = -\partial\mathcal{L}/\partial t = mgu$. (c) The extra terms are $\mathrm{d}F/\mathrm{d}t$ with $F = -mul\cos\theta + \tfrac12 mu^2t - \tfrac12 mgut^2$. (d) The swings are those of a fixed pendulum. The growth of $h$ is the potential energy of the whole pendulum, which rises at $mgu$ as the support lifts it.
:::
