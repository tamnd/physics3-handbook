---
title: Solutions
---

## Check yourself

::: answer chk:gyr-ready
1. The angular velocities add, so $\boldsymbol\omega = \Omega\,\hat{\mathbf{z}} + \omega\,\hat{\mathbf{x}} = (\omega, 0, \Omega)$.
2. About the rod, $\tfrac12 mR^2$. About the line through the end, $\tfrac14 mR^2 + ml^2$, by the parallel axis rule.
3. The angle $\phi$ is cyclic, and its momentum $p_\phi = mr^2\dot\phi$ is constant.
4. $E = \tfrac12 m\dot r^2 + p_\phi^2/(2mr^2) + U(r)$. The function $p_\phi^2/(2mr^2) + U(r)$ plays the part of the potential.
5. $\Omega = Mgd/(I\omega) = (2.0 \times 9.807 \times 0.20)/(0.18 \times 62.8)\ \unit{rad/s} = \qty{0.347}{rad/s}$.
:::

::: answer chk:gyr-euler-angles
1. $\mathsf{R}_x(90^\circ) = \mathsf{R}_z(0)\,\mathsf{R}_x(90^\circ)\,\mathsf{R}_z(0)$, so $\phi = 0$, $\theta = 90^\circ$ and $\psi = 0$. The line of nodes lies along $x$.
2. Any rates with $\dot\phi + \dot\psi = \Omega$. At $\theta = 0$ only the sum counts, which is the gimbal lock of the upright top.
3. $\omega_1^2 + \omega_2^2 = \dot\theta^2$, and $\omega_3 = 0$.
:::

::: answer chk:gyr-lagrangian
1. $p_\phi$ is still constant, since the torque of the weight has no part along $z$. $p_\psi$ is not, since $\psi$ now appears in $K$.
2. Both are zero, since $\omega_3 = 0$ and $\dot\phi = 0$. They stay zero, so the axis does not go round. The top falls over in a vertical plane, like a pendulum turned upside down.
3. The middle term, $-I_3\omega_3\dot\phi\sin\theta$. The slow precession turns round with the spin, so the product $\omega_3\dot\phi$ keeps its sign and the term still lifts the axis.
:::

::: answer chk:gyr-effective
1. In $\mathcal{L}$ the term of the swing is part of $K$, with a plus sign. Put in there, it acts as minus a potential. The barrier at the vertical turns into a pit, which would draw the axis toward the vertical.
2. Since $(1 - \cos\theta)/\sin\theta = \tan(\theta/2)$, the potential is $V = p_\psi^2\tan^2(\theta/2)/2I_1 + mgl\cos\theta$, and $V(0) = mgl$ is finite. The axis can reach the vertical and stand there. Whether it stays there is a question of the spin.
3. The two turning points coincide, so the tilt stays fixed. The axis precesses steadily.
:::

::: answer chk:gyr-precession
1. $mgl/(I_3\omega_3) = 0.01471/(2.25\times10^{-5} \times 314.2)\ \unit{rad/s} = \qty{2.08}{rad/s}$. The exact slow root is \qty{2.11}{rad/s}.
2. The torque $mgl\sin\theta$ and the level part of $\mathbf{L}$ that it turns, $I_3\omega_3\sin\theta$, both carry the factor $\sin\theta$. Their ratio, the rate, does not.
3. $\omega_\mathrm{min} = 2\sqrt{I_1\,mgl\cos60^\circ}/I_3 = \qty{57.2}{rad/s}$, or 9.1 turns a second.
:::

## Exercises

::: answer exr:gyr-matrix
(a) $\mathbf{e}_1 = (0, 1, 0)$, $\mathbf{e}_2 = (0, 0, 1)$, $\mathbf{e}_3 = (1, 0, 0)$. (c) $(\sin\theta\sin\phi, -\sin\theta\cos\phi, \cos\theta)$.
:::

::: solution exr:gyr-matrix
(a) With $\mathsf{R}_z(90^\circ)$ having the rows $(0, -1, 0)$, $(1, 0, 0)$, $(0, 0, 1)$, and $\mathsf{R}_x(90^\circ)$ the rows $(1, 0, 0)$, $(0, 0, -1)$, $(0, 1, 0)$, the product has the rows $(0, 0, 1)$, $(1, 0, 0)$, $(0, 1, 0)$. Its columns are the body axes: $\mathbf{e}_1$ along $y$, $\mathbf{e}_2$ along $z$ and $\mathbf{e}_3$ along $x$.

(b) @eq:gyr-axis gives $\mathbf{e}_3 = (\sin90^\circ\sin90^\circ, -\sin90^\circ\cos90^\circ, \cos90^\circ) = (1, 0, 0)$ and $\mathbf{n} = (0, 1, 0)$. With $\psi = 0$ the last turn does nothing, so $\mathbf{e}_1 = \mathbf{n}$, as found.

