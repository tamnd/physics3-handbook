---
title: Solutions
---

## Check yourself

::: answer chk:grd-ready
1. $f'(x) = 6x - 2$, so $f'(2) = 10$. The derivative of $e^{-x^2}$ is $-2x\,e^{-x^2}$, by the chain rule.
2. $\lvert \mathbf{a} \rvert = \sqrt{9 + 16} = 5$, $\mathbf{a} \cdot \mathbf{b} = 3$, and $\cos\theta = 3/5$, so $\theta = 53.13^\circ$.
3. $\hat{\mathbf{a}} = \mathbf{a}/5 = 0.6\,\hat{\mathbf{x}} + 0.8\,\hat{\mathbf{y}}$.
4. $\Delta U = mg\,\Delta z$, with $g = \const{g}$, which gives \qty{9.81}{J} for $m = \qty{0.50}{kg}$ and $\Delta z = \qty{2.0}{m}$.
5. $p = \qty{50}{N}/\qty{0.010}{m^2} = \qty{5000}{Pa}$.
:::

::: answer chk:grd-scalar-fields
1. $\partial T/\partial x = 6xy = \qty{12}{K/m}$ and $\partial T/\partial y = 3x^2 = \qty{3}{K/m}$. The coefficient 3 has the unit $\mathrm{K/m^3}$.
2. The slope is $\qty{10}{m}/\qty{25}{m} = 0.40$.
3. No. At a crossing point the pressure would have two values, one for each line. Two lines of the same value are parts of one isobar.
:::

::: answer chk:grd-vector-fields
1. The arrows are $\hat{\mathbf{y}}$ at $(1, 0)$, $-\hat{\mathbf{x}}$ at $(0, 1)$, $-\hat{\mathbf{y}}$ at $(-1, 0)$ and $\hat{\mathbf{x}}$ at $(0, -1)$. Each arrow is at a right angle to the line from the origin, so the field lines are circles about the origin, run counterclockwise.
2. The field falls as $1/r^2$, so at $r = 2R$ it is $g/4 = \qty{2.45}{m/s^2}$.
3. No. The field lines of $\mathbf{g}$ in a room are straight vertical lines, and the ball follows a parabola. The field gives the acceleration of the ball, not its velocity.
:::

::: answer chk:grd-gradient
1. $\nabla f = 2xy\,\hat{\mathbf{x}} + (x^2 + 3)\,\hat{\mathbf{y}} = 4\,\hat{\mathbf{x}} + 4\,\hat{\mathbf{y}}$, with the length $4\sqrt{2} = 5.657$.
2. $\lvert \nabla h \rvert \approx \qty{10}{m}/\qty{40}{m} = 0.25$, an angle of $\arctan 0.25 = 14.0^\circ$.
3. $q = \lambda \lvert \nabla T \rvert = (\qty{1.0}{W/(m K)})(\qty{30}{K/m}) = \qty{30}{W/m^2}$.
:::

::: answer chk:grd-directional
1. $D_{\hat{\mathbf{u}}} f = (3 \times 3 - 4 \times 4)/5 = -1.4$.
2. $0.30\cos 60^\circ = 0.15$.
3. It does not change. Along a contour line the depth is the same at each point, so $\nabla d \cdot \mathbf{v} = 0$.
:::

::: answer chk:grd-force-potential
1. $\nabla U = (\qty{6.0}{N})\,\hat{\mathbf{x}} + (\qty{12}{N})\,\hat{\mathbf{y}}$ at the point, so $\mathbf{F} = (\qty{-6.0}{N})\,\hat{\mathbf{x}} - (\qty{12}{N})\,\hat{\mathbf{y}}$, of the size \qty{13.4}{N}.
2. Along the level surface $U$ does not change, so $\mathrm{d}U = \nabla U \cdot \mathrm{d}\mathbf{r} = 0$. The work of the force is $\mathbf{F} \cdot \mathrm{d}\mathbf{r} = -\mathrm{d}U = 0$.
3. The gradient of $p$ points to the west, up the pressure, so the push $-\nabla p$ points to the east, across the isobars.
:::

