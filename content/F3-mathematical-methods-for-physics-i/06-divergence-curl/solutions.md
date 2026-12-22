---
title: Solutions
---

## Check yourself

::: answer chk:dvc-ready
1. $\partial f/\partial x = 2xy$ and $\partial f/\partial y = x^2 + 3$.
2. The arrows are $\hat{\mathbf{y}}$ at $(1, 0)$, $-\hat{\mathbf{x}}$ at $(0, 1)$, $-\hat{\mathbf{y}}$ at $(-1, 0)$ and $\hat{\mathbf{x}}$ at $(0, -1)$. The flow goes round the origin counterclockwise.
3. $\hat{\mathbf{x}} \times \hat{\mathbf{y}} = \hat{\mathbf{z}}$ and $\hat{\mathbf{z}} \times \hat{\mathbf{x}} = \hat{\mathbf{y}}$.
4. $v = \omega r = (\qty{3.5}{rad/s})(\qty{0.10}{m}) = \qty{0.35}{m/s}$.
5. \qty{12}{L} in a minute. The mean speed is $(\qty{2.0e-4}{m^3/s})/(\qty{2.0e-4}{m^2}) = \qty{1.0}{m/s}$.
:::

::: answer chk:dvc-sources
1. $\nabla \cdot \mathbf{v} = 2 - 1 + 3 = 4$, in the unit of $\mathbf{v}$ per metre. It is not zero, so it is not a flow of water with no sources.
2. $\nabla \cdot \mathbf{v} = y + z + x = 6$ at $(1, 2, 3)$.
3. $v = Q/(2\pi h r) = (\qty{1.0e-4}{m^3/s})/\bigl(2\pi(\qty{5.0e-3}{m})(\qty{0.20}{m})\bigr) = \qty{0.0159}{m/s}$. The whole of $Q$, \qty{0.10}{L} each second, crosses the circle.
4. $v_x = ky$ does not change along $x$, and $v_y = v_z = 0$, so every term of @eq:dvc-div is zero. The speed changes across the flow, not along it.
:::

::: answer chk:dvc-turning
1. $(\nabla \times \mathbf{v})_z = 5 - 3 = 2$, in the unit of $\mathbf{v}$ per metre. The curl points up, so the wheel turns counterclockwise, seen from above, at half the curl, 1 radian per unit of time.
2. $\nabla \times \mathbf{v} = (x - x)\,\hat{\mathbf{x}} + (y - y)\,\hat{\mathbf{y}} + (z - z)\,\hat{\mathbf{z}} = \mathbf{0}$.
3. No. The wheel turns at half the component of the curl along its axis, and the component along $\hat{\mathbf{x}}$ is zero.
4. $(\qty{6.0e-5}{m^2/s})/(\qty{0.020}{m})^2 = \qty{0.15}{s^{-1}}$.
:::

::: answer chk:dvc-examples
1. $\nabla \cdot \mathbf{v} = 2c$ and $(\nabla \times \mathbf{v})_z = 2\Omega$. The lines are spirals that wind outward from the centre, counterclockwise for $\Omega > 0$ and $c > 0$.
2. $v = \Gamma/(2\pi r) = (\qty{0.0126}{m^2/s})/(2\pi \cdot \qty{0.060}{m}) = \qty{0.0334}{m/s}$. The square does not enclose the axis, and the curl is zero all over it, so the circulation round it is zero.
3. The vortex has curved lines and no curl. The shear has straight lines and a curl.
:::

::: answer chk:dvc-physics-fields
1. With $G = \const{G}$, $\nabla \cdot \mathbf{g} = -4\pi G\rho = -4\pi G\,(\qty{3000}{kg/m^3}) = \qty{-2.516e-6}{s^{-2}}$.
2. $J = (\qty{2.0}{A})/\bigl(\pi(\qty{5.0e-4}{m})^2\bigr) = \qty{2.546e6}{A/m^2}$, and $\mu_0 J = \qty{3.20}{T/m}$, along the current.
3. No. The divergence has three terms, and the fall of $B_z$ along the axis is one of them. The lines spread out sideways, and the two sideways terms cancel it: away from the magnet the divergence is zero.
:::

::: answer chk:dvc-identities
1. $(\nabla \times \mathbf{F})_x = \partial(x + y)/\partial y - \partial(x + z)/\partial z = 1 - 1 = 0$, and the other two components are zero in the same way. A potential energy is $U = -(xy + yz + zx)$, plus any constant.
2. $\nabla^2(x^2 - y^2) = 2 - 2 = 0$ and $\nabla^2(x^2 + y^2) = 4$. Only $x^2 - y^2$ can be the temperature of a plate in a steady state with no heat made inside it.
3. No. The divergence of a curl is zero everywhere, by @eq:dvc-div-curl, and $2x$ is not.
:::

