---
title: Point sources
---

What is the density of a point charge? Coulomb's law treats an electron as a point, but the equations of the field are written with a charge density $\rho$ in \unit{C/m^3}. A point has no volume, so the density must be infinite at the point and zero elsewhere, with the integral $q$. That is a delta in three dimensions, and this section writes points, lines and sheets of charge or mass with deltas.

## A point as a limit of small balls

Spread a charge $q$ evenly through a ball of radius $a$ centred on $\mathbf{r}_0$. Its density is $3q/4\pi a^3$ inside and zero outside, and its integral is $q$ for every $a$. As $a$ shrinks, the density grows as $1/a^3$ and the ball shrinks to its centre (@fig:dlt-balls). These balls are narrow pulses of fixed area in three dimensions, and their limit is
$$ \rho(\mathbf{r}) = q\,\delta^3(\mathbf{r} - \mathbf{r}_0) . $$ {#eq:dlt-point-charge}
A point mass $m$ has the mass density $m\,\delta^3(\mathbf{r} - \mathbf{r}_0)$ in the same way. Writing a source of no size as a density with a delta is the **point-source density**. It lets a single equation, written with densities, hold for points, lines, sheets and spread-out sources alike.

::: figure fig:dlt-balls {fig=f4-04-balls width=1}
A point charge as a limit of small balls. (a) The density of a charge $q$ spread evenly through a ball of radius $a$, in units of $q/a_0^3$, against the distance $r/a_0$ from the centre, for $a = a_0$, $a_0/1.5$ and $a_0/2$: the height $3/4\pi = 0.239$ grows to $0.806$ and $1.910$. (b) The charge inside the radius $r$, in units of $q$: each curve reaches $1$ at its own $a$, and in the limit it becomes the step $\Theta(r)$.
:::

The density of a line or a sheet has fewer deltas. A wire along the $z$ axis that carries the charge $\lambda$ per metre has
$$ \rho = \lambda\,\delta(x)\,\delta(y) , $$ {#eq:dlt-line-charge}
in \unit{C/m} times \unit{m^{-2}}, so in \unit{C/m^3}. A sheet in the plane $z = 0$ with the charge $\sigma$ per square metre has $\rho = \sigma\,\delta(z)$. The number of deltas is the number of directions in which the source has no size. Integrating $\rho$ over a box that the wire crosses gives $\lambda$ times the length of wire inside the box, as it should.

::: example ex:dlt-ring (The density of a charged ring)
A thin ring of radius $R = \qty{5.0}{cm}$ in the plane $z = 0$, centred on the $z$ axis, carries the charge $Q = \qty{1.0}{nC}$ spread evenly. Write its density with deltas, check that it holds the charge $Q$, and find the potential on the axis at $z = 0$ and at $z = \qty{12}{cm}$.

*Estimate.* The ring has the length $2\pi R \approx \qty{0.31}{m}$, so about \qty{3}{nC} on each metre. On the axis every point of the ring is at the same distance, so the potential is that of a point charge $Q$ at that distance: near $9 \times 10^9 \times 10^{-9}/0.05 = \qty{180}{V}$ at the centre.

*Solution.* In cylindrical coordinates $(s, \varphi, z)$ the ring has no size in $s$ and in $z$, so its density holds $\delta(s - R)\,\delta(z)$ with a constant $C$ in front. The integral over all space, with $\mathrm{d}V = s\,\mathrm{d}s\,\mathrm{d}\varphi\,\mathrm{d}z$, is $C \times R \times 2\pi$. Setting it equal to $Q$ gives
$$ \rho = \frac{Q}{2\pi R}\,\delta(s - R)\,\delta(z) , $$
with the charge per length $\lambda = Q/2\pi R = \qty{3.183}{nC/m}$. The potential at $\mathbf{r}$ is $\int\rho(\mathbf{r}')/(4\pi\varepsilon_0|\mathbf{r} - \mathbf{r}'|)\,\mathrm{d}V'$. The deltas set $s' = R$ and $z' = 0$. On the axis $|\mathbf{r} - \mathbf{r}'| = \sqrt{R^2 + z^2}$ for every $\varphi'$, and the integral over $\varphi'$ gives $2\pi$:
$$ V(z) = \frac{Q}{4\pi\varepsilon_0\sqrt{R^2 + z^2}} . $$
At $z = 0$ this is \qty{179.75}{V}, and at $z = \qty{12}{cm}$, where $\sqrt{R^2 + z^2} = \qty{13}{cm}$, it is \qty{69.14}{V}.

*Check.* Far from the ring, $\sqrt{R^2 + z^2} \to |z|$, and the potential is that of a point charge $Q$. The density has the units \unit{C} over \unit{m} for $R$ and \unit{m^{-2}} for the two deltas, so \unit{C/m^3}, as a density should.
:::

## The Laplacian of $1/r$

F3, Chapter 9 found that $\nabla^2(1/r) = 0$ everywhere except at the origin, where $1/r$ is not defined. Is the origin a gap in the formula, or does something sit there? The divergence theorem answers. The gradient of $1/r$ is $-\hat{\mathbf{r}}/r^2$. Its flux out of a sphere of radius $R$ is $-1/R^2$ times the area $4\pi R^2$, so $-4\pi$ for every $R$ (@fig:dlt-flux). By the divergence theorem (F3, Chapter 8) the volume integral of $\nabla^2(1/r) = \nabla\cdot\nabla(1/r)$ over the ball is also $-4\pi$. The Laplacian is zero away from the origin and has the integral $-4\pi$ over any region round it. That is a delta of weight $-4\pi$:
$$ \nabla^2\frac{1}{r} = -4\pi\,\delta^3(\mathbf{r}) . $$ {#eq:dlt-laplacian}

::: figure fig:dlt-flux {fig=f4-04-flux width=1}
The flux through a sphere round $1/r$. (a) The field $-\hat{\mathbf{r}}/r^2$, the gradient of $1/r$, in a plane through the origin, with circles of radius $1$ and $2$ (dashed): the arrows are four times shorter on the larger circle, which is four times larger in area. (b) The flux $-4\pi R^2/R^2$ through a sphere of radius $R$ against $R$: the constant $-4\pi = -12.566$.
:::

Narrow pulses make the same point without a theorem. Round off the point at the origin, $1/r \to 1/\sqrt{r^2 + \varepsilon^2}$, as for a charge spread over a small cloud. A direct calculation gives
$$ \nabla^2\frac{1}{\sqrt{r^2 + \varepsilon^2}} = -\frac{3\varepsilon^2}{(r^2 + \varepsilon^2)^{5/2}} , $$
a smooth bump of width $\varepsilon$ whose volume integral, $-\int_0^\infty 4\pi r^2\,3\varepsilon^2(r^2 + \varepsilon^2)^{-5/2}\,\mathrm{d}r$, is $-4\pi$ for every $\varepsilon$ (@fig:dlt-cloud). As $\varepsilon$ shrinks the bump narrows at fixed integral, which is a delta again.

::: figure fig:dlt-cloud {fig=f4-04-cloud width=0.8}
The Laplacian of the rounded $1/\sqrt{r^2 + \varepsilon^2}$, times $-4\pi r^2$ so that the area under each curve is its volume integral over $4\pi$: shells of the bump for $\varepsilon = 1$, $0.5$ and $0.25$, against $r$. Each curve has the area $1$, and $2^{-3/2} = 0.354$ of it lies inside $r = \varepsilon$.
:::

With @eq:dlt-laplacian the potential of a point charge solves the Poisson equation at the charge too. The potential $\phi = q/4\pi\varepsilon_0 r$ has
$$ \nabla^2\phi = \frac{q}{4\pi\varepsilon_0}\nabla^2\frac{1}{r} = -\frac{q\,\delta^3(\mathbf{r})}{\varepsilon_0} = -\frac{\rho}{\varepsilon_0} , $$
with the density @eq:dlt-point-charge. The same holds for gravity: the potential $-Gm/r$ of a point mass has $\nabla^2\phi = 4\pi G\rho$, with $\rho = m\,\delta^3(\mathbf{r})$. Chapter 11 builds on this: any density is a sum of points, so its potential is a sum of $1/r$ terms.

::: check chk:dlt-point-sources
1. Write the density of two point charges, $q$ at $(0, 0, a)$ and $-q$ at $(0, 0, -a)$.
2. A long wire along the $z$ axis carries \qty{2.0}{nC/m}. What charge lies in a cube of side \qty{10}{cm} that the wire crosses through its centre, parallel to four of its edges?
3. What is $\int\nabla^2(1/|\mathbf{r} - \mathbf{r}_0|)\,\mathrm{d}V$ over a ball that holds $\mathbf{r}_0$, and over one that does not?
:::
