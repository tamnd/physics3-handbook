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

::: answer chk:gyr-nutation
1. Loops. At the start $\dot\phi = \qty{-1}{rad/s}$, backward, but the mean rate is forward, about \qty{5.7}{rad/s}, so $\dot\phi$ must change sign during each nod. In numbers, $b/a = 0.8611$ lies between $u_2 = 0.7724$ and $u_1 = 0.8660$.
2. At a cusp $\dot\theta = \dot\phi = 0$, so the energy of the swing, $\tfrac12 I_1(\dot\theta^2 + \dot\phi^2\sin^2\theta)$, is zero there. Elsewhere it is positive, and it can come only from the weight, so the centre of mass must be lower everywhere else. The cusp is the highest place of the axis.
3. It wakes when the spin falls to 12.87 turns a second, after $\qty{40}{s} \times \log_2(20/12.87) = \qty{25}{s}$.
:::

::: answer chk:gyr-earth
1. The weight pulls the axis of a top away from the vertical, and the Sun and the Moon pull the axis of the Earth toward the pole of the ecliptic. The torque has the opposite sign, so the precession goes the other way, with $\dot\phi = -U'/(p_\psi\sin\theta)$ in both cases.
2. The pull on the bulge is the difference of the pulls on its near and far sides, so it goes as $M/r^3$, not as $M/r^2$. The Sun has $2.7\times10^7$ times the mass of the Moon and is 389 times as far, and $389^3 = 5.9\times10^7$. The ratio is about 2.2.
3. Nothing. The pull of the Moon would keep its direction, and the swing of 18.6 years would vanish. The precession would stay, a little faster, and so would the small swings of half a year and half a month.
:::

::: answer chk:gyr-lab
1. The slow root is lower by the share $I_1\,mgl\sin\delta/(I_3\omega_3)^2 = 0.94\%$.
2. The peaks are spaced by \qty{52}{Hz}, so the rotor turns 52 times a second. The microphone of a phone hears so low a note poorly, and the peak at \qty{52}{Hz} is lost in the noise.
3. No. Each point still has $\Omega = mgl/(I_3\omega_3)$, as long as the spin changes little during one turn, so the slope is $mgl/I_3$ in both runs. The faster run gives fewer points.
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

::: answer exr:gyr-path-kind
(b) $0.8461$, $0.8611$, $0.8660$ and $0.8809$. (c) Loops, loops, cusps and waves.
:::

::: solution exr:gyr-path-kind
(a) By @eq:gyr-momenta, $p_\phi = I_1\dot\phi_0\sin^2\theta_0 + p_\psi u_0$. Divide by $I_1$: $b = \dot\phi_0\sin^2\theta_0 + a u_0$, and divide by $a$.

(b) Here $a = I_3\omega_3/I_1 = \qty{50.27}{rad/s}$ and $\sin^2\theta_0 = 0.25$, so $b/a = 0.8660 + 0.004974\,\dot\phi_0$, with $\dot\phi_0$ in \unit{rad/s}. This gives the four values above.

(c) In all four starts the axis falls from $30^\circ$, so $u_1 = u_0 = 0.8660$. The lower turning points give $u_2 = 0.7257$, $0.7724$, $0.7873$ and $0.8299$. For $-4$ and $-1$, $b/a$ lies between $u_2$ and $u_1$, so $\dot\phi$ changes sign and the axis draws loops. For $0$, $b/a = u_1$, the cusps. For $+3$, $b/a > u_1$, so $\dot\phi$ keeps its sign and the axis draws waves, as in @fig:gyr-paths.
:::

::: answer exr:gyr-cycloid
(a) $\phi = (\beta/2a^2)(at - \sin at)$. (c) At 100 turns a second, $r = \qty{0.062}{mm}$, the arch \qty{0.39}{mm} wide and \qty{0.12}{mm} high. At 20 turns a second, $r = \qty{1.55}{mm}$, \qty{9.8}{mm} wide and \qty{3.1}{mm} high.
:::