::: answer chk:dvc-grids
1. $(\qty{30}{\mu T} - \qty{26}{\mu T})/(\qty{0.040}{m}) + (\qty{14}{\mu T} - \qty{16}{\mu T})/(\qty{0.040}{m}) = \qty{100}{\mu T/m} - \qty{50}{\mu T/m} = \qty{50}{\mu T/m}$.
2. The error falls as the square of the step, so a step four times smaller gives an error 16 times smaller.
3. Clockwise turning seen from above is a negative relative vorticity. In the Southern Hemisphere $\sin\varphi < 0$, so $f$ is negative too: the eddy turns the same way as the Earth below it, and its Rossby number is positive.
:::

## Exercises

::: answer exr:dvc-predict-check
(a) \qty{1.2}{m/s}, \qty{0.318}{m/s}, \qty{0.50}{m/s}. (b) The divergence is zero in all three. The curl is \qty{0.20}{s^{-1}} in flow (a), zero in flow (b) and \qty{1.0}{s^{-1}} in flow (c). (c) Flow (a): counterclockwise at \qty{0.10}{rad/s}; flow (b): no turning; flow (c): counterclockwise at \qty{0.50}{rad/s}.
:::

::: solution exr:dvc-predict-check
(a) In flow (a), $v = u_0 + sx = \qty{1.0}{m/s} + (\qty{0.20}{s^{-1}})(\qty{1.0}{m}) = \qty{1.2}{m/s}$. In flow (b), $v = \Gamma/(2\pi r) = (\qty{2.0}{m^2/s})/(2\pi \cdot \qty{1.0}{m}) = \qty{0.318}{m/s}$. In flow (c), $v = \Omega r = \qty{0.50}{m/s}$.

(b) In flow (a), $v_y$ depends only on $x$, so $\nabla \cdot \mathbf{v} = \partial v_y/\partial y = 0$ and $(\nabla \times \mathbf{v})_z = \partial v_y/\partial x = s = \qty{0.20}{s^{-1}}$. In flow (b), both are zero off the axis, as @sec:dvc-examples shows. In flow (c), by @ex:dvc-rigid, the divergence is zero and the curl is $2\Omega = \qty{1.0}{s^{-1}}$.

(c) By @eq:dvc-paddle the wheel turns at half the curl. In flow (a), \qty{0.10}{rad/s} counterclockwise: the water on the right of the wheel moves up faster than on its left. In flow (b), the wheel goes round the centre without turning. In flow (c), it turns counterclockwise at \qty{0.50}{rad/s}, once for each trip round the centre. So the straight flow turns the wheel, and one of the two curved flows does not.
:::

::: answer exr:dvc-div-practice
(a) 12. (b) 0. (c) $2e^x\cos y$, which is 2 at the origin. (d) $2/r$.
:::

::: solution exr:dvc-div-practice
(a) $\nabla \cdot \mathbf{v} = 2x + 2y + 2z = 2 + 4 + 6 = 12$ at $(1, 2, 3)$.

(b) $\partial y/\partial x + \partial(-x)/\partial y = 0$. This is a rigid rotation, clockwise.

(c) $\partial(e^x\cos y)/\partial x = e^x\cos y$ and $\partial(e^x\sin y)/\partial y = e^x\cos y$, so $\nabla \cdot \mathbf{v} = 2e^x\cos y$, and 2 at the origin.

(d) $\partial(x/r)/\partial x = 1/r - x \cdot x/r^3$, by the quotient rule with $\partial r/\partial x = x/r$. The three terms add to $3/r - (x^2 + y^2 + z^2)/r^3 = 3/r - 1/r = 2/r$. The arrows all have the length 1, and still the field has sources everywhere: the flow out of a sphere of radius $r$ is $4\pi r^2$, which grows with $r$.
:::

::: answer exr:dvc-curl-practice
(a) $-(x^2 + y^2)\,\hat{\mathbf{z}}$, zero only at the origin. (b) $\hat{\mathbf{x}} + \hat{\mathbf{y}} + \hat{\mathbf{z}}$. (c) $2y\,\hat{\mathbf{x}} - 2x\,\hat{\mathbf{y}}$, which is $-2\,\hat{\mathbf{y}}$ at $(1, 0, 0)$.
:::

::: solution exr:dvc-curl-practice
(a) $(\nabla \times \mathbf{v})_z = \partial(-xy^2)/\partial x - \partial(x^2 y)/\partial y = -y^2 - x^2$. It is zero only where $x = y = 0$, and negative elsewhere: the flow turns clockwise.

