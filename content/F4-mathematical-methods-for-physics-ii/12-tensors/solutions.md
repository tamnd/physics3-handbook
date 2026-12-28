---
title: Solutions
---

## Check yourself

::: answer chk:tns-ready
1. $(2, 1, 0)\times(0, 1, 3) = (1\times 3 - 0\times 1,\ 0\times 0 - 2\times 3,\ 2\times 1 - 1\times 0) = (3, -6, 2)$. Its dot products with the two vectors are $6 - 6 + 0 = 0$ and $0 - 6 + 6 = 0$.
2. $(\cos 30^\circ, \sin 30^\circ) = (0.866, 0.500)$, and $0.866^2 + 0.500^2 = 1.000$.
3. The eigenvalues are $3$ and $1$, with the eigenvectors $(1, 1)$ and $(1, -1)$. Their dot product is zero, so they are at a right angle, as for every symmetric matrix.
4. $\nabla\times\mathbf{v} = (0, 0, \omega + \omega) = (0, 0, 2\omega)$: twice the angular velocity.
5. The rod has $ma^2/12$. The plate has the same, $ma^2/12$: its mass lies at the same distances from that line as the mass of the rod, only spread along $b$.
:::

::: answer chk:tns-index
1. $\delta_{ij}\delta_{ij} = \delta_{ii} = 3$, and $\delta_{ij}a_ib_j = a_ib_i = \mathbf{a}\cdot\mathbf{b}$.
2. $a_iT_{ij}$ and $T_{ij}b_j + c_i$ are correct. $a_ib_ic_i$ has the index three times, and in $a_i + b_j$ the two terms have different free indices.
3. Six entries are $\pm 1$ and the rest are zero, so the sum of the squares is $6$.
:::

::: answer chk:tns-rotations
1. The product of $\mathsf{R}$ and $\mathsf{R}^\mathsf{T}$ has $\cos^2\phi + \sin^2\phi = 1$ on the diagonal and $\cos\phi\sin\phi - \sin\phi\cos\phi = 0$ off it.
2. Now $\phi = 240^\circ$, and $v'_1 = \qty{8.66}{m/s}$, $v'_2 = \qty{5.00}{m/s}$. The wind blows \qty{8.66}{m/s} along the way of the aircraft, a tailwind, and \qty{5.00}{m/s} toward its left, from its right.
3. The trace does not change, so it is $3 + 5 = 8$.
:::

::: answer chk:tns-inertia
1. $I_{ii} = \sum m\,(3r^2 - x_ix_i) = \sum m\,(3r^2 - r^2) = 2\sum m\,r^2$. The distance $r$ of each bit from the origin does not depend on the axes.
2. $\mathbf{L} \propto (7.39\times 10^{-5}, 3.11\times 10^{-4})$, at $\arctan(3.11/0.739) = 76.6^\circ$ from the long edge: much nearer the short edge.
3. Every bit has $x_2 = x_3 = 0$. So $I_{11} = 0$ and all the products of inertia are zero, and $I_{22} = I_{33} = ma^2/12$.
:::

::: answer chk:tns-stress
1. $\theta = 60^\circ$, so $\sigma_\mathrm{n} = \qty{100}{MPa}\times\cos^2 60^\circ = \qty{25}{MPa}$ and $\tau = \qty{100}{MPa}\times\sin 60^\circ\cos 60^\circ = \qty{43.3}{MPa}$.
2. $\sigma_{ij} = -\qty{200}{kPa}\,\delta_{ij}$. On any plane, tilted or not, the traction is $-\qty{200}{kPa}\,\hat{\mathbf{n}}$: a push of \qty{200}{kPa} along the normal, with no shear.
3. All the stresses go as $p$, so every entry falls to $0.6$ of its value: \qty{24.75}{MPa} along the axis and \qty{49.5}{MPa} round the can, and still no shear.
:::

::: answer chk:tns-media
1. Along $x_2$. It is a principal axis, so $\mathbf{q} = (0, -6.21\,\partial_2T, 0)$, straight down the slope.
2. The ratio of the half axes is $\sqrt{10.4/6.21} = 1.29$, so the ellipse is $13/1.29 = \qty{10.0}{mm}$ wide.
3. The molecules point every way, and the mean of their tables is $\alpha\,\delta_{ij}$ with $\alpha = (\alpha_\parallel + 2\alpha_\perp)/3$, the same in all directions. The gas has one index for every field.
:::

::: answer chk:tns-invariants
1. The trace is \qty{100}{MPa} and the determinant $80\times 20 - 40^2 = 0$. So $\lambda^2 - 100\lambda = 0$, and the principal stresses are \qty{100}{MPa} and $0$.
2. No. A turn about $x_3$ leaves it as it is, but a turn about $x_1$ mixes the entries $2$ and $3$ and gives entries off the diagonal. A cubic crystal needs three equal entries. The table suits a crystal with one special axis, such as quartz.
3. The torque is the cross product of two vectors, a pseudovector. In $\mathbf{L}\cdot\boldsymbol{\omega}$ both factors take the sign $\det\mathsf{R}$ in a mirror, and the two signs cancel: it is a true scalar, twice the kinetic energy.
:::

::: answer chk:tns-phone-lab
1. The period goes as $1/d$, so it halves: $0.98/2 = \qty{0.49}{s}$.
2. All the periods are taken with the same $m$, $g$, $d$ and $\ell$, so each moment is the same factor times $T^2$. The rule for the diagonal is a sum of moments, and the factor cancels from both sides.
3. $\tan\theta = 0.50$, so $\theta = 26.6^\circ$.
:::

## The opening

::: answer exr:tns-predict-check
$m = \qty{0.085}{kg}$ and $I = \qty{3.54e-5}{kg m^2}$ about every line through the centre, so the period is \qty{0.965}{s} about all three. The table is $(ma^2/6)\,\delta_{ij}$ in every set of axes.
:::

