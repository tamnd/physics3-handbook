---
title: Exercises
---

## The opening

::: exercise exr:tns-predict-check {level=1 kind=computation}
Go back to @fig:tns-predict and to your prediction. The cube is \qty{5.0}{cm} on a side, of beech with the density \qty{680}{kg/m^3}, and the threads are \qty{6.0}{cm} apart and \qty{50}{cm} long. (a) Find its mass, and its principal moments about its centre by @eq:tns-box. (b) Use @eq:tns-moment-axis to find its moment about the line through two face centres, about the diagonal of a face and about the diagonal from corner to corner. (c) Find the period on the threads about each line. (d) Was your prediction right? What does the table of the cube look like in any set of axes through its centre?
:::

## Index notation

::: exercise exr:tns-symbols {level=1 kind=derivation}
Use the rules of @sec:tns-index. (a) Show that $\varepsilon_{ijk}\delta_{jk} = 0$. (b) Put $l = j$ in @eq:tns-eps-delta and show that $\varepsilon_{ijk}\varepsilon_{ijm} = 2\delta_{km}$. (c) Then show that $\varepsilon_{ijk}\varepsilon_{ijk} = 6$. (d) Show that $\mathbf{a}\cdot(\mathbf{a}\times\mathbf{b}) = 0$ for every $\mathbf{a}$ and $\mathbf{b}$, from the signs of $\varepsilon_{ijk}$.
:::

::: exercise exr:tns-lagrange {level=1 kind=derivation}
(a) Use @eq:tns-eps-delta to show that $\lvert\mathbf{a}\times\mathbf{b}\rvert^2 = \lvert\mathbf{a}\rvert^2\lvert\mathbf{b}\rvert^2 - (\mathbf{a}\cdot\mathbf{b})^2$. (b) Check it with $\mathbf{a} = (2, 1, 0)$ and $\mathbf{b} = (0, 1, 3)$. (c) Write the angle $\theta$ between the vectors into both sides, and show that the identity is $\sin^2\theta + \cos^2\theta = 1$.
:::

::: exercise exr:tns-div-cross {level=2 kind=derivation}
(a) Show in indices that $\nabla\cdot(\mathbf{a}\times\mathbf{b}) = \mathbf{b}\cdot(\nabla\times\mathbf{a}) - \mathbf{a}\cdot(\nabla\times\mathbf{b})$ for two fields $\mathbf{a}$ and $\mathbf{b}$. (b) Use it with $\mathbf{a} = \boldsymbol{\Omega}\times\mathbf{r}$ and $\mathbf{b} = \mathbf{r}$, and @eq:tns-curl-rigid, to find $\nabla\cdot\bigl((\boldsymbol{\Omega}\times\mathbf{r})\times\mathbf{r}\bigr)$. (c) Check the answer another way: write $(\boldsymbol{\Omega}\times\mathbf{r})\times\mathbf{r}$ with @eq:tns-bac-cab first, and then take the divergence.
:::

::: exercise exr:tns-storm-spin {level=1 kind=computation}
The upright part of the curl of the ground's velocity is $2\Omega\sin\lambda$, with $\Omega = \qty{7.292e-5}{rad/s}$. (a) Find it at Sydney, at the latitude $33.9^\circ$ south, and at $5^\circ$ north. (b) What does its sign at Sydney tell you about the way storms turn there? (c) A storm draws air from a ring \qty{500}{km} across into a ring \qty{50}{km} across. If the air keeps its angular momentum about the centre, by how much does its spin grow?
:::

## Turning the axes

::: exercise exr:tns-crosswind {level=1 kind=computation}
A runway points due west, and the wind blows at \qty{12.0}{m/s} from $300^\circ$, a little north of west (@fig:tns-exr-runway). (a) Write the wind in components east and north. (b) Find the headwind and the crosswind with @eq:tns-vector-rule. From which side does the crosswind come? (c) Is the landing within a limit of \qty{7}{m/s} of crosswind? (d) In which direction would a runway have no crosswind at all?
:::

::: figure fig:tns-exr-runway {fig=f4-12-exr-runway width=0.8}
The runway of @exr:tns-crosswind, pointing due west, and a wind of \qty{12.0}{m/s} from $300^\circ$, measured clockwise from north.
:::

::: exercise exr:tns-flux-trace {level=1 kind=derivation}
The momentum flux of the wind of @ex:tns-runway is $\Pi_{22} = \qty{120}{Pa}$ in east and north, with the other entries zero. (a) Use @eq:tns-tensor-rule and @eq:tns-turn-plane to find $\Pi'_{11}$, $\Pi'_{12}$ and $\Pi'_{22}$ in axes turned by any angle $\phi$. (b) Show that the trace is \qty{120}{Pa} for every $\phi$. (c) For which $\phi$ is $\Pi'_{12}$ largest, and how large is it?
:::

::: exercise exr:tns-not-tensor {level=2 kind=derivation}
From a vector $\mathbf{v}$ in the plane, a recipe makes the table $A_{ij} = v_i + v_j$ in every set of axes. (a) Write the table for $\mathbf{v} = (1, 0)$. (b) Turn the axes by $90^\circ$. Find $\mathbf{v}'$ and the table that the recipe gives there. (c) Find the table that @eq:tns-tensor-rule gives from (a). Do they agree? (d) Show that the trace of the recipe's table is $2(v_1 + v_2)$, and say why that is enough to show that it is not a tensor.
:::