(b) By @eq:dvc-curl, the $x$ component is $\partial y/\partial y - \partial x/\partial z = 1$, the $y$ component is $\partial z/\partial z - \partial y/\partial x = 1$, and the $z$ component is $\partial x/\partial x - \partial z/\partial y = 1$.

(c) Only $v_z$ is not zero, so the curl is $(\partial v_z/\partial y)\,\hat{\mathbf{x}} - (\partial v_z/\partial x)\,\hat{\mathbf{y}} = 2y\,\hat{\mathbf{x}} - 2x\,\hat{\mathbf{y}}$. At $(1, 0, 0)$ it is $-2\,\hat{\mathbf{y}}$. Put a paddle wheel there with its axis along $y$. The flow is faster on its side at larger $x$, and the wheel turns clockwise as seen from positive $y$, as the sign says.
:::

::: answer exr:dvc-wall-flow
(a) Both are zero. (c) The width grows ten times in \qty{4.61}{s}. (d) No.
:::

::: solution exr:dvc-wall-flow
(a) $\nabla \cdot \mathbf{v} = a - a = 0$, and $(\nabla \times \mathbf{v})_z = \partial(-ay)/\partial x - \partial(ax)/\partial y = 0$.

(b) A line of the flow has the slope $\mathrm{d}y/\mathrm{d}x = v_y/v_x = -y/x$. The curves $xy = C$ have $x\,\mathrm{d}y + y\,\mathrm{d}x = 0$, the same slope. They are hyperbolas. The two axes are the lines of the flow through the point where the jet lands.

(c) The two sides at $x$ and $x + \Delta x$ move at $ax$ and $a(x + \Delta x)$, so the width grows at $\mathrm{d}(\Delta x)/\mathrm{d}t = a\,\Delta x$, and $\Delta x = \Delta x_0 e^{at}$. In the same way $\Delta y = \Delta y_0 e^{-at}$, and the area $\Delta x\,\Delta y$ stays the same, as a zero divergence requires. The width grows ten times when $e^{at} = 10$, at $t = \ln 10/a = \qty{4.61}{s}$.

(d) No: the curl is zero. The square is stretched into a long thin rectangle, but its sides stay along the axes.
:::

::: answer exr:dvc-loop-circulation
(a) $2a(x + y)\,\hat{\mathbf{z}}$. (b) $2aL^3 = \qty{0.050}{m^2/s}$. (c) The same.
:::

::: solution exr:dvc-loop-circulation
(a) $(\nabla \times \mathbf{v})_z = \partial(ax^2)/\partial x - \partial(-ay^2)/\partial y = 2ax + 2ay$.

(b) On the bottom side, $y = 0$, $v_x = 0$, and the side adds nothing. On the right side, $x = L$, $v_y = aL^2$ along the whole side, which adds $aL^2 \cdot L = aL^3$. On the top side, $y = L$, the step is along $-\hat{\mathbf{x}}$ and $v_x = -aL^2$, which adds $(-aL^2)(-L) = aL^3$. On the left side, $x = 0$, $v_y = 0$. The circulation is $2aL^3 = 2(\qty{0.20}{m^{-1} s^{-1}})(\qty{0.50}{m})^3 = \qty{0.050}{m^2/s}$.

(c) At the centre $(L/2, L/2)$ the curl is $2a(L/2 + L/2) = 2aL$, and times the area $L^2$ it gives $2aL^3$, the same. The curl grows in proportion to $x + y$, so over the square its mean equals its value at the centre, for a square of any size. For most other fields, the two agree only in the limit of a small square.
:::

::: answer exr:dvc-sector
(a) Zero. (b) $\Omega\,\Delta\theta\,(r_2^2 - r_1^2)$, which is $2\Omega$ times the area $\tfrac12\Delta\theta\,(r_2^2 - r_1^2)$. (c) The vortex has no curl inside the loop; the rigid rotation has the curl $2\Omega$.
:::

::: solution exr:dvc-sector
(a) On the two radial pieces the flow is across the path, and $\mathbf{v} \cdot \mathrm{d}\mathbf{l} = 0$. On the outer arc, traced counterclockwise, the speed is $\Gamma/(2\pi r_2)$ along the path over the length $r_2\,\Delta\theta$, which adds $\Gamma\,\Delta\theta/(2\pi)$. On the inner arc, traced clockwise, it adds $-\Gamma\,\Delta\theta/(2\pi)$. The circulation is zero, for any $r_1$, $r_2$ and $\Delta\theta$.

(b) The arcs now add $\Omega r_2 \cdot r_2\,\Delta\theta$ and $-\Omega r_1 \cdot r_1\,\Delta\theta$, so the circulation is $\Omega\,\Delta\theta\,(r_2^2 - r_1^2)$. The area between the arcs is $\tfrac12\Delta\theta\,(r_2^2 - r_1^2)$, and the circulation is $2\Omega$ times it.