::: solution exr:tns-predict-check
(a) $m = \qty{680}{kg/m^3}\times(\qty{0.050}{m})^3 = \qty{0.085}{kg}$. By @eq:tns-box all three principal moments are $ma^2/6 = 0.085\times 0.050^2/6 = \qty{3.54e-5}{kg m^2}$.

(b) In the principal axes $I_{ij} = I\,\delta_{ij}$, so @eq:tns-moment-axis gives $I_{\hat{n}} = I\,n_in_i = I$ for every unit vector $\hat{\mathbf{n}}$. The three lines have the same moment, \qty{3.54e-5}{kg m^2}.

(c) $T = (4\pi/0.060)\sqrt{3.54\times 10^{-5}\times 0.50/(0.085\times 9.81)} = \qty{0.965}{s}$ about each.

(d) If you guessed that the diagonals turn slower or faster, the cube shows otherwise: it hangs with the same period whichever way you tie it. A table $I\,\delta_{ij}$ goes by @eq:tns-tensor-rule to $I\,R_{ik}R_{jk} = I\,\delta_{ij}$, so it is the same in every set of axes through the centre.
:::

## Index notation

::: answer exr:tns-symbols
(a) $0$, since $\varepsilon_{ijj} = 0$. (b) $3\delta_{km} - \delta_{km} = 2\delta_{km}$. (c) $2\delta_{kk} = 6$. (d) The sum equals minus itself, so it is zero.
:::

::: solution exr:tns-symbols
(a) $\varepsilon_{ijk}\delta_{jk} = \varepsilon_{ijj}$, and every $\varepsilon$ with two equal indices is zero.

(b) With $l = j$, @eq:tns-eps-delta reads $\varepsilon_{ijk}\varepsilon_{ijm} = \delta_{jj}\delta_{km} - \delta_{jm}\delta_{kj} = 3\delta_{km} - \delta_{km} = 2\delta_{km}$.

(c) Put $m = k$: $\varepsilon_{ijk}\varepsilon_{ijk} = 2\delta_{kk} = 6$, as in @chk:tns-index.

(d) $\mathbf{a}\cdot(\mathbf{a}\times\mathbf{b}) = \varepsilon_{ijk}a_ia_jb_k$. Rename $i$ as $j$ and $j$ as $i$; the sum is the same, and it reads $\varepsilon_{jik}a_ja_ib_k = -\varepsilon_{ijk}a_ia_jb_k$. A number equal to minus itself is zero.
:::

::: answer exr:tns-lagrange
(b) $\mathbf{a}\times\mathbf{b} = (3, -6, 2)$, of square length $49$, and $5\times 10 - 1^2 = 49$.
:::

::: solution exr:tns-lagrange
(a) $\lvert\mathbf{a}\times\mathbf{b}\rvert^2 = \varepsilon_{ijk}a_jb_k\,\varepsilon_{ilm}a_lb_m = (\delta_{jl}\delta_{km} - \delta_{jm}\delta_{kl})\,a_jb_ka_lb_m = a_ja_j\,b_kb_k - a_jb_j\,a_kb_k$, which is $\lvert\mathbf{a}\rvert^2\lvert\mathbf{b}\rvert^2 - (\mathbf{a}\cdot\mathbf{b})^2$.

(b) $\mathbf{a}\times\mathbf{b} = (3, -6, 2)$ and $9 + 36 + 4 = 49$. On the right, $\lvert\mathbf{a}\rvert^2 = 5$, $\lvert\mathbf{b}\rvert^2 = 10$ and $\mathbf{a}\cdot\mathbf{b} = 1$, so $50 - 1 = 49$.

(c) The left side is $a^2b^2\sin^2\theta$ and the right side $a^2b^2 - a^2b^2\cos^2\theta$. Divide by $a^2b^2$.
:::

::: answer exr:tns-div-cross
(b) and (c) both give $2\,\boldsymbol{\Omega}\cdot\mathbf{r}$.
:::

::: solution exr:tns-div-cross
(a) $\partial_i(\varepsilon_{ijk}a_jb_k) = \varepsilon_{ijk}(\partial_ia_j)\,b_k + \varepsilon_{ijk}a_j\,\partial_ib_k$. In the first term $\varepsilon_{kij}\partial_ia_j$ is $(\nabla\times\mathbf{a})_k$. In the second, $\varepsilon_{ijk} = -\varepsilon_{jik}$, and $\varepsilon_{jik}\partial_ib_k$ is $(\nabla\times\mathbf{b})_j$. So the sum is $\mathbf{b}\cdot(\nabla\times\mathbf{a}) - \mathbf{a}\cdot(\nabla\times\mathbf{b})$.

(b) By @eq:tns-curl-rigid $\nabla\times(\boldsymbol{\Omega}\times\mathbf{r}) = 2\boldsymbol{\Omega}$, and $\nabla\times\mathbf{r} = 0$, since $\varepsilon_{ijk}\partial_jx_k = \varepsilon_{ijk}\delta_{jk} = 0$. The divergence is $2\,\boldsymbol{\Omega}\cdot\mathbf{r}$.

(c) By @eq:tns-bac-cab, $(\boldsymbol{\Omega}\times\mathbf{r})\times\mathbf{r} = -\mathbf{r}\times(\boldsymbol{\Omega}\times\mathbf{r}) = \mathbf{r}\,(\boldsymbol{\Omega}\cdot\mathbf{r}) - \boldsymbol{\Omega}\,r^2$. Its divergence is $\partial_i(x_i\,\Omega_jx_j - \Omega_i\,x_jx_j) = 3\,\boldsymbol{\Omega}\cdot\mathbf{r} + \boldsymbol{\Omega}\cdot\mathbf{r} - 2\,\boldsymbol{\Omega}\cdot\mathbf{r} = 2\,\boldsymbol{\Omega}\cdot\mathbf{r}$.
:::

