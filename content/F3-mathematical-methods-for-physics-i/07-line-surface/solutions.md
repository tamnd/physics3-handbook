---
title: Solutions
---

## Check yourself

::: answer chk:lsi-ready
1. $W = \mathbf{F} \cdot \Delta\mathbf{r} = (3.0)(2.0) + (4.0)(-1.0)\ \mathrm{J} = \qty{2.0}{J}$.
2. $\int_0^1 (3t^2 + 2t)\,\mathrm{d}t = 1 + 1 = 2$, and $\int_0^{2\pi} \sin^2 t\,\mathrm{d}t = \pi$.
3. $\mathrm{d}A = r\,\mathrm{d}r\,\mathrm{d}\theta$, and $\int_0^{2\pi}\int_0^a r\,\mathrm{d}r\,\mathrm{d}\theta = 2\pi \times a^2/2 = \pi a^2$.
4. $\nabla\varphi = 2xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}} = 4\,\hat{\mathbf{x}} + \hat{\mathbf{y}}$ at $(1, 2)$.
5. $\mathbf{F} = -k(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$, straight toward the origin.
:::

::: answer chk:lsi-work
1. The force is constant, so $W = \mathbf{F} \cdot \Delta\mathbf{r} = (2.0)(3.0) + (5.0)(1.0)\ \mathrm{J} = \qty{11}{J}$ on any path between the two points.
2. $\mathbf{r}'(t) = \hat{\mathbf{x}} + 3t^2\,\hat{\mathbf{y}}$, so $\mathrm{d}\boldsymbol{\ell} = (\hat{\mathbf{x}} + 3\,\hat{\mathbf{y}})\,\mathrm{d}t$ at $t = 1$.
3. Zero. At each point $\mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell} = 0$, because the step is along the velocity.
:::

::: answer chk:lsi-conservative
1. By @eq:lsi-work-potential, $W = \qty{5.0}{J} - \qty{2.0}{J} = \qty{3.0}{J}$ from A to B, and \qty{-3.0}{J} back.
2. $\partial(2xy)/\partial x - \partial(y^2)/\partial y = 2y - 2y = 0$. A potential is $\varphi = xy^2$.
3. No. The field of @eq:lsi-wire-field passes the test at each point but the origin, and gives $2\pi$ round a loop about the origin.
:::

::: answer chk:lsi-circulation
1. $\Gamma = 2\pi\omega R^2 = 2\pi\,(\qty{0.50}{rad/s})(\qty{2.0}{m})^2 = \qty{12.6}{m^2/s}$.
2. Round the wire, $\mu_0 I = \qty{5.03e-6}{T m}$, whatever the size of the square. Beside the wire, zero.
3. Zero. The flow is the gradient of $v_0 x$, so it has a potential.
:::

::: answer chk:lsi-flux
1. $\Phi = vA\cos\theta = (\qty{8.0}{m/s})(\qty{1.2}{m^2})\cos 40^\circ = \qty{7.35}{m^3/s}$.
2. Zero. The normal of a surface in the $xz$ plane is along $\hat{\mathbf{y}}$, at a right angle to $\mathbf{E}$.
3. It changes its sign and keeps its size.
:::

::: answer chk:lsi-curved
1. The field is along the outward normal and has the same size on the whole side, so $\Phi = E \times 2\pi s h = (\qty{50}{N/C})(2\pi)(\qty{0.10}{m})(\qty{0.30}{m}) = \qty{9.42}{N m^2/C}$.
2. By @eq:lsi-gauss, $\Phi = \qty{2.0e-9}{C}/\varepsilon_0 = \qty{225.9}{N m^2/C}$.
3. The field goes in through the faces that look at the charge and out through the others. The flux in and the flux out have the same size.
:::

::: answer chk:lsi-paths-data
1. Each step is $\sqrt{30^2 + 40^2}\ \mathrm{m} = \qty{50}{m}$, so $L = \qty{100}{m}$.
2. The net rise is $\qty{12.5}{m} - \qty{12.0}{m} = \qty{0.5}{m}$. The total climb is $0.4 + 0.4\ \mathrm{m} = \qty{0.8}{m}$.
3. Each wobble makes a step longer, so the length grows with the noise. The work of gravity depends only on the heights of the two ends, and the noise of the steps between them cancels.
:::

