---
title: Exercises
---

## Euler angles

::: exercise exr:gyr-matrix {level=1 kind=computation}
(a) Multiply out @eq:gyr-euler-matrix for $\phi = 90^\circ$, $\theta = 90^\circ$ and $\psi = 0$. Say where the body axes $\mathbf{e}_1$, $\mathbf{e}_2$ and $\mathbf{e}_3$ point. (b) Check $\mathbf{e}_3$ and $\mathbf{n}$ against @eq:gyr-axis. (c) For general angles, find the third column of $\mathsf{R}_z(\phi)\,\mathsf{R}_x(\theta)$, and explain why $\mathsf{R}_z(\psi)$ does not change it.
:::

::: exercise exr:gyr-omega-room {level=2 kind=derivation}
(a) Use @eq:gyr-axis to write $\boldsymbol\omega$ of @eq:gyr-omega-sum in room components. (b) Show that $\lvert\boldsymbol\omega\rvert^2 = \dot\phi^2 + \dot\theta^2 + \dot\psi^2 + 2\dot\phi\dot\psi\cos\theta$. (c) Get the same sum from the body components of @eq:gyr-omega.
:::

::: exercise exr:gyr-gimbal {level=2 kind=computation}
A camera on a gimbal mount points almost straight up, with $\theta = 2.0^\circ$ and $\psi = 0$. It must turn at \qty{0.10}{rad/s} about the level line at right angles to $n$. (a) Write that line with @eq:gyr-axis as a sum of $\hat{\mathbf{z}}$ and $\mathbf{e}_3$. (b) Find the rates $\dot\phi$, $\dot\theta$ and $\dot\psi$ that give this turn. (c) What happens to them as $\theta \to 0$? Relate your answer to @eq:gyr-gimbal-det.
:::

## The heavy top

::: exercise exr:gyr-torque {level=2 kind=derivation}
Show without Lagrange's equations that the torque @eq:gyr-torque keeps $L_z$ and $\mathbf{L}\cdot\mathbf{e}_3$ constant. (a) Show that $\boldsymbol\tau\cdot\hat{\mathbf{z}} = 0$. (b) For a symmetric top write $\mathbf{L} = I_1\boldsymbol\omega + (I_3 - I_1)\,\omega_3\mathbf{e}_3$. Use $\dot{\mathbf{e}}_3 = \boldsymbol\omega\times\mathbf{e}_3$ to show that $\mathbf{L}\cdot\dot{\mathbf{e}}_3 = 0$. (c) Conclude that $\mathrm{d}(\mathbf{L}\cdot\mathbf{e}_3)/\mathrm{d}t = 0$. Which step fails for $I_1 \ne I_2$?
:::

::: exercise exr:gyr-hanging {level=2 kind=computation}
A top hangs from its tip, with its centre of mass below it, so $\theta > 90^\circ$. (a) Show that @eq:gyr-steady then has two real roots of opposite sign for every spin. (b) Find both for the model top at 100 turns a second and $\theta = 120^\circ$. Compare the slow one with $mgl/(I_3\omega_3)$. (c) Find the rate for $\omega_3 = 0$, and show that it is the rate of a conical pendulum.
:::

## One coordinate left

::: exercise exr:gyr-turning {level=2 kind=computation}
The model top spins at 100 turns a second. It is started at $\theta_0 = 30^\circ$ with $\dot\theta = 0$ and $\dot\phi = \qty{2.0}{rad/s}$, about twice the slow rate. (a) Use @eq:gyr-theta to find whether the axis first rises or falls. (b) Show that $u_0 = \cos\theta_0$ is a root of @eq:gyr-cubic. (c) Find the other turning point, with a computer or by hand for a fast top.
:::

::: exercise exr:gyr-period {level=3 kind=derivation}
For the top let go at rest, @ex:gyr-let-go found $f(u) = \beta(u_0 - u)(u - u_2)(u_3 - u)$. (a) Put $u = u_2 + (u_0 - u_2)\sin^2 s$ and show that $\int_{u_2}^{u_0}\mathrm{d}u/\sqrt{(u_0 - u)(u - u_2)} = \pi$. (b) For a fast top $u_3 \gg u_0$. Show that @eq:gyr-nod-period then gives $T_\theta \approx 2\pi I_1/(I_3\omega_3)$. (c) Evaluate it at 100 and at 20 turns a second, and compare with the exact periods \qty{0.0252}{s} and \qty{0.153}{s}.
:::

## Steady precession

::: exercise exr:gyr-predict-check {level=1 kind=computation}
The two tops of @fig:gyr-predict are model tops at $30^\circ$, spinning at 25 and at 50 turns a second. (a) Find the slow rate of each from @eq:gyr-two-rates, and the time of one turn. (b) Find the ratio of the two rates. Why is it not exactly 2? (c) Find the fast rates and their ratio.
:::

::: exercise exr:gyr-cone {level=2 kind=computation}
A solid cone of \qty{30}{g} spins on its point (@fig:gyr-exr-cone). Its height is $h = \qty{4.0}{cm}$ and the radius of its base $R = \qty{2.0}{cm}$. About its axis $I_3 = \tfrac{3}{10}mR^2$, and about a line through the tip at right angles to the axis $I_1 = \tfrac35 m\left(\tfrac14 R^2 + h^2\right)$. The centre of mass is at $l = \tfrac34 h$ from the tip. (a) Find $I_3$, $I_1$ and $mgl$. (b) It spins at 50 turns a second with its axis at $20^\circ$. Find $\omega_\mathrm{min}$ and both rates of steady precession. (c) Compare the slow rate with $mgl/(I_3\omega_3)$. Why does the rule of M1 fail so badly for this top?
:::

::: figure fig:gyr-exr-cone {fig=m3-08-exr-cone width=0.4}
A solid cone of height $h$ and base radius $R$ spinning on its point $O$. Its centre of mass $C$ lies on the axis at $l = \tfrac34 h$ from $O$.
:::

::: exercise exr:gyr-wheel {level=1 kind=computation}
The bicycle wheel of @ex:bicycle-wheel-precession has $I_3 = \qty{0.18}{kg m^2}$, $m = \qty{2.0}{kg}$ and $d = \qty{0.20}{m}$, and spins at \qty{62.8}{rad/s}. All its mass is in the rim, so its moment about a diameter is $\tfrac12 I_3$. (a) Find $I_1$ about the point where the string holds the axle. (b) Find the slow rate of steady precession with the axle $30^\circ$ above the level and $30^\circ$ below it. (c) Compare both with \qty{0.347}{rad/s}. Was M1 right that the tilt does not change the rate?
:::