(c) $\mathsf{R}_x(\theta)$ sends $(0, 0, 1)$ to $(0, -\sin\theta, \cos\theta)$, and $\mathsf{R}_z(\phi)$ sends that to $(\sin\theta\sin\phi, -\sin\theta\cos\phi, \cos\theta)$. The third column of $\mathsf{R}$ is $\mathsf{R}$ applied to $(0, 0, 1)$. $\mathsf{R}_z(\psi)$ leaves $(0, 0, 1)$ as it is, since it turns about that same axis.
:::

::: answer exr:gyr-omega-room
(a) $\boldsymbol\omega = (\dot\theta\cos\phi + \dot\psi\sin\theta\sin\phi,\ \dot\theta\sin\phi - \dot\psi\sin\theta\cos\phi,\ \dot\phi + \dot\psi\cos\theta)$.
:::

::: solution exr:gyr-omega-room
(a) Put $\hat{\mathbf{z}} = (0, 0, 1)$ and $\mathbf{n}$ and $\mathbf{e}_3$ from @eq:gyr-axis into @eq:gyr-omega-sum, and add the components.

(b) The unit vectors obey $\mathbf{n}\cdot\hat{\mathbf{z}} = 0$, $\mathbf{n}\cdot\mathbf{e}_3 = 0$ and $\hat{\mathbf{z}}\cdot\mathbf{e}_3 = \cos\theta$. So the square of the sum has only one cross term, $2\dot\phi\dot\psi\cos\theta$.

(c) @eq:gyr-omega-across gives $\omega_1^2 + \omega_2^2 = \dot\theta^2 + \dot\phi^2\sin^2\theta$, and $\omega_3^2 = \dot\phi^2\cos^2\theta + 2\dot\phi\dot\psi\cos\theta + \dot\psi^2$. Their sum is the same, since $\sin^2\theta + \cos^2\theta = 1$. The size of $\boldsymbol\omega$ does not depend on the axes.
:::

::: answer exr:gyr-gimbal
(b) $\dot\theta = 0$, $\dot\phi = \qty{2.86}{rad/s}$, $\dot\psi = \qty{-2.87}{rad/s}$. (c) Both grow as $1/\theta$ without bound.
:::

::: solution exr:gyr-gimbal
(a) Call the level line $\mathbf{m} = \hat{\mathbf{z}}\times\mathbf{n} = (-\sin\phi, \cos\phi, 0)$. @eq:gyr-axis reads $\mathbf{e}_3 = \cos\theta\,\hat{\mathbf{z}} - \sin\theta\,\mathbf{m}$, so $\mathbf{m} = (\cos\theta\,\hat{\mathbf{z}} - \mathbf{e}_3)/\sin\theta$.

(b) The turn is $\boldsymbol\omega = 0.10\,\mathbf{m}$. Match it with @eq:gyr-omega-sum. There is no part along $\mathbf{n}$, so $\dot\theta = 0$. Then $\dot\phi = 0.10\cos\theta/\sin\theta = \qty{2.86}{rad/s}$ and $\dot\psi = -0.10/\sin\theta = \qty{-2.87}{rad/s}$. The outer ring and the camera must turn fast in opposite senses to give a slow turn.

(c) As $\theta \to 0$ both rates grow as $0.10/\theta$, without bound. At $\theta = 0$ the turn about $\mathbf{m}$ cannot be made at all. This is the zero of the determinant $-\sin\theta$ of @eq:gyr-gimbal-det.
:::

::: answer exr:gyr-torque
(c) The step $\mathbf{L} = I_1\boldsymbol\omega + (I_3 - I_1)\,\omega_3\mathbf{e}_3$ needs $I_1 = I_2$.
:::

::: solution exr:gyr-torque
(a) $\boldsymbol\tau = mgl\sin\theta\,\mathbf{n}$, and $\mathbf{n}$ lies in the floor, so $\boldsymbol\tau\cdot\hat{\mathbf{z}} = 0$. Since $\hat{\mathbf{z}}$ is fixed, $\mathrm{d}L_z/\mathrm{d}t = \tau_z = 0$.

(b) In body axes $\mathbf{L} = (I_1\omega_1, I_1\omega_2, I_3\omega_3)$, which is $I_1\boldsymbol\omega + (I_3 - I_1)\,\omega_3\mathbf{e}_3$. Then $\mathbf{L}\cdot(\boldsymbol\omega\times\mathbf{e}_3) = I_1\boldsymbol\omega\cdot(\boldsymbol\omega\times\mathbf{e}_3) + (I_3 - I_1)\,\omega_3\,\mathbf{e}_3\cdot(\boldsymbol\omega\times\mathbf{e}_3)$. Both triple products have a vector twice, so both vanish.