## Work along a path

::: answer exr:lsi-predict-check
(a) The swirl gives $\mathbf{F} \cdot \mathbf{r}' = 1$ and the integral $2\pi$. The source gives $\mathbf{F} \cdot \mathbf{r}' = 0$ and the integral 0. (b) $-2\pi$ and 0.
:::

::: solution exr:lsi-predict-check
(a) On the circle, $\mathbf{r}' = -\sin t\,\hat{\mathbf{x}} + \cos t\,\hat{\mathbf{y}}$. The swirl there is $-\sin t\,\hat{\mathbf{x}} + \cos t\,\hat{\mathbf{y}}$, so $\mathbf{F} \cdot \mathbf{r}' = \sin^2 t + \cos^2 t = 1$, and the integral from 0 to $2\pi$ is $2\pi$. The source there is $\cos t\,\hat{\mathbf{x}} + \sin t\,\hat{\mathbf{y}}$, so $\mathbf{F} \cdot \mathbf{r}' = -\cos t\sin t + \sin t\cos t = 0$, and the integral is 0. (b) With $t$ from 0 to $-2\pi$ the integrands are the same, and the integrals are $-2\pi$ and 0. (c) The bead gains work in the swirl, which pushes it along the circle at each point. The student is wrong: a closed loop always gives zero only for a field with a potential, such as the source, which is the gradient of $\tfrac12(x^2 + y^2)$.
:::

::: answer exr:lsi-parabola-work
(a) $11/15 = 0.733$. (b) $2/3 = 0.667$. (c) $\mathbf{F}$ is not a gradient: the test gives $y$, not 0.
:::

::: solution exr:lsi-parabola-work
(a) Take $\mathbf{r} = t\,\hat{\mathbf{x}} + t^2\,\hat{\mathbf{y}}$, $t$ from 0 to 1. Then $\mathbf{r}' = \hat{\mathbf{x}} + 2t\,\hat{\mathbf{y}}$ and $\mathbf{F} = t^2\,\hat{\mathbf{x}} + t^3\,\hat{\mathbf{y}}$, so $\mathbf{F} \cdot \mathbf{r}' = t^2 + 2t^4$, with the integral $1/3 + 2/5 = 11/15 = 0.733$. (b) With $\mathbf{r} = t\,\hat{\mathbf{x}} + t\,\hat{\mathbf{y}}$, $\mathbf{F} \cdot \mathbf{r}' = t^2 + t^2$, with the integral $2/3$. (c) Two paths between the same points give two values, so the integral of $\mathbf{F}$ depends on the path, and $\mathbf{F}$ is not a gradient. The test gives $\partial(xy)/\partial x - \partial(x^2)/\partial y = y - 0 = y$, which is not zero.
:::

::: answer exr:lsi-helix
(a) $W = \qty{-9.42}{kJ}$. (b) \qty{77.08}{m}. (c) \qty{-1156}{J}.
:::

::: solution exr:lsi-helix
(a) Take $\mathbf{r}(t) = 3.0\cos(8\pi t)\,\hat{\mathbf{x}} + 3.0\sin(8\pi t)\,\hat{\mathbf{y}} + 16t\,\hat{\mathbf{z}}$ in metres, $t$ from 0 to 1. The weight is $-mg\,\hat{\mathbf{z}}$, so $\mathbf{F} \cdot \mathbf{r}' = -mg \times \qty{16}{m}$, and the integral over $t$ is $W = -(\qty{60}{kg})(\const{g})(\qty{16}{m}) = \qty{-9417.6}{J}$, with $g = \const{g}$. This is $-mg\,\Delta z$, as @eq:lsi-gravity-work says. (b) $\lvert \mathbf{r}' \rvert = \sqrt{(24\pi)^2 + 16^2}\ \mathrm{m} = \qty{77.08}{m}$ for each unit of $t$, so the ramp is \qty{77.08}{m} long. (c) The rolling force points against the motion with a constant size, so $W = -\qty{15}{N} \times \qty{77.08}{m} = \qty{-1156}{J}$.
:::

## Fields with a potential

::: answer exr:lsi-paths
(a) 2, 2 and 0, with $\varphi = xy$. (b) 0, $-2$ and $-4$, with no potential. (c) $\mathbf{F}$.
:::