(c) Shrink the loop to a point. The circulation per unit area is zero for the vortex and $2\Omega$ for the rigid rotation, at every point that the loop can surround without enclosing the axis. These are the curls of @sec:dvc-examples, and you found them without taking a derivative.
:::

::: answer exr:dvc-tornado
(a) \qty{1.2}{rad/s}, \qty{2.4}{s^{-1}} and \qty{5.24}{s}. (b) \qty{1.885e4}{m^2/s}. (c) \qty{6.0}{m/s}, with zero curl.
:::

::: solution exr:dvc-tornado
(a) The core turns as a rigid body with $\Omega = v/a = (\qty{60}{m/s})/(\qty{50}{m}) = \qty{1.2}{rad/s}$. The curl inside is $2\Omega = \qty{2.4}{s^{-1}}$, and debris in the core goes round once in $2\pi/\Omega = \qty{5.24}{s}$.

(b) Round the edge of the core, $\Gamma = 2\pi a v = 2\pi(\qty{50}{m})(\qty{60}{m/s}) = \qty{1.885e4}{m^2/s}$, and the same round every larger circle, since there is no curl outside the core.

(c) Outside the core $v = \Gamma/(2\pi r)$, so at ten times the radius of the core the wind is ten times weaker, \qty{6.0}{m/s}, and the curl is zero.
:::

::: answer exr:dvc-charged-ball
(a) \qty{1.910e-5}{C/m^3}. (b) $\rho/\varepsilon_0 = \qty{2.157e6}{V/m^2}$. (c) \qty{3.595e4}{V/m}, the same both ways.
:::

::: solution exr:dvc-charged-ball
(a) $\rho = Q/(\tfrac43\pi R^3) = (\qty{1.0e-8}{C})/(\qty{5.236e-4}{m^3}) = \qty{1.910e-5}{C/m^3}$.

(b) $\mathbf{E} = c\,\mathbf{r}$ with $c = \rho/(3\varepsilon_0)$, which by @ex:dvc-cloud has the divergence $3c = \rho/\varepsilon_0 = \qty{2.157e6}{V/m^2}$. The charge is the source of the field, as mass is the sink of the field of gravity in @eq:dvc-div-g.

(c) At $r = R$, $E = \rho R/(3\varepsilon_0) = (\qty{2.157e6}{V/m^2})(\qty{0.050}{m})/3 = \qty{3.595e4}{V/m}$. The field of a point charge, $Q/(4\pi\varepsilon_0 R^2)$ with $Q = \qty{1.0e-8}{C}$ and $R = \qty{0.050}{m}$, gives \qty{3.595e4}{V/m} too: the two agree at the surface.
:::

::: answer exr:dvc-coax
(a) \qty{3.95}{T/m} along the current in the wire, zero between, \qty{0.808}{T/m} against the current in the wire in the tube, zero outside. (b) \qty{0.40}{mT}.
:::

::: solution exr:dvc-coax
(a) In the inner wire, $J = I/(\pi a^2)$ and $|\nabla \times \mathbf{B}| = \mu_0 I/(\pi a^2) = \qty{3.95}{T/m}$, out of the page. Between the conductors and outside the cable there is no current, and the curl is zero. In the tube, $J = I/\bigl(\pi(c^2 - b^2)\bigr)$ into the page, and the curl is $\mu_0 J = \qty{0.808}{T/m}$, into the page.

(b) At \qty{1.0}{mm} the circle encloses the whole inner current, and $B = \mu_0 I/(2\pi r) = \qty{0.40}{mT}$, by @eq:dvc-wire-outside.

(c) A circle that encloses the whole cable encloses the current $I$ out and $I$ in, a net current of zero. The field outside goes round the axis in circles and has the same size all round a circle, so its circulation is $2\pi r B$. For the field of each conductor by itself the circulation is $\mu_0$ times its current, and the sum is zero, so $B = 0$. A coaxial cable keeps its field inside.
:::

::: answer exr:dvc-identities-check
(a) $\nabla f = 2xyz^3\,\hat{\mathbf{x}} + x^2 z^3\,\hat{\mathbf{y}} + 3x^2 y z^2\,\hat{\mathbf{z}}$, with zero curl. (b) $\nabla \times \mathbf{A} = -y\,\hat{\mathbf{x}} - z\,\hat{\mathbf{y}} - x\,\hat{\mathbf{z}}$, with zero divergence. (c) $2yz^3 + 6x^2 yz$.
:::