(c) $\mathrm{d}(\mathbf{L}\cdot\mathbf{e}_3)/\mathrm{d}t = \boldsymbol\tau\cdot\mathbf{e}_3 + \mathbf{L}\cdot\dot{\mathbf{e}}_3 = 0 + 0$, since $\mathbf{n}$ is at right angles to $\mathbf{e}_3$. With $I_1 \ne I_2$, $\mathbf{L}$ is not a sum of $\boldsymbol\omega$ and $\mathbf{e}_3$, and $\mathbf{L}\cdot\dot{\mathbf{e}}_3$ need not vanish.
:::

::: answer exr:gyr-hanging
(b) \qty{1.0384}{rad/s} and \qty{-503.7}{rad/s}. (c) \qty{22.9}{rad/s}, $\dot\phi^2 = mgl/(I_1\lvert\cos\theta\rvert)$.
:::

::: solution exr:gyr-hanging
(a) For $\cos\theta < 0$ the term under the root of @eq:gyr-two-rates is $I_3^2\omega_3^2 + 4I_1\,mgl\lvert\cos\theta\rvert > 0$. The product of the roots is $mgl/(I_1\cos\theta) < 0$, so they have opposite signs.

(b) With $I_3\omega_3 = \qty{0.014137}{kg m^2/s}$ and $\cos\theta = -0.5$, @eq:gyr-two-rates gives \qty{1.0384}{rad/s} and \qty{-503.7}{rad/s}. The rule $mgl/(I_3\omega_3)$ gives \qty{1.0405}{rad/s}, now a little high. Hanging or standing, the slow rate keeps its sense.

(c) With $\omega_3 = 0$, @eq:gyr-steady gives $\dot\phi^2 = mgl/(I_1\lvert\cos\theta\rvert) = 0.01471/(5.625\times10^{-5} \times 0.5)\ \unit{s^-2}$, so $\dot\phi = \qty{22.9}{rad/s}$. For a point mass on a light rod $I_1 = ml^2$, and this is $\dot\phi^2 = g/(l\cos\alpha)$, with $\alpha = 180^\circ - \theta$ the angle from the downward vertical. That is the conical pendulum.
:::

::: answer exr:gyr-turning
(a) It rises, with $\ddot\theta = \qty{-119}{rad/s^2}$. (c) $\theta_1 = 29.78^\circ$.
:::

::: solution exr:gyr-turning
(a) @eq:gyr-theta gives $I_1\ddot\theta = \sin\theta_0\left(I_1\dot\phi^2\cos\theta_0 - I_3\omega_3\dot\phi + mgl\right) = 0.5\,(0.00019 - 0.02827 + 0.01471)\ \unit{J}$. So $\ddot\theta = \qty{-119}{rad/s^2}$, and the axis rises. It goes round faster than the slow rate, so the spin term wins over the weight.

(b) With $\dot\theta = 0$ at the start, $\dot u = 0$ there, so $f(u_0) = \dot u^2 = 0$.

(c) A computer finds the other root of @eq:gyr-cubic at $u_1 = 0.86793$, so $\theta_1 = 29.78^\circ$. By hand, for a fast top: near $u_0$, $f(u) \approx f'(u_0)(u - u_0) - a^2(u - u_0)^2$. Here $f'(u_0) = 2\ddot u_0 = -2\sin\theta_0\,\ddot\theta_0$. So $\theta_1 - \theta_0 \approx 2\ddot\theta_0/a^2 = 2 \times (-119)/251.3^2 = \qty{-3.76e-3}{rad}$, or $-0.216^\circ$. The axis nods between $29.78^\circ$ and $30^\circ$.
:::

::: answer exr:gyr-period
(b) $T_\theta \approx 2\pi/\sqrt{\beta u_3} \approx 2\pi/a$. (c) \qty{0.0250}{s} and \qty{0.125}{s}.
:::

::: hint exr:gyr-period
For (a), the substitution turns the square root into $(u_0 - u_2)\sin s\cos s$. For (b), take $u_3 - u \approx u_3$ and use $u_3 \approx 2\lambda$ from @ex:gyr-let-go.
:::

::: solution exr:gyr-period
(a) With $u = u_2 + (u_0 - u_2)\sin^2 s$, $\mathrm{d}u = 2(u_0 - u_2)\sin s\cos s\,\mathrm{d}s$, and $(u_0 - u)(u - u_2) = (u_0 - u_2)^2\sin^2 s\cos^2 s$. The integrand becomes $2\,\mathrm{d}s$, from $s = 0$ to $\pi/2$, and the integral is $\pi$.

