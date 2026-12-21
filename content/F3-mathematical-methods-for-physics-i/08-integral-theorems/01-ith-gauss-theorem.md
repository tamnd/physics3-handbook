---
title: The divergence theorem
---

Chapter 6 gave the divergence of a field as the flux out of a small box, per unit volume of the box. Here we turn the statement around. If each small box tells you its own flux, then a large region, cut into small boxes, tells you the flux out of its whole surface. Adding up the boxes is the whole idea of the divergence theorem. The rest of this section makes it exact and says when it holds.

## The flux out of a small box

Take a field $\mathbf{F}(x, y, z)$ and a small box with the sides $\Delta x$, $\Delta y$ and $\Delta z$ at the point $(x, y, z)$. The flux out through the face at $x + \Delta x$ is about $F_x(x + \Delta x, y, z)\,\Delta y\,\Delta z$, and the flux out through the face at $x$ is about $-F_x(x, y, z)\,\Delta y\,\Delta z$, since the outward normal there points along $-\hat{\mathbf{x}}$. The two faces together give $(\partial F_x/\partial x)\,\Delta x\,\Delta y\,\Delta z$. The other two pairs of faces give the same with $y$ and $z$, so the flux out of the box is
$$ \oint_\text{box} \mathbf{F}\cdot\hat{\mathbf{n}}\,\mathrm{d}A \approx \left( \frac{\partial F_x}{\partial x} + \frac{\partial F_y}{\partial y} + \frac{\partial F_z}{\partial z} \right) \Delta V = (\nabla\cdot\mathbf{F})\,\Delta V , $$ {#eq:ith-box-flux}
with $\Delta V = \Delta x\,\Delta y\,\Delta z$. The error is of a higher order in the size of the box: it falls faster than the volume when you shrink the box. This is the definition of the divergence of Chapter 6, read backward: the divergence is a density of flux, the flux per unit volume.

## Two boxes that share a face

Put two small boxes side by side, so that they share one face, as in @fig:ith-two-boxes. The flux out of the left box through the shared face is the flux of $\mathbf{F}$ along $+\hat{\mathbf{x}}$. For the right box, the outward normal of the same face points along $-\hat{\mathbf{x}}$, so its flux out through that face is the same number with the other sign. When you add the two boxes, the shared face drops out. What is left is the flux out through the ten outer faces, which is the flux out of the large box that the two make together.

::: figure fig:ith-two-boxes {fig=f3-08-two-boxes width=0.8}
Two boxes that share a face (shaded), in a field drawn as arrows. The outward normal of the shared face points along $+\hat{\mathbf{x}}$ for the left box and along $-\hat{\mathbf{x}}$ for the right box (accent). The flux through the shared face counts once with each sign, so the sum of the fluxes out of the two boxes is the flux out of the ten outer faces.
:::

The same holds for any number of boxes. Cut a region into a stack of small boxes. Each inner face belongs to two boxes, with opposite normals, and its flux cancels in the sum. Each outer face belongs to one box, and its flux stays. So the sum of the fluxes out of all the boxes is the flux out of the outer surface. By @eq:ith-box-flux, each box gives $(\nabla\cdot\mathbf{F})\,\Delta V$, and the sum of these over the boxes is a Riemann sum for a triple integral, the kind of sum that Chapter 4 turned into an integral. As the boxes shrink, the sum becomes the integral of the divergence over the region.

A region with a curved surface does not fit exactly into boxes. The boxes at the edge stick out or leave gaps, as the steps of a staircase do along a slope. @fig:ith-region-boxes shows a cut through a ball filled with boxes. As the boxes shrink, the staircase hugs the sphere. The flux out of the staircase tends to the flux out of the sphere. The reason is that the field is smooth and that each face of a step points along an axis. On a small patch of the sphere, the faces of the steps that point along $x$ add up to the area of the patch times $n_x$, and the same holds for $y$ and $z$. The area of the staircase does not tend to the area of the sphere, but these three sums do, and the flux needs only them. The proof of this step is the hard part of the theorem, and Math 3.0 gives it (math3:N2, Chapter 15).

::: figure fig:ith-region-boxes {fig=f3-08-region-boxes width=1}
A cut through a ball of radius 1 in the field $\mathbf{F} = (x + y^2,\ y,\ z)$, filled with cubes of the side 1/2, 1/4 and 1/8. The cubes with their centre inside the ball are shaded. The accent line is the outer surface of the staircase of cubes. Below each cut stand the sum of the fluxes out of the cubes and the flux out of the sphere, $4\pi = 12.57$. The sum of the cubes is the volume of the staircase times 3. The three sums, 12.00, 13.13 and 12.75, fall on either side of $4\pi$ and close in on it as the cubes shrink.
:::

@fig:ith-box-splitter lets you split a region yourself, in a plane, where the boxes are squares. Each time you halve the side of the squares, there are four times as many, and the flux through each inner edge cancels with its twin. The total does not change. In space each halving gives eight times as many boxes, and the inner faces cancel in the same way.

::: figure fig:ith-box-splitter {fig=f3-08-box-splitter width=0.8 interactive=box-splitter}
A square region in a plane field, cut into $1$, $4$, $16$ and $64$ squares; the moving version has a slider for the number of cuts. In the panels of 1, 4 and 16 squares, each square shows its own outward flux as a number, and each inner edge carries two arrows that point opposite ways, one for each square. The sum of the numbers in the squares stays equal to the flux out through the outer edge (accent) for each number of cuts.
:::

## The theorem

::: theorem thm:ith-divergence (The divergence theorem) {lean="none: the divergence and Stokes theorems on curved surfaces in R^3 are not in Mathlib at the pin"}
Let $V$ be a closed and bounded region of space whose boundary $S$ is made of one or more closed surfaces, smooth in pieces, with the outward unit normal $\hat{\mathbf{n}}$. Let $\mathbf{F}$ be a vector field whose components have continuous first partial derivatives on $V$ and on $S$. Then
$$ \oint_S \mathbf{F}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \int_V \nabla\cdot\mathbf{F}\,\mathrm{d}V . $$ {#eq:ith-divergence}
:::

The left side is the flux out of the closed surface, an integral over a surface of the kind that Chapter 7 computed. The small circle on the integral sign says that the surface is closed. The right side is a triple integral over the region inside, of the kind that Chapter 4 computed. The theorem says that the two numbers are equal. It is also called Gauss's theorem, or Ostrogradsky's theorem, after Mikhail Ostrogradsky, who proved it in general in 1826. Gauss had used special cases of it in 1813, and George Green used it in 1828 in his essay on electricity [@katz1979; @green1828].

Each word of the statement does some work. The region is bounded, so that the integrals are finite. The surface is closed, so that it has an inside and an outside, and the normal points out. "Smooth in pieces" lets in a cube or a can, whose surface is made of flat or curved faces that meet at edges. The integral over the surface is the sum of the integrals over the faces. And the field has continuous first derivatives at each point of $V$, so that the divergence is defined and finite everywhere inside. The last condition is the one that physics breaks most often, as the end of this section shows. E1 gives the same theorem for the electric field, with the argument of the two boxes, in @sec:gau-divergence. For a second view, with more pictures, read [@schey2005, Chapter II] or [@feynman1964, Chapter 3]; [@purcell2013, Chapter 2] gives the theorem in the language of the electric field.

## Checking the theorem on a cube

Here is the theorem at work on a cube, with the flux counted face by face in @fig:ith-cube-check and then as a volume integral.


::: figure fig:ith-cube-check {fig=f3-08-cube-check width=0.7}
The unit cube $0 \le x, y, z \le 1$ in the field $\mathbf{F} = x^2\,\hat{\mathbf{x}} + xy\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$. Each face carries its outward flux: 1 out of the face $x = 1$, 1/2 out of the face $y = 1$ and 1 out of the face $z = 1$. The flux is 0 out of the three faces through the origin (accent), where the normal component of $\mathbf{F}$ is zero.
:::

::: example ex:ith-cube (The flux out of a cube)
<!-- phb:allow U003 x, y and z are pure numbers in this field of mathematics, and F is not a force -->
Find the flux of the field $\mathbf{F} = x^2\,\hat{\mathbf{x}} + xy\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$ out of the unit cube $0 \le x, y, z \le 1$ in two ways: face by face, and with the divergence theorem.

*Estimate.* On the far faces each component of $\mathbf{F}$ is between 0 and 1, and each face has the area 1, so the flux out is a few units. On the three faces through the origin the field is small or along the face.

<!-- phb:allow U003 x, y and z are pure numbers in this field of mathematics, and F is not a force -->
*Face by face.* On the face $x = 1$ the normal is $\hat{\mathbf{x}}$ and $\mathbf{F}\cdot\hat{\mathbf{n}} = x^2 = 1$, so the flux is 1. On the face $x = 0$ the normal is $-\hat{\mathbf{x}}$ and $\mathbf{F}\cdot\hat{\mathbf{n}} = -x^2 = 0$. On the face $y = 1$ the normal is $\hat{\mathbf{y}}$ and $\mathbf{F}\cdot\hat{\mathbf{n}} = x$, so the flux is $\int_0^1\!\int_0^1 x\,\mathrm{d}x\,\mathrm{d}z = 1/2$. On the face $y = 0$, $F_y = x \cdot 0 = 0$. On the face $z = 1$, $\mathbf{F}\cdot\hat{\mathbf{n}} = z = 1$, so the flux is 1, and on the face $z = 0$ it is 0. The total is $1 + 1/2 + 1 = 5/2$.

<!-- phb:allow U003 x, y and z are pure numbers in this field of mathematics, and F is not a force -->
*Divergence.* $\nabla\cdot\mathbf{F} = 2x + x + 1 = 3x + 1$. Its integral over the cube is
<!-- phb:allow U003 x, y and z are pure numbers in this field of mathematics, and F is not a force -->
$$ \int_0^1\!\int_0^1\!\int_0^1 (3x + 1)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z = \frac{3}{2} + 1 = \frac{5}{2} . $$

*Check.* The two ways agree, as @eq:ith-divergence says. The divergence grows with $x$, so most of the flux leaves through the far faces, which is what the count by faces shows.
:::

The face by face count took six integrals, and the divergence took one. For a cube the saving is small. For a ball, a can or a shape whose surface is hard to describe, the triple integral is often much the easier side.

## A volume from a surface

The theorem also runs the other way. The position field $\mathbf{r} = x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$ has the divergence $1 + 1 + 1 = 3$ at each point. So for any closed surface,
$$ V = \frac{1}{3} \oint_S \mathbf{r}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:ith-volume}
The volume of a region is a sum over its surface. A 3D scanner gives a body as a closed net of small triangles, and a program finds its volume this way. It adds $\mathbf{r}\cdot\hat{\mathbf{n}}$ times the area over the triangles and divides by 3, with no grid of points inside the body. @fig:ith-can-flux shows the position field on the surface of a can.

::: figure fig:ith-can-flux {fig=f3-08-can-flux width=0.7}
A closed cylinder of the radius $a$ and the height $h$, standing on the plane $z = 0$ with its axis on the $z$ axis, and the position field $\mathbf{r}$ drawn at points of its surface. On the side, $\mathbf{r}\cdot\hat{\mathbf{n}} = a$; on the top (accent), $\mathbf{r}\cdot\hat{\mathbf{n}} = h$; on the bottom, $\mathbf{r}$ lies in the face and $\mathbf{r}\cdot\hat{\mathbf{n}} = 0$.
:::

::: example ex:ith-can-volume (The volume of a can from its surface)
A closed cylinder has the radius $a = \qty{0.033}{m}$ and the height $h = \qty{0.122}{m}$, the outside size of a drinks can. Find its volume from @eq:ith-volume, and compare with $\pi a^2 h$.

*Estimate.* The can is about \qty{7}{cm} wide and \qty{12}{cm} tall, so its volume is near $\qty{0.07}{m} \times \qty{0.07}{m} \times \qty{0.12}{m} \times 0.8 = \qty{4.7e-4}{m^3}$, about half a litre.

*Side.* Put the origin at the centre of the bottom, as in @fig:ith-can-flux. On the side, the outward normal points away from the axis and $\mathbf{r}\cdot\hat{\mathbf{n}} = a$. The side has the area $2\pi a h$, so its flux is
$$ a \times 2\pi a h = 2\pi a^2 h = \qty{8.348e-4}{m^3} . $$

*Top and bottom.* On the top, $\hat{\mathbf{n}} = \hat{\mathbf{z}}$ and $\mathbf{r}\cdot\hat{\mathbf{n}} = h$, so the flux is $h \times \pi a^2 = \qty{4.174e-4}{m^3}$. On the bottom, $z = 0$ and $\mathbf{r}$ lies in the face, so the flux is 0.

*Volume.* The total flux is $2\pi a^2 h + \pi a^2 h = 3\pi a^2 h = \qty{1.2522e-3}{m^3}$, and a third of it is \qty{4.174e-4}{m^3}, or \qty{417}{cm^3}.

*Check.* $\pi a^2 h = \qty{4.174e-4}{m^3}$, the same. A real can holds less, about \qty{355}{cm^3}, because its top and bottom are drawn in and its wall has a thickness. The units: $\mathbf{r}\cdot\hat{\mathbf{n}}$ is a length and $\mathrm{d}A$ an area, so the flux is a volume.
:::

## Where the theorem fails

The theorem asks for two things that a real problem can miss: a surface that is the whole boundary of the region, and a field that is smooth at each point inside. @fig:ith-theorem-limits shows one case of each.

The first case is a region with a hole inside, as a thick shell between two spheres, or a block of cheese with a bubble. Its boundary has two pieces: the outer surface and the surface of the cavity. On the surface of the cavity, the outward normal of the region points into the cavity, toward its centre. If you leave out this surface, the theorem gives a wrong answer. With it, the theorem holds as stated. For a field with zero divergence in the shell, the flux out of the outer sphere is equal to the flux into the region through the inner sphere.

::: figure fig:ith-theorem-limits {fig=f3-08-theorem-limits width=1}
Two cases at the edge of the theorem. (a) A shell between two spheres. Its boundary has two pieces, and on the inner sphere the outward normal of the region (accent) points toward the centre. (b) The field $\hat{\mathbf{r}}/r^2$ of a point source at the origin. Its divergence is zero at each point other than the origin, yet its flux out of each sphere about the origin is $4\pi$. At the origin the field is not defined, so the theorem does not apply to a region that holds the origin.
:::

The second case is the field of a point source,
$$ \mathbf{F} = \frac{\hat{\mathbf{r}}}{r^2} = \frac{\mathbf{r}}{r^3} . $$
Chapter 6 found that its divergence is zero at each point with $r \ne 0$. On the sphere of radius $R$ about the origin, $\mathbf{F}\cdot\hat{\mathbf{n}} = 1/R^2$ and the area is $4\pi R^2$, so the flux out is $4\pi$ for each $R$. If the theorem held, the flux would be the integral of zero, which is zero. It does not hold, because the field is not defined at the origin and its derivatives are not continuous there. All of the flux comes from one point.

Physics deals with this point in one of two ways. The first is to treat a point charge as the limit of a small ball of charge, whose field is smooth. Inside the ball the divergence is large and positive, and its integral over the ball is $4\pi$ for each size of the ball. This is the way of E1, in @sec:gau-divergence. The second is to keep the point and cut it out: take the region between a small sphere about the origin and the outer surface. In that region the field is smooth, the divergence is zero, and the theorem says that the flux out of the outer surface is equal to the flux out of the small sphere, $4\pi$. @sec:ith-gauss-law uses this second way to show that each closed surface about a charge has the same flux.

The theorem hides one more thing. It gives the total flux, not the flux through each face. In @ex:ith-cube, it gave $5/2$ but not the split $1 + 1/2 + 1$. To find the flux through one face, or through an open surface, you need the integral of Chapter 7.

::: check chk:ith-divergence
1. Find the flux of the field $\mathbf{F} = x^3\,\hat{\mathbf{x}} + y^3\,\hat{\mathbf{y}} + z^3\,\hat{\mathbf{z}}$ out of the sphere of radius $a$ about the origin. Use the divergence theorem, with the triple integral in spherical coordinates.
2. A field is constant, $\mathbf{F} = \mathbf{c}$. Show that its flux out of any closed surface is zero, and say what this means for the areas of the faces of a closed box when each is multiplied by its normal.
3. Find the flux of $\mathbf{F} = y\,\hat{\mathbf{x}} + z\,\hat{\mathbf{y}} + x\,\hat{\mathbf{z}}$ out of the cube $-1 \le x, y, z \le 1$, and explain the answer without integrals.
:::
