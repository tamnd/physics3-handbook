---
title: Round problems
---

A drum head, a can of soup and the core of an optical fibre share one shape: their edges are circles. In Cartesian coordinates the rim of a drum is $x^2 + y^2 = a^2$, and a condition on it mixes $x$ and $y$. In polar coordinates the same rim is $r = a$, one coordinate held fixed. So the equations of a drum should separate in $r$ and $\varphi$, as the Laplace equation on a sphere did in Chapter 9. This section finds the equation that the radial part must solve.

## A drum head is a membrane

A drum head is a thin sheet of plastic film, pulled tight over a round frame. It is so thin that it has almost no stiffness of its own, and only its tension pulls it back. Such a sheet is a membrane. Its tension $S$ is a force per length of any cut through it, in \unit{N/m}, and it is the same everywhere and in every direction. Let the sheet have the mass $\sigma$ per area, and let $u(x, y, t)$ be its small displacement up from the plane of the frame.

Take a small rectangle of the sheet, $\Delta x$ by $\Delta y$. Its two edges along $y$ feel the forces $S\,\Delta y$, and their upward parts are $S\,\Delta y\,\partial u/\partial x$ at each edge. They differ only because the slope changes from one edge to the other, as on the string of Chapter 6. The two edges along $x$ add the same with $x$ and $y$ swapped. Newton's second law for the rectangle, divided by $\sigma\,\Delta x\,\Delta y$, gives
$$ \frac{\partial^2 u}{\partial t^2} = c^2\left(\frac{\partial^2 u}{\partial x^2} + \frac{\partial^2 u}{\partial y^2}\right) = c^2\,\nabla^2 u , \qquad c = \sqrt{\frac{S}{\sigma}} . $$ {#eq:bsl-membrane}
This is the wave equation of Chapter 6 in two dimensions. Waves run over the head at the speed $c$, and the rim, glued to the frame, has $u = 0$.

## Polar coordinates

The coordinates of a point on the head are its distance $r$ from the centre and its angle $\varphi$ from a fixed line (@fig:bsl-coords). F3, Chapter 9, found the Laplacian in them:
$$ \nabla^2 u = \frac{\partial^2 u}{\partial r^2} + \frac{1}{r}\frac{\partial u}{\partial r} + \frac{1}{r^2}\frac{\partial^2 u}{\partial\varphi^2} . $$ {#eq:bsl-polar-laplacian}
The middle term is new. It is there because a ring of radius $r$ has the length $2\pi r$, so the rings get longer outward. A bump that spreads out from the centre has to cover longer and longer rings, and its height falls even where its profile is straight.

::: figure fig:bsl-coords {fig=f4-10-coords width=0.8}
Polar coordinates on a drum head of radius $a$. A point P sits at the distance $r$ from the centre and at the angle $\varphi$ from the line $\varphi = 0$. The rim $r = a$ (thick) is one value of one coordinate, and it is held at $u = 0$. The small piece between the radii $r$ and $r + \Delta r$ and the angles $\varphi$ and $\varphi + \Delta\varphi$ (accent) has the area $r\,\Delta r\,\Delta\varphi$.
:::

A drum at rest already shows the new term at work. Press a finger on the middle of the head, and the sheet dips into a funnel. The shape is steady, so $\nabla^2 u = 0$, and it has no $\varphi$ in it. Then $(r u')' = 0$, so $r u'$ is a constant and $u$ is a logarithm of $r$. On a string a steady shape between two points is straight. On a membrane it curves, because the same pull has to spread over longer rings.

::: example ex:bsl-head-tension (How tight is a drum head?)
A drum head of radius $a = \qty{15}{cm}$ is pressed at its centre by a finger with the force $F = \qty{10}{N}$. The finger touches it on a circle of radius $b = \qty{8}{mm}$, and the head dips by $d = \qty{2.3}{mm}$ there. The head is polyester film \qty{0.19}{mm} thick, with the density \qty{1390}{kg/m^3}. Find the tension, and the speed of waves on the head.

*Estimate.* A string of tension $F_\mathrm{T}$ pushed sideways by $F$ at its middle dips by about $FL/(4F_\mathrm{T})$. Treat the head as a strip of width $2b$ and length $2a$. Then its share of the tension is $2bS$, and $d \approx Fa/(4bS)$, so $S \approx Fa/(4bd) \approx \qty{2e4}{N/m}$. That is too high, since the real sheet spreads the pull over a whole disc, not a strip. The answer should be smaller.

*Solution.* Outside the finger the dip is $u = -A\ln(a/r)$, zero at the rim. Cut the head along the circle of radius $r$. The tension pulls up on the inside part with $S\,u'(r)$ per length of the circle, and the finger pushes down with $F$. So $2\pi r\,S\,u'(r) = F$, and $A = F/(2\pi S)$. At $r = b$ the dip is $d = F\ln(a/b)/(2\pi S)$, so
$$ S = \frac{F\ln(a/b)}{2\pi d} = \frac{\qty{10}{N}\times\ln 18.75}{2\pi\times\qty{2.3e-3}{m}} = \qty{2.0e3}{N/m} . $$
The film has $\sigma = \qty{0.19e-3}{m}\times\qty{1390}{kg/m^3} = \qty{0.26}{kg/m^2}$, so by @eq:bsl-membrane $c = \sqrt{S/\sigma} = \qty{88}{m/s}$ (@fig:bsl-press).

*Check.* The slope of the funnel is largest at the finger, $A/b = 0.10$. That is small, so the tension hardly changes during the press, and the small-slope model holds. The estimate was ten times too high, as expected: the logarithm lets most of the dip happen close to the finger.
:::

::: figure fig:bsl-press {fig=f4-10-press width=1}
The drum head of @ex:bsl-head-tension, pressed at its centre with \qty{10}{N}, in a cut through the centre. (a) The dip $u = -A\ln(a/r)$ outside the finger (accent), with the depth in millimetres and the radius in centimetres, so that it looks far steeper than it is. It is flat under the finger of radius \qty{8}{mm}. (b) The same dip against $r$ on a log scale, a straight line from \qty{2.3}{mm} at the finger to zero at the rim.
:::

## Separation

A mode of the head moves everywhere in step, $u = U(r, \varphi)\cos\omega t$. Put it into @eq:bsl-membrane, and the cosine cancels:
$$ \nabla^2 U + k^2 U = 0 , \qquad k = \frac{\omega}{c} . $$ {#eq:bsl-helmholtz}
This is the Helmholtz equation. Heat in a long rod of any cross section gives the same equation, through $T = U e^{-\lambda t}$ and $k^2 = \lambda/D$. So the drum and the cooling rod share their shapes.

Try a product, $U = R(r)\,\Phi(\varphi)$, as in Chapter 7. Put it into @eq:bsl-polar-laplacian and @eq:bsl-helmholtz, multiply by $r^2$ and divide by $R\,\Phi$:
$$ \frac{r^2R'' + rR'}{R} + k^2r^2 = -\frac{\Phi''}{\Phi} . $$
The left side depends only on $r$ and the right side only on $\varphi$. Both must equal one constant, which we call $n^2$. Then $\Phi'' = -n^2\Phi$, so $\Phi$ is $\cos n\varphi$ or $\sin n\varphi$. Going once round the centre brings a point back to itself, so $\Phi(\varphi + 2\pi) = \Phi(\varphi)$. That needs $n = 0, 1, 2, \dots$, a whole number (@fig:bsl-angle). The circle has done to $\Phi$ what the two ends of a string did to $X$.

::: figure fig:bsl-angle {fig=f4-10-angle width=1}
Why $n$ must be whole on a disc. (a) $\cos n\varphi$ once round the centre, from $\varphi = 0$ to $2\pi$. For $n = 2$ (accent) the end meets the start. For $n = 1.5$ (dashed) it ends at $-1$ where it started at $1$, so the head would tear along the line $\varphi = 0$. (b) The sign of $\cos 2\varphi$ on the disc, up (accent) and down (grey), with its two nodal lines through the centre.
:::

The radial part is left with
$$ r^2R'' + rR' + (k^2r^2 - n^2)\,R = 0 . $$ {#eq:bsl-radial}
Put $x = kr$. Then $r\,\mathrm{d}/\mathrm{d}r = x\,\mathrm{d}/\mathrm{d}x$, $k$ drops out, and $y(x) = R(r)$ solves
$$ x^2y'' + xy' + (x^2 - n^2)\,y = 0 . $$ {#eq:bsl-bessel}
This is Bessel's equation of order $n$. Every radial part of every mode is one solution of it, stretched along $r$ by the factor $1/k$. The size of the drum enters only through the rim, where $R(a) = 0$ picks out the values of $k$.

## The form of Chapter 8

Divide @eq:bsl-radial by $r$:
$$ \bigl(rR'\bigr)' - \frac{n^2}{r}R + k^2 r R = 0 . $$ {#eq:bsl-sl}
This is the form @eq:stl-form, with $p = r$, $q = n^2/r$, $w = r$ and $\lambda = k^2$. The weight $r$ is the length of a ring over $2\pi$, so a ring counts in proportion to its size. At the centre $p = 0$, as at the foot of the hanging chain, and the only condition there is that $R$ stays finite. At the rim $R(a) = 0$. So Chapter 8 gives the results before we know a single solution. The values of $k^2$ are real and positive, and for each $n$ they form a rising list. Two radial parts of one $n$ are orthogonal with the weight $r$. The mode with the $k$th value of $k$ has $k - 1$ zeros inside.

A long cylinder needs one more coordinate, the height $z$ along its axis. The Laplacian then gains the term $\partial^2 u/\partial z^2$. Far from the ends of a long can or pipe nothing changes along $z$, and the problem is the disc again. @sec:bsl-chain-cylinder heats a can that way.

::: check chk:bsl-cylinder
1. A membrane shaped like a quarter of a disc is held along its two straight edges, $\varphi = 0$ and $\varphi = \pi/2$, and along its arc. Which angle parts $\Phi$ are allowed?
2. The head of @ex:bsl-head-tension is pressed with \qty{20}{N} on the same circle. How far down does the head go?
3. Show that the radial equation @eq:bsl-radial with $n = 0$ and $k = 0$ is solved by $1$ and by $\ln r$. Which sum of the two is zero at the rim? Why can it not hold all the way to the centre?
:::