::: answer chk:grd-maps
1. $\partial h/\partial x = (512 - 488)/60 = 0.40$ and $\partial h/\partial y = (500 - 506)/60 = -0.10$. The steepest slope is $\sqrt{0.40^2 + 0.10^2} = 0.412$.
2. The heights have errors from the rounding and from the radar, so the differences between next points are not zero. The length $\lvert \nabla h \rvert$ is never negative, so these errors add to the mean slope and do not cancel.
3. The truncation error falls by a factor of 4, and the error from the rounding doubles.
:::

## Fields and maps

::: answer exr:grd-predict-check
(a) A: \qty{49.94}{m} and 0.2774; B: \qty{49.94}{m} and 0.1387; C: \qty{98.02}{m} and 0.0731. (b) A is the steepest and C the least steep. (c) Due north, straight across the contour line. (d) $\nabla h = 0$ at the top.
:::

::: solution exr:grd-predict-check
(a) The partial derivatives are $\partial h/\partial x = -(2x/a^2)h$ and $\partial h/\partial y = -(2y/b^2)h$. At A, $h = h_0 e^{-0.6944} = \qty{49.94}{m}$ and $\nabla h = -0.2774\,\hat{\mathbf{y}}$. At B, $h = h_0 e^{-0.6944} = \qty{49.94}{m}$, the same height, and $\nabla h = -0.1387\,\hat{\mathbf{x}}$. At C, $h = h_0 e^{-0.02} = \qty{98.02}{m}$ and $\nabla h = -0.0327\,\hat{\mathbf{x}} - 0.0653\,\hat{\mathbf{y}}$, of the length 0.0731. (b) A is the steepest, at $15.5^\circ$, and C the least steep, at $4.2^\circ$. A and B have the same height, but A is twice as steep, because the hill is half as wide along $y$: the contour lines at A are half as far apart. (c) $-\nabla h = 0.2774\,\hat{\mathbf{y}}$ points due north, away from the top and straight across the contour line, so the water follows the arrow at a right angle to the line. (d) At the top both partial derivatives are zero. The student is wrong: the top is the highest point and the least steep.
:::

::: answer exr:grd-plate
(a) Ellipses, $\sqrt{2}$ times longer along $x$ than along $y$. (b) $\nabla T = (\qty{-10}{K/m})\,\hat{\mathbf{x}} - (\qty{20}{K/m})\,\hat{\mathbf{y}}$, of the length \qty{22.4}{K/m}. (c) At $63.4^\circ$ from the $x$ axis, $18.4^\circ$ off the line from the hot point.
:::

::: solution exr:grd-plate
(a) An isotherm $T = T_1$ is the curve $50x^2 + 100y^2 = 40 - T_1$, an ellipse about the hot point. Its half axis along $x$ is $\sqrt{2}$ times its half axis along $y$. (b) $\partial T/\partial x = -100x$ and $\partial T/\partial y = -200y$, in K/m, so at the point $\nabla T = (\qty{-10}{K/m})\,\hat{\mathbf{x}} - (\qty{20}{K/m})\,\hat{\mathbf{y}}$, with the length $\sqrt{10^2 + 20^2}\ \mathrm{K/m} = \qty{22.4}{K/m}$. The temperature there is \qty{38.5}{°C}. (c) The heat flows along $-\nabla T$, which points along $\hat{\mathbf{x}} + 2\hat{\mathbf{y}}$, at $\arctan 2 = 63.4^\circ$ from the $x$ axis. The line from the hot point runs at $45^\circ$. The heat turns $18.4^\circ$ from this line toward the $y$ axis, along which the temperature falls faster. It crosses the ellipse at a right angle.
:::