(b) For $u_3 \gg u_0$ the factor $u_3 - u$ is nearly $u_3$ over the range. So $T_\theta = 2\pi/\sqrt{\beta u_3}$. In @ex:gyr-let-go, $u_3 \approx 2\lambda = a^2/\beta$, so $\beta u_3 \approx a^2$, and $T_\theta \approx 2\pi/a = 2\pi I_1/(I_3\omega_3)$.

(c) At 100 turns a second $a = \qty{251.3}{s^-1}$ and $T_\theta \approx \qty{0.0250}{s}$, against the exact \qty{0.0252}{s}. At 20 turns a second $a = \qty{50.27}{s^-1}$ and $T_\theta \approx \qty{0.125}{s}$, against \qty{0.153}{s}. The fast rule falls short at the slow spin, as the dip did.
:::

::: answer exr:gyr-predict-check
(a) \qty{4.433}{rad/s} in \qty{1.417}{s}, and \qty{2.112}{rad/s} in \qty{2.975}{s}. (b) $2.099$. (c) \qty{68.12}{rad/s} and \qty{142.99}{rad/s}, again in the ratio $2.099$.
:::

::: solution exr:gyr-predict-check
(a) At 25 turns a second $\omega_3 = \qty{157.08}{rad/s}$, and @eq:gyr-two-rates gives $\dot\phi_- = \qty{4.433}{rad/s}$, a turn in \qty{1.417}{s}. At 50 turns a second $\dot\phi_- = \qty{2.112}{rad/s}$, a turn in \qty{2.975}{s}.

(b) The ratio is $4.433/2.112 = 2.099$. The slow root exceeds $mgl/(I_3\omega_3)$ by the share $I_1\,mgl\cos\theta/(I_3\omega_3)^2$, which is $5.7\%$ at the slower spin and $1.4\%$ at the faster. So halving the spin a little more than doubles the rate.

(c) $\dot\phi_+ = \qty{68.12}{rad/s}$ and \qty{142.99}{rad/s}. The product of the two roots does not depend on the spin. So the fast rates have the same ratio as the slow ones, the other way round.
:::

::: answer exr:gyr-cone
(a) $I_3 = \qty{3.60e-6}{kg m^2}$, $I_1 = \qty{3.06e-5}{kg m^2}$, $mgl = \qty{8.83e-3}{J}$. (b) $\omega_\mathrm{min} = \qty{279.9}{rad/s}$, rates \qty{10.73}{rad/s} and \qty{28.60}{rad/s}. (c) \qty{7.80}{rad/s}, $27\%$ low.
:::

::: solution exr:gyr-cone
(a) $I_3 = 0.3 \times 0.030 \times 0.020^2\ \unit{kg m^2} = \qty{3.60e-6}{kg m^2}$. $I_1 = 0.6 \times 0.030 \times (1.0 + 16)\times10^{-4}\ \unit{kg m^2} = \qty{3.06e-5}{kg m^2}$. With $l = \qty{3.0}{cm}$, $mgl = \qty{8.83e-3}{J}$.

(b) @eq:gyr-least-spin gives $\omega_\mathrm{min} = 2\sqrt{I_1\,mgl\cos20^\circ}/I_3 = \qty{279.9}{rad/s}$. The spin is $2\pi \times 50 = \qty{314.2}{rad/s}$, only $12\%$ above it. @eq:gyr-two-rates gives \qty{10.73}{rad/s} and \qty{28.60}{rad/s}.

(c) The rule of M1 gives $mgl/(I_3\omega_3) = \qty{7.80}{rad/s}$, $27\%$ below the slow root. The cone is a long body about its tip, with $I_1 = 8.5\,I_3$, and a small $I_3$ needs a large spin. At 50 turns a second it is far from a fast top, and the two rates have nearly met.
:::

::: answer exr:gyr-wheel
(a) \qty{0.170}{kg m^2}. (b) \qty{0.3479}{rad/s} above the level and \qty{0.3461}{rad/s} below. (c) Both within $0.3\%$ of \qty{0.347}{rad/s}.
:::

::: solution exr:gyr-wheel
(a) $I_1 = \tfrac12 I_3 + md^2 = 0.090 + 2.0 \times 0.20^2 = \qty{0.170}{kg m^2}$.

(b) Here $I_3\omega_3 = \qty{11.30}{kg m^2/s}$ and $mgl = \qty{3.923}{J}$. Above the level $\theta = 60^\circ$, and @eq:gyr-two-rates gives \qty{0.3479}{rad/s}. Below it $\theta = 120^\circ$, and the slow root is \qty{0.3461}{rad/s}.

(c) The rule of M1 gives \qty{0.3470}{rad/s}. The tilt changes the rate by $\pm0.26\%$, the share $I_1\,mgl\cos\theta/(I_3\omega_3)^2$. M1 was right for this fast wheel, to a few parts in a thousand.
:::