::: solution exr:dvc-identities-check
(a) The components of the curl of $\nabla f$ are $\partial(3x^2yz^2)/\partial y - \partial(x^2z^3)/\partial z = 3x^2z^2 - 3x^2z^2 = 0$, then $\partial(2xyz^3)/\partial z - \partial(3x^2yz^2)/\partial x = 6xyz^2 - 6xyz^2 = 0$, and $\partial(x^2z^3)/\partial x - \partial(2xyz^3)/\partial y = 2xz^3 - 2xz^3 = 0$.

(b) $(\nabla \times \mathbf{A})_x = \partial(zx)/\partial y - \partial(yz)/\partial z = -y$, $(\nabla \times \mathbf{A})_y = \partial(xy)/\partial z - \partial(zx)/\partial x = -z$, and $(\nabla \times \mathbf{A})_z = \partial(yz)/\partial x - \partial(xy)/\partial y = -x$. Each component does not depend on its own coordinate, so the divergence is $0 + 0 + 0$.

(c) $\nabla^2 f = \partial^2 f/\partial x^2 + \partial^2 f/\partial y^2 + \partial^2 f/\partial z^2 = 2yz^3 + 0 + 6x^2yz$.
:::

::: answer exr:dvc-vortex-force
(b) $2\pi k = \qty{1.257}{J}$ for both rings. (d) $U = -k\arctan(y/x)$, plus a constant.
:::

::: hint exr:dvc-vortex-force
The force has the form of the vortex of @eq:dvc-vortex. On a circle of radius $r$ it points along the circle with the size $k/r$. For (d), the polar angle $\theta$ has the gradient $\hat{\boldsymbol{\theta}}/r$.
:::

::: solution exr:dvc-vortex-force
(a) $\mathbf{F}$ is the vortex of @eq:dvc-vortex with $\Gamma/(2\pi)$ replaced by $k$. Its curl is $k\bigl[(y^2 - x^2)/r^4 + (x^2 - y^2)/r^4\bigr] = 0$ for $r \ne 0$, as @sec:dvc-examples showed.

(b) On a ring of radius $r$ the force points along the ring, counterclockwise, with the size $k/r$, so the work once round is $(k/r)(2\pi r) = 2\pi k = \qty{1.257}{J}$, the same for both rings. Each trip round adds \qty{1.257}{J} to the kinetic energy of the bead.

(c) The test of @sec:dvc-identities runs one way: a force from a potential has no curl. The reverse needs a region in which every loop can shrink to a point. The force is not defined at the origin, and the region of all other points has a hole there: a ring round the origin cannot shrink to a point without crossing it. So a zero curl off the origin does not make $\mathbf{F}$ a gradient there, and the work round the ring need not be zero. The work is the same for any two rings round the origin, because there is no curl between them.

(d) In the half plane $x > 0$ every loop can shrink to a point, so a potential exists. The polar angle $\theta = \arctan(y/x)$ has $\nabla\theta = (-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})/r^2$, so $\mathbf{F} = k\,\nabla\theta$ and $U = -k\theta = -k\arctan(y/x)$, plus a constant. Round the whole origin, $\theta$ grows by $2\pi$ and does not come back to its first value, so $U$ cannot have a single value at each point there.
:::

::: answer exr:dvc-plate
(a) $\nabla^2 T = 0$; \qty{51.5}{°C}, and the mean of the neighbours is the same. (b) \qty{-2000}{K/m^2}; \qty{1.0e5}{W/m^3}, which is the power per unit volume. (c) The second.
:::

::: solution exr:dvc-plate
(a) $\nabla^2 T = 2a - 2a = 0$. At the point, $T = \qty{50}{°C} + (\qty{200}{K/m^2})\bigl((\qty{0.10}{m})^2 - (\qty{0.05}{m})^2\bigr) = \qty{51.5}{°C}$. The neighbours at $x \pm h$ add $2ah^2$ to the sum of the two, and the neighbours at $y \pm h$ add $-2ah^2$. So the mean of the four is \qty{51.5}{°C}, the value at the point. It is exact here, because the temperature has no terms of higher order.

(b) $\nabla^2 T = -2b - 2b = -4b = \qty{-2000}{K/m^2}$. The flow of heat has $\nabla \cdot \mathbf{q} = -\lambda\nabla^2 T = (\qty{50}{W/(m K)})(\qty{2000}{K/m^2}) = \qty{1.0e5}{W/m^3}$. In a steady state the heat that leaves each small box each second must be made inside it, so the current makes \qty{1.0e5}{W/m^3}: the divergence of $\mathbf{q}$ is the source density of heat.

(c) The second plate is hottest at its centre, where heat is made. The first has zero Laplacian, so each value is the mean of its neighbours, and its hottest point lies on its edge.
:::

