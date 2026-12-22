---
title: Scale factors
---

Walk one degree of latitude north, and you always cover about \qty{111}{km}. Walk one degree of longitude east, and the distance depends on where you are. It is \qty{111}{km} at the equator, less and less on the way north, and nothing at the pole. So a step in a coordinate is not yet a length. You have met this in the volume elements of Chapter 4, where the spherical element has the sides $\mathrm{d}r$, $r\,\mathrm{d}\theta$ and $r\sin\theta\,\mathrm{d}\varphi$ (@eq:mul-spherical-element). In this section the factors in front of the steps get a name. We find them for each system from the position vector, and the unit vectors come with them.

## The length of a small step

To treat all systems at once, call the three coordinates $u_1$, $u_2$ and $u_3$. The position $\mathbf{r}(u_1, u_2, u_3)$ is a function of them. Let $u_1$ grow by the small $\mathrm{d}u_1$ and keep the other two fixed. Then the point moves by $(\partial\mathbf{r}/\partial u_1)\,\mathrm{d}u_1$. The length of that move is $h_1\,\mathrm{d}u_1$, with
$$ h_i = \left|\frac{\partial\mathbf{r}}{\partial u_i}\right| , \qquad \hat{\mathbf{e}}_i = \frac{1}{h_i}\,\frac{\partial\mathbf{r}}{\partial u_i} . $$ {#eq:crv-scale-factor}
Here $h_i$ is the *scale factor* of the coordinate $u_i$, the length of the step per unit of the coordinate. The unit vector $\hat{\mathbf{e}}_i$ points the way the point moves when only $u_i$ grows.

Try it on spherical coordinates, @eq:mul-spherical, with $\mathbf{r} = (r\sin\theta\cos\varphi, r\sin\theta\sin\varphi, r\cos\theta)$. The three derivatives are
$$ \frac{\partial\mathbf{r}}{\partial r} = (\sin\theta\cos\varphi, \sin\theta\sin\varphi, \cos\theta) , \quad \frac{\partial\mathbf{r}}{\partial\theta} = r\,(\cos\theta\cos\varphi, \cos\theta\sin\varphi, -\sin\theta) , \quad \frac{\partial\mathbf{r}}{\partial\varphi} = r\sin\theta\,(-\sin\varphi, \cos\varphi, 0) . $$
Each vector in brackets has the length 1, because $\sin^2 + \cos^2 = 1$. So the scale factors are $h_r = 1$, $h_\theta = r$ and $h_\varphi = r\sin\theta$, and the brackets are the unit vectors:
$$ \hat{\mathbf{r}} = (\sin\theta\cos\varphi, \sin\theta\sin\varphi, \cos\theta) , \quad \hat{\boldsymbol{\theta}} = (\cos\theta\cos\varphi, \cos\theta\sin\varphi, -\sin\theta) , \quad \hat{\boldsymbol{\varphi}} = (-\sin\varphi, \cos\varphi, 0) . $$ {#eq:crv-spherical-unit}
The same steps for cylindrical coordinates, @eq:mul-cylindrical, give $h_s = 1$, $h_\varphi = s$ and $h_z = 1$. The unit vectors are $\hat{\mathbf{s}} = (\cos\varphi, \sin\varphi, 0)$, the same $\hat{\boldsymbol{\varphi}}$ as in @eq:crv-spherical-unit, and $\hat{\mathbf{z}}$ (@fig:crv-unit-vectors). For $x$, $y$ and $z$ all three scale factors are 1.

::: figure fig:crv-unit-vectors {fig=f3-09-unit-vectors width=1}
The local unit vectors at a point $P$. (a) Cylindrical coordinates: $\hat{\mathbf{s}}$ away from the $z$ axis, $\hat{\boldsymbol{\varphi}}$ round it, and $\hat{\mathbf{z}}$. (b) Spherical coordinates: $\hat{\mathbf{r}}$ away from the origin, $\hat{\boldsymbol{\theta}}$ along the meridian away from the $+z$ axis, and $\hat{\boldsymbol{\varphi}}$ round the axis. The $\hat{\boldsymbol{\varphi}}$ of the two systems is the same vector.
:::

On the Earth these three have everyday names. With $z$ along the axis to the North Pole, $\hat{\mathbf{r}}$ points up and $\hat{\boldsymbol{\varphi}}$ points east. $\hat{\boldsymbol{\theta}}$ points south, because $\theta$ grows away from the North Pole, so a field that points north has a negative $\theta$ part. The angle $\varphi$ is the longitude in both systems. The distance $s$ from the axis is $r\sin\theta$, the radius of the circle of latitude.

## Orthogonal coordinates

The dot products of the three vectors of @eq:crv-spherical-unit are zero: for example $\hat{\mathbf{r}} \cdot \hat{\boldsymbol{\theta}} = \sin\theta\cos\theta(\cos^2\varphi + \sin^2\varphi) - \cos\theta\sin\theta = 0$. When this holds at each point, the system has *orthogonal coordinates*, and all three systems of this chapter do. In such a system a small step that changes all three coordinates is
$$ \mathrm{d}\mathbf{r} = h_1\,\mathrm{d}u_1\,\hat{\mathbf{e}}_1 + h_2\,\mathrm{d}u_2\,\hat{\mathbf{e}}_2 + h_3\,\mathrm{d}u_3\,\hat{\mathbf{e}}_3 , $$ {#eq:crv-step}
The parts are at right angles, so Pythagoras gives its length:
$$ \mathrm{d}\ell^2 = h_1^2\,\mathrm{d}u_1^2 + h_2^2\,\mathrm{d}u_2^2 + h_3^2\,\mathrm{d}u_3^2 . $$ {#eq:crv-step-length}
The three steps span a small box with the volume $\mathrm{d}V = h_1 h_2 h_3\,\mathrm{d}u_1\,\mathrm{d}u_2\,\mathrm{d}u_3$, which is $s\,\mathrm{d}s\,\mathrm{d}\varphi\,\mathrm{d}z$ and $r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi$, the elements of Chapter 4. Here are the three systems side by side.

| System | Coordinates | Scale factors | Volume element |
| --- | --- | --- | --- |
| Cartesian | $x$, $y$, $z$ | $1$, $1$, $1$ | $\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z$ |
| Cylindrical | $s$, $\varphi$, $z$ | $1$, $s$, $1$ | $s\,\mathrm{d}s\,\mathrm{d}\varphi\,\mathrm{d}z$ |
| Spherical | $r$, $\theta$, $\varphi$ | $1$, $r$, $r\sin\theta$ | $r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi$ |

Units help you to remember them. An angle in radians is a pure number, so the step $h_\theta\,\mathrm{d}\theta$ is a length only if $h_\theta$ is a length. Indeed $h_\theta = r$ is in metres, and so is $h_\varphi = r\sin\theta$. The scale factors of $r$, $s$ and $z$ are pure numbers. If the axes are not at right angles, say at $60^\circ$ to each other, @eq:crv-step-length gets cross terms such as $2h_1h_2\cos 60^\circ\,\mathrm{d}u_1\,\mathrm{d}u_2$. The formulas of the next sections then fail, and this book uses orthogonal systems only.

::: example ex:crv-earth-step (Two steps on the Earth)
A traveller at the latitude $45^\circ$ N moves one degree of latitude north and one degree of longitude east (@fig:crv-earth-step). Take the Earth as a ball of radius $R = \const{R_E_mean}$. How long is each step, and how far is the traveller from the start?

*Estimate.* A quarter of the circumference, from the equator to the pole, is about \qty{10000}{km} and spans 90 degrees, so a degree north is about \qty{111}{km}. A degree east is shorter by the factor $\cos 45^\circ \approx 0.7$, about \qty{80}{km}. Together, at right angles, they give about $\sqrt{111^2 + 80^2} \approx 137$ in \unit{km}.

*Steps.* At the latitude $45^\circ$ N the polar angle is $\theta = 45^\circ$. One degree is $\mathrm{d}\theta = \mathrm{d}\varphi = \pi/180 = \qty{0.017453}{rad}$. The step north is $h_\theta\,\mathrm{d}\theta = R\,\mathrm{d}\theta = \qty{111.20}{km}$, and the step east is $h_\varphi\,\mathrm{d}\varphi = R\sin\theta\,\mathrm{d}\varphi = \qty{78.63}{km}$.

*Distance.* By @eq:crv-step-length, with $\mathrm{d}r = 0$, the distance is $\sqrt{111.20^2 + 78.63^2} = \qty{136.2}{km}$.

*Check.* A step of one degree is not small on the Earth, and the formula treats the patch as flat. The great circle from $45^\circ$ N, $0^\circ$ to $46^\circ$ N, $1^\circ$ E is \qty{135.8}{km}, 0.3 percent less. The patch is curved, and at $46^\circ$ N a degree east is only \qty{77.24}{km}. The difference shrinks as the steps get smaller.
:::

::: figure fig:crv-earth-step {fig=f3-09-earth-step width=0.5}
Lines of latitude and longitude every $15^\circ$ on a globe, with the steps of one degree north and one degree east at $45^\circ$ N drawn to a larger scale. The step east is shorter by the factor $\sin\theta = \cos 45^\circ$, and the two steps are at right angles.
:::

::: check chk:crv-scale-factors
1. Find $h_s$, $h_\varphi$ and $h_z$ of cylindrical coordinates from @eq:crv-scale-factor and @eq:mul-cylindrical.
2. Check that $\hat{\boldsymbol{\theta}} \cdot \hat{\boldsymbol{\varphi}} = 0$ and $|\hat{\boldsymbol{\theta}}| = 1$ from @eq:crv-spherical-unit.
3. What are $\hat{\mathbf{r}}$, $\hat{\boldsymbol{\theta}}$ and $\hat{\boldsymbol{\varphi}}$ at a point on the equator of the Earth at the longitude $0^\circ$, in terms of $\hat{\mathbf{x}}$, $\hat{\mathbf{y}}$ and $\hat{\mathbf{z}}$?
4. At the radius \qty{2.0}{m} and $\theta = 30^\circ$, how long is the step of $\mathrm{d}\varphi = \qty{0.010}{rad}$?
:::
