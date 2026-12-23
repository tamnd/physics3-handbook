---
title: Exercises
---

## Sources and turning

::: exercise exr:dvc-predict-check {level=1 kind=computation}
Here are numbers for the three flows of @fig:dvc-predict. Flow (a) is $\mathbf{v} = (u_0 + sx)\,\hat{\mathbf{y}}$, with $u_0 = \qty{1.0}{m/s}$, $s = \qty{0.20}{s^{-1}}$ and P at $x = \qty{1.0}{m}$. Flow (b) is the vortex of @eq:dvc-vortex with $\Gamma = \qty{2.0}{m^2/s}$. Flow (c) is the rigid rotation $\Omega\,(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$ with $\Omega = \qty{0.50}{rad/s}$. In flows (b) and (c), P is at the distance \qty{1.0}{m} from the centre. (a) Find the speed of the water at P in each flow. (b) Find the divergence and the curl at P in each. (c) Which way, and at what rate, does the paddle wheel at P turn in each? Compare with your predictions.
:::

::: exercise exr:dvc-div-practice {level=1 kind=computation}
Find the divergence of each field. (a) $\mathbf{v} = x^2\,\hat{\mathbf{x}} + y^2\,\hat{\mathbf{y}} + z^2\,\hat{\mathbf{z}}$ at the point $(1, 2, 3)$. (b) $\mathbf{v} = y\,\hat{\mathbf{x}} - x\,\hat{\mathbf{y}}$. (c) $\mathbf{v} = e^x\cos y\,\hat{\mathbf{x}} + e^x\sin y\,\hat{\mathbf{y}}$, in general and at the origin. (d) The unit vector $\hat{\mathbf{r}} = \mathbf{r}/r$ in space, at the distance $r$ from the origin.
:::

::: exercise exr:dvc-curl-practice {level=1 kind=computation}
Find the curl of each field. (a) $\mathbf{v} = x^2 y\,\hat{\mathbf{x}} - xy^2\,\hat{\mathbf{y}}$. Where in the plane is the curl zero? (b) $\mathbf{v} = z\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}} + y\,\hat{\mathbf{z}}$. (c) $\mathbf{v} = (x^2 + y^2)\,\hat{\mathbf{z}}$, a flow along $z$ that is faster farther from the $z$ axis. Which way does the curl point at the point $(1, 0, 0)$?
:::

::: exercise exr:dvc-wall-flow {level=2 kind=derivation}
A jet of water falls on a wide flat floor and spreads along it. Near the point where the jet lands, in the plane of @fig:dvc-exr-wall, the flow is $\mathbf{v} = ax\,\hat{\mathbf{x}} - ay\,\hat{\mathbf{y}}$, with $a = \qty{0.50}{s^{-1}}$ and the floor at $y = 0$. (a) Find the divergence and the curl. (b) Show that the lines of the flow are the curves $xy = C$. (c) The flow carries a small square of water with its sides along the axes. Show that its area stays the same, and find the time in which its width along $x$ becomes ten times as large. (d) Does a small paddle wheel in the flow turn?
:::

::: figure fig:dvc-exr-wall {fig=f3-06-exr-wall width=0.7}
The flow $\mathbf{v} = ax\,\hat{\mathbf{x}} - ay\,\hat{\mathbf{y}}$ of @exr:dvc-wall-flow above a floor at $y = 0$, with its lines and a small square of water drawn at two moments.
:::

::: exercise exr:dvc-loop-circulation {level=2 kind=derivation}
The flow $\mathbf{v} = a\,(-y^2\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}})$ has $a = \qty{0.20}{m^{-1} s^{-1}}$. (a) Find its curl. (b) Find the circulation round the square with the corners $(0, 0)$, $(L, 0)$, $(L, L)$ and $(0, L)$, traced counterclockwise as in @fig:dvc-exr-loop, with $L = \qty{0.50}{m}$. Take one side after another. (c) Compare it with the curl at the centre of the square times its area. Why do the two agree here for a square of any size?
:::

::: figure fig:dvc-exr-loop {fig=f3-06-exr-loop width=0.7}
The flow of @exr:dvc-loop-circulation and the square loop of side $L$ with one corner at the origin, traced counterclockwise.
:::

::: exercise exr:dvc-sector {level=2 kind=derivation}
A loop is made of two arcs of circles about the origin, of the radii $r_1$ and $r_2 > r_1$, joined by two pieces of the radii at the angles $0$ and $\Delta\theta$. (a) Find the circulation of the vortex of @eq:dvc-vortex round the loop, traced counterclockwise, one piece after another. (b) Do the same for the rigid rotation with the angular velocity $\Omega$, and show that the circulation is $2\Omega$ times the area of the loop. (c) What do the two results tell you about the curl of each flow?
:::