::: answer exr:tns-storm-spin
(a) \qty{-8.13e-5}{1/s} at Sydney and \qty{1.27e-5}{1/s} at $5^\circ$ north. (b) Storms there turn clockwise. (c) A hundred times.
:::

::: solution exr:tns-storm-spin
(a) At Sydney $2\times\qty{7.292e-5}{rad/s}\times\sin(-33.9^\circ) = \qty{-8.13e-5}{1/s}$. At $5^\circ$ north it is $2\times 7.292\times 10^{-5}\times\sin 5^\circ = \qty{1.27e-5}{1/s}$, a quarter of the value at Hanoi.

(b) The minus sign means that, seen from above, the ground at Sydney turns clockwise. Air drawn into a low keeps that sense and turns faster, so storms in the southern half of the Earth turn clockwise, the opposite way to those of the north.

(c) A ring of air that keeps its angular momentum has $r^2\omega$ fixed. The radius falls ten times, so the angular velocity, and the spin with it, grows $10^2 = 100$ times. At the latitude of Hanoi the air starts with the angular velocity $\Omega\sin\lambda = \qty{2.62e-5}{rad/s}$ about the upright and ends with \qty{2.62e-3}{rad/s}, which at \qty{25}{km} from the centre is \qty{65}{m/s}, the wind of a strong typhoon. Friction with the ground keeps real storms below this.
:::

## Turning the axes

::: answer exr:tns-crosswind
(a) $(10.39, -6.00)$ in metres per second. (b) A headwind of \qty{10.4}{m/s} and a crosswind of \qty{6.0}{m/s} from the right, the north. (c) Yes. (d) Along $300^\circ$ or $120^\circ$.
:::

::: solution exr:tns-crosswind
(a) The wind comes from $300^\circ$, so it blows toward $120^\circ$, and $\mathbf{v} = 12.0\,(\sin 120^\circ, \cos 120^\circ) = (10.39, -6.00)$ in metres per second, east and north.

(b) The runway points due west, $\phi = 180^\circ$ from east, so $\hat{\mathbf{e}}'_1 = (-1, 0)$ along it and $\hat{\mathbf{e}}'_2 = (0, -1)$ to its left. Then $v'_1 = \qty{-10.39}{m/s}$ and $v'_2 = \qty{6.00}{m/s}$. The aircraft meets a headwind of \qty{10.4}{m/s}, and the wind pushes it \qty{6.0}{m/s} toward its left, so the crosswind comes from its right, the north side.

(c) \qty{6.0}{m/s} is within the limit of \qty{7}{m/s}, but not by much.

(d) A runway along the line of the wind has no crosswind: pointing $300^\circ$, into the wind, or $120^\circ$, with it behind. Pilots land into the wind, so $300^\circ$.
:::

::: answer exr:tns-flux-trace
(a) $\Pi'_{11} = 120\sin^2\phi$, $\Pi'_{22} = 120\cos^2\phi$, $\Pi'_{12} = 120\sin\phi\cos\phi$ in pascals. (c) \qty{60}{Pa} at $\phi = 45^\circ$.
:::

::: solution exr:tns-flux-trace
(a) Only $\Pi_{22}$ is not zero, so @eq:tns-tensor-rule gives $\Pi'_{ij} = R_{i2}R_{j2}\Pi_{22}$. From @eq:tns-turn-plane $R_{12} = \sin\phi$ and $R_{22} = \cos\phi$, so $\Pi'_{11} = 120\sin^2\phi$, $\Pi'_{22} = 120\cos^2\phi$ and $\Pi'_{12} = \Pi'_{21} = 120\sin\phi\cos\phi$, in pascals.

(b) $\Pi'_{11} + \Pi'_{22} = 120\,(\sin^2\phi + \cos^2\phi) = \qty{120}{Pa}$.

(c) $\Pi'_{12} = 60\sin 2\phi$ is largest at $\phi = 45^\circ$, with \qty{60}{Pa}. At $\phi = 60^\circ$ it is $52.0$, the value of @sec:tns-rotations.
:::

::: answer exr:tns-not-tensor
(a) $\begin{pmatrix} 2 & 1 \\ 1 & 0 \end{pmatrix}$. (b) $\mathbf{v}' = (0, -1)$ and $\begin{pmatrix} 0 & -1 \\ -1 & -2 \end{pmatrix}$. (c) $\begin{pmatrix} 0 & -1 \\ -1 & 2 \end{pmatrix}$. They differ in the last entry.
:::

::: solution exr:tns-not-tensor
(a) $A_{11} = 2v_1 = 2$, $A_{12} = A_{21} = v_1 + v_2 = 1$ and $A_{22} = 2v_2 = 0$.

(b) With $\phi = 90^\circ$, $\mathsf{R} = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ and $\mathbf{v}' = \mathsf{R}\mathbf{v} = (0, -1)$. The recipe gives $A'_{11} = 0$, $A'_{12} = -1$ and $A'_{22} = -2$.

(c) $\mathsf{R}\mathsf{A} = \begin{pmatrix} 1 & 0 \\ -2 & -1 \end{pmatrix}$ and $\mathsf{R}\mathsf{A}\mathsf{R}^\mathsf{T} = \begin{pmatrix} 0 & -1 \\ -1 & 2 \end{pmatrix}$. The recipe gives $-2$ where the rule gives $2$, so it does not make a tensor.

(d) The trace of a tensor is the same in all axes (@eq:tns-trace). Here the trace is $2(v_1 + v_2)$, which is $2$ in the old axes and $-2$ in the new ones. One set of axes with a different trace is enough.
:::

## The inertia tensor

::: answer exr:tns-book
(a) $I_1 = \qty{1.99e-3}{kg m^2}$, $I_2 = \qty{3.90e-3}{kg m^2}$, $I_3 = \qty{5.77e-3}{kg m^2}$. (b) \qty{2.63e-3}{kg m^2}. (c) Both traces are \qty{1.165e-2}{kg m^2}. (d) About the middle axis, along the 24 cm edge.
:::