::: solution exr:lsi-paths
(a) On $C_1$, $\mathbf{r} = 2t\,\hat{\mathbf{x}} + t\,\hat{\mathbf{y}}$ and $\mathbf{F} \cdot \mathbf{r}' = (t)(2) + (2t)(1) = 4t$, with the integral 2. On $C_2$, the first leg has $y = 0$ and $F_x = 0$, and the second has $x = 2$ and $F_y = 2$ over a rise of 1, so the total is 2. Round $C_3$ the four sides give $0 + 2 - 2 + 0 = 0$. A potential is $\varphi = xy$, with $\varphi(\mathrm{P}) = 2$. (b) On $C_1$, $\mathbf{G} \cdot \mathbf{r}' = (t)(2) + (-2t)(1) = 0$. On $C_2$ the first leg gives 0 and the second gives $G_y = -2$ over a rise of 1, so $-2$. Round $C_3$: 0 along the bottom, $-2$ up the right side, $G_x = 1$ over $\Delta x = -2$ along the top, which is $-2$, and $G_y = 0$ down the left side, so $-4$. (c) $\mathbf{F}$ passes @eq:lsi-curl-test with $1 - 1 = 0$, and $\mathbf{G}$ fails it with $-1 - 1 = -2$.
:::

::: answer exr:lsi-find-potential
(a) $1 - 1 = 0$. (b) $\varphi = x^2 + xy + y^3$. (c) 11.
:::

::: solution exr:lsi-find-potential
(a) $\partial(x + 3y^2)/\partial x = 1$ and $\partial(2x + y)/\partial y = 1$, so the test gives 0. (b) Along the $x$ axis to $(X, 0)$, $F_x = 2x$, which gives $X^2$. Up to $(X, Y)$, $F_y = X + 3y^2$, which gives $XY + Y^3$. So $\varphi = x^2 + xy + y^3$. Check: $\partial\varphi/\partial x = 2x + y$ and $\partial\varphi/\partial y = x + 3y^2$. (c) By @eq:lsi-gradient-theorem, $\varphi(1, 2) - \varphi(0, 0) = 1 + 2 + 8 = 11$.
:::

::: answer exr:lsi-gradient-test
(a) Yes, $\varphi = xy^2$. (b) Yes, $\varphi = (x^3 + y^3)/3$. (c) No. (d) Yes, $\varphi = x\cos y$.
:::

::: solution exr:lsi-gradient-test
The test @eq:lsi-curl-test gives (a) $2y - 2y = 0$, (b) $0 - 0 = 0$, (c) $2 - 1 = 1$, and (d) $-\sin y - (-\sin y) = 0$. The plane has no holes, so the fields (a), (b) and (d) are gradients. Integrating $F_x$ over $x$ and checking $F_y$ gives $\varphi = xy^2$, $\varphi = (x^3 + y^3)/3$ and $\varphi = x\cos y$. For (c), the way along $x$ first gives $2XY$ and the way along $y$ first gives $XY$, so no potential exists.
:::

::: answer exr:lsi-spring-2d
$W = \qty{-0.75}{J}$, on any path.
:::

::: solution exr:lsi-spring-2d
The force is $-\nabla U$ with $U = \tfrac12 k(x^2 + y^2)$, so by @eq:lsi-work-potential $W = U(\mathrm{A}) - U(\mathrm{B}) = \tfrac12(\qty{50}{N/m})\bigl[(\qty{0.10}{m})^2 - (\qty{0.20}{m})^2\bigr] = \qty{-0.75}{J}$. The springs give a field with a potential, so the path does not matter.
:::

::: answer exr:lsi-satellite
(a) $W = -GM_\mathrm{E} m/(2R_\mathrm{E}) = \qty{-1.562e10}{J}$. (b) $mgR_\mathrm{E} = \qty{3.13e10}{J}$, twice as much.
:::