::: exercise exr:dvc-tornado {level=2 kind=computation}
Model a tornado as a Rankine vortex with a core of radius $a = \qty{50}{m}$ and the largest wind $v = \qty{60}{m/s}$ at the edge of the core. (a) Find the angular velocity of the core, the curl inside it, and the period of the turning of a piece of debris carried in the core. (b) Find the circulation round a circle that encloses the core. (c) Find the wind \qty{500}{m} from the axis, and the curl there.
:::

## The fields of physics

::: exercise exr:dvc-charged-ball {level=2 kind=computation}
A ball of radius $R = \qty{5.0}{cm}$ carries the charge $Q = \qty{10}{nC}$, spread evenly through its volume. Inside it, the electric field is $\mathbf{E} = \rho\,\mathbf{r}/(3\varepsilon_0)$, where $\rho$ is the charge density and $\varepsilon_0 = \const{epsilon_0}$. (a) Find $\rho$. (b) Find $\nabla \cdot \mathbf{E}$ inside the ball, and show that it equals $\rho/\varepsilon_0$. (c) Find the field at the surface, and check it against the field $Q/(4\pi\varepsilon_0 R^2)$ of a point charge.
:::

::: exercise exr:dvc-coax {level=2 kind=computation}
A coaxial cable carries $I = \qty{2.0}{A}$ along its inner wire, of radius $a = \qty{0.45}{mm}$, and back along its outer conductor, a tube with the radii $b = \qty{1.5}{mm}$ and $c = \qty{1.8}{mm}$ (@fig:dvc-exr-coax). Each current is spread evenly over its cross-section. (a) Find the curl of the magnetic field inside the inner wire, between the conductors, in the tube and outside the cable. (b) Find the field \qty{1.0}{mm} from the axis. (c) Outside the cable the field is zero. Explain this with the circulation round a circle that encloses the whole cable.
:::

::: figure fig:dvc-exr-coax {fig=f3-06-exr-coax width=0.7}
The cross-section of the coaxial cable of @exr:dvc-coax: the inner wire of radius $a$ with the current out of the page, and the outer tube between the radii $b$ and $c$ with the current into the page.
:::

::: exercise exr:dvc-identities-check {level=1 kind=computation}
(a) For $f = x^2 y z^3$, find $\nabla f$, and check that its curl is zero, component by component. (b) For $\mathbf{A} = xy\,\hat{\mathbf{x}} + yz\,\hat{\mathbf{y}} + zx\,\hat{\mathbf{z}}$, find $\nabla \times \mathbf{A}$, and check that its divergence is zero. (c) Find $\nabla^2 f$.
:::

::: exercise exr:dvc-vortex-force {level=3 kind=derivation}
A bead slides without friction on a horizontal ring of wire about the origin, pushed by the force $\mathbf{F} = k\,(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})/(x^2 + y^2)$, with $k = \qty{0.20}{N m}$. (a) Show that $\nabla \times \mathbf{F} = \mathbf{0}$ at every point off the origin. (b) Find the work that the force does on the bead once round a ring of radius \qty{0.10}{m}, and round a ring of radius \qty{1.0}{m}. (c) Explain why a field with no curl can do work round a closed path here, and why this does not contradict the test of @sec:dvc-identities. (d) Find a potential energy $U$ for $\mathbf{F}$ in the half plane $x > 0$.
:::

::: exercise exr:dvc-plate {level=2 kind=computation}
A thin metal plate with the thermal conductivity $\lambda = \qty{50}{W/(m K)}$ is in a steady state. (a) On the first plate the temperature is $T = T_0 + a\,(x^2 - y^2)$, with $T_0 = \qty{50}{°C}$ and $a = \qty{200}{K/m^2}$. Find $\nabla^2 T$, the temperature at $(\qty{0.10}{m}, \qty{0.05}{m})$, and the mean of the four neighbours at \qty{2.0}{cm} from that point. (b) On the second plate, which carries an electric current, $T = T_0 - b\,(x^2 + y^2)$ with $b = \qty{500}{K/m^2}$. Find $\nabla^2 T$, the divergence of the flow of heat $\mathbf{q} = -\lambda\nabla T$, and the power that the current makes per unit volume. (c) Which plate has its hottest point inside?
:::

## Data on a grid

::: exercise exr:dvc-grid-step {level=1 kind=estimation}
Use the test field of @sec:dvc-grids. (a) What step $kh$ gives the curl with an error of 0.1 percent? (b) If the cells of a pattern of eddies are \qty{100}{km} across, so that $2\pi/k = \qty{100}{km}$, what step of a grid does that need? (c) Compare it with the steps of the OSCAR grid at the eddy of @ex:dvc-eddy.
:::