::: solution exr:gyr-cycloid
(a) Integrate $\dot\phi = (\beta/2a)(1 - \cos at)$ from $0$: $\phi = (\beta/2a)(t - \sin at/a) = (\beta/2a^2)(at - \sin at)$.

(b) $s = l\sin\theta_0\,\phi = (l\beta\sin\theta_0/2a^2)(at - \sin at)$. By @eq:gyr-fast-nod, $x = (\Delta/2)(1 - \cos at)$ with $\Delta = \beta\sin^2\theta_0/a^2$, so $y = l\,x/\sin\theta_0 = (l\beta\sin\theta_0/2a^2)(1 - \cos at)$. Both have the same $r$, and $(s, y) = r(at - \sin at, 1 - \cos at)$ is the path of a point on the rim of a wheel of radius $r$ that rolls along the circle. The cusps lie on the upper circle, where $y = 0$.

(c) $\beta = 2mgl/I_1 = \qty{523.0}{s^-2}$ and $l = \qty{3.0}{cm}$. At 100 turns a second $a = \qty{251.3}{rad/s}$, so $r/l = 523.0 \times 0.5/(2 \times 251.3^2) = 2.07\times10^{-3}$ and $r = \qty{0.062}{mm}$. The height $2r$ over $l$ is the dip $0.237^\circ$. At 20 turns a second $a$ is a fifth of that and $r$ 25 times as large. There the dip of $5.9^\circ$ is not small, the exact dip is $8.1^\circ$, and the cycloid is only a rough guide to the arches of @fig:gyr-paths (b).
:::

::: answer exr:gyr-sleeping-cone
(a) \qty{288.7}{rad/s}, or 45.95 turns a second. (b) \qty{11.19}{rad/s} and \qty{25.77}{rad/s}. (c) After \qty{15.6}{s}.
:::

::: solution exr:gyr-sleeping-cone
(a) From @exr:gyr-cone, $I_3 = \qty{3.60e-6}{kg m^2}$, $I_1 = \qty{3.06e-5}{kg m^2}$ and $mgl = \qty{8.826e-3}{J}$. @eq:gyr-sleeping gives $\omega_3 > 2\sqrt{I_1\,mgl}/I_3 = 2\sqrt{2.701\times10^{-7}}/(3.60\times10^{-6})\ \unit{rad/s} = \qty{288.7}{rad/s}$.

(b) At 50 turns a second $I_3\omega_3 = \qty{1.131e-3}{kg m^2/s}$. The roots of $I_1\dot\phi^2 - I_3\omega_3\dot\phi + mgl = 0$ are \qty{11.19}{rad/s} and \qty{25.77}{rad/s}. They lie close together, since the spin is only $9\%$ above the limit.

(c) The spin falls to 45.95 turns a second when it has fallen by the factor $0.4595$, so at $t = \qty{20}{s} \times \ln(100/45.95) = \qty{15.6}{s}$. This cone has a small $I_3$ and a long axis. It must spin almost four times as fast as the model top to sleep.
:::

::: answer exr:gyr-near-vertical
(b) $I_1\Omega^2 - I_3\omega_3\Omega + mgl = 0$, with real roots for $I_3^2\omega_3^2 \ge 4I_1\,mgl$. (c) \qty{9.16}{rad/s} and \qty{28.53}{rad/s}. At 12 turns a second, $\gamma = \qty{5.84}{s^-1}$ and the turn \qty{15.08}{rad/s}.
:::

::: hint exr:gyr-near-vertical
With $p_\psi = I_3(\dot\psi + \dot\phi\cos\theta)$, the function $R$ is $\tfrac12 I_1(\dot\theta^2 + \dot\phi^2\sin^2\theta) - p_\psi^2/2I_3 + p_\psi\dot\phi\cos\theta - mgl\cos\theta$. For small $\theta$, $\dot x^2 + \dot y^2 = \dot\theta^2 + \theta^2\dot\phi^2$ and $x\dot y - y\dot x = \theta^2\dot\phi$.
:::

