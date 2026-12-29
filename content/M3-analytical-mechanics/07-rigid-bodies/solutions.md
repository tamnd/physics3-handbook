---
title: Solutions
---

## Check yourself

::: answer chk:rgd-ready
1. $\boldsymbol\omega\times\mathbf{r} = (-3, 6, 0)$. The part $5$ along $\boldsymbol\omega$ does not count.
2. $ml^2/12$ about the centre, and $ml^2/12 + m(l/2)^2 = ml^2/3$ about one end.
3. The moments about two diameters at right angles add to $\tfrac12MR^2$, and they are equal, so each is $\tfrac14MR^2$.
4. The eigenvalues are 6 and 1, with the eigenvectors $(2, 1)$ and $(1, -2)$. Their dot product is $2 - 2 = 0$.
5. $\tfrac12Mv^2 + \tfrac12\bigl(\tfrac12MR^2\bigr)(v/R)^2 = \tfrac34Mv^2$.
:::

::: answer chk:rgd-angular-velocity
1. $\boldsymbol\omega\times\mathbf{r} = (0, 1, 0)\,\unit{m/s}$. The part of $\mathbf{r}$ along $\boldsymbol\omega$ gives a cross product of zero, so the height of the point does not count.
2. From the contact point, the point is at $(r, 0, r)$. So $\boldsymbol\omega\times(r, 0, r) = (15, 0.09, -15)\,\unit{m/s}$: forward at the speed of the car, down at the same speed, and a little toward the centre of the bend.
3. Stand the book upright with its cover toward you and its spine on the left. Turn it about the vertical axis and then about the axis toward you. The spine then faces you or faces away, by the senses of the turns. In the other order the spine ends at the top or the bottom.
:::

::: answer chk:rgd-inertia-tensor
1. The diagonal entries are $\sum m\,(r^2 - x_i^2)$. Their sum is $\sum m\,(3r^2 - r^2) = 2\sum m\,r^2$.
2. All points have $x_2 = x_3 = 0$. So $I_{11} = 0$ and every product of inertia is zero. Only $I_{22} = I_{33} = ml^2/12$ remain.
3. Smaller. For the cylinder $I_3 = \tfrac12MR^2$ and $I_1 = \tfrac14MR^2 + M(2R)^2/12 = \tfrac{7}{12}MR^2$, so $\lvert I_3 - I_1\rvert = MR^2/12$ against $MR^2/4$ for the disc. The torque is a third as large, and $\mathbf{L}$ leans to the other side of the shaft.
:::

::: answer chk:rgd-principal-axes
1. No, since $1 + 2 < 4$. Yes, since $2 + 3 = 5$, but only for a flat body.
2. A rectangular plate has three mirror planes: its own plane and the two planes at right angles to it through the middles of the edges. Their normals, along the two edges and across the plate, are the principal axes.
3. With $\mathbf{d} = (l/2, 0, 0)$, the tensor is $\mathrm{diag}(0, ml^2/12, ml^2/12) + m\,\mathrm{diag}(0, l^2/4, l^2/4) = \mathrm{diag}(0, ml^2/3, ml^2/3)$, with no products of inertia.
4. The centre of mass lies along the body diagonal from the corner, not along an edge. The term $-Md_id_j$ adds the same product $-Ma^2/4$ to every entry off the diagonal, so the edges are no longer eigenvectors. The body diagonal is one principal axis.
:::

::: answer chk:rgd-kinetic-energy
1. $\tfrac12Mv^2 + \tfrac12\bigl(\tfrac25MR^2\bigr)(v/R)^2 = \tfrac{7}{10}Mv^2$.
2. From $L^2/2I_3 = \qty{6}{J}$ to $L^2/2I_1 = \qty{18}{J}$.
3. About the axis through the pages, where the energy for this $L$ is least, at $L/I_3 = \qty{3.5}{rad/s}$.
4. The distance is $2K/L$, and a free body keeps both $K$ and $L$.
:::

## Exercises

::: answer exr:rgd-two-turns
(b) $\mathsf{R}_x\mathsf{R}_z$ sends $(1, 0, 0)$ to $(0, 0, 1)$, and $\mathsf{R}_z\mathsf{R}_x$ sends it to $(0, 1, 0)$. (c) $\boldsymbol\omega = (\omega\cos\Omega t, \omega\sin\Omega t, \Omega)$.
:::