::: answer exr:dvc-grid-step
(a) $kh = 0.0775$. (b) \qty{1.23}{km}. (c) The OSCAR grid has steps of about \qty{30}{km}, 24 times larger.
:::

::: solution exr:dvc-grid-step
(a) The error is $(kh)^2/6 = 0.001$, so $kh = \sqrt{0.006} = 0.0775$.

(b) $k = 2\pi/(\qty{100}{km})$, so $h = 0.0775/k = 0.0775 \times (\qty{100}{km})/(2\pi) = \qty{1.23}{km}$.

(c) At the eddy the OSCAR steps are \qty{29.9}{km} and \qty{37.1}{km}, about 24 and 30 times larger. With $kh = 1.88$ for the step of \qty{29.9}{km}, the test field would give its curl low by more than half: a grid of that step cannot resolve eddies \qty{100}{km} across, only larger ones.
:::

::: answer exr:dvc-grid-wind
(a) $\nabla \cdot \mathbf{v} = \qty{-9.0e-5}{s^{-1}}$ and $(\nabla \times \mathbf{v})_z = \qty{2.2e-4}{s^{-1}}$. (b) Counterclockwise, a low. (c) \qty{0.090}{m/s}.
:::

::: solution exr:dvc-grid-wind
(a) With $2\Delta x = 2\Delta y = \qty{100}{km}$, by @eq:dvc-central,
$$ \nabla \cdot \mathbf{v} \approx \frac{(-2.0 - 3.0) + (-1.5 - 2.5)}{\qty{1.0e5}{m}}\ \mathrm{m/s} = \qty{-9.0e-5}{s^{-1}} , \qquad (\nabla \times \mathbf{v})_z \approx \frac{(6.0 + 5.0) - (-6.0 - 5.0)}{\qty{1.0e5}{m}}\ \mathrm{m/s} = \qty{2.2e-4}{s^{-1}} . $$
(b) The curl is positive, so the air turns counterclockwise, seen from above. In the Northern Hemisphere air turns that way round a low, and the air flows in toward it, as the negative divergence says.

(c) With the full divergence zero, $\partial w/\partial z = -\nabla \cdot \mathbf{v} = \qty{9.0e-5}{s^{-1}}$, so at \qty{1.0}{km} the air rises at $(\qty{9.0e-5}{s^{-1}})(\qty{1000}{m}) = \qty{0.090}{m/s}$. Rising air cools, and its water forms clouds: a low brings clouds and rain.
:::

::: answer exr:dvc-ocean-ring
(a) $v_\mathrm{E} = \qty{-0.4989}{m/s}$, $v_\mathrm{W} = \qty{0.6455}{m/s}$, $u_\mathrm{N} = \qty{0.5942}{m/s}$ and $u_\mathrm{S} = \qty{-0.0931}{m/s}$; $\zeta = \qty{-2.952e-5}{s^{-1}}$. (b) Clockwise. (c) $-0.313$, and 4.93 days.
:::

::: hint exr:dvc-ocean-ring
The rows of the file are in steps of a third of a degree. At the latitude $\varphi$, $\Delta x = R\cos\varphi \cdot (\pi/540)$ and $\Delta y = R \cdot (\pi/540)$, with $R = \const{R_E_mean}$.
:::

::: solution exr:dvc-ocean-ring
(a) The rows at $40.6667^\circ$ and $40.0000^\circ$ north give $u_\mathrm{N}$ and $u_\mathrm{S}$, and the columns at $61.6667^\circ$ and $62.3333^\circ$ west give $v_\mathrm{E}$ and $v_\mathrm{W}$, with the values above. At $\varphi = 40.3333^\circ$, $\Delta x = \qty{28.254}{km}$ and $\Delta y = \qty{37.065}{km}$. Then
$$ \frac{\partial v}{\partial x} \approx \frac{-0.4989 - 0.6455}{\qty{56509}{m}}\ \mathrm{m/s} = \qty{-2.0252e-5}{s^{-1}} , \qquad \frac{\partial u}{\partial y} \approx \frac{0.5942 + 0.0931}{\qty{74130}{m}}\ \mathrm{m/s} = \qty{9.272e-6}{s^{-1}} , $$
and $\zeta = \qty{-2.0252e-5}{s^{-1}} - \qty{9.272e-6}{s^{-1}} = \qty{-2.952e-5}{s^{-1}}$.

(b) The water flows south on the east side, north on the west side, east on the north side and west on the south side: clockwise, as the negative sign says.

(c) $f = 2\Omega\sin\varphi = 2(\qty{7.2921e-5}{rad/s})(0.6472) = \qty{9.439e-5}{s^{-1}}$, so $\zeta/f = -0.313$. The water turns at $|\zeta|/2 = \qty{1.476e-5}{rad/s}$, once in \qty{4.26e5}{s}, or 4.93 days.