::: solution exr:tns-book
(a) With $a = \qty{24}{cm}$ along $x_1$, $b = \qty{17}{cm}$ along $x_2$ and $c = \qty{3.0}{cm}$ along $x_3$, @eq:tns-box gives $I_1 = 0.80\times(0.17^2 + 0.030^2)/12 = \qty{1.99e-3}{kg m^2}$, $I_2 = 0.80\times(0.24^2 + 0.030^2)/12 = \qty{3.90e-3}{kg m^2}$ and $I_3 = 0.80\times(0.24^2 + 0.17^2)/12 = \qty{5.77e-3}{kg m^2}$.

(b) The diagonal is $\arctan(17/24) = 35.3^\circ$ from the long edge, with $n_1^2 = 0.666$ and $n_2^2 = 0.334$. By @eq:tns-moment-axis $I_{\hat{n}} = 0.666\times 1.99\times 10^{-3} + 0.334\times 3.90\times 10^{-3} = \qty{2.63e-3}{kg m^2}$.

(c) In axes along the diagonal, across it in the face, and through the face, $I'_{11} = \qty{2.63e-3}{kg m^2}$, $I'_{22} = 0.334\times 1.99\times 10^{-3} + 0.666\times 3.90\times 10^{-3} = \qty{3.26e-3}{kg m^2}$ and $I'_{33} = \qty{5.77e-3}{kg m^2}$. The sum is \qty{1.165e-2}{kg m^2}, the same as $I_1 + I_2 + I_3$.

(d) Spun about the axis of the largest or the smallest moment, the book turns cleanly. Spun about the axis of the middle moment, $I_2$, along the long edge, it flips over half a turn after half a turn, however carefully it is thrown. The tennis racket theorem says that spin about the middle principal axis is unstable.
:::

::: answer exr:tns-dumbbell-axes
(b) $\mathsf{I}' = \mathrm{diag}(0.0400, 0.0400, 0)$ in \unit{kg m^2}. (c) The moment about the rod. (d) $\mathbf{L}' = (-0.200, 0, 0)$ in \unit{kg m^2/s}.
:::

::: solution exr:tns-dumbbell-axes
(a) The rod points along $(\sin 30^\circ, 0, \cos 30^\circ)$, which must be $\hat{\mathbf{e}}'_3$. With $\hat{\mathbf{e}}'_1 = (\cos 30^\circ, 0, -\sin 30^\circ)$ and $\hat{\mathbf{e}}'_2 = (0, 1, 0)$, the rows of $\mathsf{R}$ are these three vectors:
$$ \mathsf{R} = \begin{pmatrix} 0.866 & 0 & -0.500 \\ 0 & 1 & 0 \\ 0.500 & 0 & 0.866 \end{pmatrix} . $$

(b) Multiplying out, $\mathsf{I}' = \mathsf{R}\,\mathsf{I}\,\mathsf{R}^\mathsf{T} = \mathrm{diag}(0.0400, 0.0400, 0)$ in \unit{kg m^2}. For example, $I'_{11} = 0.750\times 0.0300 + 2\times 0.433\times 0.0173 + 0.250\times 0.0100 = 0.0400$, and $I'_{13} = 0.433\times(0.0300 - 0.0100) - 0.500\times 0.0173 = 0$.

(c) $I'_{33} = 0$: the balls are points on the line of the rod, at zero distance from it. The other two are $2\times 0.50\times 0.20^2 = \qty{0.0400}{kg m^2}$.

(d) $\boldsymbol{\omega}' = \mathsf{R}\,(0, 0, 10) = (-5.00, 0, 8.66)$ in radians per second. Then $\mathbf{L}' = (0.0400\times(-5.00), 0, 0) = (-0.200, 0, 0)$, of size \qty{0.200}{kg m^2/s}, at right angles to the rod, as in @sec:tns-inertia.
:::

::: answer exr:tns-coin
(a) \qty{2.84}{mm} along the long edge and \qty{1.42}{mm} along the short edge. (b) $I_{xx} = \qty{8.12e-5}{kg m^2}$, $I_{yy} = \qty{3.405e-4}{kg m^2}$, $I_{xy} = \qty{-1.46e-5}{kg m^2}$. (c) \qty{8.04e-5}{kg m^2}, $3.2^\circ$ from the long edge toward the coin. (d) \qty{1.00}{s}.
:::

::: hint exr:tns-coin
Put $x$ along the long edge and $y$ along the short edge, with the origin at the centre of the phone. Move the phone's moments to the new centre with the parallel axis rule, and add the coin as a point. Remember the minus sign in $I_{xy} = -\sum m\,xy$. Then use @eq:tns-principal-stress, which works for any symmetric table of two by two.
:::

::: solution exr:tns-coin
(a) The total mass is \qty{179.5}{g}. The centre of mass moves by $8.5\times 60/179.5 = \qty{2.84}{mm}$ along the long edge and $8.5\times 30/179.5 = \qty{1.42}{mm}$ along the short edge.

(b) From the new centre the phone's centre is at $(-2.84, -1.42)$ mm and the coin at $(57.16, 28.58)$ mm. About the long edge,
$$ I_{xx} = 7.39\times 10^{-5} + 0.171\times 0.00142^2 + 0.0085\times 0.02858^2 = \qty{8.12e-5}{kg m^2} , $$
about the short edge $I_{yy} = 3.11\times 10^{-4} + 0.171\times 0.00284^2 + 0.0085\times 0.05716^2 = \qty{3.405e-4}{kg m^2}$, and
$$ I_{xy} = -(0.171\times 0.00284\times 0.00142 + 0.0085\times 0.05716\times 0.02858) = \qty{-1.46e-5}{kg m^2} . $$
The coin gives almost all of the product of inertia.

