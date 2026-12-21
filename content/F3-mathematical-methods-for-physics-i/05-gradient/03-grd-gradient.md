---
title: The gradient
---

Stand at the point P of the round hill of @ex:grd-hill-slopes. The ground falls by 0.133 for each metre to the east and by 0.200 for each metre to the north. Which way is the steepest climb, and how steep is it? The two partial derivatives hold the answer, once you put them together as one vector.

## A small step

Take a small step from the point $(x, y)$ to $(x + \mathrm{d}x, y + \mathrm{d}y)$. Over a small step the surface of the field is close to a plane, as the curve of a function of one variable is close to its tangent. The step along $x$ changes $f$ by $(\partial f/\partial x)\,\mathrm{d}x$, and the step along $y$ by $(\partial f/\partial y)\,\mathrm{d}y$. The two changes add:
$$ \mathrm{d}f = \frac{\partial f}{\partial x}\,\mathrm{d}x + \frac{\partial f}{\partial y}\,\mathrm{d}y . $$ {#eq:grd-differential}
This is the first term of the Taylor series of @eq:ser-taylor, with two variables. The right side has the form of a dot product (@eq:vec-dot-components): the step is the vector $\mathrm{d}\mathbf{r} = \mathrm{d}x\,\hat{\mathbf{x}} + \mathrm{d}y\,\hat{\mathbf{y}}$, and the other vector holds the two partial derivatives. That vector is the gradient of $f$, written $\nabla f$ and read "grad f" [@boas2006, Chapter 6]:
$$ \nabla f = \frac{\partial f}{\partial x}\,\hat{\mathbf{x}} + \frac{\partial f}{\partial y}\,\hat{\mathbf{y}} + \frac{\partial f}{\partial z}\,\hat{\mathbf{z}} , $$ {#eq:grd-gradient}
with the third term for a field in space. Then @eq:grd-differential reads
$$ \mathrm{d}f = \nabla f \cdot \mathrm{d}\mathbf{r} . $$ {#eq:grd-df}
The change of the field over a small step is the dot product of the gradient with the step. Math 3.0 gives the gradient and its properties in math3:N2, Chapters 4 and 8. The symbol $\nabla$ is called nabla, and it stands for the operation "take the partial derivatives along the axes". It has the unit 1/m. So the gradient of a field has the unit of the field per metre: K/m for a temperature, Pa/m for a pressure, and no unit for a height on a map.

## The steepest rise

Write the step as a length $\mathrm{d}s$ in the direction of a unit vector $\hat{\mathbf{u}}$, so $\mathrm{d}\mathbf{r} = \hat{\mathbf{u}}\,\mathrm{d}s$. The dot product of @eq:vec-dot then gives
$$ \mathrm{d}f = \lvert \nabla f \rvert \,\mathrm{d}s\,\cos\theta , $$ {#eq:grd-df-angle}
where $\theta$ is the angle between the step and the gradient. All steps of one length $\mathrm{d}s$ change the field by an amount that depends only on $\cos\theta$ (@fig:grd-steepest). Three directions stand out:

- $\theta = 0$: the step along $\nabla f$ gives the largest rise, $\lvert \nabla f \rvert \,\mathrm{d}s$. So the gradient points the way of the steepest rise, and its length is the rate of that rise, the change of the field per metre.
- $\theta = 180^\circ$: the step against $\nabla f$ gives the largest fall. So $-\nabla f$ points the way of the steepest fall.
- $\theta = 90^\circ$: a step at a right angle to $\nabla f$ does not change the field. The field keeps its value along a contour line, so the contour line runs at a right angle to the gradient.

::: figure fig:grd-steepest {fig=f3-05-steepest width=0.8}
The gradient $\nabla f$ at a point P, with the contour line through P (solid) and the next lines (dashed). A step $\mathrm{d}\mathbf{r}$ of the length $\mathrm{d}s$ at the angle $\theta$ to $\nabla f$ changes the field by $\lvert \nabla f \rvert \,\mathrm{d}s\,\cos\theta$. The step along the contour line, at $90^\circ$, does not change it.
:::

The last point gives a rule to draw a gradient on any contour map, with no formula. The arrow crosses the contour line at a right angle, toward the higher values, and it is long where the lines are close together. Where two lines are a distance $\Delta s$ apart and differ by $\Delta f$, the length of the gradient is about $\Delta f/\Delta s$. @fig:grd-gradient-map shows the arrows of $\nabla h$ on the map of a hill.

::: figure fig:grd-gradient-map {fig=f3-05-gradient-map width=1 interactive=gradient-probe}
The gradient on a contour map of a hill with two tops. At each marked point the arrow of $\nabla h$ crosses the contour line at a right angle and points uphill. The arrows are long where the lines are close together and short near the tops and on the flat ground, where $\nabla h$ is close to zero.
:::

Now the questions of @fig:grd-predict have answers. The ground is steepest at A, where the lines are closest, and least steep at C, near the top, where the lines are far apart. Water at A starts straight across the contour line, along $-\nabla h$, the steepest way down. The student is wrong: the slope depends on how fast the height changes, not on the height. At a top the height is largest and the gradient is zero.

::: example ex:grd-steepest-climb (The steepest climb on a round hill)
On the hill of @ex:grd-hill-slopes, at the point P with $x = \qty{200}{m}$ and $y = \qty{300}{m}$, the partial derivatives are $-0.1331$ and $-0.1997$. Find the direction and the slope of the steepest climb.

*Estimate.* The hill is round, so the steepest climb points straight at the top, to the south-west. Its slope is a little more than the larger of the two partial derivatives, near 0.2.

*Gradient.* By @eq:grd-gradient, $\nabla h = -0.1331\,\hat{\mathbf{x}} - 0.1997\,\hat{\mathbf{y}}$. Its length is the steepest slope:
$$ \lvert \nabla h \rvert = \sqrt{0.1331^2 + 0.1997^2} = 0.2400 , $$
and the angle of the slope is $\arctan 0.2400 = 13.50^\circ$. The vector points at $-0.1331$ to the east and $-0.1997$ to the north. This is the direction of $-(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$, straight at the top.

*Check.* For the round hill, $\nabla h = -(2h/w^2)(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$, so its length is $2hr/w^2 = 2(53.25)(360.6)/400^2 = 0.2400$, with $r = \qty{360.6}{m}$ from the top. The slope 0.24 is larger than either partial derivative, as it must be: the slope along an axis is $\lvert \nabla h \rvert \cos\theta$.
:::

## Heat flows down the gradient

Heat flows from hot to cold, and in a solid at rest it flows the way that the temperature falls fastest. Fourier wrote this law of heat conduction in 1822 [@fourier1822]: the heat that crosses a unit area each second, the heat flux density $\mathbf{q}$, is
$$ \mathbf{q} = -\lambda \nabla T , $$ {#eq:grd-fourier}
where $\lambda$ is the thermal conductivity of the material, in W/(m K). The minus sign sends the heat down the gradient, from high $T$ to low $T$. So the heat flows across the isotherms at a right angle, and it flows fastest where the isotherms are close together. In the air of a room, the warm air also rises and carries heat with it, and the flow of heat is larger than @eq:grd-fourier gives. The map of @fig:grd-opening shows the direction of the heat that crosses the air near the table; the way that the air moves is a field of its own.

::: example ex:grd-room-gradient (The flow of heat in a room)
A long room has a window in the wall at $x = 0$ and a heater at the far end. Its two side walls, at $y = \pm\qty{2.0}{m}$, are cold outer walls. Near the floor the temperature is $T = T_0 + ax - by^2$, with $T_0 = \qty{18.0}{°C}$, $a = \qty{1.2}{K/m}$ and $b = \qty{0.30}{K/m^2}$. Find the gradient of the temperature at the point $x = \qty{2.0}{m}$, $y = \qty{1.0}{m}$, and the direction in which the heat flows there.

*Estimate.* The temperature rises toward the heater, along $+x$, and falls toward the side wall at $y = \qty{2.0}{m}$. The heat flows toward the window and toward the near side wall.

*Gradient.* With $y$ fixed, $\partial T/\partial x = a = \qty{1.2}{K/m}$. With $x$ fixed, $\partial T/\partial y = -2by = \qty{-0.60}{K/m}$. So
$$ \nabla T = (\qty{1.2}{K/m})\,\hat{\mathbf{x}} - (\qty{0.60}{K/m})\,\hat{\mathbf{y}} , $$
with the length $\sqrt{1.2^2 + 0.60^2}\ \mathrm{K/m} = \qty{1.342}{K/m}$. Its angle from the $x$ axis is $\arctan(-0.60/1.2) = -26.57^\circ$.

*Heat.* By @eq:grd-fourier the heat flows along $-\nabla T = \qty{-1.2}{K/m}\,\hat{\mathbf{x}} + \qty{0.60}{K/m}\,\hat{\mathbf{y}}$, at $180^\circ - 26.57^\circ = 153.43^\circ$ from the $x$ axis: mostly toward the window, and partly toward the side wall at $y = \qty{2.0}{m}$ (@fig:grd-room-gradient).

*Check.* The temperature at the point is $\qty{18.0}{°C} + \qty{2.4}{K} - \qty{0.3}{K} = \qty{20.1}{°C}$. A step of \qty{10}{cm} along $-\nabla T$ lowers it by $(\qty{1.342}{K/m})(\qty{0.10}{m}) = \qty{0.134}{K}$, more than a step of \qty{10}{cm} in any other direction. The units: $b$ in $\mathrm{K/m^2}$ times $y$ in m is a gradient in K/m.
:::

::: figure fig:grd-room-gradient {fig=f3-05-room-gradient width=0.85}
The isotherms of $T = T_0 + ax - by^2$ in the room of @ex:grd-room-gradient, every \qty{0.5}{°C}, with the window at the left. At the point P, the gradient $\nabla T$ points up the temperature, at a right angle to the isotherm, and the heat flows along $-\nabla T$ (accent).
:::

In a flat wall the isotherms are planes parallel to its faces, and the heat crosses the wall straight. @fig:grd-wall shows the temperature inside a brick wall, a straight line from the warm face to the cold face, and the heat flux, the same at each point of the wall.

::: example ex:grd-wall (Heat through a wall)
A brick wall of the thickness $L = \qty{0.25}{m}$ has the thermal conductivity $\lambda = \qty{0.70}{W/(m K)}$. Its inner face is at \qty{18}{°C} and its outer face at \qty{2}{°C}, a difference $\Delta T = \qty{16}{K}$. Find the heat flux density, and the heat that crosses $A = \qty{10}{m^2}$ of the wall each second.

*Estimate.* The temperature falls by \qty{16}{K} over \qty{0.25}{m}, about \qty{60}{K/m}, and the flux is near $(\qty{0.7}{W/(m K)})(\qty{60}{K/m}) = \qty{42}{W/m^2}$.

*Gradient and flux.* In the steady state the temperature in the wall is a straight line in the depth, so its gradient is the same at each point. It points into the room, up the temperature, and its length is $\Delta T/L = \qty{64}{K/m}$. By @eq:grd-fourier the heat flows out, with
$$ q = \frac{\lambda \Delta T}{L} = \qty{44.8}{W/m^2} , $$
and through the area $A$ the heat flow is $P = qA = \qty{448}{W}$.

*Check.* A heater of a few hundred watts replaces the heat that this wall loses on a cold day. A wall twice as thick halves the gradient and halves the loss.
:::

::: figure fig:grd-wall {fig=f3-05-wall width=0.85}
A brick wall of the thickness $L$, warm on the inside and cold on the outside. (a) The temperature across the wall falls on a straight line, so the gradient $\nabla T$ is the same at each point and points into the room. (b) The isotherms are planes parallel to the faces, and the heat flux $\mathbf{q} = -\lambda \nabla T$ (accent) crosses them at a right angle, out of the room.
:::

## Fall lines

Follow $-\nabla h$ from point to point on a hill, and you trace a fall line, the curve of the steepest way down. It is a field line of $-\nabla h$, and it crosses each contour line at a right angle. Water that trickles over the ground follows the fall lines, and so does a ball that rolls slowly through thick grass, where the friction keeps its speed small. On the round hill the fall lines are straight lines out from the top. On a hill of another shape they curve, as in @fig:grd-fall-lines.

::: figure fig:grd-fall-lines {fig=f3-05-fall-lines width=1 interactive=ball-on-hill}
The fall lines (accent) of a long hill with two tops, from points near the tops. Each line crosses the contour lines at a right angle. The dashed curve is the path of a ball that rolls freely from the marked start of one of the lines. It gains speed, runs past the fall line on the outside of its bend, crosses the low ground between the tops and climbs part of the way up the lower top.
:::

A ball that rolls freely does not follow a fall line. The slope gives it an acceleration along $-\nabla h$, not a velocity. So the ball gains speed, keeps its direction for a while, and runs wide of the fall line on a bend, as the dashed curve of @fig:grd-fall-lines shows. Only when friction takes away the speed as fast as the slope gives it does the velocity point along $-\nabla h$. This is the same difference as between a field line and a path in @sec:grd-vector-fields.

## Gradients in space

In space a field $T(x, y, z)$ has a gradient with three components, and @eq:grd-df holds for a step in any direction. The level surfaces of $T$ take the place of the contour lines, and the gradient crosses each level surface at a right angle. In a room the air near the ceiling is often a few degrees warmer than the air near the floor, so $\partial T/\partial z$ is near \qty{1}{K/m}, and the gradient of the temperature points partly up. The flow of heat by conduction then has a downward part, while the warm air itself rises.

::: check chk:grd-gradient
1. Find the gradient of $f = x^2 y + 3y$ at the point $(1, 2)$, and its length.
2. On a map, two contour lines \qty{10}{m} apart in height are \qty{40}{m} apart on the ground. Find the length of $\nabla h$ between them, and give the angle of the slope.
3. The gradient of the temperature at a point of a window pane has the length \qty{30}{K/m}. Glass has $\lambda = \qty{1.0}{W/(m K)}$. Find the heat flux density.
:::
