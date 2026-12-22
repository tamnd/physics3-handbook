---
title: The Laplacian
---

The Laplacian is the divergence of the gradient (@eq:dvc-laplacian). Put the parts of @eq:crv-gradient into @eq:crv-div-general: the part $F_1 = (1/h_1)\,\partial f/\partial u_1$ is multiplied by $h_2h_3$, and so on round the three coordinates:
$$ \nabla^2 f = \frac{1}{h_1h_2h_3}\left[\frac{\partial}{\partial u_1}\left(\frac{h_2h_3}{h_1}\frac{\partial f}{\partial u_1}\right) + \frac{\partial}{\partial u_2}\left(\frac{h_3h_1}{h_2}\frac{\partial f}{\partial u_2}\right) + \frac{\partial}{\partial u_3}\left(\frac{h_1h_2}{h_3}\frac{\partial f}{\partial u_3}\right)\right] . $$ {#eq:crv-laplacian-general}
In spherical coordinates this is
$$ \nabla^2 f = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial f}{\partial r}\right) + \frac{1}{r^2\sin\theta}\frac{\partial}{\partial\theta}\left(\sin\theta\,\frac{\partial f}{\partial\theta}\right) + \frac{1}{r^2\sin^2\theta}\frac{\partial^2 f}{\partial\varphi^2} , $$ {#eq:crv-laplacian-sph}
and in cylindrical coordinates
$$ \nabla^2 f = \frac{1}{s}\frac{\partial}{\partial s}\left(s\frac{\partial f}{\partial s}\right) + \frac{1}{s^2}\frac{\partial^2 f}{\partial\varphi^2} + \frac{\partial^2 f}{\partial z^2} . $$ {#eq:crv-laplacian-cyl}
The Laplacian in round coordinates is not the sum of the second derivatives: the first term of each holds the factor $r^2$ or $s$ inside the derivative, from the faces of the box that grow.

## Functions with no Laplacian

A field with $\nabla^2 f = 0$ is *harmonic*. The potential of gravity in empty space and the electric potential where there is no charge are harmonic, by @eq:dvc-poisson, and so is a steady temperature in a body with no heat source. For a field that depends only on $r$, @eq:crv-laplacian-sph keeps its first term, and $\nabla^2 f = 0$ says that $r^2\,\mathrm{d}f/\mathrm{d}r$ is a constant, $-B$. In cylindrical coordinates, for a field that depends only on $s$, it says that $s\,\mathrm{d}f/\mathrm{d}s$ is a constant $B$. One more integration gives
$$ f(r) = A + \frac{B}{r} , \qquad f(s) = A + B\ln s , $$ {#eq:crv-radial-harmonic}
the only harmonic fields of these two kinds (@fig:crv-harmonic). The first is the potential of a point mass or a point charge. The second is the potential of a long straight wire with a charge: its field, $-\mathrm{d}f/\mathrm{d}s = -B/s$, falls as $1/s$, as the field of a line of charge must.

::: figure fig:crv-harmonic {fig=f3-09-harmonic width=1}
(a) The arrows of $\nabla(1/r)$ on two spheres round the centre, in a plane through it. On the sphere of twice the radius the arrows are four times shorter and the area is four times larger, so the flux through the two is the same, $-4\pi$, and the shell between them holds no source. (b) The two radial harmonic fields of @eq:crv-radial-harmonic with the value 0 at the distance 1, $1/r - 1$ and $-\ln s$, against the distance.
:::

::: example ex:crv-inverse-r (The Laplacian of 1/r)
Show that $\nabla^2(1/r) = 0$ at every point other than the origin, first with @eq:crv-laplacian-sph and then with @eq:dvc-laplacian. Then find the flux of $\nabla(1/r)$ out of a sphere of radius $R$ round the origin.

*Estimate.* The function $1/r$ is of the form $A + B/r$ of @eq:crv-radial-harmonic, so the answer for $r \ne 0$ should be zero.

*Spherical.* $\mathrm{d}(1/r)/\mathrm{d}r = -1/r^2$, so $r^2\,\mathrm{d}(1/r)/\mathrm{d}r = -1$, whose derivative is zero.

*Cartesian.* From @eq:grd-gravity-force, $\partial(1/r)/\partial x = -x/r^3$. A second derivative with the product rule, and $\partial r/\partial x = x/r$, gives $\partial^2(1/r)/\partial x^2 = -1/r^3 + 3x^2/r^5 = (3x^2 - r^2)/r^5$. The same holds for $y$ and $z$, and the sum is $(3x^2 + 3y^2 + 3z^2 - 3r^2)/r^5 = 0$.

*Flux.* On the sphere, $\nabla(1/r) = -\hat{\mathbf{r}}/R^2$ by @eq:crv-gradient-radial, and its flux out is $(-1/R^2)(4\pi R^2) = -4\pi$ by @eq:lsi-sphere-area, the same for every $R$.

*Check.* The flux of a field out of a small box is its divergence times the volume, and the divergence of $\nabla(1/r)$ is $\nabla^2(1/r)$. If this were zero everywhere, the flux out of each sphere would be zero. It is $-4\pi$, so the whole source sits at the origin, where $1/r$ has no derivative. Chapter 8 turns this count of boxes into the divergence theorem. A source of zero size at one point is the delta function, which F4, Mathematical Methods for Physics II, develops with its Green's functions.
:::

::: example ex:crv-shell-temperature (A shell of insulation)
A ball of hot water of radius $a = \qty{10.0}{cm}$ sits in a shell of foam out to $b = \qty{15.0}{cm}$, with the conductivity $\lambda = \qty{0.040}{W/(m K)}$. The inner surface of the foam is at \qty{90}{°C} and the outer at \qty{20}{°C}, and the heat flows steadily. Find the temperature in the middle of the foam, at $r = \qty{12.5}{cm}$, and the heat that flows out (@fig:crv-shell).

*Estimate.* A wall of the same thickness would be at the mean of the two temperatures, \qty{55}{°C}, in the middle. In the shell the inner layers have less area, so the heat flow per square metre is larger there and the temperature falls faster: the middle is cooler than \qty{55}{°C}.

*Temperature.* The foam has no heat source, so $T$ is harmonic, and $T = A + B/r$ by @eq:crv-radial-harmonic. The two surfaces give $B(1/a - 1/b) = \qty{70}{K}$, so $B = \qty{21.0}{K m}$ and $A = \qty{20}{°C} - B/b = \qty{-120}{°C}$. In the middle, $T = -120 + 21.0/0.125 = \qty{48.0}{°C}$.

*Heat.* The flow of heat per unit area is $-\lambda\nabla T = (\lambda B/r^2)\,\hat{\mathbf{r}}$, by @eq:crv-gradient-radial. Over a sphere of radius $r$ it gives $4\pi r^2 \times \lambda B/r^2 = 4\pi\lambda B = \qty{10.6}{W}$.

*Check.* The heat that flows out does not depend on $r$: what enters each layer of foam leaves it, as it must with no source in the foam. The constant $A$ is below the outer temperature, and it is not a temperature anywhere in the foam; only $A + B/r$ between $a$ and $b$ is.
:::

::: figure fig:crv-shell {fig=f3-09-shell width=0.8}
The temperature in the shell of @ex:crv-shell-temperature against the radius, from \qty{90}{°C} at $a$ to \qty{20}{°C} at $b$. The straight line is the profile of a flat wall of the same thickness; the curve $A + B/r$ falls faster at the inner side.
:::

The fields of this section depend on one coordinate. Fields that also depend on the angles, such as the potential of a magnet, $\cos\theta/r^2$, are harmonic too (@exr:crv-dipole-harmonic). The general method for such fields, the separation of variables with the special functions of the angles, belongs to F4.

::: check chk:crv-laplacian
1. Find $\nabla^2 r^2$ from @eq:crv-laplacian-sph, and check it against $\nabla^2(x^2 + y^2 + z^2)$.
2. Is $f = s^2$ harmonic? Is $f = \ln s$ harmonic on the $z$ axis?
3. The temperature between two long coaxial pipes is steady. Which form of @eq:crv-radial-harmonic does it take?
4. Why can $1/r$ have no Laplacian away from the origin and yet a flux of $-4\pi$ out of every sphere round it?
:::