::: solution exr:rgd-two-turns
(a) The columns of a turn are the images of the three axes. So $\mathsf{R}_z$ has the rows $(0, -1, 0)$, $(1, 0, 0)$, $(0, 0, 1)$, and $\mathsf{R}_x$ has the rows $(1, 0, 0)$, $(0, 0, -1)$, $(0, 1, 0)$.

(b) Multiply out. $\mathsf{R}_x\mathsf{R}_z$ has the rows $(0, -1, 0)$, $(0, 0, -1)$, $(1, 0, 0)$. Its first column says that $(1, 0, 0)$ goes to $(0, 0, 1)$. $\mathsf{R}_z\mathsf{R}_x$ has the rows $(0, 0, 1)$, $(1, 0, 0)$, $(0, 1, 0)$, and it sends $(1, 0, 0)$ to $(0, 1, 0)$. The products differ, so finite turns do not commute.

(c) The frame $\mathsf{R}_z(\Omega t)$ turns with $(0, 0, \Omega)$. In the frame the body turns about the frame's axis $x$ at the rate $\omega$. In room axes that axis is $\mathsf{R}_z(\Omega t)(1, 0, 0) = (\cos\Omega t, \sin\Omega t, 0)$. The rates add, so $\boldsymbol\omega = (\omega\cos\Omega t, \omega\sin\Omega t, \Omega)$. Its size is $\sqrt{\omega^2 + \Omega^2}$, and it goes round the axis $z$ once in each turn of the frame.
:::

::: answer exr:rgd-screw
(a) The screw axis is the line along $x$ at \qty{0.30}{m} to the side of the centre, and the pitch is zero. (b) The axis is the line along $z$ through $(0, 0.5, 0)\,\unit{m}$, with the pitch \qty{0.25}{m/rad} and the slide \qty{0.5}{m/s}.
:::

::: solution exr:rgd-screw
(a) Put $\mathbf{v}_C = (0, 0, 3)\,\unit{m/s}$ and $\boldsymbol\omega = (10, 0, 0)\,\unit{rad/s}$. Then $\mathbf{r}_P - \mathbf{r}_C = \boldsymbol\omega\times\mathbf{v}_C/\omega^2 = (0, -30, 0)/100 = (0, -0.30, 0)\,\unit{m}$. The pitch is $\boldsymbol\omega\cdot\mathbf{v}_C/\omega^2 = 0$, since the motion lies across the axis. Check the point $P$: $(0, 0, 3) + (10, 0, 0)\times(0, -0.30, 0) = (0, 0, 3) + (0, 0, -3) = \mathbf{0}$. At this instant the points at rest lie on a line \qty{30}{cm} beside the centre, outside a phone \qty{15}{cm} long. They are points of space that move with the phone, not points of the phone itself. The phone turns about that line as a wheel turns about its contact line.

(b) $\boldsymbol\omega\times\mathbf{v}_C = (0, 0, 2)\times(1, 0, 0.5) = (0, 2, 0)$, so $\mathbf{r}_P = (0, 2, 0)/4 = (0, 0.5, 0)\,\unit{m}$. The pitch is $\boldsymbol\omega\cdot\mathbf{v}_C/\omega^2 = 1/4 = \qty{0.25}{m/rad}$. The slide is $\boldsymbol\omega\cdot\mathbf{v}_C/\omega = \qty{0.5}{m/s}$. Check: $\mathbf{v}_P = (1, 0, 0.5) + (0, 0, 2)\times(0, 0.5, 0) = (1, 0, 0.5) + (-1, 0, 0) = (0, 0, 0.5)\,\unit{m/s}$, along the axis.
:::

::: answer exr:rgd-cone
(b) The axis turns about the vertical at $\Omega = 2\pi/T$. The spin about its own axis is $\Omega/\sin\alpha$. Together, $\lvert\boldsymbol\omega\rvert = \Omega\cot\alpha$. (c) \qty{5.44}{rad/s}.
:::

::: solution exr:rgd-cone
(a) Take the tip, which is at rest, as $C$. The points on the line of contact do not slip, so they are at rest too. A point is at rest only if it lies on the line through $C$ along $\boldsymbol\omega$, so $\boldsymbol\omega$ lies along the line of contact.