::: solution exr:lsi-satellite
(a) With $U = -GM_\mathrm{E} m/r$, @eq:lsi-work-potential gives $W = U(R_\mathrm{E}) - U(2R_\mathrm{E}) = -GM_\mathrm{E} m/R_\mathrm{E} + GM_\mathrm{E} m/(2R_\mathrm{E}) = -GM_\mathrm{E} m/(2R_\mathrm{E})$. With the numbers, $W = \qty{-1.562e10}{J}$, on any path. (b) If the weight stayed $mg$, the work would be $-mgR_\mathrm{E} = \qty{-3.13e10}{J}$. The pull falls as $1/r^2$, to a quarter at $2R_\mathrm{E}$, so the true work is smaller, here half.
:::

::: answer exr:lsi-closed-zero
(a) The integrand is $-\mathrm{d}U/\mathrm{d}t$. (b) A closed path has $\mathrm{A} = \mathrm{B}$. (c) Friction gives negative work round a loop.
:::

::: solution exr:lsi-closed-zero
(a) Along $\mathbf{r}(t)$ from A at $t_0$ to B at $t_1$, the chain rule gives $\mathrm{d}U(\mathbf{r}(t))/\mathrm{d}t = \nabla U \cdot \mathbf{r}'(t)$. So $\mathbf{F} \cdot \mathbf{r}' = -\mathrm{d}U/\mathrm{d}t$, and by the fundamental theorem of Chapter 3 the integral is $-[U(\mathrm{B}) - U(\mathrm{A})]$. (b) A closed path ends where it starts, so $U(\mathrm{A}) - U(\mathrm{B}) = 0$. (c) Push a box round a closed loop on a floor. At each step friction does $-\mu mg\,\mathrm{d}\ell < 0$, so the work round the loop is $-\mu mg$ times its length, not zero. By (b), friction cannot be $-\nabla U$.
:::

## Circulation

::: answer exr:lsi-shear
(a) $\Gamma = \qty{-0.80}{m^2/s}$. (b) The top side. (c) It turns clockwise, at \qty{0.10}{rad/s}.
:::

::: solution exr:lsi-shear
(a) Go round from the corner at the origin. Along the bank, $v = 0$. Up the right side, the flow is along $x$ and the steps along $y$, so $\mathbf{v} \cdot \mathrm{d}\boldsymbol{\ell} = 0$. Along the top, $y = \qty{2.0}{m}$ and $v = \qty{0.40}{m/s}$, and the steps go against the flow over \qty{2.0}{m}, which gives $\qty{-0.80}{m^2/s}$. Down the left side, 0 again. (b) Only the top side gives it. The water runs faster along the top than along the bank, where it stands still. (c) The ratio $\Gamma/A = \qty{-0.80}{m^2/s}/\qty{4.0}{m^2} = \qty{-0.20}{s^{-1}}$ is $2\omega$, so the wheel turns with $\omega = \qty{-0.10}{rad/s}$, clockwise in the figure. The water away from the bank pushes its top blades harder.
:::

::: answer exr:lsi-wire-square
(a) $\mu_0 I/4 = \qty{1.571e-6}{T m}$. (b) $\mu_0 I = \qty{6.283e-6}{T m}$. (c) No.
:::

::: solution exr:lsi-wire-square
(a) On the side $x = d$, $y$ from $-d$ to $d$, the step is $\hat{\mathbf{y}}\,\mathrm{d}y$, and the field of @eq:lsi-wire-b is $\mu_0 I/(2\pi)$ times @eq:lsi-wire-field. So $\mathbf{B} \cdot \mathrm{d}\boldsymbol{\ell} = \frac{\mu_0 I}{2\pi}\,\frac{d}{d^2 + y^2}\,\mathrm{d}y$, and the integral is $\frac{\mu_0 I}{2\pi}\bigl[\arctan(y/d)\bigr]_{-d}^{d} = \frac{\mu_0 I}{2\pi} \times \frac{\pi}{2} = \frac{\mu_0 I}{4}$. With $I = \qty{5.0}{A}$ this is \qty{1.571e-6}{T m}. (b) The four sides are alike, so the circulation is $\mu_0 I = \qty{6.283e-6}{T m}$, as @eq:lsi-ampere says. (c) The answer does not contain $d$. Each side sees the wire under a right angle, a quarter of a turn, for any $d$.
:::

::: answer exr:lsi-wire-any-circle
(a) $\mathbf{F} \cdot \mathbf{r}' = 1$ for each $R$. (b) On such a circle, $\mathbf{F}$ is the gradient of the polar angle. (c) The plane without the origin has a hole.
:::