(d) This ring turns the other way from the eddy south of the stream, at a similar rate: $|\zeta|$ is \qty{2.95e-5}{s^{-1}} here and \qty{3.31e-5}{s^{-1}} there, and both Rossby numbers are near a third. On this grid each eddy is only a few cells across, so both cores probably turn faster than these values say.
:::

::: answer exr:dvc-lab-layer
(a) \qty{-9.8}{\mu T/cm} in the table layer and \qty{-8.0}{\mu T/cm} in the block layer. (b) It leaves out $\partial B_z/\partial z = \qty{6.90}{\mu T/cm}$.
:::

::: solution exr:dvc-lab-layer
(a) In the table layer, $\partial B_x/\partial x \approx (36.7 - 105.7)/(\qty{4.0}{cm}) = \qty{-17.25}{\mu T/cm}$ and $\partial B_y/\partial y \approx (15.8 + 14.1)/(\qty{4.0}{cm}) = \qty{7.475}{\mu T/cm}$, with the sum \qty{-9.775}{\mu T/cm}. In the block layer, $(33.5 - 89.3)/4.0 = -13.95$ and $(11.8 + 11.9)/4.0 = 5.925$, with the sum \qty{-8.025}{\mu T/cm}. (b) The field of the magnet is not a field in a plane: while it weakens along $x$, its lines also spread out along $z$, above and below the plane of the magnet. The sum in the plane leaves out $\partial B_z/\partial z$, which the two layers give as \qty{6.90}{\mu T/cm}. With it the divergence is $(-9.775 - 8.025)/2 + 6.90 = \qty{-2.00}{\mu T/cm}$, within the errors of zero and of the grid. A map in one layer cannot test $\nabla \cdot \mathbf{B} = 0$; it needs a second layer.
:::

::: answer exr:dvc-lab-earth
(a) Only the arrows change. (b) $\Delta B_x = \qty{-0.19}{\mu T}$ and $\Delta B_y = \qty{-1.92}{\mu T}$; the curl changes by \qty{-0.24}{\mu T/cm}, less than its uncertainty of \qty{0.61}{\mu T/cm}, and the divergence by \qty{-0.02}{\mu T/cm}.
:::

::: solution exr:dvc-lab-earth
(a) The field of the Earth is the same at every point of the grid, so it adds the same amount to each reading and drops out of every difference of @eq:dvc-central. The divergence and the curl do not change. The arrows do, because each one is then the sum of the field of the magnet and the field of the Earth, \qty{19.4}{\mu T} in the plane. (b) In axes turned counterclockwise by $\alpha$, the components are $B_x' = B_x\cos\alpha + B_y\sin\alpha$ and $B_y' = -B_x\sin\alpha + B_y\cos\alpha$. With $\cos 2.0^\circ = 0.99939$ and $\sin 2.0^\circ = 0.034899$, $B_x' = 55.066 - 0.161 = \qty{54.906}{\mu T}$ and $B_y' = -1.923 - 4.597 = \qty{-6.520}{\mu T}$: the changes are \qty{-0.19}{\mu T} and \qty{-1.92}{\mu T}. The field of the Earth that you take away was measured with the phone straight, so the changes stay in the reading. The reading at $(14, 0)$ is the E neighbour of $(12, 0)$. In the curl of the table layer it enters as $B_{y,\mathrm{E}}/(\qty{4.0}{cm})$, a change of \qty{-0.480}{\mu T/cm}, and the curl of the lab is the mean of two layers, so it changes by \qty{-0.240}{\mu T/cm}, from 0.76 to \qty{0.52}{\mu T/cm}. This is less than $\sigma_\mathrm{curl} = \qty{0.61}{\mu T/cm}$: one turned reading would not show. In the divergence the change of $B_x$ enters as $-0.194/4.0/2 = \qty{-0.024}{\mu T/cm}$. A turn of the phone moves mostly the component across the field, and so the curl more than the divergence.
:::

::: answer exr:dvc-lab-step
(a) At \qty{1.0}{cm}: 0.37, 2.73, \qty{2.75}{\mu T/cm}; at \qty{2.0}{cm}: 1.47, 1.36, \qty{2.01}{\mu T/cm}; at \qty{3.0}{cm}: 3.31, 0.91, \qty{3.43}{\mu T/cm}. (b) $h = \qty{1.74}{cm}$, $E = \qty{1.92}{\mu T/cm}$. (c) $h = \qty{1.38}{cm}$, $E = \qty{1.21}{\mu T/cm}$.
:::

::: hint exr:dvc-lab-step
Set the derivative of $E^2 = a^2h^4 + b^2/h^2$ with respect to $h$ to zero. At the best step the first term is half the second.
:::

