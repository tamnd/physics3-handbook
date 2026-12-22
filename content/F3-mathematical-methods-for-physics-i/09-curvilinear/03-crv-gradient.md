---
title: The gradient
---

Walk in a circle round a campfire, and your face stays equally warm. Take one step toward the fire, and you feel the change at once. The warmth depends only on the distance from the fire, so its gradient must point straight at it. In $x$ and $y$ you would have to differentiate a square root twice to see this. In polar coordinates one derivative is enough. The gradient of Chapter 5 allows this change of coordinates, because its definition never mentions $x$, $y$ and $z$. It is the vector whose dot product with a small step gives the change of the field over that step (@eq:grd-df). We know the step from @eq:crv-step, so we can find the gradient in any system.

## The gradient from the step

Take a scalar field $f(u_1, u_2, u_3)$. Over a small step, each coordinate adds its own change:
$$ \mathrm{d}f = \frac{\partial f}{\partial u_1}\,\mathrm{d}u_1 + \frac{\partial f}{\partial u_2}\,\mathrm{d}u_2 + \frac{\partial f}{\partial u_3}\,\mathrm{d}u_3 . $$
Write the gradient as $\nabla f = G_1\hat{\mathbf{e}}_1 + G_2\hat{\mathbf{e}}_2 + G_3\hat{\mathbf{e}}_3$ with three parts still to find. The unit vectors are at right angles, so the dot product with the step of @eq:crv-step is $G_1h_1\,\mathrm{d}u_1 + G_2h_2\,\mathrm{d}u_2 + G_3h_3\,\mathrm{d}u_3$. This must equal $\mathrm{d}f$ for every step, so the terms match one by one, and $G_i = (1/h_i)\,\partial f/\partial u_i$:
$$ \nabla f = \frac{1}{h_1}\frac{\partial f}{\partial u_1}\,\hat{\mathbf{e}}_1 + \frac{1}{h_2}\frac{\partial f}{\partial u_2}\,\hat{\mathbf{e}}_2 + \frac{1}{h_3}\frac{\partial f}{\partial u_3}\,\hat{\mathbf{e}}_3 . $$ {#eq:crv-gradient}
Read each part as a change of $f$ per metre: the change per unit of the coordinate, divided by the metres per unit. With the scale factors of the table in @sec:crv-scale-factors,
$$ \nabla f = \frac{\partial f}{\partial s}\,\hat{\mathbf{s}} + \frac{1}{s}\frac{\partial f}{\partial\varphi}\,\hat{\boldsymbol{\varphi}} + \frac{\partial f}{\partial z}\,\hat{\mathbf{z}} $$ {#eq:crv-gradient-cyl}
in cylindrical coordinates, and
$$ \nabla f = \frac{\partial f}{\partial r}\,\hat{\mathbf{r}} + \frac{1}{r}\frac{\partial f}{\partial\theta}\,\hat{\boldsymbol{\theta}} + \frac{1}{r\sin\theta}\frac{\partial f}{\partial\varphi}\,\hat{\boldsymbol{\varphi}} $$ {#eq:crv-gradient-sph}
in spherical coordinates. Look at the factor $1/s$. Far from the axis a radian of turn is a long walk, so the same change per radian is a small change per metre.

## A potential that depends on the distance

When $f$ depends only on $r$, two of the three derivatives in @eq:crv-gradient-sph are zero, and
$$ \nabla f(r) = \frac{\mathrm{d}f}{\mathrm{d}r}\,\hat{\mathbf{r}} . $$ {#eq:crv-gradient-radial}
The gradient points straight out where $f$ grows with $r$, and straight in where $f$ falls, as for the campfire. Its length is $|\mathrm{d}f/\mathrm{d}r|$ (@fig:crv-radial-gradient). For the potential energy of gravity, $U = -GMm/r$ of @eq:grd-gravity-potential, the derivative is $\mathrm{d}U/\mathrm{d}r = GMm/r^2$, and the force is
$$ \mathbf{F} = -\nabla U = -\frac{GMm}{r^2}\,\hat{\mathbf{r}} , $$
This is the result of @eq:grd-gravity-force. There you had to differentiate a square root three times, and here it takes one line. The same line gives the field of a point charge from its potential $q/(4\pi\varepsilon_0 r)$.

::: figure fig:crv-radial-gradient {fig=f3-09-radial-gradient width=0.8}
The potential energy $U = -k/r$ in a plane through the centre. The circles are levels of $U$ at equal steps of $U$, closer together near the centre. The arrows show the force $-\nabla U$ at points on one ray: they point to the centre, and their length falls as $1/r^2$.
:::

## The field of a small magnet

Next comes the field that turns the dip needle. Outside a small magnet, where no current flows, the magnetic field comes from a potential, $\mathbf{B} = -\mu_0\nabla\psi$. For a magnet with the moment $m$ along $z$ at the origin the potential is
$$ \psi = \frac{m\cos\theta}{4\pi r^2} . $$ {#eq:crv-dipole-potential}
In Cartesian form this is $mz/(4\pi r^3)$, and its three partial derivatives give the long formula of @eq:dvc-dipole. In spherical form two short derivatives are enough.

::: example ex:crv-dipole (The field of a small magnet in spherical parts)
A small magnet with the moment $m = \qty{1.0}{A.m^2}$, about that of a neodymium cube with sides of \qty{1}{cm}, points along $+z$ (@fig:crv-dipole-parts). Find $B_r$, $B_\theta$ and the size of its field at $r = \qty{10}{cm}$ and $\theta = 60^\circ$, with $\mu_0 = \const{mu_0}$.

*Estimate.* The scale of the field is $\mu_0 m/(4\pi r^3) = (\qty{1e-7}{T m/A})(\qty{1}{A.m^2})/(\qty{1e-3}{m^3}) = \qty{1e-4}{T}$, so each part is near \qty{100}{\mu T}, twice the field of the Earth.

*Derivatives.* By @eq:crv-gradient-sph, with $\psi$ of @eq:crv-dipole-potential,
$$ B_r = -\mu_0\frac{\partial\psi}{\partial r} = \frac{\mu_0 m}{4\pi}\,\frac{2\cos\theta}{r^3} , \qquad B_\theta = -\frac{\mu_0}{r}\frac{\partial\psi}{\partial\theta} = \frac{\mu_0 m}{4\pi}\,\frac{\sin\theta}{r^3} , \qquad B_\varphi = 0 . $$ {#eq:crv-dipole-field}
*Numbers.* With $\mu_0 m/(4\pi r^3) = \qty{100.0}{\mu T}$, $B_r = 2\cos 60^\circ \times \qty{100.0}{\mu T} = \qty{100.0}{\mu T}$ and $B_\theta = \sin 60^\circ \times \qty{100.0}{\mu T} = \qty{86.6}{\mu T}$. The size is $\sqrt{100.0^2 + 86.6^2} = \qty{132.3}{\mu T}$, at $40.9^\circ$ from $\hat{\mathbf{r}}$ toward $\hat{\boldsymbol{\theta}}$.

*Check.* On the $z$ axis, $\theta = 0$, the field is $B_r = 2\mu_0 m/(4\pi r^3)$ along $\hat{\mathbf{z}}$, and @eq:dvc-dipole with $x = y = 0$ gives $\mu_0 m(3z^2 - z^2)/(4\pi z^5)$, the same. In the plane $z = 0$ we have $\theta = 90^\circ$ and $\hat{\boldsymbol{\theta}} = -\hat{\mathbf{z}}$. The field there is $\mu_0 m/(4\pi r^3)$ along $-\hat{\mathbf{z}}$, as @eq:dvc-dipole gives with $z = 0$.
:::

::: figure fig:crv-dipole-parts {fig=f3-09-dipole-parts width=0.8}
Field lines of a small magnet at the origin with its moment along $+z$. At the point of @ex:crv-dipole, $r = \qty{10}{cm}$ and $\theta = 60^\circ$, the field $\mathbf{B}$ is split into its parts $B_r\,\hat{\mathbf{r}}$ and $B_\theta\,\hat{\boldsymbol{\theta}}$.
:::

Put the moment of the Earth in place of $m$, and the same formulas give the field of the Earth at any latitude. @sec:crv-earth-field starts from them.

::: check chk:crv-gradient
1. Find $\nabla f$ for $f = s^2$ from @eq:crv-gradient-cyl, and check it against the gradient of $x^2 + y^2$ from @eq:grd-gradient.
2. Find the gradient of $f = \varphi$ in cylindrical coordinates. How long is it at \qty{2.0}{m} from the axis?
3. The temperature round a small heater is $T = T_0 + A/r$, with $A > 0$. Which way does $\nabla T$ point, and which way does heat flow?
4. Where on a sphere round the magnet of @ex:crv-dipole is $B_r$ zero, and which way does the field point there?
:::
