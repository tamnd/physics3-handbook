---
title: Principal axes
---

The inertia tensor is a symmetric table of real numbers, so it has three principal axes at right angles (@sec:eig-symmetric). F4 found them for a phone about its centre (@ex:tns-phone). What do the axes do for the motion? This section answers that, and it shows what the symmetry of a body tells you about them before any sum. It also asks how they change when the body turns about a point other than its centre of mass.

## The body in its own axes

In the principal axes the tensor is diagonal. Its three entries $I_1$, $I_2$ and $I_3$ are the **principal moments of inertia**, and we number them so that $I_1 \le I_2 \le I_3$. In these axes the energy and the angular momentum become

$$ K = \tfrac12\bigl(I_1\omega_1^2 + I_2\omega_2^2 + I_3\omega_3^2\bigr) , \qquad \mathbf{L} = (I_1\omega_1, I_2\omega_2, I_3\omega_3) . $$ {#eq:rgd-principal}

There are no cross terms, as for the normal coordinates of @sec:sml-normal-coordinates. Each part of $\mathbf{L}$ is the part of $\boldsymbol\omega$ times its own moment. So $\mathbf{L}$ lies along $\boldsymbol\omega$ only if $\boldsymbol\omega$ lies along a principal axis, or in a plane of two equal moments.

This settles which spins can last without help. Let a body turn about a fixed point with no torque, or fly freely, so that $\mathbf{L}$ stays the same. Suppose it spins at a steady rate about an axis fixed in the room. Then $\boldsymbol\omega$ is fixed, the body turns about it, and $\mathbf{L} = \mathsf{I}(t)\,\boldsymbol\omega$ by @eq:rgd-room. If $\boldsymbol\omega$ is not a principal axis, $\mathbf{L}$ sweeps round a cone as the body turns, as for the crooked disc. That needs a torque. So a free body can spin steadily only about a principal axis. Whether such a spin survives a small wobble is another question, and it has a surprising answer.

## A triangle rule

Can the three moments be any three positive numbers? They cannot. In the principal axes,

$$ I_1 + I_2 - I_3 = \sum m\,(x_2^2 + x_3^2) + \sum m\,(x_1^2 + x_3^2) - \sum m\,(x_1^2 + x_2^2) = 2\sum m\,x_3^2 \ge 0 , $$ {#eq:rgd-triangle}

and the same holds for any order of the three. Each moment is at most the sum of the other two, like the sides of a triangle. The rule becomes an equality only for a flat body with all its mass in the plane $x_3 = 0$. That is the perpendicular-axis theorem of M1 (@eq:perpendicular-axis).

A phone is nearly flat. Its moments give $I_1 + I_2 = \qty{3.852e-4}{kg m^2}$ against $I_3 = \qty{3.835e-4}{kg m^2}$. The small gap is $2\sum m\,x_3^2 = 2Mc^2/12$ for the thickness $c = \qty{7.8}{mm}$, which is \qty{1.7e-6}{kg m^2}. A table of three moments that breaks the rule cannot belong to any body, so the rule is a quick test of a result.

## What symmetry tells you

Often you can name the principal axes without a sum.

**A mirror plane.** Suppose a reflection in a plane through $O$ leaves the body the same. Then the line at right angles to that plane is a principal axis. Put $x_3$ along that line. Each bit of mass at $(x_1, x_2, x_3)$ has a partner at $(x_1, x_2, -x_3)$, so $I_{13} = -\sum m\,x_1x_3$ and $I_{23}$ are zero. The third column of $\mathsf{I}$ is then $(0, 0, I_{33})$, which means that $x_3$ is an eigenvector.

**An axis of turning.** Suppose a turn by $120^\circ$ or less about a line through $O$ leaves the body the same. A triangular prism, a square plate and a wheel are such bodies. Then that line is a principal axis, and the two other moments are equal. The cut of the ellipsoid of inertia across that axis is an ellipse, and the turn must carry it into itself. An ellipse that is not a circle goes into itself only by turns of $180^\circ$. So the cut is a circle, and every line across the axis is a principal axis with the same moment. Such a body is a symmetric top. A turn by $180^\circ$ is not enough: a brick has such turns about all three axes and three different moments.

**Several axes of turning.** A cube about its centre has axes of order four along all three edges. Each gives two equal moments, so all three are equal, and every line through the centre is a principal axis with the moment $Ma^2/6$. A cube spun about its body diagonal has the same moment as one spun about an edge. In its inertia it is a sphere, though it does not look like one.

## A point other than the centre

A body often turns about a point that is not its centre of mass: a hinge, a pivot, the corner by which you hold it. M1 moved the axis of a moment by the parallel-axis theorem (@eq:parallel-axis). The whole tensor moves in the same way.

::: derivation der:rgd-parallel (The parallel-axis rule for the tensor)
Let $\mathbf{d}$ be the place of the centre of mass seen from the point $O$. Write each bit of mass at $\mathbf{r} = \mathbf{d} + \mathbf{s}$, with $\mathbf{s}$ measured from the centre. Then $\sum m\,\mathbf{s} = \mathbf{0}$. Put $\mathbf{r}$ into the entries of @eq:rgd-energy:
$$ \sum m\,(r^2\delta_{ij} - x_ix_j) = \sum m\,\bigl[(d^2 + 2\mathbf{d}\cdot\mathbf{s} + s^2)\,\delta_{ij} - (d_i + s_i)(d_j + s_j)\bigr] . $$
Every term with one factor of $\mathbf{s}$ adds up to zero, because $\sum m\,\mathbf{s} = \mathbf{0}$. The terms with $\mathbf{s}$ twice give the tensor about the centre, and the terms with $\mathbf{d}$ twice give $M(d^2\delta_{ij} - d_id_j)$.
:::

The result is

$$ I^O_{ij} = I^\mathrm{cm}_{ij} + M\,(d^2\delta_{ij} - d_id_j) . $$ {#eq:rgd-parallel}

The added part is the tensor of a point mass $M$ at the centre of mass. On the diagonal it gives M1's rule, $Md^2$ minus the square of the part of $\mathbf{d}$ along the axis. Off the diagonal it adds products of inertia, $-Md_id_j$, so the principal axes about $O$ need not be parallel to those about the centre. They are parallel only if $\mathbf{d}$ lies along one of the principal axes about the centre. A phone held by a corner shows the turn of the axes (@fig:rgd-axes).

::: figure fig:rgd-axes {fig=m3-07-axes width=0.8}
The face of the phone, with its principal axes about the corner $O$. The axis of least moment is $21.8^\circ$ from the long edge, close to the diagonal of the face, which is $25.9^\circ$ from it (dashed). The second axis lies in the face at right angles to the first, and the third is across the screen. The ellipse is the cut of the ellipsoid of inertia about $O$.
:::

::: example ex:rgd-phone-corner (A phone held by a corner)
*Problem.* Treat the phone of F4 as a uniform box of $M = \qty{171}{g}$ with the sides $a = \qty{147.6}{mm}$, $b = \qty{71.6}{mm}$ and $c = \qty{7.8}{mm}$. About its centre it has $I_1 = \qty{7.39e-5}{kg m^2}$, $I_2 = \qty{3.11e-4}{kg m^2}$ and $I_3 = \qty{3.84e-4}{kg m^2}$. Ignore the thickness when you place the point, and find the principal axes and moments about a corner of the face.

*Estimate.* About the corner, most of the mass lies close to the diagonal of the face. So the axis of least moment should lie near that diagonal. Its moment should be small, close to the moment about the diagonal through the centre.

*Solution.* Put $x_1$ along the long edge, $x_2$ along the short edge and $x_3$ across the screen, with the origin at the corner. The centre of mass is at $\mathbf{d} = (a/2, b/2, 0) = (73.8, 35.8, 0)\,\unit{mm}$. By @eq:rgd-parallel, with $Md_1^2 = \qty{9.31e-4}{kg m^2}$ and $Md_2^2 = \qty{2.19e-4}{kg m^2}$,
$$ I^O_{11} = I_1 + Md_2^2 = \qty{2.93e-4}{kg m^2} , \qquad I^O_{22} = I_2 + Md_1^2 = \qty{1.243e-3}{kg m^2} , $$
$$ I^O_{12} = -Md_1d_2 = \qty{-4.52e-4}{kg m^2} , \qquad I^O_{33} = I_3 + M(d_1^2 + d_2^2) = \qty{1.534e-3}{kg m^2} . $$
The entries $I^O_{13}$ and $I^O_{23}$ are zero, because $d_3 = 0$. So $x_3$ is a principal axis with the moment \qty{1.534e-3}{kg m^2}, and the other two lie in the face. Their moments are the eigenvalues of the block with rows $(2.931, -4.518)$ and $(-4.518, 12.427)$, in units of \qty{1e-4}{kg m^2}. The mean of the diagonal is 7.679 and the half difference is 4.748. So
$$ I^O = 7.679 \mp \sqrt{4.748^2 + 4.518^2} = 7.679 \mp 6.554 , $$
that is \qty{1.125e-4}{kg m^2} and \qty{1.423e-3}{kg m^2}. The axis of the smaller moment obeys $(2.931 - 1.125)\,n_1 = 4.518\,n_2$, so $n_2/n_1 = 0.400$, which is $21.8^\circ$ from the long edge.

*Check.* The phone is almost flat. So by @eq:rgd-triangle the two moments in the face should add to the third: $1.125 + 14.233 = 15.358$ against $15.34$, in units of \qty{1e-4}{kg m^2}. The small moment is close to the moment \qty{1.19e-4}{kg m^2} about the diagonal through the centre, as estimated. The trace grows by $2Md^2 = \qty{2.30e-3}{kg m^2}$, as @eq:rgd-parallel says.
:::

The axis of least moment misses the diagonal by $4^\circ$. Seen from the corner, the part of the phone beyond the diagonal is not a copy of the part in front of it. So the diagonal is not a mirror line. Hold the corner in a ball joint and let nothing else act. The phone can then spin steadily only about one of these three axes. To spin it about the diagonal, the joint must supply a torque.

::: check chk:rgd-principal-axes
1. Can a body have the principal moments 1, 2 and 4, in any units? What about 2, 3 and 5?
2. Name the principal axes of a uniform rectangular plate about its centre, using only its mirror planes.
3. A uniform rod of mass $m$ and length $l$ turns about one end. Use @eq:rgd-parallel to find its tensor about that end, with $x_1$ along the rod.
4. Why are the principal axes of a cube about a corner not parallel to its edges?
:::