::: answer exr:grd-field-lines
(b) $y = Cx^2$, and the $y$ axis. (c) $\nabla f = x\,\hat{\mathbf{x}} + 2y\,\hat{\mathbf{y}} = \mathbf{F}$.
:::

::: solution exr:grd-field-lines
(a) The arrows are $\hat{\mathbf{x}}$ at $(1, 0)$, $\hat{\mathbf{x}} + 2\hat{\mathbf{y}}$ at $(1, 1)$, $2\hat{\mathbf{y}}$ at $(0, 1)$ and $-\hat{\mathbf{x}} + 2\hat{\mathbf{y}}$ at $(-1, 1)$. All point away from the origin. (b) $\mathrm{d}y/\mathrm{d}x = 2y/x$, so $\mathrm{d}y/y = 2\,\mathrm{d}x/x$, and $\ln\lvert y \rvert = 2\ln\lvert x \rvert + \text{constant}$, which gives $y = Cx^2$. The case $C = 0$ is the $x$ axis. On the $y$ axis $F_x = 0$, and the field line is the axis itself. (c) $\partial f/\partial x = x$ and $\partial f/\partial y = 2y$, so $\nabla f = \mathbf{F}$. At $(1, 1)$ the field line $y = x^2$ has the direction $\hat{\mathbf{x}} + 2\hat{\mathbf{y}}$. The level curve $\tfrac12 x^2 + y^2 = \tfrac32$ has the slope $\mathrm{d}y/\mathrm{d}x = -x/(2y) = -\tfrac12$ there, the direction $2\hat{\mathbf{x}} - \hat{\mathbf{y}}$. The dot product $(1)(2) + (2)(-1)$ is zero.
:::

## The gradient

::: answer exr:grd-radial
(a) $\nabla r = \hat{\mathbf{r}}$. (b) $\mathbf{F} = -U'(r)\,\hat{\mathbf{r}}$. (c) $r = 2^{1/6}\sigma = \qty{0.382}{nm}$; a push at shorter distances.
:::

::: solution exr:grd-radial
(a) $\partial r/\partial x = \tfrac12(x^2 + y^2 + z^2)^{-1/2}(2x) = x/r$, and the same for $y$ and $z$, so $\nabla r = \mathbf{r}/r = \hat{\mathbf{r}}$. The level surfaces of $r$ are spheres about the origin, so the gradient points straight out, and $r$ grows by \qty{1}{m} for each metre outward, so its length is 1. (b) By the chain rule, $\partial U/\partial x = U'(r)\,\partial r/\partial x$, so $\nabla U = U'(r)\,\nabla r = U'(r)\,\hat{\mathbf{r}}$ and $\mathbf{F} = -U'(r)\,\hat{\mathbf{r}}$. For $U = -GMm/r$, $U' = GMm/r^2$ and $\mathbf{F} = -(GMm/r^2)\,\hat{\mathbf{r}}$, as in @eq:grd-gravity-force. (c) $U'(r) = 4\varepsilon\bigl(-12\sigma^{12}/r^{13} + 6\sigma^6/r^7\bigr)$, which is zero where $r^6 = 2\sigma^6$, at $r = 2^{1/6}\sigma = 1.1225 \times \qty{0.34}{nm} = \qty{0.382}{nm}$. At shorter distances the first term wins, $U' < 0$, and $\mathbf{F} = -U'\,\hat{\mathbf{r}}$ points outward: a push. At longer distances the atoms pull on each other.
:::

::: answer exr:grd-ellipse
(a) $\nabla f = \hat{\mathbf{x}} + 2\hat{\mathbf{y}}$. (b) $(2\hat{\mathbf{x}} - \hat{\mathbf{y}})/\sqrt{5}$. (c) Along $-(\hat{\mathbf{x}} + 2\hat{\mathbf{y}})/\sqrt{5}$.
:::