(b) The axis of the cone goes round with the line of contact, so it turns about the vertical at $\Omega = 2\pi/T$. Write $\boldsymbol\omega = \Omega\hat{\mathbf{z}} + s\,\hat{\mathbf{e}}$, with $\hat{\mathbf{e}}$ along the axis of the cone. The axis rises at the angle $\alpha$ above the line of contact, in the vertical plane through it. The sum must be level, along the line of contact. So the vertical parts cancel, $\Omega + s\sin\alpha = 0$, and the spin has the size $\Omega/\sin\alpha$. The level part is then $\lvert s\rvert\cos\alpha = \Omega\cot\alpha$.

(c) $\Omega = \pi\ \unit{rad/s}$, so $\lvert\boldsymbol\omega\rvert = \pi\sqrt3 = \qty{5.44}{rad/s}$, and the spin about the axis of the cone is $2\pi = \qty{6.28}{rad/s}$. The body turns faster than its axis goes round, as a wheel spins faster than a car turns.
:::

::: answer exr:rgd-trace
(a) The sum is $\sum m\,(3r^2 - r^2) = 2\sum m\,r^2$. (b) $\tfrac25MR^2$. (c) $\tfrac23MR^2$.
:::

::: solution exr:rgd-trace
(a) The moment about the axis $x_i$ is $I_{ii} = \sum m\,(r^2 - x_i^2)$. Add the three: $\sum m\,(3r^2 - x_1^2 - x_2^2 - x_3^2) = 2\sum m\,r^2$. The distance $r$ from the point does not depend on the axes, so neither does the sum. It is the trace of $\mathsf{I}$, which the tensor rule leaves the same.

(b) A ball has the same moment $I$ about every diameter, so $3I = 2\times\tfrac35MR^2$, and $I = \tfrac25MR^2$.

(c) For the shell $\sum m\,r^2 = MR^2$, so $3I = 2MR^2$ and $I = \tfrac23MR^2$. The shell has the larger moment, because all its mass is far out.
:::

::: answer exr:rgd-cube
(a) Each diagonal entry is $\tfrac23Ma^2 = \qty{1.42e-4}{kg m^2}$, and each entry off it is $-\tfrac14Ma^2 = \qty{-5.31e-5}{kg m^2}$. (b) $\tfrac16Ma^2 = \qty{3.54e-5}{kg m^2}$ along the body diagonal, and $\tfrac{11}{12}Ma^2 = \qty{1.95e-4}{kg m^2}$ about every line through the corner across it. (c) \qty{0.461}{s}.
:::

::: solution exr:rgd-cube
(a) About its centre the cube has $\tfrac16Ma^2$ about every axis, with no products. The centre is at $\mathbf{d} = (a/2, a/2, a/2)$, so $d^2 = \tfrac34a^2$. By @eq:rgd-parallel each diagonal entry gains $M(\tfrac34a^2 - \tfrac14a^2) = \tfrac12Ma^2$, and each entry off the diagonal gains $-\tfrac14Ma^2$. With $M = \qty{0.085}{kg}$ and $a = \qty{0.050}{m}$, $Ma^2 = \qty{2.125e-4}{kg m^2}$, which gives the numbers above.

(b) A matrix with $p$ on the diagonal and $q$ off it has the eigenvalue $p + 2q$ along $(1, 1, 1)$. Every vector at right angles to $(1, 1, 1)$ has the eigenvalue $p - q$. Here $p + 2q = \tfrac23 - \tfrac12 = \tfrac16$ and $p - q = \tfrac23 + \tfrac14 = \tfrac{11}{12}$, in units of $Ma^2$. The moment along the body diagonal does not change, since $\mathbf{d}$ lies along it.

(c) Hung from the corner, the cube rests with its centre straight below, at $d = \tfrac{\sqrt3}{2}a = \qty{4.33}{cm}$. A swing by the small angle $\theta$ about a level axis through the corner gives $K = \tfrac12I\dot\theta^2$ and $U \approx \tfrac12Mgd\,\theta^2$. So $\omega^2 = Mgd/I = 6\sqrt3\,g/(11a) = \qty{185}{s^-2}$, and $T = 2\pi/\omega = \qty{0.461}{s}$. Every level axis through the corner lies across the body diagonal, which is now vertical. All of them have the same moment $\tfrac{11}{12}Ma^2$, so the period is the same in every direction. The mass drops out.
:::

