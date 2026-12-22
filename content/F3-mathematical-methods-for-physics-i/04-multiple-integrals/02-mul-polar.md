---
title: Polar coordinates
---

Cover a round table with small square tiles, and the edge never comes out right: some tiles stick out, and gaps stay open. Small rectangles fit a disc, a ring or the round spot of a laser beam just as badly. On a round plate the natural coordinates are the distance $r$ from the centre and the angle $\varphi$ from the $x$ axis. This section finds the area element in these coordinates from a picture. We then use it for the disc and the ring of the opening and for the half disc. At the end it solves an integral that cannot be done in $x$ only.

## The polar element

A point of the plane has the polar coordinates $r$ and $\varphi$, with
$$ x = r\cos\varphi , \qquad y = r\sin\varphi , $$ {#eq:mul-polar}
$r \ge 0$, and $\varphi$ from 0 to $2\pi$. Lines of constant $r$ are circles round the origin, and lines of constant $\varphi$ are rays from it, like the threads of a spider's web. Together they cut the plane into small pieces, each between two arcs and two rays (@fig:mul-polar-element). Take the piece between the radii $r$ and $r + \mathrm{d}r$ and the angles $\varphi$ and $\varphi + \mathrm{d}\varphi$. Along a ray its side is $\mathrm{d}r$. Along the arc its side is the radius times the angle, $r\,\mathrm{d}\varphi$, because an angle in radians is an arc divided by its radius. For small $\mathrm{d}r$ and $\mathrm{d}\varphi$ the piece is a rectangle with these two sides, so
$$ \mathrm{d}A = r\,\mathrm{d}r\,\mathrm{d}\varphi . $$ {#eq:mul-polar-element}
The factor $r$ is what matters here. Two pieces with the same $\mathrm{d}r$ and $\mathrm{d}\varphi$ do not have the same area. The piece at twice the radius has twice the arc, so twice the area. Near the centre the pieces are thin wedges, and far out they are wide.

::: figure fig:mul-polar-element {fig=f3-04-polar-element width=0.85 interactive=polar-element}
The polar element between the radii $r$ and $r + \mathrm{d}r$ and the angles $\varphi$ and $\varphi + \mathrm{d}\varphi$ (accent), with its sides $\mathrm{d}r$ along the ray and $r\,\mathrm{d}\varphi$ along the arc. A second element with the same $\mathrm{d}r$ and $\mathrm{d}\varphi$ at half the radius has half the area. On the site sliders set $r$ and $\varphi$, the element moves and grows with $r$, and a readout gives its area $r\,\mathrm{d}r\,\mathrm{d}\varphi$ next to the area of the exact curved piece.
:::

The picture also shows what the formula leaves out. The exact piece is a part of an annulus, and its area is $\tfrac12\left((r + \mathrm{d}r)^2 - r^2\right)\mathrm{d}\varphi = \left(r + \tfrac12\mathrm{d}r\right)\mathrm{d}r\,\mathrm{d}\varphi$. The term $\tfrac12\mathrm{d}r$ is small next to $r$, and in the limit it drops out of the integral. At the centre, $r = 0$, the piece is a triangle and not a rectangle, but its area goes to zero, so it adds nothing. As a test, add all the elements of a disc of radius $R$:
$$ A = \int_0^{2\pi} \int_0^R r\,\mathrm{d}r\,\mathrm{d}\varphi = 2\pi \cdot \frac{R^2}{2} = \pi R^2 . $$ {#eq:mul-disc-area}
This is the area of the disc. In @sec:mul-double the same area needed a substitution with a sine. Here the limits are constants, and the integrals over $r$ and over $\varphi$ separate.

If you forget the factor $r$, the units show the mistake at once. The result, $\int_0^{2\pi}\int_0^R \mathrm{d}r\,\mathrm{d}\varphi = 2\pi R$, is in metres: it is the length of the rim, not an area. An area element needs a length times a length. An angle has no unit, so $\mathrm{d}r\,\mathrm{d}\varphi$ has only one length, and $r$ brings the other.

## A disc as rings

A sliced onion shows rings. Any body that looks the same at every angle can be cut in this way: the integral over $\varphi$ gives $2\pi$ at once, and a sum of thin rings is left. A ring of radius $r$ and width $\mathrm{d}r$ has the length $2\pi r$, so its area is
$$ \mathrm{d}A = 2\pi r\,\mathrm{d}r . $$ {#eq:mul-ring-element}
This is @eq:mul-polar-element added round the circle. It explains panel (b) of @fig:mul-opening: in a uniform disc the mass between $r$ and $r + \mathrm{d}r$ grows in proportion to $r$, because the rings get longer. Half of the mass of a disc lies outside the radius $R/\sqrt2 = 0.71\,R$, and only a quarter lies inside $R/2$ (@fig:mul-disc-rings).

::: figure fig:mul-disc-rings {fig=f3-04-disc-rings width=0.85}
A disc of radius $R$ cut into eight rings of equal width. The ring at radius $r$ (accent) has the length $2\pi r$ and the width $\mathrm{d}r$. The outer ring has 15 times the area of the inner one. The dashed circle at $R/\sqrt2$ splits the area into two equal halves.
:::

::: example ex:mul-disc-ring (A disc and a ring)
A disc and a thin ring each have the mass $M = \qty{0.50}{kg}$ and the radius $R = \qty{0.10}{m}$. Find the moment of inertia of each about the axis through the centre at a right angle to its plane.

*Estimate.* All of the mass of the ring is at the distance $R$, so its moment of inertia is $MR^2 = \qty{5.0e-3}{kg m^2}$. The mass of the disc is at all distances up to $R$, so its moment of inertia is smaller.

*Ring.* With the mass per length $\lambda = M/(2\pi R)$, a piece of the ring of length $R\,\mathrm{d}\varphi$ has the mass $\lambda R\,\mathrm{d}\varphi$, and each piece is at the distance $R$:
$$ I_\mathrm{ring} = \int_0^{2\pi} R^2 \lambda R\,\mathrm{d}\varphi = 2\pi\lambda R^3 = MR^2 , $$
so $I_\mathrm{ring} = MR^2 = \qty{5.0e-3}{kg m^2}$.

*Disc.* The disc is uniform, with the mass per area $\sigma = M/(\pi R^2)$. By @eq:mul-plate-inertia with $x^2 + y^2 = r^2$ and the element @eq:mul-polar-element,
$$ I_\mathrm{disc} = \int_0^{2\pi} \int_0^R r^2\,\sigma\,r\,\mathrm{d}r\,\mathrm{d}\varphi = 2\pi\sigma \frac{R^4}{4} = \frac{\pi\sigma R^4}{2} . $$
With $\sigma \pi R^2 = M$ this is $\tfrac12 MR^2$, so $I_\mathrm{disc} = \tfrac12 MR^2 = \qty{2.50e-3}{kg m^2}$.

*Check.* The disc has half the moment of inertia of the ring of the same mass and radius, and both answers have the unit $\mathrm{kg\,m^2}$. The factor $\tfrac12$ comes from the factor $r$ of the element: with it, the integrand grows as $r^3$, and the outer rings count most. A disc with $I = \tfrac12 MR^2$ turns as easily as a ring of the same mass with the radius $R/\sqrt2$.
:::

Here is the reason why the coin beats the ring. A ring is twice as hard to spin as a disc of the same mass and radius: the same torque gives it half the angular acceleration. @sec:mul-cylindrical-spherical turns this into the result of the race.

## The centre of mass of a half disc

Counting squares gave the balance point of a half disc nearly right. An integral gives it exactly, and in polar coordinates the work is short. The half disc of @sec:mul-double is the region $0 \le r \le R$, $0 \le \varphi \le \pi$, with constant limits. Its height above the diameter is $y = r\sin\varphi$.

::: example ex:mul-half-disc (The centre of mass of a half disc)
A uniform half disc has the radius $R = \qty{0.050}{m}$. Find the height of its centre of mass above the straight edge.

*Estimate.* The half disc is widest at the straight edge, so its centre of mass is below the middle height $R/2 = \qty{0.025}{m}$.

*Moment.* The integral of $y$ over the area is
$$ \int_0^{\pi} \int_0^R r\sin\varphi \; r\,\mathrm{d}r\,\mathrm{d}\varphi = \frac{R^3}{3} \int_0^\pi \sin\varphi\,\mathrm{d}\varphi = \frac{2R^3}{3} . $$
The area is half that of @eq:mul-disc-area, $\pi R^2/2$.

*Centre of mass.* Divide the moment by the area:
$$ y_\mathrm{cm} = \frac{2R^3/3}{\pi R^2/2} = \frac{4R}{3\pi} = \qty{0.0212}{m} . $$

*Check.* $4/(3\pi) = 0.4244$, so the centre of mass is at $0.42\,R$, below $R/2$ as the estimate said. It agrees with the count on squared paper in @sec:mul-double, \qty{4.244}{cm} for a radius of \qty{10}{cm}. The moment $2R^3/3$ is the same as the Cartesian one: the coordinates change the work, not the answer.
:::

A half ring of thin wire, bent along the same half circle, has all its mass at the distance $R$. The same steps give its centre of mass at $2R/\pi = 0.637\,R$, higher than for the half disc (@fig:mul-half-disc). The wire has no mass near the straight edge to pull the centre of mass down. Both points lie on the axis of symmetry, as they must. The one of the wire lies in empty space, off the body.

::: figure fig:mul-half-disc {fig=f3-04-half-disc width=0.85}
A uniform half disc of radius $R$ and a half ring of thin wire of the same radius. The centre of mass of the half disc is at $4R/(3\pi) = 0.424\,R$ above the straight edge (accent dot), and that of the wire at $2R/\pi = 0.637\,R$ (open dot), in the empty space inside the arc. The dashed line marks $R/2$.
:::

## The square trick

The brightness of a laser spot falls from the middle to the edge as the Gaussian $e^{-x^2/a^2}$, with a width $a$. The heights in a crowd and each component of the velocity of gas molecules follow the same curve. To use it, you need the area under it, but its antiderivative has no formula in elementary functions. Chapter 3 found the area in a surprising way: it went from the line to the plane, and cut the plane into rings (@sec:itg-gaussian). That argument used two facts from this chapter: a product of two integrals is a double integral, and a ring has the area $2\pi r\,\mathrm{d}r$. Here is the argument again with a width $a$. Call the integral $Q$:
$$ Q = \int_{-\infty}^{\infty} e^{-x^2/a^2}\,\mathrm{d}x . $$ {#eq:mul-gauss-integral}
Now look at the double integral of $e^{-x^2/a^2}\,e^{-y^2/a^2}$ over the whole plane. The inner integral over $x$ holds $y$ fixed, so the factor $e^{-y^2/a^2}$ comes out of it, and the number $Q$ is left. The outer integral over $y$ then gives $Q \cdot Q$. The integrand is positive, so the infinite limits do no harm:
$$ Q^2 = \int_{-\infty}^{\infty} \int_{-\infty}^{\infty} e^{-(x^2 + y^2)/a^2}\,\mathrm{d}x\,\mathrm{d}y . $$
The integrand depends only on $x^2 + y^2 = r^2$: it is a hill that looks the same in every direction (@fig:mul-gaussian-volume). In polar coordinates, with the element @eq:mul-polar-element, the plane is $0 \le r < \infty$ and $0 \le \varphi \le 2\pi$, and
$$ Q^2 = \int_0^{2\pi} \int_0^\infty e^{-r^2/a^2}\,r\,\mathrm{d}r\,\mathrm{d}\varphi = 2\pi \cdot \frac{a^2}{2} = \pi a^2 . $$
The factor $r$ of the element makes the inner integral easy: $r\,e^{-r^2/a^2}$ is the derivative of $-\tfrac12 a^2 e^{-r^2/a^2}$. So
$$ Q = \sqrt{\pi}\,a . $$ {#eq:mul-gauss-value}
For $a = 1$ the integral is $\sqrt\pi = 1.7725$, the value of Chapter 3.

::: figure fig:mul-gaussian-volume {fig=f3-04-gaussian-volume width=0.9}
The surface $e^{-(x^2 + y^2)/a^2}$ over the plane, a round hill of height 1. Its volume is $\pi a^2$. One thin ring of the base, at the radius $r$ with the width $\mathrm{d}r$, carries a shell of the volume $2\pi r\,e^{-r^2/a^2}\,\mathrm{d}r$ (accent). The slice of the hill at $y = 0$ is the curve $e^{-x^2/a^2}$, whose area is $\sqrt\pi\,a$.
:::

The trick has a picture: the volume of the round hill is the square of the area under its profile. It works only for the whole line or the half line. Over a finite interval, as from 0 to $a$, the double integral covers a square and not a disc, and the polar limits are no longer constants. That integral, the error function, has to be computed by a series or numerically.

## Where polar coordinates fail

Try to describe a square floor by the distance and the angle from its centre, and you see the limit of this tool. Polar coordinates fit a region whose edges are circles round the origin and rays from it: a disc, a ring, a sector, a half disc. For a square they are worse than $x$ and $y$. The edge $x = a$ becomes $r = a/\cos\varphi$, and the limits of $r$ depend on $\varphi$. They also have a weak point at the origin, where $\varphi$ has no value and the element has zero area. An integrand that is finite there causes no trouble. An integrand that grows like $1/r$ is still fine, because the factor $r$ of the element cancels it. One that grows like $1/r^2$ gives an infinite integral, as in the example at the end of @sec:mul-double.

::: check chk:mul-polar
1. Find the area of the ring between the radii \qty{4.0}{cm} and \qty{5.0}{cm} with @eq:mul-polar-element, and compare it with $2\pi r\,\Delta r$ at the middle radius.
2. A disc of radius $R$ has the mass per area $\sigma = \sigma_0 r/R$, heavier at the rim. Find its mass and its moment of inertia about the axis, in units of $MR^2$. Is the factor larger or smaller than $\tfrac12$?
3. Find the centre of mass of a uniform quarter disc of radius $R$. Why are its two coordinates equal?
:::