::: solution exr:grd-ellipse
(a) $\nabla f = (x/2)\,\hat{\mathbf{x}} + 2y\,\hat{\mathbf{y}} = \hat{\mathbf{x}} + 2\hat{\mathbf{y}}$ at $(2, 1)$. (b) A vector at a right angle to $\nabla f$ is $2\hat{\mathbf{x}} - \hat{\mathbf{y}}$, of the length $\sqrt{5}$, so $\hat{\mathbf{t}} = (0.894, -0.447)$. Then $\hat{\mathbf{t}} \cdot \nabla f = (0.894)(1) + (-0.447)(2) = 0$. (c) The ball starts along the steepest fall, $-\nabla f$, with the unit vector $(-0.447, -0.894)$. This does not point at the centre of the bowl, which is along $(-0.894, -0.447)$ from the point: the bowl is steeper along $y$.
:::

::: answer exr:grd-window
(a) \qty{32.8}{W/m^2}. (b) Glass: \qty{32.8}{K/m} and \qty{0.131}{K}; air: \qty{1311}{K/m} and \qty{15.74}{K}. (c) \qty{4000}{W/m^2}, about 120 times more.
:::

::: solution exr:grd-window
(a) In a layer of the thickness $L$ the flux is $q = \lambda\,\Delta T/L$, so each layer has the drop $\Delta T = qL/\lambda$. The drops add to \qty{16}{K}: $q\bigl(2 \times 0.004/1.0 + 0.012/0.025\bigr)\ \mathrm{m^2 K/W} = \qty{16}{K}$, which gives $q = \qty{16}{K}/(\qty{0.488}{m^2\,K/W}) = \qty{32.8}{W/m^2}$. (b) In the glass, $\lvert \nabla T \rvert = q/\lambda = \qty{32.8}{K/m}$, a drop of \qty{0.131}{K} across each pane. In the air, $\lvert \nabla T \rvert = \qty{1311}{K/m}$, a drop of \qty{15.74}{K}. The gradient is large where $\lambda$ is small, so the layer of air holds back nearly all of the heat. (c) One pane by itself gives $q = (\qty{1.0}{W/(m K)})(\qty{16}{K})/(\qty{0.004}{m}) = \qty{4000}{W/m^2}$. A real pane loses far less, because thin films of still air cling to both faces and take most of the drop. These films have a resistance near $\qty{0.17}{m^2\,K/W}$ together, which gives a loss near $\qty{16}{K}/(\qty{0.17}{m^2\,K/W}) \approx \qty{90}{W/m^2}$ for one pane. The gap of the double window is a third film between the panes.
:::

## Directions, forces and real maps

::: answer exr:grd-ski
(a) 0.50, $26.6^\circ$, toward $(0.6, 0.8)$. (b) $-0.30$. (c) $-0.433$. (d) Along $\pm(0.8\,\hat{\mathbf{x}} - 0.6\,\hat{\mathbf{y}})$.
:::

::: solution exr:grd-ski
(a) $\lvert \nabla h \rvert = \sqrt{0.30^2 + 0.40^2} = 0.50$, an angle of $\arctan 0.50 = 26.6^\circ$. The fall line runs along $-\nabla h = 0.30\,\hat{\mathbf{x}} + 0.40\,\hat{\mathbf{y}}$, with the unit vector $(0.6, 0.8)$, toward the north-east, $36.9^\circ$ east of north. (b) $\hat{\mathbf{x}} \cdot \nabla h = -0.30$: the run toward the east falls \qty{0.30}{m} for each metre. (c) The run is at $30^\circ$ to $-\nabla h$, so its slope is $-0.50\cos 30^\circ = -0.433$. (d) A level run is at a right angle to $\nabla h$, along $\pm(0.8\,\hat{\mathbf{x}} - 0.6\,\hat{\mathbf{y}})$, along the contour lines.
:::

::: answer exr:grd-trail
(a) $76.8^\circ$. (b) About \qty{3.75}{km} of trail, and \qty{908}{m} along the fall line. (c) About 19 legs, so about 18 switchbacks.
:::