(c) The centre of the circle is $(I_{xx} + I_{yy})/2 = \qty{2.108e-4}{kg m^2}$, and its radius is $\sqrt{(1.296\times 10^{-4})^2 + (1.46\times 10^{-5})^2} = \qty{1.304e-4}{kg m^2}$. The principal moments are \qty{8.04e-5}{kg m^2} and \qty{3.41e-4}{kg m^2}. The eigenvector of the smaller one is along $(I_{yy} - 8.04\times 10^{-5}, -I_{xy}) = (2.60\times 10^{-4}, 1.46\times 10^{-5})$, at $3.2^\circ$ from the long edge, turned toward the coin.

(d) $T = (4\pi/0.060)\sqrt{8.04\times 10^{-5}\times 0.50/(0.1795\times 9.81)} = \qty{1.00}{s}$, against \qty{0.98}{s} for the bare phone. The coin adds \qty{5}{\%} to the mass but \qty{9}{\%} to the moment, since it sits far out.
:::

::: answer exr:tns-ellipsoid
(b) The half axes are $1/\sqrt{I_1}$, $1/\sqrt{I_2}$ and $1/\sqrt{I_3}$. (c) A sphere.
:::

::: solution exr:tns-ellipsoid
(a) $x_iI_{ij}x_j = n_iI_{ij}n_j/I_{\hat{n}} = I_{\hat{n}}/I_{\hat{n}} = 1$, by @eq:tns-moment-axis.

(b) In the principal axes the table is diagonal and $x_iI_{ij}x_j = I_1x_1^2 + I_2x_2^2 + I_3x_3^2$. On the axis $x_1$ the surface is at $x_1 = 1/\sqrt{I_1}$, and so on: the half axes are $1/\sqrt{I_1}$, $1/\sqrt{I_2}$ and $1/\sqrt{I_3}$. The longest lies along the axis of the smallest moment.

(c) For the cube all three moments are \qty{3.54e-5}{kg m^2}, so the surface is a sphere of the radius $1/\sqrt{3.54\times 10^{-5}} = 168$ in units of \unit{kg^{-1/2} m^{-1}}. A sphere looks the same from every direction, which is why the cube had the same period about every line.
:::

## Stress

::: answer exr:tns-scarf
(a) \qty{6.0}{MPa}. (b) $82.9^\circ$. (c) $\sigma_\mathrm{n} = \qty{0.092}{MPa}$, $\tau = \qty{0.74}{MPa}$. (d) Straight across the glue carries \qty{6.0}{MPa} of pull.
:::

::: solution exr:tns-scarf
(a) $\sigma_0 = \qty{12}{kN}/(\qty{20}{mm}\times\qty{100}{mm}) = \qty{6.0}{MPa}$.

(b) The glue line is at $\arctan(1/8) = 7.1^\circ$ to the axis, so its normal is at $\theta = 90^\circ - 7.1^\circ = 82.9^\circ$.

(c) By @eq:tns-slant, $\sigma_\mathrm{n} = \qty{6.0}{MPa}\times\cos^2 82.9^\circ = \qty{0.092}{MPa}$ and $\tau = \qty{6.0}{MPa}\times\sin 82.9^\circ\cos 82.9^\circ = \qty{0.74}{MPa}$.

(d) A joint glued straight across has $\theta = 0$: the glue carries the whole \qty{6.0}{MPa} as a pull and no shear, on the end grain, where glue holds badly. The scarf spreads the load over $1/\sin 7.1^\circ = 8.1$ times the area and turns it almost all into shear, which glue holds well. The pull that tries to open the joint is $65$ times smaller.
:::

::: answer exr:tns-chalk
(a) Bent: $\sigma_{11}$ along the stick and $0$ across. Twisted: $\pm\tau_0$ at $45^\circ$ to the stick. (b) Straight across, and along a spiral at $45^\circ$.
:::

::: solution exr:tns-chalk
(a) In bending, the table is already diagonal: the principal stresses are $\sigma_{11}$, along the stick, and $0$, round it. In twisting, $\sigma_{11} = \sigma_{22} = 0$ and $\sigma_{12} = \tau_0$, so @eq:tns-principal-stress gives $\sigma_\pm = \pm\tau_0$ with $\tan 2\theta_\mathrm{p}$ infinite, $\theta_\mathrm{p} = 45^\circ$. The pull $+\tau_0$ is at $45^\circ$ to the stick, and the squeeze $-\tau_0$ at right angles to it.

(b) The break runs at right angles to the largest pull. Bent, the pull is along the stick, so the break goes straight across. Twisted, the pull is at $45^\circ$, so the break runs at $45^\circ$ round the stick, a spiral.

(c) A twisted stick of chalk breaks with a slanted, pointed end, unlike the flat end of a bent one.
:::

::: answer exr:tns-pipe
(a) \qty{21.5}{MPa}. (b) \qty{110}{MPa}. (c) Along its length.
:::

::: solution exr:tns-pipe
(a) The mean radius is $7.5 - 0.35 = \qty{7.15}{mm}$. As for the can, $\sigma_\mathrm{h} = pr/t$, so $p = \qty{220}{MPa}\times\qty{0.7}{mm}/\qty{7.15}{mm} = \qty{21.5}{MPa}$, about $210$ times the pressure of the air.

(b) Along the pipe the stress is $pr/(2t)$, half as much, \qty{110}{MPa}, if the ice pushes on the ends as well.

(c) The largest stress pulls round the pipe, so the crack opens across that direction, along the length of the pipe. Frozen pipes split lengthwise, as cans and sausages do.
:::

::: answer exr:tns-mohr-circle
(b) It equals $\sigma_\mathrm{d}^2 + \sigma_{12}^2$. (c) The centre is at \qty{61.9}{MPa} and the radius is \qty{20.6}{MPa}. The scratch at $30^\circ$ is the point $(72.2, -17.9)$ and the scratch along the axis is $(82.5, 0)$.
:::

