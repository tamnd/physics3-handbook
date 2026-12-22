---
title: Solutions
---

## Check yourself

::: answer chk:prp-ready
1. $3x^2$, $1/(2\sqrt{x})$, $-1/x^2$ and $1/\cos^2 x$.
2. $u(y) = 5 \times 0.2 = 1.0$.
3. $\sqrt{0.24^2 + 0.22^2} = 0.326$.
4. 0.839, 1.000 and 11.4.
5. $0.040/5.483 = 0.73$ percent.
:::

::: answer chk:prp-one-input
1. $\pi \times 50.0^2\ \mathrm{mm^2} = \qty{7854}{mm^2}$, and $2\pi \times \qty{50.0}{mm} \times \qty{0.2}{mm} = \qty{62.8}{mm^2}$.
2. 1 percent for $\sqrt{x}$ and 2 percent for $1/x$.
3. The derivative of $\sin$ or $\tan$ is per radian, so $u(\theta)$ must be in radians: $0.5 \times \pi/180 = 0.008727$.
:::

::: answer chk:prp-law
1. $c_s = 1/t = \qty{1.25}{s^{-1}}$ and $c_t = -s/t^2 = \qty{-3.125}{m/s^2}$.
2. $\sqrt{0.30^2 + 0.40^2} = 0.50$: the sign is squared away.
3. Independence: the error of the scale factor is shared by both lengths, so their errors are correlated.
:::

::: answer chk:prp-products
1. $\sqrt{(2 \times 0.5)^2 + 0.3^2} = 1.04$ percent.
2. $\sqrt{0.1^2 + 0.4^2} = 0.41$ percent.
3. $u_\mathrm{r}$ divides by the estimate, which is zero. Use @eq:prp-law with $u$ itself.
:::

::: answer chk:prp-design
1. $n \ge 0.0707/0.001 = 70.7$, so 71 periods.
2. At about 30 m, where the angle is 45 degrees. The angle contributes $2u(\theta) = 2 \times 0.01745 = 3.5$ percent.
3. Timing 40 periods: it gives $\sqrt{0.400^2 + 0.249^2} = 0.471$ percent, against $\sqrt{0.200^2 + 0.498^2} = 0.537$ percent for the better tape.
:::

::: answer chk:prp-nonlinear
1. The law gives $u(y) = 0$, since the slope is zero. Both steps give $+0.01$.
2. $\tfrac{1}{2} f''(0) u^2 = \tfrac{1}{2} \times 0.04 = 0.02$.
3. The steps are $+0.03544$ and $-0.03439$, against $\pm 0.03491$ from the law. They differ by 3 percent, so the law holds.
:::

::: answer chk:prp-cavendish
1. $g = GM/R^2$ with $M = \tfrac{4}{3}\pi R^3\rho$ gives $g = \tfrac{4}{3}\pi G R\rho$; solve for $G$.
2. $\sqrt{0.362^2 + 0.059^2 + 0.095^2} = 0.379$ percent.
3. $G = \qty{6.754e-11}{N m^2/kg^2}$.
:::

::: answer chk:prp-lab
1. $c_\theta \times 0.173^\circ = \qty{30.19}{m/rad} \times \qty{0.003023}{rad} = \qty{0.091}{m}$.
2. $u_d = \tan\theta\, u(d)$, and $\tan\theta$ falls from 1.91 at 62 degrees to 0.37 at 20 degrees.
3. The angle, which gives 0.268 of 0.269 m. Take more sightings, or move closer, to near 45 degrees.
:::

## One input and the law

::: answer exr:prp-predict-check
(a) 2 percent. (b) Where the angle is near 45 degrees. (c) 0.250 percent from the length and 0.223 percent from the period; the length is larger.
:::

::: solution exr:prp-predict-check
(a) By @eq:prp-power with the power 2, $u_\mathrm{r}(A) = 2 \times 1\ \% = 2\ \%$. (b) The angle contributes $2u(\theta)/\sin 2\theta$ to $u_\mathrm{r}(H)$, smallest where $\sin 2\theta = 1$, at 45 degrees: stand at a distance near the height. (c) The length gives $1 \times 0.250 = 0.250$ percent and the period $2 \times 0.1115 = 0.223$ percent. The length is larger, but by a small margin, and $u_\mathrm{r}(g) = 0.335$ percent.
:::

