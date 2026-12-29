---
title: Magnetized bodies
---

Inside a magnet with no current round it, $\mathbf{H}$ points against $\mathbf{M}$, and the shape of the magnet decides how strongly. This section finds the field of a uniformly magnetized sphere, then of an ellipsoid of any proportions, where one number holds the effect of the shape. With that number it finds where a magnet works on its loop, and why a shell of iron keeps a field out.

## The magnetized sphere

A sphere of radius $a$ with a uniform $\mathbf{M}$ along $z$ has no magnetic charge in its volume and $\sigma_\mathrm{m} = M\cos\theta$ on its surface. That is the bound charge of the polarized sphere of @der:fim-polarized-sphere with $M$ in place of $P$, so its $\mathbf{H}$ is the $\varepsilon_0\mathbf{E}$ of that sphere:
$$ \mathbf{H}_\text{in} = -\frac{\mathbf{M}}{3} , \qquad \mathbf{B}_\text{in} = \mu_0(\mathbf{H}_\text{in} + \mathbf{M}) = \frac23\,\mu_0\mathbf{M} . $$ {#eq:fim-magnetized-sphere}
Outside, $\mathbf{B} = \mu_0\mathbf{H}$ is the field of a dipole with the moment $\mathbf{m} = \tfrac43\pi a^3\mathbf{M}$ (@eq:mpl-magnetic-field), down to the surface.

The bound current gives the same result by another road. On the surface $\mathbf{K}_\mathrm{b} = \mathbf{M}\times\hat{\mathbf{n}} = M\sin\theta\,\hat{\boldsymbol{\phi}}$, the current of a charged spherical shell that spins about $z$. Its field is uniform inside and a dipole outside, and Chapter 4 finds it from the vector potential. Inside the sphere $\mathbf{B}$ points along $\mathbf{M}$ and $\mathbf{H}$ against it (@fig:fim-magnetized-sphere). At the poles $B_\perp$ is continuous: just outside the north pole the dipole field is $2\mu_0m/4\pi a^3 = \tfrac23\mu_0M$, the field inside. On the equator the field outside is $-\tfrac13\mu_0M$, half as large and pointing down.

::: figure fig:fim-magnetized-sphere {fig=e4-03-magnetized-sphere width=1}
A sphere with a uniform magnetization $\mathbf{M}$ upward. (a) The lines of $\mathbf{B}$: a dipole field outside, and a uniform field $\tfrac23\mu_0\mathbf{M}$ inside, pointing up, so that each line closes on itself. The bound current $M\sin\theta$ circles the sphere. (b) The lines of $\mathbf{H}$: the same lines outside, and a uniform $-\mathbf{M}/3$ inside, pointing down, from the magnetic charge $+M\cos\theta$ on the upper half to the $-M\cos\theta$ on the lower half.
:::

::: example ex:fim-ndfeb-sphere (An NdFeB sphere with $B_\mathrm{r} = 1.3$ T)
A ball of neodymium, iron and boron \qty{10}{mm} across is magnetized along $z$, with $B_\mathrm{r} = \qty{1.3}{T}$ and $\mu_\text{rec} = 1.05$ (@eq:fim-recoil). Find $H$, $B$ and $\mu_0M$ inside, the field just outside the pole and the equator, and the moment.

*Estimate.* If the material held $\mu_0M = B_\mathrm{r}$, @eq:fim-magnetized-sphere would give $B = \tfrac23 \times \qty{1.3}{T} = \qty{0.87}{T}$ and $H = -B_\mathrm{r}/3\mu_0 = \qty{-3.4e5}{A/m}$. The reverse field turns the moments a little, so $B$ should be a little less.

*Solution.* In the sphere $\mathbf{H} = -\mathbf{M}/3$, so $\mathbf{M} = -3\mathbf{H}$ and $B = \mu_0(H + M) = -2\mu_0H$. The material sets $B = B_\mathrm{r} + \mu_0\mu_\text{rec}H$. The two together give
$$ H = -\frac{B_\mathrm{r}}{\mu_0(2 + \mu_\text{rec})} = \qty{-3.39e5}{A/m} , \qquad B = \qty{0.852}{T} , \qquad \mu_0M = \qty{1.28}{T} . $$
Just outside the north pole the field is \qty{0.852}{T}, upward. Just outside the equator it is $-\tfrac13\mu_0M = \qty{-0.426}{T}$. The moment is $\tfrac43\pi a^3M = \qty{0.533}{A.m^2}$ with $a = \qty{5}{mm}$.

*Check.* The reverse field $\qty{3.39e5}{A/m}$ is about a third of $H_\mathrm{cJ}$, so the ball keeps its magnetization. The moment is twice that of the disc \qty{10}{mm} by \qty{3}{mm} of Chapter 2, \qty{0.244}{A.m^2} (@ex:mpl-disc-moment), for 2.2 times its volume.
:::

## The ellipsoid and its factor

A uniformly magnetized ellipsoid has a uniform $\mathbf{H}$ inside, as the sphere does. Along each of its axes the field inside is in proportion to $\mathbf{M}$.

::: definition def:fim-demagnetizing-factor (The demagnetizing factor)
For an ellipsoid magnetized uniformly along one of its axes, the field inside is
$$ \mathbf{H}_\text{in} = -N_\mathrm{d}\,\mathbf{M} , $$ {#eq:fim-demagnetizing}
and the number $N_\mathrm{d}$ is the **demagnetizing factor** of that axis. It depends on the proportions of the ellipsoid only, and the factors of the three axes add to 1.
:::

A sphere has $N_\mathrm{d} = \tfrac13$ along each axis. A long needle magnetized along its length has $N_\mathrm{d} \to 0$: its magnetic charges sit on two small ends far apart, and they make almost no field at its middle. A thin flat disc magnetized across its faces has $N_\mathrm{d} \to 1$, like the polarized slab of @sec:fim-polarization with $H = -M$ inside. For a spheroid with the axis of symmetry $c$ and the other two axes $a$, the factor along $c$ has a closed form [@osborn1945]. For a long spheroid with $r = c/a > 1$,
$$ N_\mathrm{d} = \frac{1}{r^2 - 1}\left[\frac{r}{\sqrt{r^2 - 1}}\,\ln\!\left(r + \sqrt{r^2 - 1}\right) - 1\right] , $$ {#eq:fim-prolate}
and for a flat one with $r < 1$,
$$ N_\mathrm{d} = \frac{1}{1 - r^2}\left[1 - \frac{r}{\sqrt{1 - r^2}}\,\arccos r\right] . $$ {#eq:fim-oblate}
A spheroid twice as long as it is wide has $N_\mathrm{d} = 0.174$, one ten times as long has $0.0203$, and a flat one with $c/a = 0.3$ has $0.661$ (@fig:fim-demag-factor).

::: figure fig:fim-demag-factor {fig=e4-03-demag-factor width=1}
The demagnetizing factor $N_\mathrm{d}$ of a spheroid along its axis of symmetry, against its proportions $c/a$ on a log scale from 0.01 to 100, from @eq:fim-prolate and @eq:fim-oblate. A flat disc ($c/a \to 0$) has $N_\mathrm{d} \to 1$, the sphere has $\tfrac13$, and a needle ($c/a \to \infty$) has $N_\mathrm{d} \to 0$. Small outlines of the shapes are drawn above the curve at $c/a = 0.1$, 1 and 10.
:::

The same factor holds for a polarized ellipsoid, with $\varepsilon_0\mathbf{E}_\text{in} = -N_\mathrm{d}\mathbf{P}$. In a uniform field $\mathbf{E}_0$, a linear dielectric ellipsoid then has
$$ \mathbf{E}_\text{in} = \frac{\mathbf{E}_0}{1 + N_\mathrm{d}(\varepsilon_\mathrm{r} - 1)} . $$ {#eq:fim-ellipsoid-field}
With $N_\mathrm{d} = \tfrac13$ this is the $3E_0/(\varepsilon_\mathrm{r} + 2)$ of the sphere (@eq:fim-dielectric-sphere). With $N_\mathrm{d} = 1$ it is the slab across the field, $E_0/\varepsilon_\mathrm{r}$, and with $N_\mathrm{d} = 0$ the slab along it, $E_0$. The bodies of @sec:fim-linear all lie on this one curve.

For soft iron in a uniform field $\mathbf{H}_0$ the same steps give $\mathbf{M} = \chi_m\mathbf{H}_0/(1 + N_\mathrm{d}\chi_m)$. A ball of iron with $\chi_m = 1000$ takes $M = 2.99H_0$, and with any large $\chi_m$ it cannot take more than $3H_0$. The field inside it is $3B_0$ at most. A spheroid of the same iron ten times as long as it is wide takes $M = 47.0H_0$ along its length. For a body of iron the shape, not the material, sets how strongly it is magnetized. That is why a core that should carry a large flux is long or closed in a ring, and why a compass needle is a needle.

## A bar and a disc

A cylinder is not an ellipsoid, and its $\mathbf{H}$ is not uniform. On its axis, at its centre, the magnetic charges $\pm M$ on its two faces make the field of two charged discs. For a cylinder of radius $a$ and length $h$ magnetized along its axis, that field is
$$ H_\text{c} = -N_\mathrm{c}M , \qquad N_\mathrm{c} = 1 - \frac{h/2}{\sqrt{(h/2)^2 + a^2}} . $$ {#eq:fim-cylinder-centre}
This $N_\mathrm{c}$ is the factor at the centre only. Toward the faces the reverse field grows. The disc magnet \qty{10}{mm} across and \qty{3}{mm} thick has $N_\mathrm{c} = 0.713$, near the $0.661$ of a flat spheroid with the same proportions. A rod \qty{3}{mm} across and \qty{30}{mm} long has $N_\mathrm{c} = 0.0050$.

## The working point of a magnet

In a magnet with no current round it, @eq:fim-demagnetizing gives $\mathbf{M} = -\mathbf{H}/N_\mathrm{d}$, and then $B = \mu_0(H + M)$ is
$$ B = -\mu_0\,\frac{1 - N_\mathrm{d}}{N_\mathrm{d}}\,H . $$ {#eq:fim-load-line}
This is a straight line through the origin in the second quadrant, the load line of the magnet. Its slope is set by the shape. The magnet works where the load line crosses the line of the material, @eq:fim-recoil (@fig:fim-working-point). A long rod has a steep load line and works near $B_\mathrm{r}$. A thin disc has a shallow one and works far down, with a large reverse field.

::: figure fig:fim-working-point {fig=e4-03-working-point width=1}
Three magnets of one material, with $B_\mathrm{r} = \qty{1.3}{T}$ and $\mu_\text{rec} = 1.05$, and their working points on the line of $B$ in the second quadrant. The load lines of @eq:fim-load-line pass through the origin. For the rod and the disc they use $N_\mathrm{c}$, the factor at the centre from @eq:fim-cylinder-centre. They are for a rod \qty{3}{mm} across and \qty{30}{mm} long ($N_\mathrm{c} = 0.0050$, $B = \qty{1.29}{T}$), a sphere ($N_\mathrm{d} = \tfrac13$, $B = \qty{0.852}{T}$) and a disc \qty{10}{mm} across and \qty{3}{mm} thick ($N_\mathrm{c} = 0.713$, $B = \qty{0.361}{T}$). The loop of $\mu_0M$ and its knee near $H_\mathrm{cJ}$ are drawn faintly for comparison.
:::

::: example ex:fim-disc-working-point (The working point of a disc magnet \qty{10}{mm} by \qty{3}{mm})
A disc of neodymium, iron and boron \qty{10}{mm} across and \qty{3}{mm} thick is magnetized across its faces, with $B_\mathrm{r} = \qty{1.3}{T}$ and $\mu_\text{rec} = 1.05$. Find $H$, $B$ and $\mu_0M$ at its centre, and the field just outside the centre of a face.

*Estimate.* The disc is thinner than it is wide, so $N_\mathrm{c}$ is near $\tfrac23$. The reverse field is then about $\tfrac23$ of $M$, about \qty{7e5}{A/m}, and $B$ is about a third of $B_\mathrm{r}$.

*Solution.* With $h/2 = \qty{1.5}{mm}$ and $a = \qty{5}{mm}$, @eq:fim-cylinder-centre gives $N_\mathrm{c} = 1 - 1.5/5.220 = 0.713$. The slope of the load line is $-\mu_0(1 - N_\mathrm{c})/N_\mathrm{c} = -0.403\,\mu_0$. With @eq:fim-recoil,
$$ H = -\frac{B_\mathrm{r}}{\mu_0(0.403 + \mu_\text{rec})} = \qty{-7.12e5}{A/m} , \qquad B = \qty{0.361}{T} , \qquad \mu_0M = \qty{1.26}{T} . $$
On the axis at a face, the charges of the near face give $\tfrac12M$, and those of the far face, at the distance $h$, take away part of it. The field just outside is
$$ B_\text{face} = \frac{\mu_0M}{2}\,\frac{h}{\sqrt{h^2 + a^2}} = \qty{0.323}{T} . $$

*Check.* $B_\perp$ is continuous at the face, so \qty{0.323}{T} is also the field just inside it, less than the \qty{0.361}{T} at the centre. The reverse field grows toward the faces, as it should. The reverse field of $\qty{7.1e5}{A/m}$ is within the $H_\mathrm{cJ}$ of the material, but not by much. Warm the disc in boiling water and $H_\mathrm{cJ}$ falls toward it, and a thin magnet of a low grade loses part of its magnetization.
:::

The magnet does not work at its remanence unless its load line is vertical, that is, unless its $N_\mathrm{d}$ is zero. A magnet in a closed ring of soft iron comes close to that. Cut a gap in the ring, and the gap acts like a shorter magnet, with a load line set by the lengths of the magnet and of the gap (@exr:fim-magnet-gap).

## The iron shield

A closed shell of soft iron in a uniform field keeps most of the field out of the space inside it. The lines of $\mathbf{B}$ that meet the shell bend into the iron, by @eq:fim-magnetic-refraction, and run round inside the wall to the far side, where they leave (@fig:fim-shield). For a spherical shell of inner radius $a$, outer radius $b$ and permeability $\mu_r$, the potential problem with three regions gives the field inside as a uniform $B_0/S$, with
$$ \frac{1}{S} = \frac{9\mu_r}{(2\mu_r + 1)(\mu_r + 2) - 2(a/b)^3(\mu_r - 1)^2} \approx \frac{1}{1 + 2\mu_rt/3a} , $$ {#eq:fim-shield}
where the second form holds for a thin wall $t = b - a$ and a large $\mu_r$. The shield factor grows with $\mu_r t/a$. The iron must be both thick and permeable, and the shield must be small.

A spherical shell of iron with $\mu_r = 1000$, \qty{10}{cm} across inside and with a wall \qty{1}{mm} thick, has $S = 13.8$ from the exact form. A wall of \qty{2}{mm} gives $S = 25.6$, and inside that shell the field of the Earth falls from about \qty{50}{\micro T} to about \qty{2}{\micro T}. Laboratories that need a field below a nanotesla use several shells inside one another, of nickel-iron alloys with $\mu_r$ far above that of iron.

::: figure fig:fim-shield {fig=e4-03-shield width=1}
A spherical shell of soft iron in a uniform field $B_0$ upward. (a) The lines of $\mathbf{B}$ for $\mu_r = 50$ and $a/b = 0.8$, so that the effect can be seen: the lines crowd into the wall and run round it, and only a few cross the space inside. (b) The shield factor $S$ against the thickness of the wall for a shell of inner radius \qty{5}{cm} and $\mu_r = 1000$, from @eq:fim-shield, with the thin-wall line $1 + 2\mu_rt/3a$.
:::

::: check chk:fim-demagnetization
1. A sphere is magnetized uniformly with $\mu_0M = \qty{1.2}{T}$. Find $B$ and $\mu_0H$ inside, and $B$ just outside the pole.
2. Show that the factors of a sphere, $\tfrac13$ along each axis, add to 1, and use the sum to find the factor of a long cylinder magnetized across its axis.
3. Two magnets of the same material have $N_\mathrm{d} = 0.1$ and $N_\mathrm{d} = 0.9$. Which one has the larger reverse field inside? Which one is closer to losing its magnetization?
:::