::: solution exr:tns-mohr-circle
(a) With $\hat{\mathbf{n}} = (\cos\theta, \sin\theta)$, @eq:tns-cauchy gives $\mathbf{t} = (\sigma_{11}\cos\theta + \sigma_{12}\sin\theta,\ \sigma_{12}\cos\theta + \sigma_{22}\sin\theta)$. Then
$$ \sigma_\mathrm{n} = \hat{\mathbf{n}}\cdot\mathbf{t} = \sigma_{11}\cos^2\theta + 2\sigma_{12}\sin\theta\cos\theta + \sigma_{22}\sin^2\theta , $$
and with $\cos^2\theta = (1 + \cos 2\theta)/2$, $\sin^2\theta = (1 - \cos 2\theta)/2$ and $2\sin\theta\cos\theta = \sin 2\theta$ this is the first of @eq:tns-mohr. The direction $90^\circ$ ahead of the normal is $(-\sin\theta, \cos\theta)$, and
$$ \tau = -(\sigma_{11} - \sigma_{22})\sin\theta\cos\theta + \sigma_{12}(\cos^2\theta - \sin^2\theta) = -\sigma_\mathrm{d}\sin 2\theta + \sigma_{12}\cos 2\theta . $$

(b) $(\sigma_\mathrm{n} - \sigma_\mathrm{c})^2 + \tau^2 = (\sigma_\mathrm{d}\cos 2\theta + \sigma_{12}\sin 2\theta)^2 + (-\sigma_\mathrm{d}\sin 2\theta + \sigma_{12}\cos 2\theta)^2 = \sigma_\mathrm{d}^2 + \sigma_{12}^2$, since the cross terms cancel.

(c) $\sigma_\mathrm{c} = \qty{61.875}{MPa}$, $\sigma_\mathrm{d} = \qty{-20.625}{MPa}$ and $\sigma_{12} = 0$, so the circle runs from \qty{41.25}{MPa} to \qty{82.5}{MPa} on the axis. The normal of the scratch at $30^\circ$ is at $\theta = 120^\circ$, and @eq:tns-mohr gives $\sigma_\mathrm{n} = 61.875 + 20.625\times 0.5 = \qty{72.2}{MPa}$ and $\tau = 20.625\times\sin 240^\circ = \qty{-17.9}{MPa}$; the sign only says that the shear points back from the direction $90^\circ$ ahead of the normal. The scratch along the axis has $\theta = 90^\circ$, the right end of the circle, $(82.5, 0)$. The two points are $60^\circ$ apart on the circle, twice the $30^\circ$ between the scratches.
:::

## Tensors of a medium

::: answer exr:tns-wax
(a) \qty{9.27}{mm}. (b) A circle. (c) $1.21$.
:::

::: solution exr:tns-wax
(a) The half axes are in the ratio $\sqrt{10.4/6.21} = 1.294$, the long one along the axis. So the ellipse is $12.0/1.294 = \qty{9.27}{mm}$ wide.

(b) Every direction in the face of a plate cut across the axis is at right angles to the axis and has $k_\perp$. The equation of @sec:tns-media becomes that of glass, and the wax melts in a circle.

(c) The ratio of the half axes is $\sqrt{k_\parallel/k_\perp} = 1.10$, so $k_\parallel/k_\perp = 1.10^2 = 1.21$.
:::

::: answer exr:tns-heat-angle
(b) $\beta = 52.3^\circ$, and the largest angle is $14.6^\circ$.
:::

::: solution exr:tns-heat-angle
(a) With $x_1$ along the axis, $-\nabla T = G(\cos\beta, \sin\beta)$, and @eq:tns-conduction gives $\mathbf{q} = G(k_\parallel\cos\beta,\ k_\perp\sin\beta)$. So $\tan\gamma = k_\perp\sin\beta/(k_\parallel\cos\beta) = (k_\perp/k_\parallel)\tan\beta$.

(b) Write $r = k_\perp/k_\parallel$ and $t = \tan\beta$. The angle is $f = \beta - \arctan(rt)$, and
$$ \frac{\mathrm{d}f}{\mathrm{d}\beta} = 1 - \frac{r\,(1 + t^2)}{1 + r^2t^2} = 0 \quad\Longrightarrow\quad 1 + r^2t^2 = r + rt^2 \quad\Longrightarrow\quad (1 - r)(1 - rt^2) = 0 . $$
With $r \ne 1$, $t^2 = 1/r$, so $\tan\beta = \sqrt{k_\parallel/k_\perp}$. For quartz $\tan\beta = \sqrt{10.4/6.21} = 1.294$ and $\beta = 52.3^\circ$. Then $\tan\gamma = \sqrt{6.21/10.4} = 0.773$, $\gamma = 37.7^\circ$, and the largest angle is $14.6^\circ$, a little more than the $14.2^\circ$ of @ex:tns-quartz-heat.

(c) $\mathbf{q}\cdot(-\nabla T) = G^2(k_\parallel\cos^2\beta + k_\perp\sin^2\beta)$, positive because both conductivities are positive. The flow may run off the slope, but never has a part up it. The rate at which a flow of heat makes entropy is $\mathbf{q}\cdot(-\nabla T)/T^2$ for each cubic metre, and the second law demands that it be positive for every slope. So every conductivity tensor has $n_ik_{ij}n_j > 0$ for every direction.
:::

::: answer exr:tns-gas-average
(b) $\tfrac{1}{3}(\alpha_\parallel + 2\alpha_\perp)\,\delta_{ij}$. (c) \qty{7.61}{W/(m K)}.
:::

::: solution exr:tns-gas-average
(a) The change $n_1 \to -n_1$ takes the set of all directions to itself and changes the sign of $n_1n_2$ and $n_1n_3$, so their means are zero, and in the same way the mean of $n_2n_3$. The means of $n_1^2$, $n_2^2$ and $n_3^2$ are equal, since no axis is special, and they add up to the mean of $n_in_i = 1$. So each is $1/3$, and the mean of $n_in_j$ is $\delta_{ij}/3$.