::: solution exr:grd-trail
(a) By @eq:grd-switchback, $\cos\theta = 0.08/0.35 = 0.2286$, so $\theta = 76.8^\circ$. (b) The trail climbs \qty{0.08}{m} for each metre, so it needs $\qty{300}{m}/0.08 = \qty{3750}{m}$ to climb \qty{300}{m}. The fall line rises \qty{300}{m} over $\qty{300}{m}/0.35 = \qty{857}{m}$ on the map, and its length along the ground is $\sqrt{857^2 + 300^2}\ \mathrm{m} = \qty{908}{m}$. (c) $\qty{3750}{m}/\qty{200}{m} = 18.75$, so about 19 legs, with a turn between each two: about 18 switchbacks. The trail is about four times longer than the fall line, the price of a slope that you can walk.
:::

::: answer exr:grd-ship
\qty{8.49e-4}{K/s}, which is \qty{3.05}{K} per hour.
:::

::: solution exr:grd-ship
The gradient points north, with $\lvert \nabla T \rvert = \qty{2.0}{K}/\qty{10}{km} = \qty{2.0e-4}{K/m}$. The velocity has the part $(\qty{6.0}{m/s})\cos 45^\circ = \qty{4.243}{m/s}$ toward the north, and its part toward the east does not change the reading. By @eq:grd-rate-path, $\mathrm{d}T/\mathrm{d}t = (\qty{2.0e-4}{K/m})(\qty{4.243}{m/s}) = \qty{8.49e-4}{K/s}$. Times \qty{3600}{s} this is \qty{3.05}{K} per hour.
:::

::: answer exr:grd-gravity-height
(b) \qty{32.1}{km}. (c) Yes: $mgz$ is too large by 0.17 percent.
:::

::: solution exr:grd-gravity-height
(a) At $r = R + z$ the field has the size $GM/(R + z)^2 = (GM/R^2)\,R^2/(R + z)^2 = g\,R^2/(R + z)^2$. (b) $R^2/(R + z)^2 = 0.99$ gives $1 + z/R = 0.99^{-1/2} = 1.005038$, so $z = 0.005038R = \qty{32.1}{km}$. (c) The exact change of $U$ from the ground to the height $z$ is $GMm\bigl(1/R - 1/(R + z)\bigr) = mgz\,R/(R + z)$. At \qty{11}{km}, $R/(R + z) = 0.99828$, so $mgz$ is too large by 0.17 percent, well inside 1 percent.
:::

::: answer exr:grd-weather-map
(a) \qty{1.6e-3}{Pa/m}. (b) \qty{1.6e-3}{N} on each cubic metre, and \qty{1.33e-3}{m/s^2}. (c) \qty{14.4}{m/s}.
:::

::: solution exr:grd-weather-map
(a) $\lvert \nabla p \rvert = \qty{400}{Pa}/\qty{250}{km} = \qty{1.6e-3}{Pa/m}$. (b) By @eq:grd-pressure-force, the push on \qty{1}{m^3} is \qty{1.6e-3}{N}, across the isobars toward the low pressure. Divided by the mass \qty{1.2}{kg} of the cubic metre, this gives $a = \qty{1.33e-3}{m/s^2}$. (c) After \qty{10800}{s}, $v = at = \qty{14.4}{m/s}$. A real wind of \qty{10}{m/s} that runs nearly along the isobars does not grow, so the push of the pressure is balanced. On the turning Earth a sideways force acts on moving air, and friction with the sea acts against its motion. Together they balance the push.
:::

::: answer exr:grd-pool
(a) \qty{998}{kg/m^3}. (b) The ratio is 816 for both.
:::

::: solution exr:grd-pool
(a) $\lvert \partial p/\partial z \rvert = \qty{9790}{Pa/m} = \rho g$, so $\rho = \qty{9790}{Pa/m}/g = \qty{998}{kg/m^3}$. (b) The air of @ex:grd-air-density has $\lvert \partial p/\partial z \rvert = \qty{12}{Pa/m}$, and $9790/12 = 816$. Both fluids obey $\partial p/\partial z = -\rho g$ with the same $g$, so the ratio of the gradients is the ratio of the densities, $998/1.223 = 816$.
:::

