---
title: Misconceptions
---

Six wrong ideas about round coordinates are common, also among students who can use the formulas. Each one below comes with the evidence against it.

::: misconception mis:crv-fixed-vectors (The unit vectors of spherical coordinates are constant)
The vector $\hat{\mathbf{r}}$ points up the axis at the North Pole and along the plane of the equator at the equator (@fig:crv-unit-vectors). As a point moves, $\hat{\mathbf{r}}$ and $\hat{\boldsymbol{\varphi}}$ turn at the rate $\dot\varphi$ (@eq:crv-unit-rates). A velocity $\dot r\,\hat{\mathbf{r}} + r\dot\varphi\,\hat{\boldsymbol{\varphi}}$ differentiated with fixed unit vectors loses the centripetal and the Coriolis terms: the car of @ex:crv-car would get \qty{1.5}{m/s^2} in place of \qty{3.25}{m/s^2}. Taken as fixed, $\hat{\mathbf{r}}$ also gives the field $E_0\hat{\mathbf{r}}$ no divergence, where it has $2E_0/r$ (@sec:crv-divergence-curl).
:::

::: misconception mis:crv-plain-divergence (The divergence in spherical coordinates is $\partial_r F_r + \partial_\theta F_\theta + \partial_\varphi F_\varphi$)
The units already rule it out: $\partial F_\theta/\partial\theta$ has the units of the field, not of the field per metre. The faces of a curved box change size from one side to the other, and @eq:crv-div-sph of @sec:crv-divergence-curl carries the factors $r^2$ and $\sin\theta$ of that change. For the field $\hat{\mathbf{r}}/r^2$ the plain sum gives $-2/r^3$, a sink everywhere, while the field has no source away from the centre and the same flux $4\pi$ out of every sphere round it (@eq:crv-div-radial).
:::

::: misconception mis:crv-two-phi (The $\varphi$ of cylindrical and of spherical coordinates are different angles)
Both are the angle round the $z$ axis from the $x$ axis, the longitude on the Earth, and $\hat{\boldsymbol{\varphi}}$ is the same vector in both systems (@fig:crv-unit-vectors). What differs is the distance from the axis: $s$ in cylindrical coordinates is $r\sin\theta$ in spherical ones, so the scale factor of $\varphi$ is $s$ in one and $r\sin\theta$ in the other, the same length (@sec:crv-scale-factors).
:::

::: misconception mis:crv-level-field (The field of the Earth is horizontal)
A compass needle lies level because it can only turn about a vertical axis, so it shows only the direction of $H$. A dip needle shows that the field tilts down by $31.93^\circ$ at Hanoi and by $66.55^\circ$ in London, where the down part, \qty{45.08}{\mu T}, is more than twice the level one (@sec:crv-earth-field). The field is level only on the dip equator (@fig:crv-dip-map), and in the lab the down part at spot 2 is \qty{24.17}{\mu T}, 62 percent of $H$ (@lab:crv-field-here).
:::

::: misconception mis:crv-inverse-r-everywhere (The Laplacian of $1/r$ is zero everywhere)
It is zero at every point but the origin (@ex:crv-inverse-r, @sec:crv-laplacian). Yet the flux of $\nabla(1/r)$ out of every sphere round the origin is $-4\pi$, and a field with zero divergence everywhere would have no flux out of any sphere. The whole source sits at the origin, where $1/r$ has no derivative. That is why $1/r$ is the potential of a point mass or a point charge, and not a field with no source at all.
:::

::: misconception mis:crv-scale-units (Scale factors have no units)
A scale factor turns a step of a coordinate into a length, so it has the units of length over the units of the coordinate. For an angle, measured in radians, it is a length: $h_\theta = r$ and $h_\varphi = r\sin\theta$. On the Earth a step of one degree to the east is \qty{78.6}{km} at $45^\circ$ N and \qty{111.2}{km} at the equator (@ex:crv-earth-step, @sec:crv-scale-factors). Only the factors of $r$, $s$ and $z$, which are lengths already, are pure numbers.
:::
