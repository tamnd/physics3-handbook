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

## Nutation

::: exercise exr:gyr-path-kind {level=1 kind=computation}
A top is started at the tilt $\theta_0$ with $\dot\theta = 0$ and the rate $\dot\phi_0$. (a) Use @eq:gyr-momenta to show that $b/a = u_0 + \dot\phi_0\sin^2\theta_0/a$, with $a = I_3\omega_3/I_1$. (b) The model top spins at 20 turns a second at $\theta_0 = 30^\circ$. Find $b/a$ for $\dot\phi_0 = -4$, $-1$, $0$ and $\qty{3}{rad/s}$. (c) The lower turning tilts of the four starts are $43.47^\circ$, $39.43^\circ$, $38.06^\circ$ and $33.91^\circ$. Say for each whether the axis draws loops, cusps or waves.
:::

::: exercise exr:gyr-cycloid {level=2 kind=derivation}
Take the fast top let go at rest of @eq:gyr-fast-nod. (a) Integrate $\dot\phi$ to find $\phi(t)$, with $\phi(0) = 0$. (b) The end of the axis, at the distance $l$ from the tip, moves along its circle by $s = l\sin\theta_0\,\phi$ and drops by $y = l\,x/\sin\theta_0$. Show that $s = r(at - \sin at)$ and $y = r(1 - \cos at)$ with one and the same $r = l\beta\sin\theta_0/(2a^2)$, so the path is a cycloid. (c) Find $r$, the width $2\pi r$ and the height $2r$ of one arch for the model top at 100 and at 20 turns a second.
:::

::: exercise exr:gyr-sleeping-cone {level=2 kind=computation}
The cone of @exr:gyr-cone spins upright on its point. (a) Find the least spin at which it can sleep. (b) At 50 turns a second, find the two rates at which its axis circles after a small push. (c) It is set down at 100 turns a second, and friction slows it by the factor $\mathrm{e}$ every \qty{20}{s}. When does it wake?
:::

::: exercise exr:gyr-near-vertical {level=3 kind=derivation}
Near the vertical, describe the axis by the complex number $\zeta = \theta\,\mathrm{e}^{\mathrm{i}\phi}$, the place of its end seen from above. (a) Hold $p_\psi$ fixed and remove $\psi$ by the rule of Routh: the function $R = \mathcal{L} - p_\psi\dot\psi$, with $\dot\psi$ written through $p_\psi$, serves as the Lagrangian of $\theta$ and $\phi$. Unlike $\mathcal{L}$ with $\dot\psi$ put in (@sec:noe-cyclic), it gives the right signs. Show that, to the second order in $\theta$ and up to a constant and a total derivative, $R = \tfrac12 I_1(\dot x^2 + \dot y^2) - \tfrac12 p_\psi(x\dot y - y\dot x) + \tfrac12 mgl(x^2 + y^2)$, with $x = \theta\cos\phi$ and $y = \theta\sin\phi$. Derive from it $I_1\ddot\zeta - \mathrm{i}I_3\omega_3\dot\zeta - mgl\,\zeta = 0$. (b) Try $\zeta = \mathrm{e}^{\mathrm{i}\Omega t}$ and find the equation for $\Omega$. When are both roots real? (c) For the model top, find the roots at 15 turns a second, and the growth rate and the rate of turn at 12 turns a second.
:::

## The Earth

::: exercise exr:gyr-sun-moon {level=1 kind=computation}
(a) Show that the share of the Moon in the precession over that of the Sun is $(T_\odot/T_\mathrm{m})^2\,\mu/(1 + \mu)$, where $T_\odot$ and $T_\mathrm{m}$ are the year and the month round the stars, if both orbits are circles in the ecliptic. Evaluate it. (b) How long would a turn of the axis take without the Moon? (c) The Moon moves away from the Earth by \qty{3.83}{cm} a year, at a mean distance of \qty{384400}{km}. By how much does its share of the precession change in a million years?
:::

::: exercise exr:gyr-earth-moment {level=2 kind=computation}
(a) Use $J_2 = 1.0826359\times10^{-3}$ and $H = 3.273795\times10^{-3}$ to find $C/(M_\oplus R_\mathrm{e}^2)$ for the Earth. (b) Model the Earth as a core of radius $0.546R_\mathrm{e}$ and the density $\rho_\mathrm{c}$ inside a mantle of the density $\rho_\mathrm{m}$, with the mean density \qty{5513}{kg/m^3}. Find the two densities that give your $C/(M_\oplus R_\mathrm{e}^2)$. (c) With $M_\oplus = \qty{5.972e24}{kg}$ and $R_\mathrm{e} = \qty{6378.137}{km}$, find $C$, the angular momentum $C\omega$, and the mean torque that turns it at \qty{50.385}{″/yr} at the tilt $23.44^\circ$. Compare M1.
:::

::: exercise exr:gyr-moon-nod {level=3 kind=derivation}
The mean pull of a ring of mass in a plane with the unit normal $\mathbf{p}$ turns the axis $\mathbf{s}$ of the Earth as $\dot{\mathbf{s}} = -\kappa\,(\mathbf{p}\cdot\mathbf{s})\,\mathbf{p}\times\mathbf{s}$. (a) For $\mathbf{p} = \hat{\mathbf{z}}$, the pole of the ecliptic, show that $\mathbf{s}$ goes round $\hat{\mathbf{z}}$ backward at $\kappa\cos\varepsilon$, so $\kappa\cos\varepsilon = \Omega_\mathrm{m}$ for the Moon. (b) Let $\mathbf{p} = \hat{\mathbf{z}} + \boldsymbol\delta$, with $\boldsymbol\delta = i(\cos N, \sin N, 0)$ small. Take the axis at $\mathbf{s} = (0, -\sin\varepsilon, \cos\varepsilon)$ at an instant. To the first order in $i$, find the extra parts of $\dot{\mathbf{s}}$ along $\partial\mathbf{s}/\partial\varepsilon$ and along $\hat{\mathbf{z}}\times\mathbf{s}$, and show that they give the two rates of @sec:gyr-earth. (c) With $N$ turning at $-\nu$, integrate them to get @eq:gyr-earth-nod, and evaluate both amplitudes.
:::

## The lab

::: exercise exr:gyr-hum {level=1 kind=computation}
A phone beside the toy gyroscope of @sec:gyr-gyroscope-lab shows the spectrum of @fig:gyr-exr-hum. (a) Find the spin of the rotor. (b) Predict the period of one turn round the tower, and the dip of the axle if it is let go level at this spin. (c) Why is the peak at the lowest frequency weaker than the next one?
:::

::: figure fig:gyr-exr-hum {fig=m3-08-exr-hum width=0.7}
A computed spectrum of the hum of a toy gyroscope, as a phone might show it, in decibels against frequency. Four narrow peaks stand above the noise.
:::

::: exercise exr:gyr-lab-tilt {level=2 kind=computation}
In a run of the lab the axle is not level but points $30^\circ$ above the level, $\theta = 60^\circ$. (a) For the toy of @sec:gyr-gyroscope-lab, find the slow rate from @eq:gyr-two-rates at 80 and at 40 turns a second, and compare each with $mgl/(I_3\omega_3)$. (b) A fit of $\Omega$ against $1/\omega_3$ over a run from 80 to 40 turns a second is forced through zero. Does it give $I_3$ too large or too small, and by roughly how much? (c) What if the axle points $30^\circ$ below the level?
:::
