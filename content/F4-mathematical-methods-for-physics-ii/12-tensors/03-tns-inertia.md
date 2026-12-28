---
title: The inertia tensor
---

A car wheel can shake the steering at speed even when its centre of mass sits exactly on the axle. The tyre fitter spins it on a machine and clips small weights to both rims, one on the inside and one on the outside, not just one. The second weight is there because a body that turns about an axis can have its angular momentum pointing off that axis. The bearings must then turn the angular momentum round with the wheel, and the push they need comes back at the speed of the wheel. This section finds the table that links the angular momentum to the spin, shows when the two point the same way, and gives the moment of inertia about any axis.

## Angular momentum from the spin

Let a rigid body turn with the angular velocity $\boldsymbol{\omega}$ about a fixed point, the origin. A bit of mass $m$ at $\mathbf{r}$ moves with $\mathbf{v} = \boldsymbol{\omega}\times\mathbf{r}$, and the body has the angular momentum $\mathbf{L} = \sum m\,\mathbf{r}\times(\boldsymbol{\omega}\times\mathbf{r})$, summed over its bits. In indices, with @eq:tns-cross and @eq:tns-eps-delta,
$$ L_i = \sum m\,\varepsilon_{kij}\,\varepsilon_{klm}\,x_j\,\omega_l\,x_m = \sum m\,(\delta_{il}\delta_{jm} - \delta_{im}\delta_{jl})\,x_jx_m\,\omega_l = \sum m\,(r^2\omega_i - x_ix_l\,\omega_l) . $$
Every term is a fixed number of the body times a component of $\boldsymbol{\omega}$, so
$$ L_i = I_{ij}\,\omega_j , \qquad I_{ij} = \sum m\,(r^2\,\delta_{ij} - x_ix_j) . $$ {#eq:tns-inertia}
For a body with smoothly spread mass the sum becomes an integral over $\mathrm{d}m$. The diagonal entries, such as $I_{11} = \sum m\,(x_2^2 + x_3^2)$, are the moments of inertia about the three axes. The others, such as $I_{12} = -\sum m\,x_1x_2$, are the products of inertia with a minus sign. The table is symmetric, $I_{ij} = I_{ji}$. It links two vectors in a law that holds in every set of axes, so by @sec:tns-rotations it is a tensor: the inertia tensor $\mathsf{I}$. In F3, Chapter 11, it appeared as a 2 by 2 matrix for a flat plate. Here it has all nine entries.

## Angular momentum off the axis

Take a dumbbell, two balls of \qty{0.50}{kg} at the ends of a light rod \qty{0.40}{m} long, fixed at its centre to an axle at $30^\circ$ to the rod. The axle turns at $\omega = \qty{10}{rad/s}$ (@fig:tns-dumbbell). Put $x_3$ along the axle and the rod, at this moment, in the $x_1x_3$ plane. The balls sit at $\pm\mathbf{r}$ with $\mathbf{r} = \qty{0.20}{m}\times(\sin 30^\circ, 0, \cos 30^\circ) = (0.100, 0, 0.173)$ in metres. By @eq:tns-inertia, with $r^2 = \qty{0.040}{m^2}$ and both balls,
$$ \mathsf{I} = 2\times\qty{0.50}{kg}\times\begin{pmatrix} 0.040 - 0.010 & 0 & -0.0173 \\ 0 & 0.040 & 0 \\ -0.0173 & 0 & 0.040 - 0.030 \end{pmatrix}\unit{m^2} = \begin{pmatrix} 0.0300 & 0 & -0.0173 \\ 0 & 0.0400 & 0 \\ -0.0173 & 0 & 0.0100 \end{pmatrix}\unit{kg m^2} . $$
With $\boldsymbol{\omega} = (0, 0, 10)$ in radians per second, $\mathbf{L} = \mathsf{I}\boldsymbol{\omega} = (-0.173, 0, 0.100)$ in \unit{kg m^2/s}. It has the size $\qty{0.200}{kg m^2/s}$ and points $60^\circ$ from the axle, at right angles to the rod. As the rod turns, $\mathbf{L}$ turns with it round the axle, and its part across the axle, \qty{0.173}{kg m^2/s}, changes direction at the rate $\omega$. That takes the torque $\omega\times\qty{0.173}{kg m^2/s} = \qty{1.73}{N m}$, which the bearings must give. With bearings \qty{30}{cm} apart, each pushes sideways with \qty{5.8}{N}, a push that turns round once a turn. That is the shake of an unbalanced wheel. The angular momentum points along the spin only for special axes.

::: figure fig:tns-dumbbell {fig=f4-12-dumbbell width=0.8}
A dumbbell of two balls of \qty{0.50}{kg}, \qty{0.40}{m} long, fixed at $30^\circ$ to an axle that turns at \qty{10}{rad/s}. The angular momentum $\mathbf{L}$, of \qty{0.200}{kg m^2/s}, is at right angles to the rod and $60^\circ$ from the spin $\boldsymbol{\omega}$. As the dumbbell turns, $\mathbf{L}$ sweeps round a cone about the axle (dotted), and the bearings must push with the forces $\mathbf{F}$ to turn it.
:::

## Principal axes

The angular momentum lies along the spin when $\mathsf{I}\boldsymbol{\omega} = \lambda\boldsymbol{\omega}$ for a number $\lambda$. That is the problem of eigenvalues of F3, Chapter 11. A symmetric table has three real eigenvalues and three eigenvectors at right angles (math3:A1). Three perpendicular directions in which a symmetric tensor acts as a plain number are the **principal axes of a tensor**. For the inertia tensor they are the principal axes of inertia, and the eigenvalues $I_1$, $I_2$, $I_3$ are the principal moments. In axes along them the table is diagonal:
$$ \mathsf{I} = \begin{pmatrix} I_1 & 0 & 0 \\ 0 & I_2 & 0 \\ 0 & 0 & I_3 \end{pmatrix} , \qquad \mathbf{L} = (I_1\omega_1, I_2\omega_2, I_3\omega_3) . $$ {#eq:tns-principal}
A spin along one principal axis gives $\mathbf{L}$ along it. A spin between two axes with different moments gives $\mathbf{L}$ tipped toward the axis with the larger moment (@fig:tns-spin).

A symmetry of the body shows where the principal axes lie. Take a uniform box with its edges along the axes and its centre at the origin. For each bit at $(x_1, x_2, x_3)$ there is one at $(-x_1, x_2, x_3)$, so $\sum m\,x_1x_2 = 0$, and so for every product. The table is diagonal in the axes of the edges, and they are the principal axes. With the edges $a$, $b$, $c$ along $x_1$, $x_2$, $x_3$, the integral of $x_2^2$ over the box is $mb^2/12$, so
$$ I_1 = \frac{m(b^2 + c^2)}{12} , \qquad I_2 = \frac{m(a^2 + c^2)}{12} , \qquad I_3 = \frac{m(a^2 + b^2)}{12} . $$ {#eq:tns-box}
For the dumbbell, one principal axis is the rod, with $I = 0$, and the other two are any two directions at right angles to it, with $I = \qty{0.040}{kg m^2}$. The axle at $30^\circ$ is none of them. To balance a wheel, the fitter adds masses until the axle is a principal axis through the centre of mass.

::: figure fig:tns-spin {fig=f4-12-spin width=1 interactive=tns-spin}
The phone of @fig:tns-opening spun about axes in the plane of its face, with $\omega = \qty{10}{rad/s}$. (a) The spin along the long edge, a principal axis: $\mathbf{L}$ lies along $\boldsymbol{\omega}$. (b) The spin along the diagonal of the face, $25.9^\circ$ from the long edge: $\mathbf{L}$ points $63.9^\circ$ from the long edge, $38.0^\circ$ off the spin, tipped toward the short edge, which has the larger moment. In the moving figure, turn $\boldsymbol{\omega}$ in the face: $\mathbf{L}$ lines up with it only along the two edges.
:::

## The moment about any axis

On two threads the phone twists about one upright axis, the unit vector $\hat{\mathbf{n}}$. Its moment of inertia about that axis is the sum of each mass times the square of its distance from the axis, $\sum m\,(r^2 - (\hat{\mathbf{n}}\cdot\mathbf{r})^2)$. With $r^2 = r^2\,n_in_i$ that is
$$ I_{\hat{n}} = \sum m\,(r^2\,n_in_j\,\delta_{ij} - n_ix_i\,x_jn_j) = n_i\,I_{ij}\,n_j = \hat{\mathbf{n}}\cdot\mathsf{I}\,\hat{\mathbf{n}} . $$ {#eq:tns-moment-axis}
In the principal axes it reads $I_{\hat{n}} = I_1n_1^2 + I_2n_2^2 + I_3n_3^2$. This is the moment about the axis $x'_1$ of any set of turned axes, $I'_{11}$ in @eq:tns-tensor-rule, since the first row of $\mathsf{R}$ is $\hat{\mathbf{n}}$. The moment about a tilted axis is a weighted average of the principal moments, weighted by the squares of the cosines, not by the angles.

The rule has a picture. Along each direction $\hat{\mathbf{n}}$ from the centre, mark the point at the distance $1/\sqrt{I_{\hat{n}}}$. The points lie on the surface $x_iI_{ij}x_j = 1$, an ellipsoid with its axes along the principal axes, the ellipsoid of inertia (@fig:tns-ellipse). It is longest along the axis with the smallest moment. For the phone, a thin plate, the cut of the ellipsoid through the face has its axes in the ratio $\sqrt{I_2/I_1} = 2.05$, almost the ratio $2.06$ of the sides of the phone.

::: figure fig:tns-ellipse {fig=f4-12-ellipse width=0.8}
The ellipse of inertia of the phone in the plane of its face, the cut of the ellipsoid $x_iI_{ij}x_j = 1$, drawn over the outline of the phone. Along each axis through the centre its radius is $1/\sqrt{I_{\hat{n}}}$: longest along the long edge, where the moment is smallest, and $2.05$ times shorter along the short edge. Along the diagonal of the face the radius is $1/\sqrt{\qty{1.19e-4}{kg m^2}}$, so it gives the moment of @ex:tns-phone.
:::

::: example ex:tns-phone (The inertia of a phone)
Treat the phone of @fig:tns-opening as a uniform box of \qty{171}{g}, \qty{147.6}{mm} by \qty{71.6}{mm} by \qty{7.8}{mm}. Find its inertia tensor about its centre, its moment about the diagonal of its face, and its period on two threads \qty{6.0}{cm} apart and \qty{50}{cm} long about that diagonal.

*Estimate.* The diagonal is $26^\circ$ from the long edge, and $\cos^2 26^\circ$ is about $0.8$. So the moment about the diagonal is about $0.8$ of the small moment and $0.2$ of the large one, well below the average of the two.

*Solution.* With $a$, $b$, $c$ along $x_1$, $x_2$, $x_3$, @eq:tns-box gives
$$ I_1 = \frac{\qty{0.171}{kg}\times(0.0716^2 + 0.0078^2)\,\unit{m^2}}{12} = \qty{7.39e-5}{kg m^2} , \qquad I_2 = \qty{3.11e-4}{kg m^2} , \qquad I_3 = \qty{3.84e-4}{kg m^2} , $$
and zeros off the diagonal. The diagonal of the face is $\hat{\mathbf{n}} = (a, b, 0)/\sqrt{a^2 + b^2} = (0.900, 0.436, 0)$, $25.9^\circ$ from the long edge, with $n_1^2 = 0.810$ and $n_2^2 = 0.190$. By @eq:tns-moment-axis
$$ I_{\hat{n}} = 0.810\times\qty{7.39e-5}{kg m^2} + 0.190\times\qty{3.11e-4}{kg m^2} = \qty{1.19e-4}{kg m^2} . $$
On the threads the period is
$$ T = \frac{4\pi}{d}\sqrt{\frac{I_{\hat{n}}\,\ell}{mg}} = \frac{4\pi}{\qty{0.060}{m}}\sqrt{\frac{\qty{1.19e-4}{kg m^2}\times\qty{0.50}{m}}{\qty{0.171}{kg}\times\qty{9.81}{m/s^2}}} = \qty{1.25}{s} , $$
the period of the opening.

*Check.* Turn the axes in the face by $25.9^\circ$, so that $x'_1$ runs along the diagonal. By @eq:tns-tensor-rule the table there has $I'_{11} = \qty{1.19e-4}{kg m^2}$, $I'_{22} = \qty{2.66e-4}{kg m^2}$ and $I'_{12} = \qty{9.32e-5}{kg m^2}$, with $I'_{33}$ unchanged. The first entry is the moment found above. The trace of the face block, $\qty{3.85e-4}{kg m^2}$, is the same as $I_1 + I_2$. The diagonal from one corner to the opposite corner tilts out of the face by only $2.7^\circ$, and its moment, \qty{1.20e-4}{kg m^2}, is almost the same. The periods go as $\sqrt{I}$, and the units of $\sqrt{\unit{kg m^2}\,\unit{m}/(\unit{kg}\,\unit{m/s^2})}/\unit{m}$ are seconds.
:::

::: check chk:tns-inertia
1. Show from @eq:tns-inertia that the trace of $\mathsf{I}$ is $2\sum m\,r^2$, and so is the same in all axes.
2. In @fig:tns-spin, $\boldsymbol{\omega}$ is at $45^\circ$ between the long and the short edge of the phone. Is $\mathbf{L}$ nearer the long edge or the short one?
3. A thin rod lies along $x_1$. Which entries of its inertia tensor about its centre are zero?
:::