::: exercise exr:dvc-grid-wind {level=2 kind=computation}
Four weather stations stand \qty{50}{km} east, west, north and south of a town, as in @fig:dvc-exr-grid. They report the east and the north component of the wind in m/s: E $(-2.0, 6.0)$, W $(3.0, -5.0)$, N $(-6.0, -1.5)$ and S $(5.0, 2.5)$. (a) Estimate the divergence and the curl of the wind over the town. (b) Which way does the air turn, and is the town under a high or a low? (c) If the air does not change its density and the divergence holds up to \qty{1.0}{km}, find the upward speed of the air there, with zero at the ground. What weather does this bring?
:::

::: figure fig:dvc-exr-grid {fig=f3-06-exr-grid width=0.7}
The four weather stations of @exr:dvc-grid-wind round a town, with their winds as arrows.
:::

::: exercise exr:dvc-ocean-ring {level=3 kind=data}
In the data set `ocean-currents`, find the four neighbours of the grid point at $40.3333^\circ$ north and $62.0000^\circ$ west, north of the Gulf Stream. (a) Read $v_\mathrm{E}$, $v_\mathrm{W}$, $u_\mathrm{N}$ and $u_\mathrm{S}$, and estimate the relative vorticity with the steps of the grid at that latitude. (b) Which way does the water turn? (c) Find the Rossby number and the period of the turning of the water. (d) Compare with the eddy of @ex:dvc-eddy, south of the stream.
:::

## The lab and the misconceptions

::: exercise exr:dvc-lab-layer {level=1 kind=data}
A student uses the readings of @lab:dvc-magnet-map in one layer only, and takes the divergence at $(12, 0)$ as $\partial B_x/\partial x + \partial B_y/\partial y$ by @eq:dvc-central. (a) Find this sum from the table of readings for the table layer and for the block layer. (b) Why is it not near zero, while the divergence of the lab is? What does it leave out?
:::

::: exercise exr:dvc-lab-earth {level=2 kind=data}
(a) A student forgets to take the field of the Earth away from the readings of @lab:dvc-magnet-map. Which of these change: the arrows of @fig:dvc-lab-field, the divergence, the curl? (b) At the point $(14, 0)$ of the table layer, the phone lay turned by $2.0^\circ$ counterclockwise, seen from above, by mistake. With the phone straight, its reading in the plane, with the field of the Earth, would have been $(B_x, B_y) = (55.1, -4.6)$ in \unit{\mu T}. Find the change of the two components, and the change of the curl and of the divergence at $(12, 0)$. Is the change of the curl larger than its uncertainty?
:::

::: exercise exr:dvc-lab-step {level=3 kind=estimation}
The divergence at $(12, 0)$ in @lab:dvc-magnet-map has two errors. The error of the grid is $a h^2$, with $a = \qty{0.368}{\mu T/cm^3}$ from the error of \qty{1.47}{\mu T/cm} at $h = \qty{2.0}{cm}$. The error from the readings is $b/h$, with $b = \sqrt{5/2}\,\sigma$ and $\sigma = \qty{1.73}{\mu T}$. Take the total as $E = \sqrt{a^2 h^4 + b^2/h^2}$. (a) Find the two errors and the total for $h = 1.0$, 2.0 and \qty{3.0}{cm}. (b) Find the step that makes $E$ smallest, and $E$ there. (c) Most of $\sigma$ comes from placing the phone. If better placing halved $\sigma$, what would the best step and the smallest total become?
:::

::: exercise exr:dvc-misc-zero {level=1 kind=computation}
Each field below is zero at the place named. Find its divergence and its curl there. (a) $\mathbf{v} = b\,x\,\hat{\mathbf{x}}$, with $b = \qty{0.40}{s^{-1}}$, on the plane $x = 0$. (b) $\mathbf{v} = \Omega\,(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$, with $\Omega = \qty{0.20}{rad/s}$, on the $z$ axis. (c) $\mathbf{v} = a\,(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}} - 2z\,\hat{\mathbf{z}})$, with $a = \qty{0.30}{s^{-1}}$, at the origin. Which misconception does each case answer?
:::

::: exercise exr:dvc-two-parts {level=2 kind=derivation}
A flow goes counterclockwise round circles about the $z$ axis with the speed $v = c\,r^p$, where $c > 0$ and $p$ are constants. (a) Use @eq:dvc-two-parts to find its curl. (b) For which $p$ is the curl zero away from the axis, and which flow of @sec:dvc-examples is that? (c) Find the curl for $p = 1$, and compare it with @ex:dvc-rigid. (d) For $p = 2$, find the two parts at the radius $r$. Which is larger?
:::