::: solution exr:gyr-near-vertical
(a) The hint gives $R$. For small $\theta$, $\sin^2\theta \approx \theta^2$ and $\cos\theta \approx 1 - \theta^2/2$. The term $p_\psi\dot\phi$ is a total derivative, and $p_\psi^2/2I_3$ and $mgl$ are constants, so all three drop out of the equations. What is left is the $R$ of the exercise. Lagrange's equation for $x$ is $I_1\ddot x + p_\psi\dot y - mgl\,x = 0$, and for $y$ it is $I_1\ddot y - p_\psi\dot x - mgl\,y = 0$. Add $\mathrm{i}$ times the second to the first. Since $\dot y - \mathrm{i}\dot x = -\mathrm{i}\dot\zeta$, this is $I_1\ddot\zeta - \mathrm{i}p_\psi\dot\zeta - mgl\,\zeta = 0$, with $p_\psi = I_3\omega_3$.

(b) With $\zeta = \mathrm{e}^{\mathrm{i}\Omega t}$ the equation becomes $-I_1\Omega^2 + I_3\omega_3\Omega - mgl = 0$. These are the rates of @eq:gyr-two-rates at $\theta = 0$. Both roots are real when $I_3^2\omega_3^2 \ge 4I_1\,mgl$. When the inequality is strict, as in @eq:gyr-sleeping, the roots differ, and a small motion near the vertical is a sum of two circles, gone round at the two rates, that stays small. At equality the root is double, and a part of the motion grows in proportion to $t$.

(c) At 15 turns a second, $I_3\omega_3 = \qty{2.121e-3}{kg m^2/s}$, and the roots are \qty{9.16}{rad/s} and \qty{28.53}{rad/s}. At 12 turns a second, $I_3^2\omega_3^2 = \qty{2.878e-6}{kg^2 m^4/s^2}$ is below $4I_1\,mgl = \qty{3.310e-6}{kg^2 m^4/s^2}$. The roots are $\Omega = I_3\omega_3/2I_1 \pm \mathrm{i}\gamma$, with the real part \qty{15.08}{rad/s} and $\gamma = \qty{5.84}{s^-1}$. One of the two solutions grows as $\mathrm{e}^{\gamma t}$, and the axis spirals out.
:::

::: answer exr:gyr-sun-moon
(a) $2.172$. (b) About 81 000 years. (c) It falls by \qty{0.010}{″/yr}, a share of $3.0\times10^{-4}$.
:::

::: solution exr:gyr-sun-moon
(a) By @eq:gyr-earth-rate each share is proportional to $GM/r^3$. For the Sun this is $n_\odot^2$, and for the Moon $n_\mathrm{m}^2\mu/(1 + \mu)$. Their ratio is $(n_\mathrm{m}/n_\odot)^2\mu/(1 + \mu) = (365.256/27.3217)^2 \times 0.0123000/1.0123000 = 178.72 \times 0.012151 = 2.172$.

(b) With only the Sun, $\Omega = \qty{15.95}{″/yr}$, and a turn takes $1296000/15.95 = 81\,300$ years.

(c) The share of the Moon goes as $1/r^3$, so $\Delta\Omega_\mathrm{m}/\Omega_\mathrm{m} = -3\Delta r/r = -3 \times \qty{38.3}{km}/\qty{384400}{km} = -2.99\times10^{-4}$ in a million years. Of \qty{34.36}{″/yr} that is \qty{0.0103}{″/yr}. The slowing of the spin of the Earth works the other way, and over long times the two must be taken together.
:::

::: answer exr:gyr-earth-moment
(a) $0.3307$. (b) $\rho_\mathrm{m} \approx \qty{4150}{kg/m^3}$ and $\rho_\mathrm{c} \approx \qty{12500}{kg/m^3}$. (c) $C = \qty{8.03e37}{kg m^2}$, $C\omega = \qty{5.86e33}{kg m^2/s}$, and the torque \qty{1.80e22}{N m}, as in M1.
:::

::: solution exr:gyr-earth-moment
(a) $C/(M_\oplus R_\mathrm{e}^2) = J_2/H = 1.0826359/3.273795 = 0.3307$.

