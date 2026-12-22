---
title: The potential of continuous charges
---

Think back to the charged ring of Chapter 2. Each piece of it gave an arrow of field, and much of the work was to find the parts of the arrows that cancel. The potential of a piece is a number, not an arrow. So the sums for a rod, a ring and a disc become shorter, because nothing cancels by direction. At the end the field follows from the slope of $V$.

## The integral

Cut the body into small pieces $\mathrm{d}q$, as in @def:efl-charge-density. Each piece acts as a point charge, with the potential $k\,\mathrm{d}q/r$ at the distance $r$. By @eq:pot-superposition these numbers add, and the sum over the pieces becomes an integral:
$$ V = k\int \frac{\mathrm{d}q}{r} . $$ {#eq:pot-continuous}
Here $r$ is the distance from the piece to the point P, and $V = 0$ far away. Compare @eq:efl-continuous: there the integrand is a vector that changes direction from piece to piece. Here it is a number with a sign.

## A ring

::: derivation der:pot-ring (The potential on the axis of a ring)
A thin [ring]{.idx key="electric potential!of a ring"} of radius $R$ carries the charge $Q$. Take the point P on its axis at the distance $z$ from its centre, as in @fig:efl-ring-axis. Every piece $\mathrm{d}q$ of the ring is at the same distance $r = \sqrt{z^2 + R^2}$ from P, so $r$ comes out of the integral:
$$ V = \frac{k}{\sqrt{z^2 + R^2}}\int \mathrm{d}q = \frac{kQ}{\sqrt{z^2 + R^2}} . $$ {#eq:pot-ring}
:::

::: lean der:pot-ring
Lean checks this derivation for $R \ne 0$, with the charge $Q/(2\pi)$ for each unit of angle. With the integral of Mathlib over the ring, it shows @eq:pot-ring. Lean also checks @der:pot-disc for $z > 0$: the integral of $2\pi k\sigma s/\sqrt{z^2 + s^2}$ from $0$ to $R$ is $2\pi k\sigma(\sqrt{z^2 + R^2} - z)$. With $2\pi k = 1/(2\varepsilon_0)$, which Lean checks in @der:efl-disc, this is @eq:pot-disc.
:::

At the centre $V = kQ/R$, and far away $V \approx kQ/z$, the potential of a point charge. The slope gives the field along the axis:
$$ E_z = -\frac{\mathrm{d}V}{\mathrm{d}z} = \frac{kQz}{(z^2 + R^2)^{3/2}} , $$
which is @eq:efl-ring, found here in one line. The derivative along the axis gives only $E_z$. On the axis the other parts of the field are zero by symmetry, but to find them off the axis we would need $V$ off the axis too.

::: example ex:pot-ring (The potential of a ring)
Take the ring of @ex:efl-ring: $R = \qty{5.0}{cm}$ and $Q = \qty{10}{nC}$. Find the potential at its centre and on its axis $\qty{10}{cm}$ from the centre. A proton sits at rest at the centre. A small push along the axis sends it away. How fast is it far from the ring?

At the centre, by @eq:pot-ring with $z = 0$,
$$ V = \frac{kQ}{R} = \frac{\qty{8.99e9}{N m^2/C^2} \times \qty{1.0e-8}{C}}{\qty{0.050}{m}} = \qty{1.80e3}{V} . $$
At $z = \qty{0.10}{m}$ the distance to each piece is $\sqrt{0.10^2 + 0.050^2}\ \mathrm{m} = \qty{0.112}{m}$, and the potential on the axis is $V_z = \qty{804}{V}$. A point charge of $\qty{10}{nC}$ would give $\qty{899}{V}$ there. The slope of $V$ at this point gives $E_z = \qty{6.4e3}{V/m}$, as in @ex:efl-ring.

The proton falls from $\qty{1.80}{kV}$ to $V = 0$. By @eq:pot-energy-conservation it gains $\qty{1.80}{keV}$, or $\qty{2.88e-16}{J}$, so
$$ v = \sqrt{\frac{2K}{m_\mathrm{p}}} = \sqrt{\frac{2 \times \qty{2.88e-16}{J}}{\const[4]{m_p}}} = \qty{5.9e5}{m/s} . $$
At the centre the field is zero and the proton is at rest there. But the centre is the top of a hill of $V$ along the axis, so the rest is not stable.
:::

@fig:pot-ring-disc (a) shows $V$ along the axis and (b) the field taken from its slope. @fig:pot-ring-map shows the equipotentials of the ring in a plane through the axis. The centre is a saddle, as in @ex:pot-saddle: along the axis $V$ has its largest value there, and in the plane of the ring its smallest. So the equipotential through the centre crosses itself.

::: figure fig:pot-ring-disc {fig=e1-04-ring-disc width=1 interactive=ring-disc-potential}
(a) The potential on the axis of the ring of @ex:pot-ring ($R = \qty{5.0}{cm}$) and the disc of @ex:pot-disc ($R = \qty{10}{cm}$), both with $Q = \qty{10}{nC}$. Both start at $\qty{1.80}{kV}$ at the centre and approach $kQ/z$ (dashed) far away. The points mark $z = \qty{10}{cm}$. (b) The field $E_z = -\mathrm{d}V/\mathrm{d}z$, computed from the slopes of the curves in (a). It agrees with @eq:efl-ring and @eq:efl-disc.
:::

::: figure fig:pot-ring-map {fig=e1-04-ring-map width=1}
Equipotentials (dashed) and field lines (solid) in a plane through the axis, computed from @eq:pot-continuous. (a) A ring, which cuts the plane at two points. The darker equipotential, $V = kQ/R$, passes through the centre and crosses itself there. (b) A disc with an even charge. The equipotentials cross the disc: it is not an equipotential, with $V = \sigma R/2\varepsilon_0$ at the centre and $2/\pi$ of this at the rim.
:::

## A disc

::: derivation der:pot-disc (The potential on the axis of a disc)
A thin [disc]{.idx key="electric potential!of a disc"} of radius $R$ carries the charge $\sigma$ per area. Cut it into rings, as in @fig:efl-disc-rings. The ring of radius $s$ and width $\mathrm{d}s$ carries $\mathrm{d}q = 2\pi\sigma s\,\mathrm{d}s$, and by @eq:pot-ring it gives $\mathrm{d}V = k\,\mathrm{d}q/\sqrt{z^2 + s^2}$ at P. Then
$$ V = \int_0^R \frac{2\pi k\sigma s\,\mathrm{d}s}{\sqrt{z^2 + s^2}} = 2\pi k\sigma\left[\sqrt{z^2 + s^2}\right]_0^R . $$
With $2\pi k = 1/(2\varepsilon_0)$, for $z \ge 0$,
$$ V = \frac{\sigma}{2\varepsilon_0}\left(\sqrt{z^2 + R^2} - z\right) . $$ {#eq:pot-disc}
:::

Check the limits. Far away, $\sqrt{z^2 + R^2} \approx z + R^2/(2z)$, so $V \approx \sigma R^2/(4\varepsilon_0 z) = kQ/z$ with $Q = \sigma\pi R^2$. At the centre $V = \sigma R/(2\varepsilon_0)$, and close to it $V \approx \sigma R/(2\varepsilon_0) - \sigma z/(2\varepsilon_0)$. The potential falls along a straight line, so the field there is the uniform $\sigma/2\varepsilon_0$ of a plane, @eq:efl-plane. The slope at any $z$ gives @eq:efl-disc (@exr:pot-disc-limits).

::: example ex:pot-disc (The potential of a disc)
Take the disc of @ex:efl-disc: $R = \qty{10}{cm}$ and $Q = \qty{10}{nC}$, so $\sigma = \qty{3.183e-7}{C/m^2}$ and $\sigma/2\varepsilon_0 = 2\pi k\sigma = 2kQ/R^2 = \qty{1.798e4}{V/m}$. Find the potential at its centre, at $z = \qty{10}{cm}$ and at $z = \qty{1.0}{m}$ on its axis.

By @eq:pot-disc, at the centre
$$ V = \frac{\sigma R}{2\varepsilon_0} = \qty{1.798e4}{V/m} \times \qty{0.10}{m} = \qty{1.80e3}{V} . $$
At $z = \qty{0.10}{m}$ the bracket is $(\sqrt{0.020} - 0.10)\ \mathrm{m} = \qty{0.04142}{m}$, and $V_z = \qty{745}{V}$. A point charge would give $\qty{899}{V}$. At $z = \qty{1.0}{m}$ the bracket is $\qty{0.004988}{m}$, and $V_z = \qty{89.7}{V}$, within 0.3 % of the point charge, $\qty{89.9}{V}$.

The disc has twice the radius of the ring of @ex:pot-ring and the same charge, yet the two centres have the same potential, $\qty{1.80}{kV}$. On the disc the average of $1/s$ over the charge is $2/R$, so its centre has $V = 2kQ/R$.
:::

## A sphere

For a sphere we know the field from Chapter 3, so we integrate the field instead of the charge, with @eq:pot-difference and $V = 0$ far away. A [thin shell]{.idx key="electric potential!of a shell"} of radius $R$ with the charge $Q$ has the field $kQ/r^2$ outside and no field inside (@der:gau-shell). Outside, the integral from far away is the one of a point charge, $V = kQ/r$. Inside, $\mathbf{E} = \mathbf{0}$, so $V$ does not change from its value at the surface:
$$ V = \frac{kQ}{R} \quad (r \le R) , \qquad V = \frac{kQ}{r} \quad (r \ge R) . $$ {#eq:pot-shell}
Inside the shell the field is zero, but the potential is not. A charge inside feels no force, but it took work to bring it in. All of that work was done on the way to the surface.

A [ball]{.idx key="electric potential!of a charged ball"} of radius $R$ with the charge $Q$ spread evenly through its volume has the field $E = kQr/R^3$ inside, @eq:gau-ball-inside. Start at the surface, where $V = kQ/R$, and go in:
$$ V(r) = \frac{kQ}{R} - \int_R^r \frac{kQr'}{R^3}\,\mathrm{d}r' = \frac{kQ}{R} + \frac{kQ(R^2 - r^2)}{2R^3} = \frac{kQ\,(3R^2 - r^2)}{2R^3} \quad (r \le R) . $$ {#eq:pot-ball}
The potential is largest at the centre, $3kQ/(2R)$, one and a half times its value at the surface.

::: example ex:pot-ball (The potential of a charged ball)
Take the plastic ball of @ex:gau-ball: $R = \qty{0.050}{m}$, with $Q = \qty{20}{nC}$ spread through its volume. Find the potential at its surface, at its centre and $\qty{0.10}{m}$ from its centre.

At the surface,
$$ V = \frac{kQ}{R} = \frac{\qty{8.99e9}{N m^2/C^2} \times \qty{2.0e-8}{C}}{\qty{0.050}{m}} = \qty{3.60e3}{V} . $$
By @eq:pot-ball the centre has $3kQ/(2R) = \qty{5.39e3}{V}$, 1.5 times this. At $\qty{0.10}{m}$, twice the radius, $V = kQ/r = \qty{1.80e3}{V}$. If the same charge sat on a thin shell of the same radius, the potential inside would be $\qty{3.60e3}{V}$ everywhere, @fig:pot-sphere-potential.
:::

::: figure fig:pot-sphere-potential {fig=e1-04-sphere-potential width=1 interactive=charged-sphere}
A shell (dashed) and a ball (solid) of radius $R = \qty{5.0}{cm}$, each with $\qty{20}{nC}$, as in @ex:pot-ball. (a) The potential is flat inside the shell and a dome inside the ball, $\qty{5.39}{kV}$ at the centre. Outside both are $kQ/r$. (b) The field. It jumps at the surface of the shell, where the charge sits. In the ball it rises along a straight line to $\qty{71.9}{kV/m}$ at the surface. In both, $E$ is minus the slope of $V$.
:::

## A line and a rod

A [long straight line]{.idx key="electric potential!of a line charge"} with the charge $\lambda$ per length has the field $E = 2k\lambda/r$, @eq:gau-line. Between the distances $a$ and $b$ from the line, @eq:pot-difference gives
$$ V_a - V_b = \int_a^b \frac{2k\lambda}{r}\,\mathrm{d}r = 2k\lambda\ln\frac{b}{a} = \frac{\lambda}{2\pi\varepsilon_0}\ln\frac{b}{a} . $$ {#eq:pot-line}
Here we cannot put $V = 0$ far away. As $b$ grows, $\ln b$ grows without limit, because a line without end carries a charge without limit. So for a line we choose the zero at some distance, for example at the outer tube of a cable.

::: example ex:pot-coax (The voltage of a coaxial cable)
Take the coaxial cable of @ex:gau-coax: a wire of radius $a = \qty{1.0}{mm}$ inside a tube of radius $b = \qty{3.5}{mm}$, with $\lambda = \qty{5.0}{nC/m}$ on the wire and $-\lambda$ on the tube. Find the potential difference between the wire and the tube.

Between them the field is that of the wire, so by @eq:pot-line
$$ V_a - V_b = 2 \times \qty{8.99e9}{N m^2/C^2} \times \qty{5.0e-9}{C/m} \times \ln 3.5 = \qty{113}{V} . $$
So the wire is $\qty{113}{V}$ above the tube. Its charge per length grows in proportion to the voltage, a relation that Chapter 5 calls the capacitance of the cable. @fig:pot-coax shows the equipotentials and the potential.
:::

::: figure fig:pot-coax {fig=e1-04-coax width=1}
The coaxial cable of @ex:pot-coax, with $a = \qty{1.0}{mm}$, $b = \qty{3.5}{mm}$ and the tube at $V = 0$. (a) The end view. The equipotentials (dashed) are \qty{20}{V} apart and lie closer together near the wire, where the field is strongest. (b) The potential is \qty{113}{V} in the wire, falls as $\ln(b/r)$ between the wire and the tube, and is zero outside the tube. A wire without the tube (dashed) has the same curve up to $r = b$, but its potential keeps falling without limit.
:::

A [rod]{.idx key="electric potential!of a rod"} of finite length $L$ with the charge $\lambda$ per length has a potential in closed form (@exr:pot-rod-ellipse). At a point at the distances $r_1$ and $r_2$ from the two ends,
$$ V = k\lambda\ln\frac{r_1 + r_2 + L}{r_1 + r_2 - L} . $$ {#eq:pot-rod}
In this result $V$ depends only on the sum $r_1 + r_2$. All points with one value of $r_1 + r_2$ make an ellipse with its foci at the ends of the rod. So the equipotentials of a rod are ellipses in a plane through the rod, @fig:pot-rod-map, and the field lines are the hyperbolas with the same foci. Close to the rod the ellipses are long and thin, like the cylinders round a line. Far away they become circles, as round a point charge.

::: figure fig:pot-rod-map {fig=e1-04-rod-map width=1}
The rod of @ex:efl-rod, $\qty{20}{cm}$ long with $\qty{10}{nC}$. The equipotentials (dashed) from @eq:pot-rod are ellipses with their foci at the ends of the rod, here at 0.4 to 2.5 kV. The field lines (solid) are hyperbolas with the same foci. At the point P, $\qty{5.0}{cm}$ from the middle of the rod, $V = \qty{1.30}{kV}$, and the slope of $V$ there gives the field $\qty{1.6e4}{V/m}$ of @ex:efl-rod.
:::

::: check chk:pot-continuous
1. A thin rod bent into a half circle of radius $R$ carries the charge $Q$. Find the potential at the centre of the circle. Why is this easier than finding the field there?
2. The field at the centre of a charged ring is zero. Is the potential zero there?
3. A long wire carries $\lambda = \qty{2.0}{nC/m}$. Find the potential difference between two points $\qty{1.0}{cm}$ and $\qty{4.0}{cm}$ from it.
:::