::: answer exr:rgd-square
(a) $\mathrm{diag}(ml^2/3, ml^2/3, 2ml^2/3)$, with no products. (b) $ml^2/3$ about the line that halves the right angle and $ml^2/12$ about the line across it. About the line at right angles to the square it is $5ml^2/12$. (c) $\tfrac13 + \tfrac13 = \tfrac23$ and $\tfrac13 + \tfrac1{12} = \tfrac5{12}$.
:::

::: solution exr:rgd-square
(a) The rod along $x_1$ has $x_2 = x_3 = 0$. It gives $I_{11} = 0$, $I_{22} = I_{33} = \int_0^l x^2\,(m/l)\,\mathrm{d}x = ml^2/3$, and no products, since each product holds $x_2$ or $x_3$. The rod along $x_2$ gives the same with $1$ and $2$ swapped. So $\mathsf{I}_O = \mathrm{diag}(ml^2/3, ml^2/3, 2ml^2/3)$. The two moments in the plane are equal, so the block in the plane is a multiple of $\mathsf{1}$. Any vector in the plane is then an eigenvector. The square has only one mirror line in its plane, so this is a lucky fact of the corner, not a symmetry.

(b) The mass is $2m$ and $\mathbf{d} = (l/4, l/4, 0)$, with $d^2 = l^2/8$. Turn @eq:rgd-parallel round: $\mathsf{I}_\mathrm{cm} = \mathsf{I}_O - 2m(d^2\delta_{ij} - d_id_j)$. This gives $I_{11} = I_{22} = ml^2/3 - 2m(l^2/8 - l^2/16) = 5ml^2/24$, $I_{12} = +2m\,l^2/16 = ml^2/8$, and $I_{33} = 2ml^2/3 - ml^2/4 = 5ml^2/12$. The block in the plane has the eigenvalues $5/24 \pm 3/24$, in units of $ml^2$: $1/3$ along $(1, 1)$ and $1/12$ along $(1, -1)$. The line $(1, 1)$ through the centre is the mirror line, as symmetry says.

(c) Both bodies are flat, so the two moments in the plane must add to the third, and they do.
:::

::: answer exr:rgd-balance
(b) $I_{13} = \qty{-9.6e-4}{kg m^2}$ with the axes chosen below, and $I_{23} = 0$. (c) \qty{2.4}{N m}, turning with the wheel.
:::

::: solution exr:rgd-balance
(a) Put the weights at $(R, 0, w)$ and $(-R, 0, -w)$, with $R = \qty{0.20}{m}$ and $w = \qty{0.080}{m}$. Their mass moment is $m(R - R, 0, w - w) = \mathbf{0}$, so the centre of mass stays on the axle.

(b) $I_{13} = -\sum m\,x_1x_3 = -(mRw + mRw) = -2mRw = -2\times\qty{0.030}{kg}\times\qty{0.20}{m}\times\qty{0.080}{m} = \qty{-9.6e-4}{kg m^2}$. Both weights have $x_2 = 0$, so $I_{12} = I_{23} = 0$.

(c) The wheel turns at $\omega = v/r = \qty{50}{rad/s}$ about $z$. By @eq:rgd-momentum, $\mathbf{L}$ has the part $I_{13}\omega$ across the axle, and this part turns round with the wheel at the rate $\omega$. The axle must give the torque $\omega^2\lvert I_{13}\rvert = \qty{2500}{s^-2}\times\qty{9.6e-4}{kg m^2} = \qty{2.4}{N m}$, as for the crooked disc.

(d) On a knife edge the wheel feels only gravity at its centre of mass, which lies on the axle. So it rests in any position, and the pair of weights cannot be seen. Their effect is a product of inertia, which shows only when the wheel turns. A balancing machine spins the wheel and measures the push on its bearings.
:::

::: answer exr:rgd-predict-check
(b) Through the pages \qty{0.072}{J}, across the cover \qty{0.049}{J}, along the spine \qty{0.025}{J}. (c) At a fixed $L$, $K = L^2/2I$ falls as $I$ grows. At a fixed $\omega$, $K = \tfrac12I\omega^2$ grows with $I$.
:::