::: answer exr:prp-functions
(a) $0.6931 \pm 0.0250$. (b) $4.482 \pm 0.224$. (c) $8.00 \pm 0.60$. (d) $0.5000 \pm 0.0151$. (e) $x^3$, with 7.5 percent.
:::

::: solution exr:prp-functions
(a) $y = \ln 2 = 0.6931$ and $f' = 1/x$, so $u(y) = 0.05/2 = 0.0250$, 3.6 percent of $y$. (b) $y = e^{1.5} = 4.482$ and $f' = e^x$, so $u(y) = 4.482 \times 0.05 = 0.224$, 5 percent. (c) $y = 8.00$ and $f' = 3x^2 = 12$, so $u(y) = 0.60$, 7.5 percent. (d) $y = \cos 60^\circ = 0.5000$ and $f' = -\sin\theta$, so $u(y) = 0.866 \times 0.017453 = 0.0151$, 3.0 percent. (e) The cube, with 7.5 percent: three times the 2.5 percent of $x$.
:::

::: answer exr:prp-resistor
(a) $P = \qty{0.2500}{W}$, $c_V = \qty{0.100}{W/V}$, $c_R = \qty{-0.00250}{W/\Omega}$. (b) $u_\mathrm{c}(P) = \qty{0.00236}{W}$. (c) The voltage, 72 percent.
:::

::: solution exr:prp-resistor
(a) $P = 5.00^2/100.0\ \mathrm{W} = \qty{0.2500}{W}$. $c_V = 2V/R = \qty{0.100}{W/V}$ and $c_R = -V^2/R^2 = \qty{-0.00250}{W/\Omega}$. (b) The contributions are $0.100 \times 0.02 = \qty{0.00200}{W}$ and $0.00250 \times 0.5 = \qty{0.00125}{W}$, so $u_\mathrm{c}(P) = \qty{0.002358}{W}$. By the powers, $u_\mathrm{r}(P) = \sqrt{(2 \times 0.4\ \%)^2 + (0.5\ \%)^2} = 0.9434$ percent, and $0.009434 \times \qty{0.2500}{W} = \qty{0.002358}{W}$. (c) The voltage gives $0.00200^2/0.002358^2 = 72$ percent of the variance.
:::

::: answer exr:prp-ramp
(a) $a = \qty{0.8657}{m/s^2}$, $c_s = \qty{0.8657}{s^{-2}}$, $c_t = \qty{-1.139}{m/s^3}$. (b) 0.00173 and 0.0228 m/s²; $u_\mathrm{c}(a) = \qty{0.0228}{m/s^2}$; the time has 99.4 percent. (c) 1.5 ms. (d) 0.24 percent.
:::

::: solution exr:prp-ramp
(a) $a = 2 \times 1.000/1.52^2\ \mathrm{m/s^2} = \qty{0.86565}{m/s^2}$. $c_s = 2/t^2 = \qty{0.86565}{s^{-2}}$ and $c_t = -4s/t^3 = \qty{-1.13901}{m/s^3}$. (b) $u_s(a) = 0.86565 \times 0.002 = \qty{0.001731}{m/s^2}$ and $u_t(a) = 1.13901 \times 0.02 = \qty{0.022780}{m/s^2}$. So $u_\mathrm{c}(a) = \qty{0.022846}{m/s^2}$, 2.64 percent, and the time has 99.4 percent of the variance. (c) $2u(t)/t \le u(s)/s$ gives $u(t) \le 1.52 \times 0.002/2\ \mathrm{s} = \qty{1.52}{ms}$. (d) The time gives $2 \times 0.001/1.52 = 0.132$ percent and the distance 0.200 percent, so $u_\mathrm{r}(a) = 0.240$ percent.
:::

::: answer exr:prp-product-exact
(b) $u_1^2 u_2^2$. (c) 1.6971 and 1.7013, a difference of 0.25 percent. (d) For equal relative uncertainties, below about 14 percent.
:::

