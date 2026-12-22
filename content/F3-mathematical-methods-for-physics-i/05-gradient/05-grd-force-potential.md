---
title: Force from a potential
---

Let go of a ball on a hillside, and it starts straight down the slope, toward lower height. Let go of a stone, and it falls toward lower potential energy. Both facts are one rule. For many forces of physics, the force is the gradient of a potential energy, with a minus sign.

## The rule

Let a body move a small step $\mathrm{d}\mathbf{r}$ under a force $\mathbf{F}$ that depends only on its position. The force does the work $\mathbf{F} \cdot \mathrm{d}\mathbf{r}$. If this work comes from a stored energy $U(\mathbf{r})$, that energy falls by the same amount: $\mathrm{d}U = -\mathbf{F} \cdot \mathrm{d}\mathbf{r}$. Compare with @eq:grd-df, which gives $\mathrm{d}U = \nabla U \cdot \mathrm{d}\mathbf{r}$ for each step. The two agree for every step only if
$$ \mathbf{F} = -\nabla U . $$ {#eq:grd-force-potential}
This is the **force from a potential**. The force points the way that the potential energy falls fastest. Its size is the rate of that fall, in joules per metre, and a joule per metre is a newton. The force crosses each level surface of $U$ at a right angle. A step along a level surface takes no work from the force, as a step along a contour line does not change the height.

Not every force has this form. Friction depends on the velocity, and the work that it does depends on the path. A field that turns about a point, as the wind of @fig:grd-wind does, cannot be a force from a potential. Along a closed loop that follows the field, $U$ would fall at each step and still come back to its start value. Chapter 7 gives a test for a field that is a gradient.

## Gravity

Near the ground, a mass $m$ has the potential energy $U = mgz$, with $z$ up. The partial derivatives along $x$ and $y$ are zero, and $\partial U/\partial z = mg$. So $\nabla U = mg\,\hat{\mathbf{z}}$ and $\mathbf{F} = -mg\,\hat{\mathbf{z}}$, the weight, straight down. The level surfaces of $U$ are the horizontal planes.

Far from the ground, a mass $m$ at the distance $r$ from the centre of the Earth has the potential energy
$$ U = -\frac{GMm}{r} , $$ {#eq:grd-gravity-potential}
with $GM$ the product of the gravitational constant and the mass of the Earth. To find its gradient, write $r = (x^2 + y^2 + z^2)^{1/2}$. Then
$$ \frac{\partial}{\partial x}\,\frac{1}{r} = -\frac{1}{2}\,(x^2 + y^2 + z^2)^{-3/2}\,(2x) = -\frac{x}{r^3} , $$
and the same holds for $y$ and $z$. So $\nabla(1/r) = -\mathbf{r}/r^3$, and
$$ \mathbf{F} = -\nabla U = GMm\,\nabla\frac{1}{r} = -\frac{GMm}{r^2}\,\hat{\mathbf{r}} , $$ {#eq:grd-gravity-force}
the law of gravity, toward the centre. The level surfaces of $U$ are spheres about the centre, and the field lines of the force are the radial lines of @fig:grd-gravity. Near the ground, $r = R + z$ with $z$ small. The Taylor series of $-GMm/(R + z)$ to first order in $z$ then gives $U = \text{constant} + (GMm/R^2)\,z$. The second term is $mgz$ with $g = GM/R^2$, as before.

::: example ex:grd-satellite (The pull on a satellite)
A satellite of the mass $m = \qty{500}{kg}$ is at the distance $r = \qty{7000}{km}$ from the centre of the Earth, with $GM = \const{GM_E}$. Find the size of the force on it from @eq:grd-gravity-force, and the change of $U$ over a step of \qty{1}{m} outward.

*Estimate.* The distance is about $1.1R$, so the pull is about $1/1.2$ of the weight on the ground, near $\qty{500}{kg} \times \qty{8}{m/s^2} = \qty{4000}{N}$.

*Force.* By @eq:grd-gravity-force,
$$ F = \frac{GMm}{r^2} = \qty{4067}{N} , $$
which is the mass times $g = \qty{8.135}{m/s^2}$ at that distance.

*Step.* The force points inward, so $\nabla U$ points outward, with the length \qty{4067}{N}. A step of \qty{1}{m} outward raises $U$ by \qty{4067}{J}, by @eq:grd-df.

*Check.* The unit of $GMm/r^2$ is $(\mathrm{m^3/s^2})(\mathrm{kg})/\mathrm{m^2} = \mathrm{kg\,m/s^2} = \mathrm{N}$, as it must be.
:::

## A spring in two directions

A small ball on a flat table is held by springs to a point O. Pull it a little to the position $\mathbf{r} = x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}}$. If the springs are equally stiff in each direction, the potential energy is
$$ U = \tfrac{1}{2} k (x^2 + y^2) , $$ {#eq:grd-spring-2d}
with $k$ the spring constant. Its gradient is $k x\,\hat{\mathbf{x}} + k y\,\hat{\mathbf{y}} = k\mathbf{r}$, so $\mathbf{F} = -k\mathbf{r}$, the law of Hooke in two directions. The level curves of $U$ are circles about O, and the force points straight at O.

If the springs are stiffer along $y$ than along $x$, the energy is $U = \tfrac{1}{2}(k_x x^2 + k_y y^2)$, with level curves that are ellipses. The force $\mathbf{F} = -k_x x\,\hat{\mathbf{x}} - k_y y\,\hat{\mathbf{y}}$ is still at a right angle to the level curve, but it does not point at O. @fig:grd-spring-2d shows the two cases.

::: figure fig:grd-spring-2d {fig=f3-05-spring-2d width=1}
The force of a spring as $-\nabla U$. (a) Springs of the same stiffness in each direction: the level curves of $U$ are circles, and the force (accent) points straight at the centre O. (b) A spring four times as stiff along $y$: the level curves are ellipses, and the force crosses them at a right angle, which is not toward O.
:::

::: example ex:grd-spring (A stiff direction)
A ball is held by springs with $k_x = \qty{40}{N/m}$ and $k_y = \qty{160}{N/m}$. It is pulled to $x = \qty{0.030}{m}$, $y = \qty{0.040}{m}$. Find the force on it, and compare its direction with the direction to O.

*Estimate.* The pull along $y$ is longer and four times as stiff, so the force along $y$ is about five times the force along $x$, and the force points mostly along $-\hat{\mathbf{y}}$.

*Force.* By @eq:grd-force-potential, $F_x = -k_x x = \qty{-1.2}{N}$ and $F_y = -k_y y = \qty{-6.4}{N}$. The size is
$$ F = \sqrt{1.2^2 + 6.4^2}\ \mathrm{N} = \qty{6.512}{N} , $$
at $-100.6^\circ$ from the $x$ axis.

*Direction.* The direction from the ball to O is along $-\mathbf{r}$, at $-126.9^\circ$. The force and the direction to O differ by $26.3^\circ$.

*Check.* With $k_x = k_y = \qty{40}{N/m}$, the force would be $(\qty{-1.2}{N}, \qty{-1.6}{N})$, at $-126.9^\circ$, straight at O. The stiff direction turns the force toward $-\hat{\mathbf{y}}$.
:::

## Pressure pushes down its gradient

Open the valve of a tyre, and the air rushes out, from high pressure to low pressure. The rule for this push has the same form, with the pressure in the place of the potential energy. Take a small box of air with the sides $\mathrm{d}x$, $\mathrm{d}y$ and $\mathrm{d}z$, as in @fig:grd-parcel. The air at the left face pushes it toward $+x$ with the force $p(x)\,\mathrm{d}y\,\mathrm{d}z$. The air at the right face pushes it back with $p(x + \mathrm{d}x)\,\mathrm{d}y\,\mathrm{d}z$. The net push along $x$ is $-(\partial p/\partial x)\,\mathrm{d}V$, with $\mathrm{d}V = \mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z$. The same holds along $y$ and $z$, so the net push of the pressure on the box is
$$ \mathrm{d}\mathbf{F} = -\nabla p\,\mathrm{d}V . $$ {#eq:grd-pressure-force}
The push goes from high pressure to low pressure, across the isobars at a right angle. In a fluid at rest it holds up the weight $\rho g\,\mathrm{d}V$ of the box, so $\partial p/\partial z = -\rho g$, the rule of @ex:ser-lift-pressure.

::: figure fig:grd-parcel {fig=f3-05-parcel width=0.8}
A small box of air. (a) The pressure on the left and right faces differs by $(\partial p/\partial x)\,\mathrm{d}x$, so the net push along $x$ is $-(\partial p/\partial x)\,\mathrm{d}V$. (b) In still air the net push of the pressure (accent), up, holds up the weight $\rho g\,\mathrm{d}V$ of the box.
:::

::: example ex:grd-air-density (The density of air from two barometers)
Two barometers in a stairwell read pressures that differ by \qty{12}{Pa} over a height of \qty{1.0}{m}, lower at the top. Find the density of the air.

*Estimate.* The air in a room has a density near \qty{1.2}{kg/m^3}, so the drop per metre is near $(\qty{1.2}{kg/m^3})(\qty{10}{m/s^2}) = \qty{12}{Pa/m}$. The reading fits.

*Gradient.* The pressure falls upward, with $\partial p/\partial z = \qty{-12}{Pa/m}$.

*Density.* From $\partial p/\partial z = -\rho g$, with $g = \const{g}$,
$$ \rho = \frac{\qty{12}{Pa/m}}{g} = \qty{1.223}{kg/m^3} . $$

*Check.* The units: Pa/m is $\mathrm{N/m^3}$, and $\mathrm{N/m^3}$ divided by $\mathrm{m/s^2}$ is $\mathrm{kg/m^3}$.
:::

On a weather map the horizontal gradient of the pressure is small, but it drives the wind. A gradient of \qty{1}{hPa} per \qty{100}{km} pushes each cubic metre of air with \qty{0.001}{N}, and gives air of the density \qty{1.2}{kg/m^3} an acceleration of $\qty{8.3e-4}{m/s^2}$. Over an hour, with no other force, this would give the air a speed of \qty{3}{m/s}. But the turning Earth bends the path of the wind. This is why the wind of @fig:grd-wind runs nearly along the isobars and not across them.

::: check chk:grd-force-potential
1. A potential energy is $U = (\qty{3.0}{J/m^2})\,(x^2 + 2y^2)$. Find the force at the point $x = \qty{1.0}{m}$, $y = \qty{1.0}{m}$.
2. Show that a step along a level surface of $U$ takes no work from the force $\mathbf{F} = -\nabla U$.
3. On a weather map the isobars run north to south, and the pressure is higher to the west. Which way does the pressure push the air?
:::