::: solution exr:rgd-predict-check
(a) The spin about the spine, with the least moment, carries the most energy and is the fastest. The spin through the pages carries the least.

(b) $K = \tfrac12I\omega^2$ with $\omega^2 = \qty{25}{s^-2}$: $\tfrac12\times\qty{5.77e-3}{kg m^2}\times\qty{25}{s^-2} = \qty{0.072}{J}$ through the pages, \qty{0.049}{J} across the cover and \qty{0.025}{J} along the spine.

(c) The two questions hold different things fixed. For a fixed $L$ a larger moment needs a slower spin, and the energy $\tfrac12L\omega$ falls. For a fixed rate a larger moment carries more mass far from the axis, and the energy grows. "The same toss" has no meaning until you say which of the two you keep.
:::

::: answer exr:rgd-bounds
(a) It follows loops round axis 1. (b) $2K - L^2/I_2 = \qty{-3.3e-7}{J}$, so $L_3$ keeps its sign. (c) $L_1$, with $2K - L^2/I_2 = \qty{+5.6e-7}{J}$.
:::

::: solution exr:rgd-bounds
(a) Write @eq:rgd-separatrix as $L_1^2(1/I_1 - 1/I_2) = (2K - L^2/I_2) + L_3^2(1/I_2 - 1/I_3)$. Both terms on the right are positive, so $L_1^2 > 0$ at all times. As $L_1$ changes smoothly, it cannot change sign. So $\mathbf{L}$ stays on one side of the plane $L_1 = 0$ and runs round a loop about one end of axis 1.

(b) With $\boldsymbol\omega = (0.10, 10, 0.10)\,\unit{rad/s}$, $\mathbf{L} = (I_1\omega_1, I_2\omega_2, I_3\omega_3)$, and the term $I_2\omega_2^2$ cancels:
$$ 2K - \frac{L^2}{I_2} = I_1\omega_1^2\Bigl(1 - \frac{I_1}{I_2}\Bigr) + I_3\omega_3^2\Bigl(1 - \frac{I_3}{I_2}\Bigr) = (5.6 - 8.9)\times10^{-7}\,\unit{J} = \qty{-3.3e-7}{J} . $$
The same argument as in (a), with axes 1 and 3 swapped, shows that $L_3$ cannot pass through zero. So $\mathbf{L}$ runs on a loop round axis 3, close to the crossing curves. $L_1$ and $L_2$ change sign, and $L_2$ swings from near $+L$ to near $-L$: the flips of @fig:rgd-opening.

(c) With the wobble about axis 1 only, only the first term is left, $\qty{+5.6e-7}{J}$, and $L_1$ keeps its sign. The phone still flips. A tiny change in the start decides which family of loops it is on, but not whether it turns over.
:::

::: answer exr:rgd-flat-spin
(a) \qty{0.039}{kg m^2} about the long axis, \qty{4.69}{kg m^2} across. (b) About an axis across the rod, at \qty{0.66}{rad/s}, about 6.3 turns per minute. (c) 99.2 percent. (d) No.
:::

::: solution exr:rgd-flat-spin
(a) $I_\parallel = \tfrac12MR^2 = \tfrac12\times\qty{14}{kg}\times(\qty{0.075}{m})^2 = \qty{0.0394}{kg m^2}$. Across, $I_\perp = M(3R^2 + l^2)/12 = \qty{4.69}{kg m^2}$.

(b) The spin is $750\times2\pi/\qty{60}{s} = \qty{78.5}{rad/s}$, so $L = I_\parallel\omega = \qty{3.09}{kg m^2/s}$. For this $L$ the energy is least about the axis of the greatest moment, any line across the rod. The satellite ends up turning end over end at $L/I_\perp = \qty{0.66}{rad/s}$.

(c) The energy falls from $\tfrac12I_\parallel\omega^2 = \qty{121}{J}$ to $L^2/2I_\perp = \qty{1.0}{J}$. The share kept is $I_\parallel/I_\perp = 0.0084$, so 99.2 percent is lost.

(d) No. For a truly rigid body a spin about the axis of least moment only wobbles, since $\mathbf{L}$ stays on a small loop. But a body that can lose energy slides from loop to loop toward the axis of the greatest moment. Only the spin about that axis is safe, which is why spinning craft are built flat, like a wheel.
:::