::: solution exr:prp-product-exact
(a) The three terms have zero covariance with each other when $\delta_1$ and $\delta_2$ are independent with mean zero: for instance, $\mathrm{E}[x_2\delta_1 \cdot \delta_1\delta_2] = x_2 \mathrm{E}[\delta_1^2]\mathrm{E}[\delta_2] = 0$. So the variance is $x_2^2 u_1^2 + x_1^2 u_2^2 + \mathrm{E}[\delta_1^2]\mathrm{E}[\delta_2^2] = x_2^2 u_1^2 + x_1^2 u_2^2 + u_1^2 u_2^2$. (b) The last, which is second order in the errors. (c) The law gives $\sqrt{1.2^2 + 1.2^2} = 1.6971$; the exact value is $\sqrt{1.44 + 1.44 + 0.0144} = 1.7013$, 0.25 percent larger. (d) Divided by $x_1^2 x_2^2$, the ratio of the dropped term to the rest is $u_\mathrm{r1}^2 u_\mathrm{r2}^2/(u_\mathrm{r1}^2 + u_\mathrm{r2}^2)$. For equal $u_\mathrm{r}$ it is $u_\mathrm{r}^2/2$, below 0.01 for $u_\mathrm{r} < 0.14$.
:::

## Products and design

::: answer exr:prp-cylinder
(a) $\rho = (4/\pi)\, m D^{-2} h^{-1}$. (b) $\rho = \qty{7862}{kg/m^3}$, $u_\mathrm{r}(\rho) = 0.294$ percent, $u_\mathrm{c}(\rho) = \qty{23}{kg/m^3}$. (c) 8, 46 and 46 percent; improve both length instruments.
:::

::: solution exr:prp-cylinder
(a) $V = \pi D^2 h/4$, so $\rho = m/V = (4/\pi)\, m D^{-2} h^{-1}$. (b) $\rho = 4 \times 0.1235/(\pi \times 0.02000^2 \times 0.0500)\ \mathrm{kg/m^3} = \qty{7862.3}{kg/m^3}$. The relative uncertainties are 0.0810 percent for $m$, $2 \times 0.100 = 0.200$ percent for $D$ and 0.200 percent for $h$. So $u_\mathrm{r}(\rho) = 0.2942$ percent and $u_\mathrm{c}(\rho) = \qty{23.1}{kg/m^3}$. (c) The shares are 7.6, 46.2 and 46.2 percent. The diameter and the height share the budget equally, so improving only one gains little. The scale needs nothing.
:::

::: answer exr:prp-refraction
(a) $n = 1.5210$, $c_i = 1.813$, $c_r = -3.262$ per radian. (b) $u_\mathrm{c}(n) = 0.033$, 2.1 percent. (c) Its coefficient is 1.8 times larger.
:::

::: solution exr:prp-refraction
(a) $n = \sin 40^\circ/\sin 25^\circ = 1.52097$. $c_i = \cos i/\sin r = 1.81262$ and $c_r = -\sin i \cos r/\sin^2 r = -3.26172$, per radian. (b) With $u = \qty{0.0087266}{rad}$, the contributions are 0.015818 and 0.028464, so $u_\mathrm{c}(n) = 0.032564$, 2.14 percent. (c) $\lvert c_r \rvert/c_i = \cot r \tan i$, which is 1.80. A small $r$ sits where $\sin r$ changes fastest relative to itself, so its error matters more.
:::

::: answer exr:prp-phone-pendulum
(a) Length 0.40, 0.125 and 0.040 percent; period 0.020, 0.011 and 0.006 percent. (b) The length. (c) Make it as long as you can; the period never limits.
:::

::: solution exr:prp-phone-pendulum
(a) The length gives $\qty{1}{mm}/L$: 0.400, 0.125 and 0.040 percent. The periods are 1.003, 1.794 and 3.172 s, so the period gives $2 \times 0.0001/T$: 0.020, 0.011 and 0.006 percent. (b) The length, by a factor of 6 to 20. (c) With a phone the period is never the problem, so the best length is the longest that you can measure well. By hand, the period dominated beyond 0.32 m, and more periods helped more than more length.
:::

::: hint exr:prp-two-angles
In (a), the near point is at $H\cot\theta_1$ from the foot and the far point at $H\cot\theta_2$, so $b = H(\cot\theta_2 - \cot\theta_1)$. In (b), the derivative of $\cot\theta$ is $-1/\sin^2\theta$. In (c), $H$ is near 22.4 m, and the angle $\theta_2$ dominates.
:::