::: solution exr:lsi-wire-any-circle
(a) With $\mathbf{r} = R\cos t\,\hat{\mathbf{x}} + R\sin t\,\hat{\mathbf{y}}$, the field is $(-\sin t\,\hat{\mathbf{x}} + \cos t\,\hat{\mathbf{y}})/R$ and $\mathbf{r}' = R(-\sin t\,\hat{\mathbf{x}} + \cos t\,\hat{\mathbf{y}})$, so $\mathbf{F} \cdot \mathbf{r}' = 1$ and the circulation is $2\pi$. (b) A circle that does not go round the origin lies in a half plane that does not hold the origin. On that half plane the polar angle $\theta$ has one smooth value at each point, and $\nabla\theta = \mathbf{F}$. So the circulation is zero by @eq:lsi-closed-zero. (c) The test holds at each point of the plane without the origin, but that region has a hole. Any potential would be the polar angle plus a constant. The polar angle cannot be smooth all the way round the origin, because it grows by $2\pi$ on each turn.
:::

## Flux

::: answer exr:lsi-cube
(a) 0 on the face $x = 0$, \qty{2.0}{N m^2/C} on the face $x = a$, and 0 on the other four. (b) \qty{2.0}{N m^2/C}. (c) Zero.
:::

::: solution exr:lsi-cube
(a) On the face $x = 0$ the field is zero. On the face $x = a$ the field is $E_0\,\hat{\mathbf{x}}$ and the outward normal is $\hat{\mathbf{x}}$, so the flux is $E_0 a^2 = (\qty{200}{N/C})(\qty{0.10}{m})^2 = \qty{2.0}{N m^2/C}$. On the other four faces the normal is at a right angle to $\mathbf{E}$. (b) The total is \qty{2.0}{N m^2/C}. By @eq:lsi-gauss the cube holds the charge $\varepsilon_0 \times \qty{2.0}{N m^2/C} = \qty{1.8e-11}{C}$. (c) A uniform field goes in through one face and out through the opposite face with the same flux, so the total is zero, and the cube holds no charge.
:::

::: answer exr:lsi-panel
(a) \qty{1575.7}{W}. (b) \qty{1225.7}{W}. (c) $40^\circ$, \qty{1600}{W}.
:::

::: solution exr:lsi-panel
(a) The panel leans $30^\circ$ toward the sun, so its normal is $30^\circ$ from the vertical toward the sun. The light comes from $90^\circ - 50^\circ = 40^\circ$ from the vertical, so the angle between the normal and the light is $10^\circ$. The flux is $(\qty{1000}{W/m^2})(\qty{1.6}{m^2})\cos 10^\circ = \qty{1575.7}{W}$. (b) Flat, the angle is $40^\circ$, and the power is $\qty{1600}{W} \times \cos 40^\circ = \qty{1225.7}{W}$. (c) The flux is largest when the normal points at the sun, at a tilt of $40^\circ$, with \qty{1600}{W}.
:::

::: answer exr:lsi-pipe
(a) $\pi a^2 v_0/2 = \qty{6.28e-5}{m^3/s}$. (b) \qty{3.77}{L/min}. (c) $v_0/2 = \qty{0.20}{m/s}$.
:::

::: solution exr:lsi-pipe
(a) The flow is along the axis, at a right angle to the section, so $\Phi = \int v\,\mathrm{d}A$ with $\mathrm{d}A = s\,\mathrm{d}s\,\mathrm{d}\varphi$. Then $\Phi = 2\pi v_0 \int_0^a (1 - s^2/a^2)\,s\,\mathrm{d}s = 2\pi v_0\,(a^2/2 - a^2/4) = \pi a^2 v_0/2 = \qty{6.28e-5}{m^3/s}$. (b) Times $60\,000$ litres per cubic metre per minute, $\qty{3.77}{L/min}$. (c) The mean speed is $\Phi/(\pi a^2) = v_0/2 = \qty{0.20}{m/s}$, half the speed on the axis.
:::

::: answer exr:lsi-windscreen
(a) About \qty{8.7}{L/h}. (b) About \qty{30}{L/h}. (c) The motion adds a large flux through the screen.
:::