(b) The mean of $\alpha_\perp\delta_{ij} + (\alpha_\parallel - \alpha_\perp)\,n_in_j$ is $\alpha_\perp\delta_{ij} + (\alpha_\parallel - \alpha_\perp)\,\delta_{ij}/3 = \tfrac{1}{3}(\alpha_\parallel + 2\alpha_\perp)\,\delta_{ij}$, a third of the trace times $\delta_{ij}$.

(c) The mean of $n_ik_{ij}n_j$ is $k_{ij}\delta_{ij}/3 = k_{ii}/3 = (10.4 + 6.21 + 6.21)/3 = \qty{7.61}{W/(m K)}$.
:::

## Invariants

::: answer exr:tns-invariants-phone
(a) \qty{3.852e-4}{kg m^2} and \qty{2.300e-8}{kg^2 m^4}. (b) \qty{3.113e-4}{kg m^2} and \qty{7.39e-5}{kg m^2}. (c) \qty{7.69e-4}{kg m^2}.
:::

::: solution exr:tns-invariants-phone
(a) The trace is $1.191\times 10^{-4} + 2.661\times 10^{-4} = \qty{3.852e-4}{kg m^2}$. The determinant is $1.191\times 10^{-4}\times 2.661\times 10^{-4} - (9.322\times 10^{-5})^2 = 3.169\times 10^{-8} - 0.869\times 10^{-8} = \qty{2.300e-8}{kg^2 m^4}$.

(b) The principal moments are the roots of $\lambda^2 - J_1\lambda + J_2 = 0$:
$$ \lambda = 1.926\times 10^{-4} \pm \sqrt{(1.926\times 10^{-4})^2 - 2.300\times 10^{-8}} = (1.926 \pm 1.187)\times 10^{-4}\,\unit{kg m^2} , $$
which gives \qty{3.113e-4}{kg m^2} and \qty{7.39e-5}{kg m^2}, the $I_2$ and $I_1$ of @ex:tns-phone. The determinant is also $I_1I_2 = 7.39\times 10^{-5}\times 3.113\times 10^{-4} = 2.30\times 10^{-8}$.

(c) $3.852\times 10^{-4} + 3.84\times 10^{-4} = \qty{7.69e-4}{kg m^2}$, the same as $I_1 + I_2 + I_3$.
:::

::: answer exr:tns-cubic
(a) $T'_{11} = T_{22}$, $T'_{12} = -T_{21}$, $T'_{13} = T_{23}$, $T'_{23} = -T_{13}$. (b) $T_{ij} = T\,\delta_{ij}$. (c) A turn of the axes by $120^\circ$ moves the point of Mohr's circle by $240^\circ$, so the radius must be zero. (d) A half turn moves the point by $360^\circ$, back to where it was, whatever the table.
:::

::: solution exr:tns-cubic
(a) The rows of $\mathsf{R}$ are the new axes in the old ones:
$$ \mathsf{R} = \begin{pmatrix} 0 & 1 & 0 \\ -1 & 0 & 0 \\ 0 & 0 & 1 \end{pmatrix} . $$
So $R_{12} = 1$, $R_{21} = -1$, $R_{33} = 1$, and @eq:tns-tensor-rule gives $T'_{11} = R_{12}R_{12}T_{22} = T_{22}$, $T'_{12} = R_{12}R_{21}T_{21} = -T_{21}$, $T'_{13} = R_{12}R_{33}T_{23} = T_{23}$ and $T'_{23} = R_{21}R_{33}T_{13} = -T_{13}$. Likewise $T'_{22} = T_{11}$ and $T'_{33} = T_{33}$.

(b) $\mathsf{T}' = \mathsf{T}$ needs $T_{11} = T_{22}$, $T_{12} = -T_{21} = -T_{12}$, so $T_{12} = 0$, and $T_{13} = T_{23} = -T_{13}$, so $T_{13} = T_{23} = 0$. The quarter turn about $x_1$ gives in the same way $T_{22} = T_{33}$ and $T_{23} = 0$. The table is $T\,\delta_{ij}$, with $T = T_{11}$.

(c) In the block across the axis, turn the axes by $\phi$. By @eq:tns-mohr the point $(k'_{11}, k'_{12})$ runs round a circle with its centre at $(k_{11} + k_{22})/2$ and the radius $\sqrt{(k_{11} - k_{22})^2/4 + k_{12}^2}$, through the angle $2\phi$. A third of a turn moves it by $240^\circ$. If the table is to stay the same, the point must come back to where it was, and a turn of $240^\circ$ round a circle does that only if the radius is zero. So $k_{11} = k_{22} = k_\perp$ and $k_{12} = 0$.

(d) A half turn gives $2\phi = 360^\circ$, and every point of the circle comes back to itself. The half turn puts no condition on the block, so a crystal with only half-turn symmetry can have three different principal conductivities.
:::

::: answer exr:tns-pseudo
(a) $\mathbf{a}\times\mathbf{b} = (6, -3, 1)$, and the cross product of the images is $(6, 3, -1)$. (b) It takes the factor $\det\mathsf{R} = -1$. (c) $\mathrm{d}\boldsymbol{\ell}$ and the force are vectors, $\mathbf{B}$ is a pseudovector.
:::

::: solution exr:tns-pseudo
(a) $\mathbf{a}\times\mathbf{b} = (2\times 3 - 0\times 1,\ 0\times 0 - 1\times 3,\ 1\times 1 - 2\times 0) = (6, -3, 1)$. The images are $(-1, 2, 0)$ and $(0, 1, 3)$, and their cross product is $(2\times 3 - 0,\ 0 - (-1)\times 3,\ -1\times 1 - 0) = (6, 3, -1)$. @eq:tns-pseudo gives $\det\mathsf{R}\,\mathsf{R}\,(6, -3, 1) = -(-6, -3, 1) = (6, 3, -1)$, the same.

