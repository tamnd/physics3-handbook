---
title: Curved and closed surfaces
---

Put a small lamp inside a round paper shade, and then inside a square one. The light spreads differently over the paper, yet the same light goes through both. Moving the lamp away from the centre changes nothing in the total either. In this section we find the same result for the field of a point charge. First we need the patches of a curved surface, where the normal turns from point to point.

## Patches of a cylinder and a sphere

On the side of a cylinder of radius $s$ about the $z$ axis, the coordinates $\varphi$ and $z$ tell you where you are. The patch between $\varphi$ and $\varphi + \mathrm{d}\varphi$ and between $z$ and $z + \mathrm{d}z$ has the sides $s\,\mathrm{d}\varphi$ and $\mathrm{d}z$, as in @eq:mul-cylindrical-element. Its outward normal is $\hat{\mathbf{s}}$, the unit vector away from the axis. So
$$ \mathrm{d}\mathbf{A} = \hat{\mathbf{s}}\,s\,\mathrm{d}\varphi\,\mathrm{d}z . $$ {#eq:lsi-cylinder-area}
On a sphere of radius $r$, the patch between $\theta$ and $\theta + \mathrm{d}\theta$ and between $\varphi$ and $\varphi + \mathrm{d}\varphi$ has the sides $r\,\mathrm{d}\theta$ and $r\sin\theta\,\mathrm{d}\varphi$, as in @eq:mul-spherical-element, and the outward normal $\hat{\mathbf{r}}$:
$$ \mathrm{d}\mathbf{A} = \hat{\mathbf{r}}\,r^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi . $$ {#eq:lsi-sphere-area}
@fig:lsi-area-elements shows the two patches.

::: figure fig:lsi-area-elements {fig=f3-07-area-elements width=1}
Area elements of curved surfaces. (a) The side of a cylinder: the patch has the sides $s\,\mathrm{d}\varphi$ and $\mathrm{d}z$ and the outward normal $\hat{\mathbf{s}}$. (b) A sphere: the patch has the sides $r\,\mathrm{d}\theta$ and $r\sin\theta\,\mathrm{d}\varphi$ and the outward normal $\hat{\mathbf{r}}$.
:::

Often the field points along the normal and has the same size on the whole surface. Then you need no integral: the flux is the size times the area. You know both areas. The side of a cylinder of height $h$ has the area $\int_0^h \int_0^{2\pi} s\,\mathrm{d}\varphi\,\mathrm{d}z = 2\pi s h$, and a sphere has the area
$$ \int_0^{2\pi} \int_0^{\pi} r^2 \sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi = r^2 \times 2 \times 2\pi = 4\pi r^2 . $$

## The flux of a point charge

A point charge $q$ at the origin has the electric field
$$ \mathbf{E} = \frac{q}{4\pi\varepsilon_0 r^2}\,\hat{\mathbf{r}} , $$ {#eq:lsi-point-field}
with $\varepsilon_0 = \const{epsilon_0}$. Put a sphere of radius $r$ round the charge. The field points along $\hat{\mathbf{r}}$, and with @eq:lsi-sphere-area,
$$ \mathbf{E} \cdot \mathrm{d}\mathbf{A} = \frac{q}{4\pi\varepsilon_0 r^2}\,r^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi = \frac{q}{4\pi\varepsilon_0}\,\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi . $$
The radius drops out, and the integral over the sphere is
$$ \oint_S \mathbf{E} \cdot \mathrm{d}\mathbf{A} = \frac{q}{4\pi\varepsilon_0} \times 4\pi = \frac{q}{\varepsilon_0} . $$ {#eq:lsi-sphere-flux}
The circle on the integral sign marks a closed surface. A larger sphere has a weaker field, falling as $1/r^2$, and a larger area, growing as $r^2$. So every sphere gets the same flux.

A closed surface of any other shape round the charge gets this flux too. Take a narrow cone of directions from the charge. It cuts a patch out of the surface. A patch that is farther away or tilted is larger, but the flux through it is the same as through a sphere in the same cone. If the charge is outside, each cone that meets the surface comes out as often as it goes in, and the parts cancel. @fig:lsi-closed-surfaces shows both cases, and the total flux when a charge moves through a cube. The result is the law of Gauss,
$$ \oint_S \mathbf{E} \cdot \mathrm{d}\mathbf{A} = \frac{Q}{\varepsilon_0} , $$ {#eq:lsi-gauss}
with $Q$ the total charge inside the closed surface $S$. Chapter 8 gives its proof with the divergence theorem, and E1 uses it to find fields.

::: figure fig:lsi-closed-surfaces {fig=f3-07-closed-surfaces width=1 interactive=closed-surfaces}
The flux of a point charge through closed surfaces. (a) A cut through a sphere with the charge inside, off the centre: each field line crosses the sphere once, going out. (b) A cut through a cube with the charge outside: the lines that meet the cube go in on one side and out on the other. (c) The total flux through a cube, over $q/\varepsilon_0$, as the charge moves along a line through it: 1 inside and 0 outside. On a face it is $1/2$.
:::

::: example ex:lsi-charge-sphere (A charge in a box)
A charge of \qty{1.0}{nC} sits at the centre of a sphere and, in a second case, at the centre of a cube. Find the flux through the sphere, through one half of the sphere, and through one face of the cube.

*Estimate.* $1/\varepsilon_0$ is about $\qty{1.1e11}{N m^2/C^2}$, so the total flux is about \qty{110}{N m^2/C}.

*Sphere.* By @eq:lsi-sphere-flux, $\Phi = q/\varepsilon_0 = \qty{1.0e-9}{C}/\const{epsilon_0} = \qty{112.9}{N m^2/C}$.

*Half and face.* The field is the same in each direction, so each half of the sphere gets half the flux, \qty{56.5}{N m^2/C}. Seen from the centre, the six faces of the cube are alike. The total is $q/\varepsilon_0$ by @eq:lsi-gauss, so each face gets $\qty{112.9}{N m^2/C}/6 = \qty{18.8}{N m^2/C}$.

*Check.* The two halves of the sphere add up to the whole, and so do the six faces of the cube.
:::

## Rain on a tilted umbrella

Walk in the rain, and you tilt your umbrella forward without thinking. The flux tells you by how much. Let rain fall at the speed $u$, and let each cubic metre of air hold water of the volume $c$. The water moves with the velocity $-u\,\hat{\mathbf{z}}$, and $cu$ is the volume that reaches each square metre of level ground per second. This is the rate of the rain: at \qty{10}{mm/h}, each square metre gets \qty{10}{L} each hour.

You walk with the velocity $v\,\hat{\mathbf{x}}$. In your frame the rain moves with the velocity $-v\,\hat{\mathbf{x}} - u\,\hat{\mathbf{z}}$, so it comes at you from the front, at the angle $\arctan(v/u)$ from the vertical. An umbrella of area $A$ tilted forward by the angle $\alpha$ has the normal $\hat{\mathbf{n}} = \sin\alpha\,\hat{\mathbf{x}} + \cos\alpha\,\hat{\mathbf{z}}$. The water that it catches each second is the flux through it, as in @fig:lsi-umbrella,
$$ \Phi = c\,(v\sin\alpha + u\cos\alpha)\,A . $$ {#eq:lsi-umbrella}

::: figure fig:lsi-umbrella {fig=f3-07-umbrella width=1}
Rain through a tilted umbrella. (a) In the frame of a walker the rain comes from the front. The umbrella is tilted forward by $\alpha$, with its normal $\hat{\mathbf{n}}$. (b) The water that the umbrella catches, in litres per hour, against $\alpha$, for rain of \qty{10}{mm/h} that falls at \qty{6.0}{m/s}, a walk at \qty{2.0}{m/s} and an umbrella of \qty{0.785}{m^2}. The largest value, \qty{8.28}{L/h}, is at $\alpha = 18.4^\circ$.
:::

::: example ex:lsi-umbrella (How to hold an umbrella)
Rain of \qty{10}{mm/h} falls at $u = \qty{6.0}{m/s}$. You walk at $v = \qty{2.0}{m/s}$ with an umbrella of radius \qty{0.50}{m}. Find the water that the umbrella catches when you hold it level, and the tilt at which it catches the most.

*Estimate.* Level, the umbrella catches the rain that falls on its area, about \qty{0.8}{m^2} times \qty{10}{mm/h}, near \qty{8}{L/h}. Tilted the right way, it catches a little more.

*Level.* With $\alpha = 0$, $\Phi = cuA$. The rate $cu$ is $\qty{10}{mm/h}$, and $A = \pi (\qty{0.50}{m})^2 = \qty{0.785}{m^2}$, so $\Phi = \qty{7.85}{L/h}$.

*Best tilt.* @eq:lsi-umbrella is $c A$ times the dot product of $\hat{\mathbf{n}}$ with $v\,\hat{\mathbf{x}} + u\,\hat{\mathbf{z}}$, the reverse of the rain in your frame. It is largest when $\hat{\mathbf{n}}$ points along that vector, with $\tan\alpha = v/u = 1/3$, so $\alpha = 18.4^\circ$. Then
$$ \Phi = c\,\sqrt{u^2 + v^2}\,A = \qty{7.854}{L/h} \times \frac{\sqrt{40}}{6} = \qty{8.28}{L/h} . $$

*Check.* The best tilt is the angle of the rain, $\arctan(v/u)$, so the umbrella then faces the rain that you see. Its whole area works as a shield. Water that the umbrella catches does not reach you, so the tilt that catches the most keeps you driest.
:::

::: check chk:lsi-curved
1. Find the flux of $\mathbf{E} = (\qty{50}{N/C})\,\hat{\mathbf{s}}$ through the side of a cylinder of radius \qty{0.10}{m} and height \qty{0.30}{m} about the $z$ axis.
2. A closed surface holds the charges \qty{3.0}{nC} and \qty{-1.0}{nC}. Find the flux of $\mathbf{E}$ through it.
3. A charge sits outside a closed box. Why can the flux through one face be large while the total is zero?
:::
