---
title: Divergence and curl
---

Cut a slice from a round cake, and cut off its tip. The piece that is left has a long curved side at the rim and a shorter one inside. Every small box in round coordinates has this shape: its outer face is larger than its inner face. So an outward field can have the same strength on both faces, and still more of it leaves through the outer one. That is the whole difference from Chapter 6. There the divergence was the net flux out of a small box per unit of its volume (@eq:dvc-div). The curl was the circulation round a small loop per unit of its area. Both definitions hold for any shape, so we can use them on the piece of cake.

## The flux out of a curved box

Take the small box whose edges are the three steps $h_1\,\mathrm{d}u_1$, $h_2\,\mathrm{d}u_2$ and $h_3\,\mathrm{d}u_3$ (@fig:crv-curved-box). Its two faces across $u_1$ have the area $h_2h_3\,\mathrm{d}u_2\,\mathrm{d}u_3$, and only the part $F_1$ of a field $\mathbf{F}$ crosses them. The flux out is the product $F_1h_2h_3\,\mathrm{d}u_2\,\mathrm{d}u_3$ at $u_1 + \mathrm{d}u_1$, and the flux in is the same product at $u_1$. Both the field and the area can change on the way. So the difference is the change of the whole product $F_1h_2h_3$, not of $F_1$ by itself:
$$ \frac{\partial}{\partial u_1}\bigl(h_2h_3F_1\bigr)\,\mathrm{d}u_1\,\mathrm{d}u_2\,\mathrm{d}u_3 . $$
The other two pairs of faces give terms of the same form. Add the three and divide by the volume $h_1h_2h_3\,\mathrm{d}u_1\,\mathrm{d}u_2\,\mathrm{d}u_3$:
$$ \nabla \cdot \mathbf{F} = \frac{1}{h_1h_2h_3}\left[\frac{\partial}{\partial u_1}\bigl(h_2h_3F_1\bigr) + \frac{\partial}{\partial u_2}\bigl(h_3h_1F_2\bigr) + \frac{\partial}{\partial u_3}\bigl(h_1h_2F_3\bigr)\right] . $$ {#eq:crv-div-general}
With the scale factors $1$, $r$, $r\sin\theta$ this is, in spherical coordinates,
$$ \nabla \cdot \mathbf{F} = \frac{1}{r^2}\frac{\partial}{\partial r}\bigl(r^2F_r\bigr) + \frac{1}{r\sin\theta}\frac{\partial}{\partial\theta}\bigl(\sin\theta\,F_\theta\bigr) + \frac{1}{r\sin\theta}\frac{\partial F_\varphi}{\partial\varphi} , $$ {#eq:crv-div-sph}
and with $1$, $s$, $1$, in cylindrical coordinates,
$$ \nabla \cdot \mathbf{F} = \frac{1}{s}\frac{\partial}{\partial s}\bigl(sF_s\bigr) + \frac{1}{s}\frac{\partial F_\varphi}{\partial\varphi} + \frac{\partial F_z}{\partial z} . $$ {#eq:crv-div-cyl}

::: figure fig:crv-curved-box {fig=f3-09-curved-box width=1 interactive=curved-box}
A small box in spherical coordinates with the edges $\mathrm{d}r$, $r\,\mathrm{d}\theta$ and $r\sin\theta\,\mathrm{d}\varphi$. (a) The box in space. (b) The two faces across $r$ seen from the side: the outer face at $r + \mathrm{d}r$ is larger than the inner face at $r$ by the factor $(r + \mathrm{d}r)^2/r^2$.
:::

## Radial fields

Many fields point straight out or straight in, with a size that depends only on $r$. For such a field, $\mathbf{F} = F(r)\,\hat{\mathbf{r}}$, only the first term of @eq:crv-div-sph is left:
$$ \nabla \cdot \bigl(F(r)\,\hat{\mathbf{r}}\bigr) = \frac{1}{r^2}\frac{\mathrm{d}}{\mathrm{d}r}\bigl(r^2F\bigr) . $$ {#eq:crv-div-radial}
Now look back at your answer about @fig:crv-predict. For the field $E_0\hat{\mathbf{r}}$ of constant length, $r^2F = E_0r^2$ and the divergence is $2E_0/r$. So the box does hold a source, and the source is stronger near the centre. The arrows do not grow along their lines, but the faces of the box do, and more flux leaves than enters. An electric field of this form needs the charge density $\rho = \varepsilon_0\nabla\cdot\mathbf{E} = 2\varepsilon_0E_0/r$.

The field $1/r^2$ of a point mass or a point charge is the special case. Here $r^2F$ is constant, and the divergence is zero at every point other than the centre. The field falls as fast as the faces grow, and all that enters a box leaves it again. This is the result of @eq:dvc-div-g outside a planet, in one line.

::: example ex:crv-mantle-gravity (Gravity that does not change with depth)
In the PREM model of the Earth [@dziewonski1981] the field of gravity in the lower mantle stays between \qty{9.94}{m/s^2} and \qty{10.02}{m/s^2} from $r = \qty{4500}{km}$ to \qty{6000}{km} (@fig:crv-mantle-gravity). Model it as $\mathbf{g} = -g_0\hat{\mathbf{r}}$ with $g_0 = \qty{9.94}{m/s^2}$. Find the density of the rock at $r = \qty{5000}{km}$ from @eq:dvc-div-g, with $G = \const{G}$.

*Estimate.* The divergence is near $2g_0/r = 2(\qty{10}{m/s^2})/(\qty{5e6}{m}) = \qty{4e-6}{s^{-2}}$ in size, and dividing by $4\pi G \approx \qty{8e-10}{m^3/(kg s^2)}$ gives about \qty{5000}{kg/m^3}.

*Divergence.* By @eq:crv-div-radial with $F = -g_0$,
$$ \nabla \cdot \mathbf{g} = -\frac{2g_0}{r} = -\frac{2\,(\qty{9.94}{m/s^2})}{\qty{5.000e6}{m}} = \qty{-3.976e-6}{s^{-2}} . $$
*Density.* By @eq:dvc-div-g,
$$ \rho = -\frac{\nabla \cdot \mathbf{g}}{4\pi G} = \frac{g_0}{2\pi G r} = \qty{4741}{kg/m^3} . $$
*Check.* PREM gives \qty{4790}{kg/m^3} at \qty{5000}{km}, 1.0 percent more. Our model left out the slope of the field. In PREM, $g$ grows outward by \qty{4.09e-8}{s^{-2}} at that radius, and @eq:crv-div-radial with $F = -g(r)$ gives $-(2g/r + \mathrm{d}g/\mathrm{d}r)$. With the slope, $\rho = (2g/r + \mathrm{d}g/\mathrm{d}r)/(4\pi G) = \qty{4789}{kg/m^3}$. So a field that does not change with depth needs rock whose density falls as $1/r$, and the lower mantle is close to that.
:::

::: figure fig:crv-mantle-gravity {fig=f3-09-mantle-gravity width=1}
The PREM model of the Earth, computed from its density [@dziewonski1981]. (a) The field of gravity against the distance from the centre. It grows through the core to its largest value at the edge of the core. From there to the surface it changes by less than a tenth. (b) The density of PREM from the edge of the core to the surface, with the curve $g_0/(2\pi G r)$ for $g_0 = \qty{9.94}{m/s^2}$.
:::

## The curl round an axis

For the curl we need a loop, and the edge of our piece of cake will do. It lies in a plane of constant $z$ and has two arcs and two straight sides (@fig:crv-wire-loop). The circulation round it, per unit of area, is the $z$ part of the curl. The arc at $s + \mathrm{d}s$ has the length $(s + \mathrm{d}s)\,\mathrm{d}\varphi$, longer than the arc at $s$. So the two arcs give the change of $sF_\varphi$, as the two faces gave the change of $h_2h_3F_1$. The two straight sides, of length $\mathrm{d}s$, give the change of $F_s$ with $\varphi$, with a minus sign. Divide by the area $s\,\mathrm{d}s\,\mathrm{d}\varphi$. The other two parts come from loops in the other two planes, and
$$ \nabla \times \mathbf{F} = \left(\frac{1}{s}\frac{\partial F_z}{\partial\varphi} - \frac{\partial F_\varphi}{\partial z}\right)\hat{\mathbf{s}} + \left(\frac{\partial F_s}{\partial z} - \frac{\partial F_z}{\partial s}\right)\hat{\boldsymbol{\varphi}} + \frac{1}{s}\left(\frac{\partial}{\partial s}\bigl(sF_\varphi\bigr) - \frac{\partial F_s}{\partial\varphi}\right)\hat{\mathbf{z}} . $$ {#eq:crv-curl-cyl}
The same loops work in any orthogonal system. The result fits in a determinant, which you expand like the cross product of @eq:dvc-curl:
$$ \nabla \times \mathbf{F} = \frac{1}{h_1h_2h_3}\begin{vmatrix} h_1\hat{\mathbf{e}}_1 & h_2\hat{\mathbf{e}}_2 & h_3\hat{\mathbf{e}}_3 \\ \partial/\partial u_1 & \partial/\partial u_2 & \partial/\partial u_3 \\ h_1F_1 & h_2F_2 & h_3F_3 \end{vmatrix} . $$ {#eq:crv-curl-general}
In spherical coordinates it gives
$$ \nabla \times \mathbf{F} = \frac{1}{r\sin\theta}\left(\frac{\partial}{\partial\theta}\bigl(\sin\theta\,F_\varphi\bigr) - \frac{\partial F_\theta}{\partial\varphi}\right)\hat{\mathbf{r}} + \frac{1}{r}\left(\frac{1}{\sin\theta}\frac{\partial F_r}{\partial\varphi} - \frac{\partial}{\partial r}\bigl(rF_\varphi\bigr)\right)\hat{\boldsymbol{\theta}} + \frac{1}{r}\left(\frac{\partial}{\partial r}\bigl(rF_\theta\bigr) - \frac{\partial F_r}{\partial\theta}\right)\hat{\boldsymbol{\varphi}} . $$ {#eq:crv-curl-sph}
You will seldom need all of it. For a field round an axis, $\mathbf{F} = F(s)\,\hat{\boldsymbol{\varphi}}$, one term of @eq:crv-curl-cyl is left: the curl is $(1/s)\,\mathrm{d}(sF)/\mathrm{d}s$ along $\hat{\mathbf{z}}$. The field $1/s$ round a wire, @eq:dvc-wire-outside, has a constant $sF$. So it has no curl outside the wire, though its lines are circles.

::: example ex:crv-wire-current (The current inside a wire from its field)
Inside a long straight wire of radius $a = \qty{2.0}{mm}$ the magnetic field is $\mathbf{B} = B_0(s/a)^2\,\hat{\boldsymbol{\varphi}}$, and outside it is $\mathbf{B} = B_0(a/s)\,\hat{\boldsymbol{\varphi}}$, with $B_0 = \qty{1.0}{mT}$ (@fig:crv-wire-loop). Find the current density inside from @eq:dvc-curl-b, its value at the surface, and the whole current, with $\mu_0 = \const{mu_0}$.

*Estimate.* At the surface the field is \qty{1}{mT}. By @eq:dvc-wire-outside, a wire with \qty{10}{A} has this field at \qty{2}{mm}, so the current is near \qty{10}{A}.

*Curl.* By @eq:crv-curl-cyl with $F = B_0s^2/a^2$, the curl is $(1/s)\,\mathrm{d}(B_0s^3/a^2)/\mathrm{d}s = 3B_0s/a^2$ along $\hat{\mathbf{z}}$, so
$$ \mathbf{J} = \frac{3B_0\,s}{\mu_0a^2}\,\hat{\mathbf{z}} . $$
The current density is zero on the axis and grows in proportion to $s$. At the surface it is $J(a) = 3B_0/(\mu_0a) = \qty{1.194e6}{A/m^2}$.

*Current.* A ring of radius $s$ and width $\mathrm{d}s$ has the area $2\pi s\,\mathrm{d}s$, so
$$ I = \int_0^a \frac{3B_0s}{\mu_0a^2}\,2\pi s\,\mathrm{d}s = \frac{2\pi aB_0}{\mu_0} = \qty{10.0}{A} . $$
*Check.* Outside, $sF = B_0a$ is constant, so the curl is zero, as it must be where no current flows. The field there is $B_0a/s = \mu_0I/(2\pi s)$ with this $I$, as @eq:dvc-wire-outside requires. The mean current density is $I/(\pi a^2) = \qty{7.96e5}{A/m^2}$, two thirds of the value at the surface, as it must be for a density that grows as $s$.
:::

::: figure fig:crv-wire-loop {fig=f3-09-wire-loop width=1}
(a) The cross-section of the wire of @ex:crv-wire-current, with the field $B_\varphi$ at points on one ray. It grows as $s^2$ inside and falls as $1/s$ outside. A small loop with the sides $\mathrm{d}s$ and $s\,\mathrm{d}\varphi$ sits inside. (b) $B_\varphi$ and the current density $J_z$ against $s$.
:::

::: check chk:crv-divergence-curl
1. Find the divergence of $\mathbf{F} = r\,\hat{\mathbf{r}}$ from @eq:crv-div-radial, and check it against $\nabla \cdot (x, y, z)$.
2. Find the divergence of $\mathbf{F} = \hat{\mathbf{s}}/s$ away from the $z$ axis.
3. Find the curl of $\mathbf{v} = \omega s\,\hat{\boldsymbol{\varphi}}$, the velocity in a body that turns, and compare with @ex:dvc-rigid.
4. Why does the term $\partial F_r/\partial r$ by itself not give the divergence in spherical coordinates?
:::
