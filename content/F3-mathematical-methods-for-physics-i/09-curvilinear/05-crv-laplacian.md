---
title: The Laplacian
---

A round tank keeps its water hot in a jacket of foam. How hot is the foam halfway, and how much heat gets through? Chapter 6 told us where to start: with a steady flow of heat and no source, the Laplacian of the temperature is zero. For a ball of water we want it in $r$, not in $x$, $y$ and $z$. That is quick, because the Laplacian is the divergence of the gradient (@eq:dvc-laplacian). Put the parts of @eq:crv-gradient into @eq:crv-div-general. The part $F_1 = (1/h_1)\,\partial f/\partial u_1$ is multiplied by $h_2h_3$, and so on for the other two:
$$ \nabla^2 f = \frac{1}{h_1h_2h_3}\left[\frac{\partial}{\partial u_1}\left(\frac{h_2h_3}{h_1}\frac{\partial f}{\partial u_1}\right) + \frac{\partial}{\partial u_2}\left(\frac{h_3h_1}{h_2}\frac{\partial f}{\partial u_2}\right) + \frac{\partial}{\partial u_3}\left(\frac{h_1h_2}{h_3}\frac{\partial f}{\partial u_3}\right)\right] . $$ {#eq:crv-laplacian-general}
In spherical coordinates this is
$$ \nabla^2 f = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial f}{\partial r}\right) + \frac{1}{r^2\sin\theta}\frac{\partial}{\partial\theta}\left(\sin\theta\,\frac{\partial f}{\partial\theta}\right) + \frac{1}{r^2\sin^2\theta}\frac{\partial^2 f}{\partial\varphi^2} , $$ {#eq:crv-laplacian-sph}
and in cylindrical coordinates
$$ \nabla^2 f = \frac{1}{s}\frac{\partial}{\partial s}\left(s\frac{\partial f}{\partial s}\right) + \frac{1}{s^2}\frac{\partial^2 f}{\partial\varphi^2} + \frac{\partial^2 f}{\partial z^2} . $$ {#eq:crv-laplacian-cyl}
So in round coordinates the Laplacian is more than a sum of second derivatives. Its first term holds the factor $r^2$ or $s$ inside the derivative, because the faces of the box grow.

## Functions whose Laplacian is zero

A field with $\nabla^2 f = 0$ is *harmonic*. You meet such fields wherever there is no source. The potential of gravity in empty space is one, and so is the electric potential where there is no charge (@eq:dvc-poisson). A steady temperature in a body that makes no heat is another. Suppose the field depends only on $r$. Then the first term of @eq:crv-laplacian-sph is the only one left, and $\nabla^2 f = 0$ says that $r^2\,\mathrm{d}f/\mathrm{d}r$ is a constant, $-B$. For a field that depends only on $s$, @eq:crv-laplacian-cyl says that $s\,\mathrm{d}f/\mathrm{d}s$ is a constant $B$. One more integration gives
$$ f(r) = A + \frac{B}{r} , \qquad f(s) = A + B\ln s , $$ {#eq:crv-radial-harmonic}
the only harmonic fields of these two kinds (@fig:crv-harmonic). The first is the potential of a point mass or a point charge. The second is the potential of a long straight wire with a charge. Its field, $-\mathrm{d}f/\mathrm{d}s = -B/s$, falls as $1/s$, as the field of a line of charge must.

::: figure fig:crv-harmonic {fig=f3-09-harmonic width=1}
(a) The arrows of $\nabla(1/r)$ on two spheres round the centre, in a plane through it. On the sphere of twice the radius the arrows are four times shorter and the area is four times larger. So the flux through the two is the same, $-4\pi$, and the shell between them holds no source. (b) The two radial harmonic fields of @eq:crv-radial-harmonic with the value 0 at the distance 1, $1/r - 1$ and $-\ln s$, against the distance.
:::

::: example ex:crv-inverse-r (The Laplacian of 1/r)
Show that $\nabla^2(1/r) = 0$ at every point other than the origin. Use @eq:crv-laplacian-sph first, and then @eq:dvc-laplacian. Then find the flux of $\nabla(1/r)$ out of a sphere of radius $R$ round the origin.

*Estimate.* The function $1/r$ is of the form $A + B/r$ of @eq:crv-radial-harmonic, so the answer for $r \ne 0$ should be zero.

*Spherical.* $\mathrm{d}(1/r)/\mathrm{d}r = -1/r^2$, so $r^2\,\mathrm{d}(1/r)/\mathrm{d}r = -1$, a constant, and its derivative is zero.

*Cartesian.* From @eq:grd-gravity-force, $\partial(1/r)/\partial x = -x/r^3$. A second derivative with the product rule, and $\partial r/\partial x = x/r$, gives $\partial^2(1/r)/\partial x^2 = -1/r^3 + 3x^2/r^5 = (3x^2 - r^2)/r^5$. The derivatives in $y$ and $z$ have the same form, and the sum is $(3x^2 + 3y^2 + 3z^2 - 3r^2)/r^5 = 0$.

*Flux.* On the sphere, $\nabla(1/r) = -\hat{\mathbf{r}}/R^2$ by @eq:crv-gradient-radial, and its flux out is $(-1/R^2)(4\pi R^2) = -4\pi$ by @eq:lsi-sphere-area, the same for every $R$.

*Check.* The flux of a field out of a small box is its divergence times the volume, and the divergence of $\nabla(1/r)$ is $\nabla^2(1/r)$. If this were zero everywhere, no flux would come out of any sphere: that is the divergence theorem of Chapter 8. But the flux is $-4\pi$, so the whole source sits at the origin, where $1/r$ has no derivative. A source of zero size at one point is described by the delta function. You will meet it in F4, Mathematical Methods for Physics II, together with Green's functions.
:::

::: example ex:crv-shell-temperature (A shell of insulation)
A ball of hot water of radius $a = \qty{10.0}{cm}$ sits in a shell of foam out to $b = \qty{15.0}{cm}$, with the conductivity $\lambda = \qty{0.040}{W/(m K)}$. The inner surface of the foam is at \qty{90}{°C} and the outer at \qty{20}{°C}, and the heat flows steadily (@fig:crv-shell). Find the temperature in the middle of the foam, at $r = \qty{12.5}{cm}$, and the heat that flows out per second.

*Estimate.* In the middle of a flat wall of the same thickness we would find the mean of the two temperatures, \qty{55}{°C}. In the shell the inner layers have less area, so more heat goes through each square metre there, and the temperature falls faster. So the middle of the shell is cooler than \qty{55}{°C}.

*Temperature.* The foam has no heat source, so $T$ is harmonic, and $T = A + B/r$ by @eq:crv-radial-harmonic. At the two surfaces this gives $B(1/a - 1/b) = \qty{70}{K}$, so $B = \qty{21.0}{K m}$ and $A = \qty{20}{°C} - B/b = \qty{-120}{°C}$. In the middle, $T = -120 + 21.0/0.125 = \qty{48.0}{°C}$.

*Heat.* The flow of heat per unit area is $-\lambda\nabla T = (\lambda B/r^2)\,\hat{\mathbf{r}}$, by @eq:crv-gradient-radial. Over a sphere of radius $r$ it gives $4\pi r^2 \times \lambda B/r^2 = 4\pi\lambda B = \qty{10.6}{W}$.

*Check.* The heat that flows out does not depend on $r$. What enters each layer of foam leaves it, as it must with no source in the foam. The constant $A$ is not the temperature of any part of the foam: only $A + B/r$ between $a$ and $b$ is that.
:::

::: figure fig:crv-shell {fig=f3-09-shell width=0.8}
The temperature in the shell of @ex:crv-shell-temperature against the radius, from \qty{90}{°C} at $a$ to \qty{20}{°C} at $b$. The straight line is the profile of a flat wall of the same thickness; the curve $A + B/r$ falls faster at the inner side.
:::

So far our harmonic fields depend on one coordinate. The potential of a magnet, $\cos\theta/r^2$, depends on an angle as well, and it is harmonic too (@exr:crv-dipole-harmonic). The general method for such fields is the separation of variables, with special functions of the angles. It belongs to F4.

::: check chk:crv-laplacian
1. Find $\nabla^2 r^2$ from @eq:crv-laplacian-sph, and check it against $\nabla^2(x^2 + y^2 + z^2)$.
2. Is $f = s^2$ harmonic? Is $f = \ln s$ harmonic on the $z$ axis?
3. The temperature between two long coaxial pipes is steady. Which form of @eq:crv-radial-harmonic does it take?
4. The Laplacian of $1/r$ is zero away from the origin. Why does a flux of $-4\pi$ still come out of every sphere round it?
:::