(b) Write $k = 0.546$ and $\bar\rho = \qty{5513}{kg/m^3}$. The mass gives $\rho_\mathrm{m} + (\rho_\mathrm{c} - \rho_\mathrm{m})k^3 = \bar\rho$. The moment of a ball is $\tfrac25$ of its mass times the square of its radius, so the moment gives $\tfrac25\left[\rho_\mathrm{m} + (\rho_\mathrm{c} - \rho_\mathrm{m})k^5\right] = 0.3307\,\bar\rho$. With $k^3 = 0.1628$ and $k^5 = 0.0485$, divide the second by $\tfrac25$ and take it from the first: $(\rho_\mathrm{c} - \rho_\mathrm{m})(k^3 - k^5) = (1 - 0.3307/0.4)\,\bar\rho$, so $\rho_\mathrm{c} - \rho_\mathrm{m} = \qty{8360}{kg/m^3}$. Then $\rho_\mathrm{m} = \qty{4150}{kg/m^3}$ and $\rho_\mathrm{c} = \qty{12500}{kg/m^3}$. The real core and mantle are not uniform, but the model shows that a value well below $0.4$ needs a core about three times as dense as the mantle.

(c) $M_\oplus R_\mathrm{e}^2 = \qty{2.430e38}{kg m^2}$, so $C = \qty{8.03e37}{kg m^2}$ and $C\omega = \qty{5.86e33}{kg m^2/s}$. The rate \qty{50.385}{″/yr} is \qty{7.74e-12}{rad/s}, and the torque is $C\omega\,\Omega\sin\varepsilon = \qty{1.80e22}{N m}$. M1 found the same torque from the same rate.
:::

::: answer exr:gyr-moon-nod
(c) $\Delta\varepsilon = \Omega_\mathrm{m}\sin i/\nu = \qty{9.13}{″}$ and $\Delta\phi = 2\Delta\varepsilon\cot2\varepsilon = \qty{17.09}{″}$.
:::

::: hint exr:gyr-moon-nod
In (b) the first-order part of $\dot{\mathbf{s}}$ is $-\kappa\left[(\boldsymbol\delta\cdot\mathbf{s})\,\hat{\mathbf{z}}\times\mathbf{s} + \cos\varepsilon\,\boldsymbol\delta\times\mathbf{s}\right]$. At the given instant $\partial\mathbf{s}/\partial\varepsilon = (0, -\cos\varepsilon, -\sin\varepsilon)$ and $\hat{\mathbf{z}}\times\mathbf{s} = (\sin\varepsilon, 0, 0)$.
:::

::: solution exr:gyr-moon-nod
(a) With $\mathbf{p} = \hat{\mathbf{z}}$, $\dot{\mathbf{s}} = -\kappa\cos\varepsilon\,\hat{\mathbf{z}}\times\mathbf{s}$. This is a turn of $\mathbf{s}$ about $\hat{\mathbf{z}}$ at the rate $-\kappa\cos\varepsilon$, at a fixed tilt. It is the backward precession at $\Omega_\mathrm{m} = \kappa\cos\varepsilon$.

(b) Here $\boldsymbol\delta\cdot\mathbf{s} = -i\sin\varepsilon\sin N$ and $\boldsymbol\delta\times\mathbf{s} = i(\cos\varepsilon\sin N, -\cos\varepsilon\cos N, -\sin\varepsilon\cos N)$. The first-order part of $\dot{\mathbf{s}}$ of the hint has the $x$ part $-\kappa i\sin N(\cos^2\varepsilon - \sin^2\varepsilon) = -\kappa i\cos2\varepsilon\sin N$. Its $y$ and $z$ parts are $-\kappa i\cos\varepsilon\cos N\,(-\cos\varepsilon, -\sin\varepsilon)$, which is $-\kappa i\cos\varepsilon\cos N$ times $\partial\mathbf{s}/\partial\varepsilon$. So $\dot\varepsilon = -\Omega_\mathrm{m} i\cos N$. A turn by $\mathrm{d}\phi$ about $\hat{\mathbf{z}}$ moves $\mathbf{s}$ by $\sin\varepsilon\,\mathrm{d}\phi$ along $x$, so $\dot\phi = -\kappa i\cos2\varepsilon\sin N/\sin\varepsilon = -2\Omega_\mathrm{m} i\cot2\varepsilon\sin N$.

