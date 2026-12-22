---
title: The fields of physics
---

A stone on a string points to the Earth, and a compass needle turns near a wire with a current. Nothing flows from the Earth to the stone or round the wire. But both fields have an arrow at each point, and @eq:dvc-div and @eq:dvc-curl need no more than that. The "flow" of such a field through a face is the component of the field across the face times the area. The divergence is this flow out of a small box, per unit volume. The curl is the circulation of the field round a small loop, per unit area.

What do you gain? The two derivatives show you where a field has its sources. This section computes them for the field of gravity, for the magnetic field of a wire and for the field of a magnet. They are zero in most places. The divergence of gravity is not zero where there is mass, the curl of the magnetic field is not zero where there is a current, and the divergence of the magnetic field is zero everywhere.

## Gravity

Suppose that you can measure a field of gravity at every point but cannot see any mass. The divergence tells you where the mass is. Start outside a planet of mass $M$, where the field is $\mathbf{g} = -GM\,\mathbf{r}/r^3$ (@eq:grd-gravity-field). Its $x$ component is $-GMx/r^3$, with $r^2 = x^2 + y^2 + z^2$, and
$$ \frac{\partial}{\partial x}\,\frac{x}{r^3} = \frac{1}{r^3} - \frac{3x}{r^4}\,\frac{x}{r} = \frac{r^2 - 3x^2}{r^5} . $$
The terms in $y$ and $z$ are the same with $x$ replaced, and the three add to $(3r^2 - 3r^2)/r^5 = 0$. So outside the planet $\nabla \cdot \mathbf{g} = 0$. The field gets weaker with the distance, but every small box in empty space lets out as much field as it takes in. The field points to the centre and its size depends only on $r$. By the argument of @sec:dvc-examples its curl is then zero, inside the planet and outside.