::: solution exr:lsi-windscreen
(a) The screen leans back $60^\circ$ from the vertical, so its normal points forward and up, at $60^\circ$ above the horizontal: $\hat{\mathbf{n}} = 0.5\,\hat{\mathbf{x}} + 0.866\,\hat{\mathbf{z}}$. Parked, only the fall counts: $\qty{10}{L/h}$ per square metre of level ground times $0.866$, about \qty{8.7}{L/h}. (b) The normal is tilted forward by $\alpha = 30^\circ$. By @eq:lsi-umbrella with $c = (\qty{10}{mm/h})/(\qty{6.0}{m/s}) = 4.63 \times 10^{-7}$, $\Phi = c\,(\qty{12.5}{m/s} + \qty{5.20}{m/s})(\qty{1.0}{m^2}) = \qty{8.19e-6}{m^3/s}$, about \qty{29.5}{L/h}. (c) At speed the screen sweeps through the rain, and it gets 3.4 times as much water in each second.
:::

## Curved and closed surfaces

::: answer exr:lsi-dome
(a) $\pi R^2 E_0 = \qty{18.85}{N m^2/C}$. (b) \qty{-18.85}{N m^2/C}. (c) Zero.
:::

::: solution exr:lsi-dome
(a) On the dome, $\mathbf{E} \cdot \hat{\mathbf{r}} = E_0\cos\theta$, so with @eq:lsi-sphere-area, $\Phi = E_0 R^2 \int_0^{2\pi}\int_0^{\pi/2} \cos\theta\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi = E_0 R^2 \times 2\pi \times \tfrac12 = \pi R^2 E_0 = \qty{18.85}{N m^2/C}$. (b) The base has the outward normal $-\hat{\mathbf{z}}$ and the area $\pi R^2$, so $\Phi = -\pi R^2 E_0$. (c) The total is zero, as @eq:lsi-gauss says for a surface with no charge inside. The field lines that go in through the base all come out through the dome.
:::

::: answer exr:lsi-cube-face
(a) \qty{225.9}{N m^2/C} and \qty{37.6}{N m^2/C}. (b) The flux through one face changes.
:::

::: solution exr:lsi-cube-face
(a) By @eq:lsi-gauss, $\Phi = \qty{2.0e-9}{C}/\varepsilon_0 = \qty{225.9}{N m^2/C}$. The six faces are alike seen from the centre, so each gets a sixth, \qty{37.6}{N m^2/C}. (b) The total stays $q/\varepsilon_0$ for any point inside. The face that the charge moves toward fills a larger part of the directions round the charge, and its flux grows.
:::

::: answer exr:lsi-line-charge
(a) $\lambda L/\varepsilon_0 = \qty{282.4}{N m^2/C}$. (b) Zero. (c) The cylinder holds the charge $\lambda L$.
:::

::: solution exr:lsi-line-charge
(a) On the side the field is along $\hat{\mathbf{s}}$, so with @eq:lsi-cylinder-area, $\mathbf{E} \cdot \mathrm{d}\mathbf{A} = \frac{\lambda}{2\pi\varepsilon_0 s}\,s\,\mathrm{d}\varphi\,\mathrm{d}z$, and the integral over $\varphi$ from 0 to $2\pi$ and $z$ over $L$ is $\lambda L/\varepsilon_0 = \qty{282.4}{N m^2/C}$. (b) On the ends the normal is along the wire, at a right angle to the field. (c) The charge inside is $\lambda L$, and @eq:lsi-gauss gives $\lambda L/\varepsilon_0$. The field falls as $1/s$ and the side grows as $s$, so $s$ drops out.
:::

::: answer exr:lsi-sphere-flux
(a) $4\pi$. (b) $\mathbf{F} \cdot \mathrm{d}\mathbf{A} = \sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi$. (c) The solid angles of the faces add to $4\pi$.
:::

::: hint exr:lsi-sphere-flux
For (a), put $\mathrm{d}\mathbf{A}$ of @eq:lsi-sphere-area in the integral, and see that $r$ drops out. For (c), cut the cube into the patches that a thin cone from the origin cuts out of it, and compare each patch with the patch of a sphere in the same cone.
:::

