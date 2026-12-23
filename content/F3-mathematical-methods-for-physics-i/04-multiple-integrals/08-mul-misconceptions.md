---
title: Misconceptions
---

Many students can do a multiple integral and still hold one of these six wrong ideas about it. Each one comes with the evidence against it.

::: misconception mis:mul-polar-element (In polar coordinates the area element is dr dφ)
The small box between $r$ and $r + \mathrm{d}r$ and between $\varphi$ and $\varphi + \mathrm{d}\varphi$ has the sides $\mathrm{d}r$ and $r\,\mathrm{d}\varphi$, so $\mathrm{d}A = r\,\mathrm{d}r\,\mathrm{d}\varphi$ (@eq:mul-polar-element). Leave out the $r$ and the "area" of a disc comes out as $\int_0^{2\pi}\int_0^R \mathrm{d}r\,\mathrm{d}\varphi = 2\pi R$, a length. The units show that mistake. They do not show it in the moment of inertia of a disc, where the $r$ is missing from the mass as well. The factor then comes out as $\tfrac13$ instead of $\tfrac12$. The same holds in three dimensions: the element has $s$ in cylindrical coordinates and $r^2\sin\theta$ in spherical ones, the Jacobians of @sec:mul-jacobian.
:::

::: misconception mis:mul-cm-on-body (The centre of mass lies on the body)
The centre of mass is an average position, and an average can fall where there is no mass. A ring has its centre of mass in the empty middle. A wire bent into a half circle of radius $R$ has its centre of mass at $2R/\pi = 0.637R$ from the centre, inside the half circle and off the wire (@sec:mul-polar). Cut an L from card, with two arms \qty{10}{cm} long on the outside and \qty{2}{cm} wide. Its centre of mass is \qty{3.22}{cm} from both outer edges, but the card ends \qty{2}{cm} from them (@fig:mul-misc-off-body). A high jumper who bends over the bar can pass it with the centre of mass below the bar (@exr:mul-high-jump).
:::

::: figure fig:mul-misc-off-body {fig=f3-04-misc-off-body width=0.9}
Three bodies whose centre of mass (accent dot) is off the body. A ring has it at its centre, and a wire bent into a half circle of radius $R$ at $2R/\pi$ from the centre. An L of card with arms \qty{10}{cm} long and \qty{2}{cm} wide has it at $(3.22, 3.22)$ cm from the outer corner, in the empty corner of the L.
:::

::: misconception mis:mul-order-limits (Swapping the order of integration means swapping the integrals)
When the order changes, the limits change, and they must be read again from the picture (@sec:mul-double). Over the triangle $0 \le y \le x \le 1$, with $x$ and $y$ as pure numbers, $\int_0^1\int_0^x y\,\mathrm{d}y\,\mathrm{d}x = \tfrac16$. Swap the two integrals and the letters in the limits, and you find $\int_0^1\int_0^y y\,\mathrm{d}x\,\mathrm{d}y = \tfrac13$. That is the integral over the other half of the square, $x \le y$. The right limits for $x$ at a fixed $y$ run from the slanted edge to the right edge, and $\int_0^1\int_y^1 y\,\mathrm{d}x\,\mathrm{d}y = \tfrac16$ again. Only for a rectangle are the limits of both orders the same numbers.
:::

::: misconception mis:mul-heavier-slower (A heavier body always rolls slower)
In @eq:mul-rolling of @sec:mul-cylindrical-spherical the mass and the radius cancel, and only the factor $\beta$ is left. A steel ball and a glass marble take the same \qty{1.81}{s} down the slope of @ex:mul-rolling-race, if they roll without slipping, and so does a uniform ball of any size. A heavy ring loses to a light disc. A full can and an empty can do roll at different speeds. The reason is not the weight: the thin soup in the full can hardly turns with it (@sec:mul-cylindrical-spherical).
:::

::: misconception mis:mul-centre-larger (Where the mass sits does not matter for the moment of inertia)
The moment of inertia weighs each piece of mass with the square of its distance from the axis (@eq:mul-plate-inertia). For the same mass and radius, a ring has $I = MR^2$, a disc $\tfrac12 MR^2$, a ball $\tfrac25 MR^2$ and the Earth $0.3307\,MR^2$. Mass at the rim counts fully, and mass near the axis hardly counts at all. That is why a skater spins faster with the arms pulled in. It is also why the moment of inertia of the Earth tells us about its core (@sec:mul-earth), which the mass by itself cannot do.
:::

::: misconception mis:mul-inertia-axis (A body has one moment of inertia)
A moment of inertia belongs to a body and an axis. A uniform disc has $\tfrac12 MR^2$ about its axis (@sec:mul-polar), $\tfrac14 MR^2$ about a diameter, and $\tfrac32 MR^2$ about an axis at a right angle to it through a point of the rim (@fig:mul-misc-axis). A rod of length $\ell$ has $M\ell^2/12$ about its middle and $M\ell^2/3$ about one end, four times as much. Always name the axis, and use the parallel-axis rule of @exr:mul-parallel-axis to move it.
:::

::: figure fig:mul-misc-axis {fig=f3-04-misc-axis width=0.9}
One uniform disc and three axes. About the axis through the centre at a right angle to the disc, $I = \tfrac12 MR^2$; about a diameter, $\tfrac14 MR^2$; about a parallel axis through the rim, $\tfrac32 MR^2$ (accent). The bars below show the three factors 0.25, 0.5 and 1.5 on one scale.
:::