::: answer exr:grd-hill-grid
(a) $\nabla h = 0.22\,\hat{\mathbf{x}} + 0.46\,\hat{\mathbf{y}}$. (b) 0.510, an angle of $27.0^\circ$; the fall line runs $25.6^\circ$ west of south. (c) 0.16 and 0.28, with the mean 0.22.
:::

::: solution exr:grd-hill-grid
(a) $\partial h/\partial x \approx (141 - 130)/50 = 0.22$ and $\partial h/\partial y \approx (148 - 125)/50 = 0.46$. (b) $\lvert \nabla h \rvert = \sqrt{0.22^2 + 0.46^2} = 0.510$, an angle of $27.0^\circ$. The gradient points $\arctan(0.22/0.46) = 25.6^\circ$ east of north, and the fall line the other way, $25.6^\circ$ west of south. (c) The forward difference is $(141 - 137)/25 = 0.16$ and the backward difference $(137 - 130)/25 = 0.28$. Their mean is $(141 - 130)/50 = 0.22$, the central difference, for any heights. The two differ because the slope along $x$ gets smaller toward the east: the ground is curved.
:::

::: answer exr:grd-saddle
(b) The lines $y = x$ and $y = -x$. (c) The fall lines are $xy = \text{constant}$; the water is at $y = \qty{10}{m}$.
:::

::: hint exr:grd-saddle
For (a), look at the height along the $x$ axis and along the $y$ axis. For (c), write the components of $-\nabla h$, and use $\mathrm{d}y/\mathrm{d}x = (-\nabla h)_y/(-\nabla h)_x$ along a fall line, as for a field line in @exr:grd-field-lines.
:::