(b) In the mirror $\mathbf{a}$ becomes $\mathsf{R}\mathbf{a}$ and $\mathbf{b}\times\mathbf{c}$ becomes $\det\mathsf{R}\,\mathsf{R}(\mathbf{b}\times\mathbf{c})$. A turn or a mirror keeps dot products, since $\mathsf{R}^\mathsf{T}\mathsf{R} = 1$, so the product becomes $\det\mathsf{R}\;\mathbf{a}\cdot(\mathbf{b}\times\mathbf{c}) = -\mathbf{a}\cdot(\mathbf{b}\times\mathbf{c})$. Three edges that make a right-handed box make a left-handed one in the mirror.

(c) $\mathrm{d}\boldsymbol{\ell}$ points along the current and $\hat{\mathbf{r}}$ from the wire to the point, so both are vectors. Their cross product, and so $\mathbf{B}$, is a pseudovector. The force is the cross product of the vector $\mathrm{d}\boldsymbol{\ell}_2$ and the pseudovector $\mathbf{B}$, so it takes the factor $\det\mathsf{R}$ twice and is a vector, as a force must be.
:::

## The lab

::: answer exr:tns-amplitude
(c) By \qty{0.19}{\%} and by \qty{0.76}{\%}. (d) Yes.
:::

::: solution exr:tns-amplitude
(a) Each lower end is $d/2$ from the upright line, so a twist by $\phi$ moves it along the chord $2(d/2)\sin(\phi/2) = d\sin(\phi/2)$. It rises by $d^2\sin^2(\phi/2)/(2\ell) = d^2(1 - \cos\phi)/(4\ell)$, and the whole phone with it, so $U = mgd^2(1 - \cos\phi)/(4\ell)$.

(b) $-\mathrm{d}U/\mathrm{d}\phi = -mgd^2\sin\phi/(4\ell)$, which for small $\phi$ is $-mgd^2\phi/(4\ell)$, the torque of @sec:tns-phone-lab.

(c) A pendulum of length $L$ has $U = mgL(1 - \cos\phi)$, the same form. A twist of $10^\circ$ is $0.1745$ rad, and $0.1745^2/16 = 0.0019$, so the period grows by \qty{0.19}{\%}. A twist of $20^\circ$ gives $0.349^2/16 = 0.0076$, \qty{0.76}{\%}.

(d) Yes. \qty{0.19}{\%} is below the error of a period read from the gyroscope, and the twists are about the same for all four periods, so the factor nearly cancels from @eq:tns-lab-periods.
:::

::: answer exr:tns-other-corner
(b) \qty{0.0382}{s^2}. (c) $0.72^\circ$. (d) $I_{11} = \qty{7.50e-5}{kg m^2}$, $I_{22} = \qty{3.09e-4}{kg m^2}$, $I_{12} = \qty{2.92e-6}{kg m^2}$.
:::

::: hint exr:tns-other-corner
The corner B is the corner A with $\theta$ replaced by $-\theta$. The phone and the threads are the same for all four periods, so each moment is the same factor times $T^2$, and you can work in $\unit{s^2}$ until part (d).
:::

::: solution exr:tns-other-corner
(a) The upright lines are $\hat{\mathbf{n}}_\mathrm{A} = (\cos\theta, \sin\theta)$ and $\hat{\mathbf{n}}_\mathrm{B} = (\cos\theta, -\sin\theta)$ in the face. By @eq:tns-moment-axis
$$ I_\mathrm{A} = I_{11}\cos^2\theta + I_{22}\sin^2\theta + 2I_{12}\sin\theta\cos\theta , \qquad I_\mathrm{B} = I_{11}\cos^2\theta + I_{22}\sin^2\theta - 2I_{12}\sin\theta\cos\theta . $$

(b) The difference is $I_\mathrm{A} - I_\mathrm{B} = 4I_{12}\sin\theta\cos\theta$, and $\sin\theta\cos\theta = 0.3927$ for $\theta = 25.9^\circ$. In units of $\unit{s^2}$, $T_\mathrm{A}^2 - T_\mathrm{B}^2 = 1.5926 - 1.5326 = 0.0600$, so $I_{12} = 0.0600/(4\times 0.3927) = \qty{0.0382}{s^2}$. The mean, $(T_\mathrm{A}^2 + T_\mathrm{B}^2)/2 = \qty{1.5626}{s^2}$, agrees with $0.8095\times 0.990^2 + 0.1905\times 2.010^2 = \qty{1.5630}{s^2}$ to \qty{0.03}{\%}, as the rule demands.

(c) By the rule for the principal axes of @eq:tns-principal-stress, $\tan 2\theta_\mathrm{p} = 2I_{12}/(I_{11} - I_{22}) = 0.0764/(0.9801 - 4.0401) = -0.0250$. So $2\theta_\mathrm{p} = -1.43^\circ$ and $\theta_\mathrm{p} = -0.72^\circ$: the axis of the smallest moment is turned by $0.72^\circ$ from the long edge, toward $-x$, the side of B.

(d) By @eq:tns-bifilar each moment is $T^2$ times
$$ \frac{mgd^2}{16\pi^2\ell} = \frac{\qty{0.171}{kg}\times\qty{9.81}{m/s^2}\times(\qty{0.060}{m})^2}{16\pi^2\times\qty{0.50}{m}} = \qty{7.65e-5}{kg m^2/s^2} . $$
So $I_{11} = 0.9801\times 7.65\times 10^{-5} = \qty{7.50e-5}{kg m^2}$, $I_{22} = 4.0401\times 7.65\times 10^{-5} = \qty{3.09e-4}{kg m^2}$ and $I_{12} = 0.0382\times 7.65\times 10^{-5} = \qty{2.92e-6}{kg m^2}$. The product of inertia is only \qty{1}{\%} of the difference $I_{22} - I_{11}$, yet it moves the two diagonal periods \qty{2}{\%} apart.
:::