::: solution exr:lsi-sphere-flux
(a) and (b) On a sphere of radius $r$, $\mathbf{F} = \hat{\mathbf{r}}/r^2$ and $\mathrm{d}\mathbf{A} = \hat{\mathbf{r}}\,r^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi$, so $\mathbf{F} \cdot \mathrm{d}\mathbf{A} = \sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi$, the solid angle of the patch. Its integral over the sphere is $2 \times 2\pi = 4\pi$, for each $r$. (c) Take a small cone of directions from the origin. It cuts a patch of area $\mathrm{d}A$ out of a face of the cube, at the distance $r$ and with its normal at the angle $\alpha$ to $\hat{\mathbf{r}}$. The flux through the patch is $\cos\alpha\,\mathrm{d}A/r^2$, the solid angle of the cone. Each direction from the origin meets the cube once, so the flux out of the cube is the total solid angle, $4\pi$.
:::

## Paths from data

::: answer exr:lsi-track
(a) \qty{209.0}{m} on the map and \qty{210.1}{m} along the ground. (b) \qty{21.0}{m} and \qty{-14.4}{kJ}. (c) About 0.5 percent, \qty{1}{m}.
:::

::: solution exr:lsi-track
(a) The map steps are \qty{41.23}{m}, \qty{43.01}{m}, \qty{43.01}{m}, \qty{39.05}{m} and \qty{42.72}{m}, with the sum \qty{209.0}{m} by @eq:lsi-track-length. With the rises of 3.5, 5.5, 5.5, 3.5 and \qty{3.0}{m}, the steps along the ground add to \qty{210.1}{m}. (b) The rise is $\qty{33.0}{m} - \qty{12.0}{m} = \qty{21.0}{m}$, and by @eq:lsi-track-work, $W = -(\qty{70}{kg})(\const{g})(\qty{21.0}{m}) = \qty{-14.4}{kJ}$, with $g = \const{g}$. (c) If the errors of the fixes do not depend on each other, the error of a step has $\sigma_\delta^2 = 2 \times (\qty{3}{m})^2 = \qty{18}{m^2}$ in each direction. With steps of about \qty{42}{m}, @eq:lsi-length-bias gives $18/(2 \times 42^2) = 0.005$, about 0.5 percent, or \qty{1}{m} on the track. The long steps keep the error small.
:::

::: answer exr:lsi-climb
(a) Zero. (b) Noise and smoothing. (c) The second app.
:::

::: solution exr:lsi-climb
(a) The run starts and ends at the same height, so by @eq:lsi-track-work the work of gravity over the whole run is zero, though the runner worked hard on the hills. (b) The total climb adds only the rises. The noise of the heights makes small rises and falls that are not real, and each rise counts. Two apps with different sensors, rates of readings or smoothing give different totals. (c) Smoothing removes small false rises, so the app with the smaller total, \qty{365}{m}, likely smooths more.
:::

## The hill lab

::: answer exr:lsi-lab-heights
(a) \qty{0.305}{Pa} per minute; the middle reading at A is \qty{0.1}{Pa} from the first. (b) \qty{23.96}{m} and \qty{24.03}{m}; \qty{-14.10}{kJ} and \qty{-14.14}{kJ}. (c) \qty{0.07(11)}{m}, not a real difference. (d) \qty{25.2}{m} against \qty{24.0}{m}.
:::

