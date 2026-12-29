---
title: The kinetic energy of a body
---

A tossed phone moves and turns at once. For a body that moves in a plane, M1 split the kinetic energy into two parts (@eq:kinetic-energy-split). One is for the centre of mass and one is for the turn. This section makes the split for any motion in space. It then holds the angular momentum fixed. How much energy can a body have with a given angular momentum? The answer settles the question of the book. It also draws the paths that the angular momentum can take inside a free body.

## Moving and turning

Take the centre of mass as the point $C$ of @eq:rgd-velocity, and write each bit of mass at $\mathbf{r} = \mathbf{r}_\mathrm{cm} + \mathbf{s}$. It moves with $\mathbf{v}_\mathrm{cm} + \boldsymbol\omega\times\mathbf{s}$. Square this and add over the body:

$$ K = \tfrac12Mv_\mathrm{cm}^2 + \mathbf{v}_\mathrm{cm}\cdot\Bigl(\boldsymbol\omega\times\sum m\,\mathbf{s}\Bigr) + \tfrac12\sum m\,\lvert\boldsymbol\omega\times\mathbf{s}\rvert^2 . $$

The middle term is zero, because $\sum m\,\mathbf{s} = \mathbf{0}$ about the centre of mass. The last term is the energy of a turn about the centre, which @eq:rgd-energy gave. So