## Where the line fails, G and the lab

::: answer exr:prp-tan-steps
(a) 3.0, 4.8, 9.9 and 53 percent. (b) Above 80 degrees.
:::

::: solution exr:prp-tan-steps
Each angle below gives the law, the step up and the step down. At 60 degrees, 0.03491, 0.03544 and 0.03439; at 70, 0.07460, 0.07644 and 0.07286. At 80 degrees, 0.2894, 0.3045 and 0.2758; at 88, 7.165, 9.552 and 5.732. (a) The steps differ by 3.0, 4.8, 9.9 and 53 percent of the law. (b) The test of about 10 percent is reached at 80 degrees, and failed beyond it.
:::

::: hint exr:prp-second-order-derive
In (b), take the expectation term by term. In (c), the variance is $\mathrm{E}[(y - \bar{y})^2]$, where $y - \bar{y} = f'\delta + \tfrac{1}{2} f''(\delta^2 - u^2) + \tfrac{1}{6} f'''\delta^3$; keep the products whose expectation is of the order $u^4$, and use $\mathrm{E}[\delta^4] = 3u^4$. In (d), $f'' = 2$ and $f''' = 0$, and the exact variance of $(x + \delta)^2$ for normal $\delta$ is $4x^2 u^2 + 2u^4$.
:::

::: answer exr:prp-gm
(b) $G = \qty{6.7107e-11}{N m^2/kg^2}$, $u_\mathrm{r}(G) = 0.778$ percent. (c) The radius, by its power 3. (d) 9.820 m/s², the same as the $g$ used.
:::

::: solution exr:prp-gm
(a) $M = \tfrac{4}{3}\pi R^3\rho$, so $G = GM/M = 3GM/(4\pi R^3\rho)$. (b) $G = 3 \times 3.986004418 \times 10^{14}/(4\pi \times (6.371 \times 10^6)^3 \times 5483.5) = \qty{6.7107e-11}{N m^2/kg^2}$. The powers give $u_\mathrm{r}(G) = \sqrt{0.7240^2 + (3 \times 0.0952)^2}$ percent $= 0.778$ percent. (c) The radius gives 0.285 percent, three times its share in @eq:prp-big-g, because it enters cubed. The pull $g$ of @eq:prp-big-g hid one power of $R$ in it. (d) $GM/R^2 = \qty{9.8203}{m/s^2}$, which lies inside the range of 9.81 to 9.83 m/s² taken for $g$.
:::

::: answer exr:prp-lab-result
(a) 0.86 percent. (b) $u(\theta) = 0.200^\circ$ and $u_\mathrm{c} = \qty{0.111}{m}$. (c) The zero of the inclination; test the zero more carefully.
:::

::: solution exr:prp-lab-result
(a) $0.143/16.595 = 0.86$ percent. (b) $u(\theta) = \sqrt{0.444^2/20 + 0.173^2} = 0.1996^\circ$. Times $c_\theta = \qty{30.19}{m/rad}$ this gives 0.1052 m, so $u_\mathrm{c} = \sqrt{0.020^2 + 0.029^2 + 0.105^2}\ \mathrm{m} = \qty{0.111}{m}$. (c) Of the variance of $u(\theta)$, the zero now holds 75 percent. Repeat the zero test on a flatter surface, or read it more times, and the angle falls further.
:::

::: answer exr:prp-lab-own
Your own readings. The smallest $u_\mathrm{c}$ should be at the distance where the angle is nearest 45 degrees, unless the scatter of your sightings changes much with the angle.
:::

::: solution exr:prp-lab-own
(a) Give the five angles, $\bar{\theta}$, $s$ and $u(\theta)$ at each distance, and a budget row with $u_{h_\mathrm{e}}$, $u_d$, $u_\theta$ and $u_\mathrm{c}$ as in @sec:prp-height-lab. (b) By @eq:prp-best-angle, the angle contributes least near 45 degrees. If your sightings scatter more at steep angles, where you lean back, the best distance moves farther out. (c) A broad crown seen from close up shows a top nearer to you than the point above the foot. A shift of $\pm 0.5$ m as a rectangle adds $\tan\theta \times \qty{0.29}{m}$ to the budget, which is largest at the near distance.
:::