## The inertia tensor

::: exercise exr:tns-book {level=1 kind=computation}
A book of \qty{0.80}{kg} is \qty{24}{cm} by \qty{17}{cm} by \qty{3.0}{cm}. Treat it as a uniform box. (a) Find its principal moments about its centre. (b) Find its moment about the diagonal of its large face. (c) Check that the trace is the same when one of the axes is the diagonal of the face. (d) Throw the book spinning about each edge in turn. About which axis is the spin the most wobbly? Look up the tennis racket theorem.
:::

::: exercise exr:tns-dumbbell-axes {level=2 kind=computation}
Take the inertia tensor of the dumbbell of @fig:tns-dumbbell in the axes of the text. (a) Turn the axes by $30^\circ$ about $x_2$, so that $x'_3$ lies along the rod. Write $\mathsf{R}$. (b) Find $\mathsf{I}' = \mathsf{R}\,\mathsf{I}\,\mathsf{R}^\mathsf{T}$ and show that it is diagonal. (c) Which principal moment is zero, and why? (d) Find $\mathbf{L}$ in the new axes from $\boldsymbol{\omega}'$, and check that it has the size \qty{0.200}{kg m^2/s}.
:::

::: exercise exr:tns-coin {level=3 kind=computation}
A coin of \qty{8.5}{g} is taped to the back of the phone of @ex:tns-phone, at \qty{6.0}{cm} along the long edge and \qty{3.0}{cm} along the short edge from the centre (@fig:tns-exr-coin). Treat the coin as a point and leave out the thickness of the phone. (a) Find the new centre of mass. (b) Find the moments and the product of inertia in the plane of the face about the new centre of mass. (c) Find the principal axis with the smallest moment, and its angle from the long edge. (d) Find the period on the threads about that axis, and compare it with \qty{0.98}{s}.
:::

::: figure fig:tns-exr-coin {fig=f4-12-exr-coin width=0.8}
The phone of @exr:tns-coin with a coin taped to its back, \qty{6.0}{cm} and \qty{3.0}{cm} from the centre along the edges. The principal axis with the smallest moment (dashed) tilts a little toward the coin.
:::

::: exercise exr:tns-ellipsoid {level=2 kind=derivation}
(a) Let $\mathbf{x} = \hat{\mathbf{n}}/\sqrt{I_{\hat{n}}}$. Use @eq:tns-moment-axis to show that $x_iI_{ij}x_j = 1$. (b) In the principal axes, write this surface as $I_1x_1^2 + I_2x_2^2 + I_3x_3^2 = 1$ and give its three half axes. (c) What is the surface for the cube of @exr:tns-predict-check?
:::

## Stress

::: exercise exr:tns-scarf {level=2 kind=computation}
Two boards, \qty{20}{mm} by \qty{100}{mm} in cross section, are glued end to end along a long slanted cut, a scarf joint, that rises \qty{1}{mm} for every \qty{8}{mm} along the board (@fig:tns-exr-scarf). The joint is pulled with \qty{12}{kN}. (a) Find the stress $\sigma_0$ in the board. (b) Find the angle of the normal of the glue line from the axis. (c) Find the normal stress and the shear on the glue. (d) Compare with a joint glued straight across. Why do woodworkers make the scarf long?
:::

::: figure fig:tns-exr-scarf {fig=f4-12-exr-scarf width=0.8}
The scarf joint of @exr:tns-scarf: two boards glued along a cut that rises 1 in 8, pulled with \qty{12}{kN}. The height is drawn twice as large as it is.
:::

::: exercise exr:tns-chalk {level=1 kind=derivation}
A stick of chalk can be broken by bending it or by twisting it (@fig:tns-exr-chalk). In bending, its surface carries a pull $\sigma_{11}$ along its length. In twisting, it carries the shear $\sigma_{12} = \tau_0$. (a) Find the principal stresses and their directions in each case with @eq:tns-principal-stress. (b) Chalk breaks across the largest pull. Which way does the break run in each case? (c) Try it.
:::

::: figure fig:tns-exr-chalk {fig=f4-12-exr-chalk width=0.8}
The two ways to break the chalk of @exr:tns-chalk. (a) Bent, it breaks straight across. (b) Twisted, it breaks along a spiral.
:::

::: exercise exr:tns-pipe {level=2 kind=computation}
A copper water pipe is \qty{15}{mm} across outside with a wall of \qty{0.7}{mm}. Soft copper breaks at a stress of about \qty{220}{MPa}. Water freezes in the pipe and pushes on it. (a) Use the mean radius to find the pressure at which the stress round the pipe reaches \qty{220}{MPa}. (b) What is the stress along the pipe then? (c) Along which line does the pipe split?
:::

::: exercise exr:tns-mohr-circle {level=2 kind=derivation}
(a) Use @eq:tns-cauchy with $\hat{\mathbf{n}} = (\cos\theta, \sin\theta)$ to derive @eq:tns-mohr. (b) Show that $(\sigma_\mathrm{n} - \sigma_\mathrm{c})^2 + \tau^2$ does not depend on $\theta$. (c) For the can of @ex:tns-can draw the circle, and mark the scratch at $30^\circ$ and the scratch along the axis on it.
:::