$$ K = \tfrac12Mv_\mathrm{cm}^2 + \tfrac12\,\boldsymbol\omega\cdot\mathsf{I}_\mathrm{cm}\boldsymbol\omega . $$ {#eq:rgd-split}

The split holds only about the centre of mass. About another point the middle term stays. The one exception is a point $O$ of the body that is at rest, a pivot. Then $K = \tfrac12\boldsymbol\omega\cdot\mathsf{I}_O\boldsymbol\omega$ with the tensor about $O$, and @eq:rgd-parallel turns this into @eq:rgd-split.

For the wheel of @ex:rgd-wheel the turn of the bend adds little. Treat the wheel as a uniform disc of \qty{15}{kg}. The spin of \qty{50}{rad/s} about the axle gives \qty{844}{J}, while the turn of \qty{0.30}{rad/s} about a diameter gives \qty{0.015}{J}. The motion of the hub adds \qty{1688}{J}.

## The energy for a given angular momentum

In the principal axes, $L_i = I_i\omega_i$. Put $\omega_i = L_i/I_i$ into @eq:rgd-principal:

$$ K = \frac{L_1^2}{2I_1} + \frac{L_2^2}{2I_2} + \frac{L_3^2}{2I_3} . $$ {#eq:rgd-energy-l}

This is $p^2/2m$ with one mass for each axis. Fix the size $L$ of the angular momentum. The energy is then largest when $\mathbf{L}$ lies along the axis of the least moment, and smallest along the axis of the greatest moment:

$$ \frac{L^2}{2I_3} \le K \le \frac{L^2}{2I_1} . $$

The derivative of @eq:rgd-energy-l is $\partial K/\partial L_i = L_i/I_i = \omega_i$. So the spin is the gradient of the energy in the space of $\mathbf{L}$, in the same way as $v = \partial K/\partial p$ for a particle.

::: example ex:rgd-book (The book with one angular momentum)
*Problem.* The book of @fig:rgd-predict has $M = \qty{0.80}{kg}$ and the sides \qty{24}{cm} along the spine, \qty{17}{cm} across the cover and \qty{3.0}{cm} through the pages. It is tossed three times with $L = \qty{0.020}{kg m^2/s}$, once about each axis. Find the kinetic energy and the rate of turning of each toss.

*Estimate.* A box has its least moment about its longest side and its greatest moment through its thinnest side. So the spin about the spine has the most energy, and the spin through the pages has the least.

*Solution.* By @eq:tns-box, F4 found $I_1 = \qty{1.99e-3}{kg m^2}$ along the spine, $I_2 = \qty{3.90e-3}{kg m^2}$ across the cover and $I_3 = \qty{5.77e-3}{kg m^2}$ through the pages. With $K = L^2/2I$ and $\omega = L/I$,
$$ K_1 = \qty{0.101}{J} ,\ \omega_1 = \qty{10.1}{rad/s} ; \qquad K_2 = \qty{0.051}{J} ,\ \omega_2 = \qty{5.1}{rad/s} ; \qquad K_3 = \qty{0.035}{J} ,\ \omega_3 = \qty{3.5}{rad/s} . $$
The spin about the spine has 2.9 times the energy of the spin through the pages. It is also 2.9 times as fast.

*Check.* Both $K = \tfrac12L\omega$ and $\omega$ grow as $1/I$ for a fixed $L$, so their ratios must agree, as they do. The largest of the three energies is that of a fall of the book by \qty{1.3}{cm}. The units: $(\unit{kg m^2/s})^2/\unit{kg m^2} = \unit{J}$.
:::

So the spin with the most energy is also the fastest one, the answer to the question of the book. The question was not idle. A body that loses a little energy in the air, through a wobbling page or a flexing part, keeps its angular momentum. It must slide toward the axis of the greatest moment, where the energy for that $L$ is least.

## Two surfaces in the body

Now let the body fly freely. Its angular momentum $\mathbf{L}$ stays the same in the room. Its energy stays the same too, since no force does work on the turn. How does $\mathbf{L}$ look from the body? It moves, because the body turns under it. Two rules hold for its parts in body axes. The length of $\mathbf{L}$ is the same in any axes, so $L_1^2 + L_2^2 + L_3^2 = L^2$, a sphere. By @eq:rgd-energy-l, $\mathbf{L}$ also lies on an ellipsoid with the half axes $\sqrt{2KI_1}$, $\sqrt{2KI_2}$ and $\sqrt{2KI_3}$. So the tip of $\mathbf{L}$ runs along a curve where the sphere and the ellipsoid cross (@fig:rgd-ellipsoid).

::: figure fig:rgd-ellipsoid {fig=m3-07-ellipsoid interactive=rgd-ellipsoid width=0.8}
The energy ellipsoid of the book in the space of $\mathbf{L}$. On it lie the curves on which the tip of $\mathbf{L}$ can run, one for each size of $L$. Near the axis of the least moment (1) and near the axis of the greatest moment (3) the curves are small loops. Through the middle axis (2) run two curves that cross there, in two planes $59.9^\circ$ from axis 1. They split the loops round axis 1 from the loops round axis 3. The dashed parts of the crossing curves lie on the far side of the ellipsoid.
:::

Hold the energy fixed and let $L$ grow from its least value $\sqrt{2KI_1}$. At first the sphere touches the ellipsoid only at the two ends of axis 1, and the crossing is two small loops round them. At the largest value $\sqrt{2KI_3}$ it touches only at the ends of axis 3. In between, at $L^2 = 2KI_2$, the sphere passes through the ends of axis 2. Take twice @eq:rgd-energy-l and subtract the sphere divided by $I_2$:

$$ L_1^2\Bigl(\frac{1}{I_1} - \frac{1}{I_2}\Bigr) - L_3^2\Bigl(\frac{1}{I_2} - \frac{1}{I_3}\Bigr) = 2K - \frac{L^2}{I_2} . $$ {#eq:rgd-separatrix}

When the right side is zero, the left side splits into two factors of the first degree. The crossing is then two planes through axis 2, which cut the sphere along two great circles. For the book they lie at $\arctan 1.72 = 59.9^\circ$ from axis 1.

The paths tell a story before any equation of motion. A spin close to axis 1 or axis 3 keeps $\mathbf{L}$ on a small loop, so the body only wobbles. A spin close to axis 2 puts $\mathbf{L}$ on a path near the crossing curves. Those curves lead from one end of axis 2 to the other end, so the body turns over. That is the phone of @fig:rgd-opening. Spun at \qty{10}{rad/s} about axis 2 only, it has $L = \qty{3.113e-3}{kg m^2/s}$ and $2K = L^2/I_2 = \qty{0.0311}{J}$. The bounds for this $L$ run from $L^2/I_3 = \qty{0.0253}{J}$ to $L^2/I_1 = \qty{0.131}{J}$, and the toss sits on the curves that cross. How fast it leaves axis 2 needs the equations of motion of @sec:rgd-euler-equations, and @sec:rgd-intermediate-axis works it out.

## Poinsot's picture

The same idea gives a picture of the motion in the room. Put the energy in the space of $\boldsymbol\omega$: the surface $\boldsymbol\omega\cdot\mathsf{I}\boldsymbol\omega = 2K$ is the **ellipsoid of inertia** of F4 (@sec:tns-inertia), scaled by $\sqrt{2K}$. It is fixed in the body and turns with it. Its normal at the point $\boldsymbol\omega$ is the gradient $2\mathsf{I}\boldsymbol\omega = 2\mathbf{L}$. So the plane that touches the ellipsoid at $\boldsymbol\omega$ is at right angles to $\mathbf{L}$. Its distance from the centre is $\boldsymbol\omega\cdot\mathbf{L}/L = 2K/L$.

For a free body both $\mathbf{L}$ and $2K/L$ stay the same. So the touching plane is fixed in the room. The point where it touches is $\boldsymbol\omega$, which lies on the axis of the turn. The points of the body on that axis are at rest. So the ellipsoid of inertia rolls on a fixed plane without slipping, while its centre stays at the centre of mass. This is Poinsot's picture of a free body. Each wobble of a free body, however odd it looks, is this one ellipsoid rolling on this one plane.

::: check chk:rgd-kinetic-energy
1. A solid ball of mass $M$ and radius $R$ rolls without slipping at speed $v$. Use @eq:rgd-split to find its kinetic energy.
2. A body has $I_1 = 1$, $I_2 = 2$ and $I_3 = 3$, in units of \unit{kg m^2}, and $L = \qty{6}{kg m^2/s}$. Between which bounds does its kinetic energy lie?
3. In @ex:rgd-book, the book loses energy slowly while it flies, and keeps its $L$. About which axis does it end up spinning, and at what rate?
4. Why must the touching plane in Poinsot's picture stay at the same distance from the centre?
:::