(c) With $N = N_0 - \nu t$, $\int\cos N\,\mathrm{d}t = -\sin N/\nu$ and $\int\sin N\,\mathrm{d}t = \cos N/\nu$. So $\varepsilon$ swings as $(\Omega_\mathrm{m} i/\nu)\sin N$ and $\phi$ as $-(2\Omega_\mathrm{m} i\cot2\varepsilon/\nu)\cos N$, which is @eq:gyr-earth-nod. With $\Omega_\mathrm{m} = \qty{34.36}{″/yr}$, $\sin i = 0.0897$ (to the first order $i$ and $\sin i$ agree, and @eq:gyr-earth-nod writes $\sin i$) and $\nu = \qty{0.3376}{rad/yr}$, $\Delta\varepsilon = \qty{9.13}{″}$, and with $2\cot2\varepsilon = 1.869$, $\Delta\phi = \qty{17.09}{″}$.
:::

::: answer exr:gyr-hum
(a) 47 turns a second, $\omega_3 = \qty{295.3}{rad/s}$. (b) $T = \qty{2.16}{s}$, and a dip of $4.5^\circ$. (c) The microphone of a phone hears low notes poorly.
:::

::: solution exr:gyr-hum
(a) The peaks stand at 47, 94, 141 and \qty{188}{Hz}, spaced by \qty{47}{Hz}. The rotor turns 47 times a second, and $\omega_3 = 2\pi \times 47 = \qty{295.3}{rad/s}$.

(b) $\Omega = (mgl/I_3)/\omega_3 = 858.1/295.3\ \unit{rad/s} = \qty{2.906}{rad/s}$, and $T = 2\pi/\Omega = \qty{2.16}{s}$. The dip is $2I_1\,mgl/(I_3\omega_3)^2 = 2 \times 9.6\times10^{-5} \times 0.02059/(7.087\times10^{-3})^2 = \qty{0.0787}{rad}$, or $4.5^\circ$.

(c) The shaking of the rotor is strongest at its turning rate, but a small microphone answers weakly to notes as low as \qty{47}{Hz}. The second harmonic, at \qty{94}{Hz}, is heard better. So read the spin from the spacing of the peaks.
:::

::: answer exr:gyr-lab-tilt
(a) At 80 turns a second \qty{1.719}{rad/s} against \qty{1.707}{rad/s}, $0.7\%$ high. At 40, \qty{3.512}{rad/s} against \qty{3.414}{rad/s}, $2.9\%$ high. (b) Too small, by about $2\%$. (c) The rates are low, and $I_3$ comes out about $2\%$ too large.
:::

::: solution exr:gyr-lab-tilt
(a) With $\cos\theta = 0.5$, @eq:gyr-two-rates gives the slow roots \qty{1.719}{rad/s} at 80 turns a second and \qty{3.512}{rad/s} at 40. The rule gives $858.1/\omega_3$, or \qty{1.707}{rad/s} and \qty{3.414}{rad/s}. The share is close to $I_1\,mgl\cos\theta/(I_3\omega_3)^2$, which grows as $1/\omega_3^2$.

(b) All the points lie above the line $mgl/(I_3\omega_3)$, and more so at the slow end, where $1/\omega_3$ is large and weighs most in a fit through zero. For a run that slows as in @fig:gyr-lab-run from 80 to 40 turns a second, the fitted slope is \qty{873}{s^-2} instead of \qty{858}{s^-2}, so $I_3 = mgl/s$ comes out $1.7\%$ too small. The points also curve up a little, away from a straight line.

(c) Below the level $\cos\theta = -0.5$, and the shares change sign. The slope comes out \qty{844}{s^-2}, and $I_3$ $1.7\%$ too large. A level axle avoids both, since at $\theta = 90^\circ$ @eq:gyr-level holds exactly.
:::