::: solution exr:lsi-lab-heights
(a) The last reading at A is $\qty{100907.0}{Pa} - \qty{100900.3}{Pa} = \qty{6.7}{Pa}$ above the first, after \qty{22}{min}, so the drift is \qty{0.305}{Pa} per minute. Take away $0.305\,t$ pascals, with $t$ in minutes: the middle reading at A becomes $\qty{100902.2}{Pa} - \qty{1.8}{Pa} = \qty{100900.4}{Pa}$, \qty{0.1}{Pa} from the first. A steady drift fits the three readings. (b) Here $\rho g = \qty{11.248}{Pa/m}$. At B by the steps the corrected reading is $\qty{100632.0}{Pa} - \qty{1.2}{Pa} = \qty{100630.8}{Pa}$, and by @eq:lsi-lab-height, $h = \qty{269.5}{Pa}/\qty{11.248}{Pa/m} = \qty{23.96}{m}$. By the path, $\qty{100634.9}{Pa} - \qty{4.9}{Pa} = \qty{100630.0}{Pa}$, and $h = \qty{270.3}{Pa}/\qty{11.248}{Pa/m} = \qty{24.03}{m}$. The work of gravity is $-mgh$: $-(\qty{60}{kg})(\const{g})(\qty{23.96}{m}) = \qty{-14.10}{kJ}$ by the steps and \qty{-14.14}{kJ} by the path. (c) The difference uses the two readings at B, each with \qty{0.8}{Pa}, and the drift over the \qty{12}{min} between them. The drift comes from two readings \qty{22}{min} apart, so its error is $\sqrt{2}\,\qty{0.8}{Pa}/22 = \qty{0.051}{Pa}$ per minute, and \qty{0.62}{Pa} over \qty{12}{min}. Together, $\sqrt{0.8^2 + 0.8^2 + 0.62^2} = \qty{1.29}{Pa}$, or \qty{0.11}{m}. The difference is \qty{0.07(11)}{m}, less than one uncertainty, so the lab sees no difference. In the work it is \qty{0.04(7)}{kJ}. (d) On the path the rises between the stops are 5.07, 4.42, 7.70 and \qty{8.02}{m}, with one fall of \qty{1.18}{m} from P2 to P3. The rises add to \qty{25.2}{m}. The work of gravity uses the rises minus the falls, \qty{24.0}{m}, as on the steps, where every step goes up.
:::

::: answer exr:lsi-lab-noise
(a) \qty{0.10}{m}. (b) About 120 pairs. (c) \qty{5.2}{Pa}, or \qty{0.46}{m}.
:::

::: solution exr:lsi-lab-noise
(a) The height is $h = (p_A - p)/(\rho g)$, with two readings of \qty{0.8}{Pa} each. Their difference has the error $\sqrt{2}\,\qty{0.8}{Pa} = \qty{1.13}{Pa}$, and the height has $\qty{1.13}{Pa}/\qty{11.25}{Pa/m} = \qty{0.10}{m}$. (b) The mean of $N$ pairs has the uncertainty $\qty{0.11}{m}/\sqrt{N}$. For \qty{0.01}{m}, $N = (0.11/0.01)^2 = 121$, about 120 pairs of climbs. At \qty{22}{min} for each pair, that is more than \qty{40}{h} of walking, and the weather does not drift at a steady rate for so long. The lab tests the path independence to about \qty{0.1}{m} in \qty{24}{m}, 0.4 percent. (c) $\tfrac12 (\qty{1.147}{kg/m^3})(\qty{3.0}{m/s})^2 = \qty{5.2}{Pa}$, and $\qty{5.2}{Pa}/\qty{11.25}{Pa/m} = \qty{0.46}{m}$. One gust moves the reading by almost five times the noise of a height, so keep the phone out of the wind.
:::

::: answer exr:lsi-lab-drag
(a) \qty{1.24}{N}. (b) Drag \qty{-77}{J} on the steps and \qty{-446}{J} on the path; gravity \qty{-14.1}{kJ} on both. (c) Drag \qty{-892}{J}, gravity 0. (d) Gravity.
:::

::: solution exr:lsi-lab-drag
(a) $F = \tfrac12 (\qty{1.147}{kg/m^3})(\qty{0.24}{m^2})(\qty{3.0}{m/s})^2 = \qty{1.24}{N}$. (b) The drag points against each step and has the same size on each, so its work is $-F$ times the length of the route: $-(\qty{1.24}{N})(\qty{62}{m}) = \qty{-77}{J}$ on the steps and $-(\qty{1.24}{N})(\qty{360}{m}) = \qty{-446}{J}$ on the path. The work of gravity is $-(\qty{60}{kg})(\const{g})(\qty{24.0}{m}) = \qty{-14.1}{kJ}$ on both routes. On the path, the work of the drag is 3.2 percent of the work of gravity. (c) Up and down the path is \qty{720}{m}, and the drag does $-(\qty{1.24}{N})(\qty{720}{m}) = \qty{-892}{J}$. Gravity does \qty{-14.1}{kJ} up and \qty{14.1}{kJ} down, 0 in all. (d) Gravity has a potential, $mgh$: its work depends only on the ends and is zero round the loop. The work of the drag grows with the length of the route and is not zero round a loop, so the drag has no potential.
:::