::: solution exr:grd-saddle
(a) $\nabla h = 2c\,(x\,\hat{\mathbf{x}} - y\,\hat{\mathbf{y}})$, which is zero at the middle. Along the $x$ axis the height is $h_0 + cx^2$, which rises on both sides toward the tops. Along the $y$ axis it is $h_0 - cy^2$, which falls on both sides into the valleys. So the middle is the lowest point of the ridge and the highest point of the valley, a pass. (b) The contour line through the middle has $h = h_0$, so $x^2 = y^2$: the two lines $y = \pm x$, which cross there. (c) $-\nabla h = 2c\,(-x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$, so along a fall line $\mathrm{d}y/\mathrm{d}x = -y/x$. Then $\mathrm{d}y/y = -\mathrm{d}x/x$, and $xy$ is a constant. From $(\qty{100}{m}, \qty{1}{m})$ the constant is \qty{100}{m^2}. The water moves toward smaller $x$, toward the pass, while $y$ is small. As $x$ falls, $y = \qty{100}{m^2}/x$ grows, and the water turns into the valley along $+y$. At $x = \qty{10}{m}$ it is at $y = \qty{10}{m}$, and later it runs away from the pass along the valley.
:::

::: answer exr:grd-srtm-step
(a) 0.4565, 0.4471, 0.3935, 0.4559 and 0.2954. (b) 1.7357, 1.0428, 0.7757, 0.6778 and 0.5658. (d) Three points in a row at \qty{773}{m}.
:::

::: hint exr:grd-srtm-step
Skip the lines of the file that start with `#`. The rows grow toward the south, so the point $k$ steps to the north of row $r$ is in row $r - k$. Use $2k\,\Delta x$ and $2k\,\Delta y$ in @eq:grd-central-gradient, with $\Delta x = \qty{30.280}{m}$ and $\Delta y = \qty{30.887}{m}$.
:::

::: solution exr:grd-srtm-step
(a) At the first point, with $k = 1$, the heights are \qty{838}{m}, \qty{815}{m}, \qty{817}{m} and \qty{833}{m} (north, south, east and west), as in @ex:grd-srtm-slope. With $k = 16$ they are \qty{943}{m}, \qty{655}{m}, \qty{695}{m} and \qty{742}{m}. The values of $\lvert \nabla h \rvert$ for $k = 1, 2, 4, 8$ and 16 are 0.4565, 0.4471, 0.3935, 0.4559 and 0.2954. (b) At the second point, with $k = 1$, the heights are \qty{687}{m}, \qty{692}{m}, \qty{668}{m} and \qty{773}{m}. Then $\lvert \nabla h \rvert$ falls from 1.7357 through 1.0428, 0.7757 and 0.6778 to 0.5658. (c) At the first point the steps from 1 to 8 agree to about 0.06, which is the size of the noise. With $k = 16$ the stencil spans nearly \qty{1}{km}, past the top of the hill to the north, and the truncation error takes over: the slope comes out far too small. A step of 1 or 2 points is good here, and the slope is near 0.45. At the second point the value with $k = 1$ comes from one large jump of \qty{105}{m} between the west and the east neighbours, \qty{61}{m} apart. The values fall fast as $k$ grows, the sign of an error in a few heights and not of a bend of the ground. A step of 2 to 4 points, with a slope near 0.8 to 1.0, is a better estimate. (d) The three points west of the second point in its row all have the height \qty{773}{m}. This is a flat step in a slope that falls by about \qty{20}{m} from one point to the next. A flat patch of equal heights on a steep slope is more likely a fault of the data, as a gap that the makers of the grid filled, than a real ledge. A photo or a visit would decide.
:::

## The stairwell lab

::: answer exr:grd-lab-fit
(a) \qty{0.267}{Pa} per minute. (b) $S = \qty{-11.71(3)}{Pa/m}$, with $p_0 = \qty{101239.4(3)}{Pa}$. (c) $\rho = \qty{1.194(8)}{kg/m^3}$. (d) $S = \qty{-11.53}{Pa/m}$ and $\rho = \qty{1.176}{kg/m^3}$, 1.5 percent too small.
:::

::: solution exr:grd-lab-fit
(a) The ground floor reads $\qty{101242.7}{Pa} - \qty{101239.5}{Pa} = \qty{3.2}{Pa}$ more after \qty{12}{min}, so the drift is \qty{0.267}{Pa} per minute. Take away $0.267\,t$ pascals, with $t$ in minutes, and round to \qty{0.1}{Pa}: the corrected readings are those of the table. (b) The heights have the mean $\bar{z} = \qty{7.5}{m}$ and $\sum (z_i - \bar{z})^2 = \qty{157.5}{m^2}$. The slope is $S = \sum (z_i - \bar{z})(p_i - \bar{p})/\sum (z_i - \bar{z})^2 = \qty{-11.711}{Pa/m}$, and the line passes through $(\bar{z}, \bar{p})$, so $p_0 = \bar{p} - S\bar{z} = \qty{101239.4}{Pa}$. The residuals are 0.11, $-0.35$, $-0.02$, 0.22, 0.45 and $-0.41$ pascals. With four degrees of freedom their scatter is $s = \sqrt{\sum r_i^2/4} = \qty{0.37}{Pa}$, and $u(S) = s/\sqrt{\qty{157.5}{m^2}} = \qty{0.030}{Pa/m}$. (c) With $g = \const{g}$, $\rho = \qty{11.711}{Pa/m}/g = \qty{1.194}{kg/m^3}$. The slope gives 0.25 percent. The step of \qty{0.1667}{m}, known to \qty{1}{mm}, gives 0.6 percent, because every height is a count of steps times the step. Together, $\sqrt{0.25^2 + 0.6^2} = 0.65$ percent, so $\rho = \qty{1.194(8)}{kg/m^3}$. (d) The raw readings give $S = \qty{-11.53}{Pa/m}$ and $\rho = \qty{1.176}{kg/m^3}$. The drift raises each reading by $0.267\,t$, and the higher landings come later, so the top of the line goes up and the line is less steep.
:::

::: answer exr:grd-lab-floors
(a) \qty{0.47}{Pa/m}, 4.0 percent of $\rho g$. (b) Four floors: \qty{0.105}{Pa/m}, 0.9 percent. (c) The error of the step height is the same on every floor.
:::

::: solution exr:grd-lab-floors
(a) Two readings at 0 and \qty{3.0}{m} have $\bar{z} = \qty{1.5}{m}$ and $\sum (z_i - \bar{z})^2 = \qty{4.5}{m^2}$, so the slope has the uncertainty $\qty{1}{Pa}/\sqrt{\qty{4.5}{m^2}} = \qty{0.47}{Pa/m}$. That is 4.0 percent of \qty{11.8}{Pa/m}. (b) For 1 percent the slope needs $\qty{0.118}{Pa/m}$, so $\sum (z_i - \bar{z})^2 \ge \qty{72}{m^2}$. With three floors, at 0, 3, 6 and \qty{9}{m}, the sum is \qty{45}{m^2}, and the uncertainty is \qty{0.149}{Pa/m}, 1.3 percent. With four floors, up to \qty{12}{m}, the sum is \qty{90}{m^2} and the uncertainty is \qty{0.105}{Pa/m}, 0.9 percent. So you need four floors, and the lab uses five to have a margin for the drift. (c) Every height is the number of steps times the height of one step. An error of \qty{1}{mm} in \qty{167}{mm} makes all heights 0.6 percent too large or too small together, and the slope by the same amount. This error does not average out over the floors. A better measurement of the step, as the height of a whole flight with the tape, makes it smaller.
:::

::: answer exr:grd-lab-elevator
(a) \qty{17.6}{Pa/s}. (b) \qty{0.008}{m/s}, 0.5 percent. (c) \qty{1.4}{Pa}, more than the noise; over \qty{15}{m} the curve is \qty{0.04}{Pa}, too small to see.
:::

::: solution exr:grd-lab-elevator
(a) By @eq:grd-rate-path, $\mathrm{d}p/\mathrm{d}t = \mathbf{v} \cdot \nabla p = v\,\partial p/\partial z = -\rho g v$. With $g = \const{g}$, $\rho g = \qty{11.71}{Pa/m}$, and the reading falls by $\qty{11.71}{Pa/m} \times \qty{1.5}{m/s} = \qty{17.6}{Pa/s}$. (b) The 11 times, 0 to \qty{10}{s}, have the mean \qty{5}{s} and $\sum (t_i - \bar{t})^2 = \qty{110}{s^2}$. The slope of $p$ against $t$ has the uncertainty $\qty{1}{Pa}/\sqrt{\qty{110}{s^2}} = \qty{0.095}{Pa/s}$, and $v = -(\mathrm{d}p/\mathrm{d}t)/(\rho g)$ has the uncertainty $\qty{0.095}{Pa/s}/\qty{11.71}{Pa/m} = \qty{0.008}{m/s}$, 0.5 percent of \qty{1.5}{m/s}. The barometer is a good meter of the speed of a lift. (c) For $z \ll H$, $p = p_0 \bigl(1 - z/H + z^2/(2H^2) - \dots\bigr)$. The straight line through the readings at 0 and $L$ has the term $z^2/(2H^2)$ as $Lz/(2H^2)$. At $z = L/2$ the two differ by $p_0 L^2/(8H^2)$. For $L = \qty{90}{m}$ this is $\qty{101240}{Pa} \times (\qty{90}{m})^2/\bigl(8\,(\qty{8580}{m})^2\bigr) = \qty{1.4}{Pa}$, more than the error of a reading, so a fit to many floors of the tower sees the curve. For $L = \qty{15}{m}$ it is 36 times smaller, \qty{0.04}{Pa}, far below the noise of \qty{0.6}{Pa}, so the straight line of the lab is right.
:::