::: solution exr:dvc-lab-step
(a) With $b = \sqrt{2.5}\times\qty{1.73}{\mu T} = \qty{2.73}{\mu T}$: at $h = \qty{1.0}{cm}$, $ah^2 = 0.37$ and $b/h = 2.73$, so $E = \qty{2.75}{\mu T/cm}$; at \qty{2.0}{cm}, $1.47$ and $1.36$, so $E = \qty{2.01}{\mu T/cm}$; at \qty{3.0}{cm}, $3.31$ and $0.91$, so $E = \qty{3.43}{\mu T/cm}$. (b) $\mathrm{d}E^2/\mathrm{d}h = 4a^2h^3 - 2b^2/h^3 = 0$ gives $h^6 = b^2/(2a^2) = 7.45/0.271 = 27.5$ in $\unit{cm^6}$, so $h = \qty{1.74}{cm}$. There $ah^2 = 1.11$ and $b/h = 1.57$, and $E = \qty{1.92}{\mu T/cm}$. The step of the lab, \qty{2.0}{cm}, is close to the best, and gives only 4 percent more; a step of \qty{1.0}{cm} would be worse, because the noise of the readings would grow more than the error of the grid falls. (c) Halving $\sigma$ halves $b$ and divides $h^6$ by 4, so $h = \qty{1.74}{cm}/4^{1/6} = \qty{1.38}{cm}$. At the best step $a^2h^4 = b^2/(2h^2)$, so $E = \sqrt{3/2}\,b/h$, and $E$ falls by the factor $0.5 \times 4^{1/6} = 0.630$ to \qty{1.21}{\mu T/cm}. A template that holds the phone, or the mean of several placings, does more than any choice of step.
:::

::: answer exr:dvc-misc-zero
(a) Divergence \qty{0.40}{s^{-1}}, curl zero. (b) Divergence zero, curl \qty{0.40}{s^{-1}} along $z$. (c) Both zero.
:::

::: solution exr:dvc-misc-zero
(a) $\nabla \cdot \mathbf{v} = \partial(bx)/\partial x = b = \qty{0.40}{s^{-1}}$ at every point, the plane $x = 0$ included, where the flow is zero; the curl is zero, since $v_x$ depends only on $x$. This answers "the divergence is zero where the field is zero": the flow spreads out from the plane on both sides. (b) The divergence is $0 + 0 = 0$, and by @eq:dvc-curl-z the curl is $\Omega + \Omega = 2\Omega = \qty{0.40}{s^{-1}}$ along $z$, on the axis too, where the flow is zero. This answers the same misconception, for the curl. (c) $\nabla \cdot \mathbf{v} = a + a - 2a = 0$, and every component depends only on its own coordinate, so the curl is zero. The flow comes in along $z$ and leaves along $x$ and $y$; along the $z$ axis it gets weaker toward the origin and still has no divergence, which answers "a field that gets weaker has a negative divergence".
:::

::: answer exr:dvc-two-parts
(a) $(1 + p)\,c\,r^{p - 1}$ along $z$. (b) $p = -1$, the vortex. (c) $2c$, the rigid rotation with $\Omega = c$. (d) $v/R = c\,r$ and $-\partial v/\partial n = 2c\,r$: the change of the speed is twice the bend.
:::

::: solution exr:dvc-two-parts
(a) The lines are circles that bend to the left with $R = r$, so $v/R = c\,r^{p - 1}$. The distance $n$ to the left points toward the axis, so $\partial v/\partial n = -\mathrm{d}v/\mathrm{d}r = -p\,c\,r^{p - 1}$. By @eq:dvc-two-parts the curl is $c\,r^{p - 1} + p\,c\,r^{p - 1} = (1 + p)\,c\,r^{p - 1}$. (b) It is zero for $p = -1$, the speed $c/r$ of the vortex of @eq:dvc-vortex with $\Gamma = 2\pi c$: the two parts cancel. (c) For $p = 1$ the speed is $c\,r$, a rigid rotation with $\Omega = c$, and the curl is $2c$, as @ex:dvc-rigid found from the components: the two parts are equal. (d) For $p = 2$, $v/R = c\,r$ and $-\partial v/\partial n = 2c\,r$, and the curl is $3c\,r$. Check with @eq:dvc-curl-z: $v_x = -c\,r\,y$ and $v_y = c\,r\,x$ with $r = \sqrt{x^2 + y^2}$, so $\partial v_y/\partial x = c\,(r + x^2/r)$ and $\partial v_x/\partial y = -c\,(r + y^2/r)$, and the curl is $c\,(2r + r) = 3c\,r$.
:::