Now go inside, into a planet of uniform density $\rho$. Only the mass inside the radius $r$ pulls a body at $r$ toward the centre. The pulls of the mass farther out cancel, and Chapter 8 shows why. The mass inside $r$ is $\tfrac43\pi r^3\rho$, so the field is
$$ \mathbf{g} = -\frac{G \cdot \tfrac43\pi r^3\rho}{r^3}\,\mathbf{r} = -\tfrac43\pi G\rho\,\mathbf{r} . $$ {#eq:dvc-g-inside}
This is the sink $-c\,\mathbf{r}$ in three dimensions, with $c = \tfrac43\pi G\rho$, and by @ex:dvc-cloud its divergence is $-3c$:
$$ \nabla \cdot \mathbf{g} = -4\pi G\rho . $$ {#eq:dvc-div-g}
The divergence of the field of gravity is zero where there is no mass and $-4\pi G$ times the density where there is. Mass is a sink of the field, and the strength of the sink at a point is proportional to the density there. This holds at each point for any distribution of mass, not only for a uniform planet. It is the law of gravity in the form of Gauss, which Chapter 8 derives.

@fig:dvc-planet shows the two regions. Inside, the arrows shrink toward the centre, and a box takes in more than it lets out. Outside, the arrows shrink outward, and each box balances.

::: figure fig:dvc-planet {fig=f3-06-planet width=1}
(a) The field of gravity of a planet of uniform density, inside and outside. (b) The size $g$ of the field against the distance $r$ from the centre: it grows as $r$ inside and falls as $1/r^2$ outside. (c) The divergence $\nabla \cdot \mathbf{g}$ against $r$: $-4\pi G\rho$ inside and zero outside.
:::

::: example ex:dvc-planet (The density of the Earth from its field)
Treat the Earth as a ball of uniform density with the mean radius $R = \const{R_E_mean}$ and the field $g = \const{g}$ at its surface. Find the divergence of the field below the surface, close to it, and the density that it gives. Compare with the mean density from $GM = \const{GM_E}$.

*Estimate.* From the surface to the centre, the field falls from $g$ to zero, so its derivatives are near $g/R$, about \qty{1.5e-6}{s^{-2}}. Three of them add to near \qty{5e-6}{s^{-2}}. The density of rock is about \qty{3000}{kg/m^3}, and the Earth has iron inside, so the answer should be a few thousand.

*Divergence.* By @eq:dvc-g-inside, $g = \tfrac43\pi G\rho\,R$ at the surface, so $c = g/R$ and
$$ \nabla \cdot \mathbf{g} = -\frac{3g}{R} = -\frac{3\,(\const{g})}{\const{R_E_mean}} = \qty{-4.619e-6}{s^{-2}} . $$
*Density.* By @eq:dvc-div-g, with $G = \const{G}$,
$$ \rho = -\frac{\nabla \cdot \mathbf{g}}{4\pi G} = \frac{3g}{4\pi G R} = \qty{5508}{kg/m^3} . $$
*Compare.* The mass is $M = GM/G$, and the mean density is $M/(\tfrac43\pi R^3) = 3\,GM/(4\pi G R^3) = \qty{5513}{kg/m^3}$. The two differ by 0.1 percent, because the field at the surface is not exactly $\const{g}$: it is $GM/R^2 = \qty{9.820}{m/s^2}$ for a ball that does not turn.

*Check.* The answer is about twice the density of surface rock, as you expect for a ball with an iron core. The real Earth is not uniform, and its density grows toward the centre. The divergence of its field is $-4\pi G$ times the density at each point, so its size is smaller than this in the crust and larger near the centre. The calculation gives the mean density, not the density of the rock under your feet.
:::

## The magnetic field of a wire

Move a compass round a long straight wire that carries the current $I$. If the current is strong, the needle turns with you and points along the circle that you walk. Outside the wire, the magnetic field goes round it in circles, with the size
$$ B = \frac{\mu_0 I}{2\pi r} , $$ {#eq:dvc-wire-outside}
where $r$ is the distance from the axis and $\mu_0 = \const{mu_0}$, the field of school physics (S15). The direction follows the rule of the right hand: with the thumb along the current, the fingers curl with the field. This is the vortex of @eq:dvc-vortex with $\Gamma = \mu_0 I$. So outside the wire the curl of $\mathbf{B}$ is zero, and the circulation round any loop that encloses the wire once is $\mu_0 I$.

Inside a wire of radius $a$, let the current be spread evenly over the cross-section, with the current density $J = I/(\pi a^2)$. Only the current inside the radius $r$ makes the field at $r$, as Chapter 8 shows. That current is $J\pi r^2$, and the field is
$$ B = \frac{\mu_0 J \pi r^2}{2\pi r} = \frac{\mu_0 J}{2}\,r . $$
This is a rigid rotation with $\Omega = \mu_0 J/2$, and by @ex:dvc-rigid its curl is $2\Omega$:
$$ \nabla \times \mathbf{B} = \mu_0 \mathbf{J} , $$ {#eq:dvc-curl-b}
along the wire, in the direction of the current. The field of a wire is the Rankine vortex of @fig:dvc-rankine, with the wire as its core. The curl of the magnetic field is zero where there is no current and $\mu_0$ times the current density where there is. This is the law of Ampère for fields that do not change in time. Chapter 8 links it to the circulation round a loop of any size.

::: example ex:dvc-wire (The field in and round a wire)
A copper wire of radius $a = \qty{1.0}{mm}$ carries $I = \qty{10}{A}$, spread evenly over its cross-section. Find the curl of the magnetic field inside the wire, and the field at its surface and at \qty{1.0}{cm} from the axis (@fig:dvc-wire).

*Estimate.* \qty{10}{A} through about \qty{3}{mm^2} is about \qty{3}{A/mm^2}, or \qty{3e6}{A/m^2}. The curl is $\mu_0$ times that, a few tesla per metre.

*Curl.* The current density is
$$ J = \frac{I}{\pi a^2} = \frac{\qty{10}{A}}{\pi(\qty{1.0e-3}{m})^2} = \qty{3.183e6}{A/m^2} , $$
and by @eq:dvc-curl-b
$$ |\nabla \times \mathbf{B}| = \mu_0 J = \qty{4.00}{T/m} $$
at every point inside the wire, along the current.

*Field.* At the surface, by @eq:dvc-wire-outside, $B = \mu_0 I/(2\pi a) = \qty{2.0}{mT}$, and at \qty{1.0}{cm} it is ten times smaller, \qty{0.20}{mT}, with zero curl.

*Check.* Inside, $B = \tfrac12\mu_0 J r$, which at $r = a$ is $\tfrac12(\qty{4.00}{T/m})(\qty{1.0e-3}{m}) = \qty{2.0}{mT}$: the two formulas agree at the surface. The field of the Earth is about \qty{50}{\mu T}, and the field at \qty{1.0}{cm} is four times as large. A compass there turns away from north.
:::

::: figure fig:dvc-wire {fig=f3-06-wire width=1}
The magnetic field of a wire with a current out of the page. (a) The field inside and outside the wire, in the plane at right angles to it, with a paddle wheel inside and outside. (b) The size $B$ of the field against the distance from the axis. (c) The curl of the field against the distance: $\mu_0 J$ inside the wire and zero outside.
:::

## The field of a magnet

Sprinkle iron filings round a small magnet, and they form curves from one end to the other. Do these curves start at the end of the magnet, as the flow starts at the jet? The divergence decides. A small magnet, or a small loop of current, has the field of a magnetic dipole. With its magnetic moment $\mathbf{m}$ along $z$, at the origin, the field at the point $\mathbf{r}$ is
$$ \mathbf{B} = \frac{\mu_0 m}{4\pi}\,\frac{3xz\,\hat{\mathbf{x}} + 3yz\,\hat{\mathbf{y}} + (3z^2 - r^2)\,\hat{\mathbf{z}}}{r^5} , $$ {#eq:dvc-dipole}
which holds at distances much larger than the magnet or the loop. On the axis, at $x = y = 0$, the field is $\mu_0 m/(2\pi z^3)$ along $z$, and it falls as the cube of the distance. A small magnet of neodymium with $m = \qty{0.50}{A.m^2}$ makes \qty{0.80}{mT} at \qty{5.0}{cm} on its axis, and \qty{0.10}{mT} at \qty{10}{cm}, twice the field of the Earth.

::: example ex:dvc-dipole (The divergence of the field of a magnet)
Show that the field of @eq:dvc-dipole has zero divergence everywhere away from the dipole. Then, for the magnet with $m = \qty{0.50}{A.m^2}$, find the three terms of the divergence at the point \qty{5.0}{cm} from it on its axis.

*Estimate.* The field lines of a magnet leave its north end and return to its south end. Outside, they neither start nor stop. So the divergence should be zero, and the three terms should cancel.

*Terms.* Write $k = \mu_0 m/4\pi$. With $\partial r/\partial x = x/r$ and the rule for $r^{-5}$,
$$ \frac{\partial B_x}{\partial x} = k\left(\frac{3z}{r^5} - \frac{15x^2 z}{r^7}\right) , \qquad \frac{\partial B_y}{\partial y} = k\left(\frac{3z}{r^5} - \frac{15y^2 z}{r^7}\right) . $$
For $B_z$, write $3z^2 - r^2 = 2z^2 - x^2 - y^2$, so that
$$ \frac{\partial B_z}{\partial z} = k\left(\frac{4z}{r^5} - \frac{5z(2z^2 - x^2 - y^2)}{r^7}\right) . $$
*Sum.* The three terms add to
$$ \nabla \cdot \mathbf{B} = k\,\frac{10z\,r^2 - 15x^2 z - 15y^2 z - 10z^3 + 5x^2 z + 5y^2 z}{r^7} = k\,\frac{10z\,(r^2 - x^2 - y^2 - z^2)}{r^7} = 0 . $$
*On the axis.* At $x = y = 0$, $z = \qty{0.050}{m}$, the terms are $\partial B_x/\partial x = \partial B_y/\partial y = 3k/z^4$ and $\partial B_z/\partial z = -6k/z^4$. With $k = \qty{5.000e-8}{T.m^3}$ and $z^4 = \qty{6.25e-6}{m^4}$, this gives $\partial B_x/\partial x = \partial B_y/\partial y = \qty{0.0240}{T/m}$ and $\partial B_z/\partial z = \qty{-0.0480}{T/m}$.

*Check.* On the axis $B_z = 2k/z^3$, and its derivative along $z$ is $-6k/z^4$, which is $-3B_z/z = -3(\qty{0.80}{mT})/(\qty{0.050}{m}) = \qty{-0.048}{T/m}$. Along the axis the field gets weaker, and the two sideways terms make up for it, because the lines spread out to the sides.
:::

The field of a magnet has no divergence at any point outside the magnet, and it has none inside either. A magnet acts as many small loops of current in its atoms, and the field of a loop of current has zero divergence everywhere, at the wire too. So the field lines of a bar magnet do not start at its north pole. They run through the magnet from its south end to its north end and close on themselves (@fig:dvc-dipole). For every magnetic field,
$$ \nabla \cdot \mathbf{B} = 0 . $$ {#eq:dvc-div-b}
No one has found a magnetic charge, a point where the lines of $\mathbf{B}$ start. The field of a bar magnet does have a curl, on the side of the magnet, where the currents of its atoms add up to a current that runs round it. Outside the magnet the curl is zero.

::: figure fig:dvc-dipole {fig=f3-06-dipole width=1}
(a) The field lines of a short bar magnet, outside and inside: they close on themselves through the magnet. (b) A small box at the north end of the magnet, half inside it: as many lines enter through the faces inside the magnet as leave through the faces outside.
:::

::: check chk:dvc-physics-fields
1. Find the divergence of the field of gravity inside a planet of uniform density \qty{3000}{kg/m^3}.
2. A wire of radius \qty{0.50}{mm} carries \qty{2.0}{A}. Find the curl of the magnetic field inside it.
3. On the axis of a magnet, the field falls from \qty{0.80}{mT} to \qty{0.10}{mT} between \qty{5.0}{cm} and \qty{10}{cm}. Does this mean that the field has a negative divergence there? Explain.
:::
