---
title: Functions as maps
---

A real function $y = f(x)$ has a graph: one axis for $x$, one for $y$. A complex function $w = f(z)$ takes a point $z = x + iy$ of a plane to a point $w = u + iv$ of a plane, and a graph of it would need four axes. So this section draws it another way. Take a grid in the $z$ plane, apply $f$ to every point, and draw where the grid lands in the $w$ plane. The two pictures side by side are a map, and from them you can read what $f$ does to lengths, angles and shapes.

## A grid and its image

Start with $w = z^2$. With $z = x + iy$,
$$ w = (x + iy)^2 = x^2 - y^2 + 2ixy , \qquad u = x^2 - y^2 , \quad v = 2xy . $$ {#eq:anf-square-parts}
A complex function is a pair of real functions $u(x, y)$ and $v(x, y)$ of two variables, and the map shows both at once. @fig:anf-square-map draws the grid lines of the first quadrant and their images.

::: figure fig:anf-square-map {fig=f4-01-square-map width=1 interactive=map-grid}
The map $w = z^2$. (a) The lines $x = 0.25$ to $1.5$ and $y = 0.25$ to $1.5$ in steps of $0.25$, the line $x = 1$ in the accent, a small square of side $0.1$ centred on $z_0 = 1 + 0.5i$ (shaded) and the ray at $30^\circ$ (dashed). (b) Their images. Each grid line goes to a parabola, the square goes to a small near-square at $z_0^2 = 0.75 + i$, and the ray at $30^\circ$ goes to the ray at $60^\circ$. In the moving figure, the sliders set the map ($z^2$, $1/z$ or $e^z$) and the centre of the small square.
:::

A vertical line $x = c$ is the set of points $c + iy$. Its image has $u = c^2 - y^2$ and $v = 2cy$, so $y = v/(2c)$ and
$$ u = c^2 - \frac{v^2}{4c^2} , $$
a parabola that opens to the left with its tip at $w = c^2$. In the same way the line $y = c$ goes to the parabola $u = v^2/(4c^2) - c^2$, which opens to the right. The two families of parabolas cross each other, as the two families of grid lines do, and in the picture they seem to cross at right angles. The next section shows why.

Rays through the origin behave in a simpler way. In polar form $z = re^{i\theta}$ and $z^2 = r^2 e^{2i\theta}$: the square doubles the angle and squares the distance. The ray at $30^\circ$ goes to the ray at $60^\circ$, the first quadrant goes to the upper half plane, and the angle of $90^\circ$ between the two axes at the origin becomes $180^\circ$. At the origin, and only there, the map does not keep angles.

::: example ex:anf-square-line (The image of a line under the square)
Find the image of the line $x = 1$ under $w = z^2$, the question of @fig:anf-predict. Where does it cross the imaginary axis of the $w$ plane?

*Estimate.* The point $1$ stays at $1$. Far up the line, $z \approx iy$ and $z^2 \approx -y^2$: the image runs far out to the left. So it is a curve from the left, through $1$ and back to the left, and not a straight line.

*Solution.* On the line, $z = 1 + iy$ and $w = 1 - y^2 + 2iy$, so $u = 1 - y^2$ and $v = 2y$. Put $y = v/2$ into the first: $u = 1 - v^2/4$. This is the parabola with $c = 1$ above, with its tip at $w = 1$. It crosses the imaginary axis where $u = 0$, at $v = \pm 2$: the points $w = 2i$ and $w = -2i$, the images of $z = 1 + i$ and $z = 1 - i$.

*Check.* The point $z = 1 + 2i$ gives $w = (1 + 2i)^2 = 1 + 4i - 4 = -3 + 4i$, and the formula gives $u = 1 - 16/4 = -3$ at $v = 4$, the same. The size also fits: $|z|^2 = 5 = |{-3} + 4i|$.
:::

## Inversion: lines become circles

The map $w = 1/z$ sends a point at the distance $r$ to the distance $1/r$, and its angle $\theta$ to $-\theta$. Points near $0$ go far away, and points far away come close to $0$. With $z = 1/w$,
$$ x = \operatorname{Re} \frac{1}{w} = \frac{u}{u^2 + v^2} . $$
The line $x = c$, for $c \ne 0$, goes to the points with $u^2 + v^2 = u/c$. Complete the square:
$$ \Bigl(u - \frac{1}{2c}\Bigr)^2 + v^2 = \frac{1}{4c^2} , $$ {#eq:anf-inverse-circle}
a circle with its centre at $1/(2c)$ and the radius $1/(2c)$, which passes through $0$. In the same way the line $y = c$ goes to the circle with the centre $-i/(2c)$ and the same radius. Both ends of the line are far from the origin, so both go to the point $0$, and the line closes up into a circle (@fig:anf-inverse-map).

::: figure fig:anf-inverse-map {fig=f4-01-inverse-map width=1}
The map $w = 1/z$. (a) The lines $x = 0.5$, $1$ and $2$ (accent) and $y = 0.5$, $1$ and $2$ (ink), and the point $1 + i$. (b) Their images: circles through $0$, with the centres $1/(2c)$ on the real axis and $-i/(2c)$ on the imaginary axis. The point $1 + i$ goes to $\tfrac{1}{2}(1 - i)$, where the two circles of $c = 1$ cross.
:::

The grid of squares becomes a grid of circles, with the large circles from the lines close to the axes. Two circles of the picture still cross at right angles, as the lines did: the circle of $x = 1$ has its centre at $\tfrac{1}{2}$, the circle of $y = 1$ at $-\tfrac{1}{2}i$, and at their crossing $\tfrac{1}{2}(1 - i)$ the two radii point along $-\tfrac{1}{2}i$ and $\tfrac{1}{2}$, at right angles.

## The exponential

For $w = e^z$, the formula of Euler from F3 splits the map into its two parts:
$$ e^{x + iy} = e^x e^{iy} = e^x (\cos y + i \sin y) . $$
The real part $x$ of $z$ sets the size $|w| = e^x$, and the imaginary part $y$ sets the angle of $w$. A vertical line $x = c$ goes to the circle of radius $e^c$, and a horizontal line $y = c$ goes to the ray at the angle $c$ (@fig:anf-exp-map). The map turns a grid of rectangles into a grid of circles and rays, the polar grid of F3.

::: figure fig:anf-exp-map {fig=f4-01-exp-map width=1}
The map $w = e^z$. (a) The strip $-\pi < y \le \pi$ (edges dashed), with the lines $x = -1$, $-0.5$, $0$, $0.5$ and $1$ ($x = 0$ in the accent) and $y = k\pi/4$ for $k = -3$ to $3$. (b) Their images: the line $x = c$ goes to the circle of radius $e^c$, from $0.368$ to $2.718$, and the line $y = c$ to the ray at the angle $c$. Both edges of the strip go to the negative real axis (dashed), and the line $x = 0$ goes to the unit circle.
:::

Since $e^{iy}$ repeats when $y$ grows by $2\pi$, so does the map: $e^{z + 2\pi i} = e^z$. The strip $-\pi < y \le \pi$ of the figure is enough to reach every point of the $w$ plane but $0$, each one once. The strip above it covers the plane again, and so does each strip of height $2\pi$. The map is many to one, and this is where the trouble of the next part starts.

## The logarithm and its cut

The logarithm should undo the exponential: $\ln z$ is a number $w$ with $e^w = z$. With $z = re^{i\theta}$, the number $w = \ln r + i\theta$ works, and so does $\ln r + i(\theta + 2\pi k)$ for every whole number $k$, since the exponential cannot tell them apart. So
$$ \ln z = \ln |z| + i(\theta + 2\pi k) , \qquad k = 0, \pm 1, \pm 2, \cdots $$ {#eq:anf-log}
has many values. To get a function with one value, pick the angle in the range $-\pi < \theta \le \pi$. This is the *principal value* of the logarithm (math3:N5), and in this book $\ln z$ means it unless a text says otherwise. It is the inverse of $e^z$ on the strip of @fig:anf-exp-map.

The price is a jump. Walk round the unit circle from $z = 1$ counterclockwise. The angle grows from $0$, and $\operatorname{Im} \ln z$ grows with it, up to $\pi$ at $z = -1$. One step further the angle is close to $-\pi$, and $\operatorname{Im} \ln z$ has dropped by $2\pi$ (@fig:anf-log-cut). The line where the jump happens, here the negative real axis, is the *branch cut* (math3:N5). The choice of the cut is free: a range $0 \le \theta < 2\pi$ would put it along the positive real axis. What is not free is the point $z = 0$, round which any closed walk adds $2\pi$ to the angle. No cut can avoid it, and it is called a *branch point*.

::: figure fig:anf-log-cut {fig=f4-01-log-cut width=1}
The principal logarithm. (a) The cut along the negative real axis (accent) and the walk round the unit circle from $z = 1$ (arrow). Two points close above and below the cut at $-1$, drawn apart for clarity, have $\operatorname{Im} \ln z \approx \pi$ and $\approx -\pi$. (b) $\operatorname{Im} \ln z$ on the walk against the angle $t$ walked: it equals $t$ up to $\pi$ and $t - 2\pi$ after it, a jump of $2\pi$ at the cut, while $\operatorname{Re} \ln z = 0$ on the whole walk.
:::

::: example ex:anf-log-jump (Two sides of the cut)
Compute $\ln(-1 + i)$, $\ln(-1 + 0.01i)$ and $\ln(-1 - 0.01i)$, principal values. How large is the jump between the last two?

*Estimate.* The point $-1 + i$ is at the distance $\sqrt{2}$ and the angle $135^\circ$, so its logarithm is close to $0.35 + 2.36i$. The other two are close to $-1$, at angles close to $\pm 180^\circ$, so the jump is close to $2\pi$.

*Solution.* For $-1 + i$: $\ln|z| = \ln\sqrt{2} = 0.346574$ and $\theta = 3\pi/4 = 2.356194$, so $\ln(-1 + i) = 0.346574 + 2.356194i$. For $-1 + 0.01i$: $|z|^2 = 1.0001$, so $\ln|z| = \tfrac{1}{2}\ln 1.0001 = 0.0000499975$; the angle is $\pi - \arctan 0.01 = 3.141593 - 0.010000 = 3.131593$. So $\ln(-1 + 0.01i) = 0.0000499975 + 3.131593i$. For $-1 - 0.01i$ the size is the same and the angle is $-3.131593$, since the principal angle lies in $(-\pi, \pi]$. The jump of the imaginary part is $6.263186$, short of $2\pi = 6.283185$ by twice $\arctan 0.01$, and it tends to $2\pi$ as the two points close in on the cut.

*Check.* Undo the logarithm: $e^{0.346574}(\cos 2.356194 + i \sin 2.356194) = 1.414214 \times (-0.707107 + 0.707107i) = -1 + i$.
:::

## Square roots and branch points

The square root has the same trouble in a milder form. With $z = re^{i\theta}$, both $\sqrt{r}\,e^{i\theta/2}$ and its negative square to $z$. The *principal value* takes $-\pi < \theta \le \pi$, so that $\sqrt{z}$ has a positive real part, or lies on the positive imaginary axis; for example $\sqrt{-4} = 2i$ and $\sqrt{3 + 4i} = 2 + i$. Its cut is again the negative real axis.

Follow the root along the walk round the unit circle, this time letting it change smoothly instead of keeping to the principal value. After the angle $t$ the root is $e^{it/2}$. After one round, $t = 2\pi$, the root has come to $e^{i\pi} = -1$, not back to $1$. A second round brings it back (@fig:anf-sqrt-branches). The two values $\pm\sqrt{z}$ are the two *branches* of the root, and one walk round the branch point $0$ trades them.

::: figure fig:anf-sqrt-branches {fig=f4-01-sqrt-branches width=0.8}
One walk round the origin takes the square root to its other branch. (a) The walk round the unit circle from $z = 1$ (arrow) and the cut of the principal root (accent). (b) The root that changes smoothly on the walk, $w = e^{it/2}$: the first round (accent) takes it from $1$ through $i$ to $-1$, and a second round (dashed) brings it back through $-i$. The principal root lies in the shaded right half plane; the smooth root leaves it at $i$, where the walk crosses the cut.
:::

In physics the cut is a choice of book-keeping, and the branch point is the part with content. An edge of a charged plate, the tip of a crack and the corner of a channel all have potentials with a power such as $\sqrt{z}$ near them, and the branch point sits on the edge (@fig:anf-opening). The potential of the plate near its edge is $\operatorname{Re}\sqrt{z}$ times a constant; its slope, and with it the **field at an edge**, grows as $1/\sqrt{s}$ at the distance $s$ from the edge.

::: check chk:anf-maps
1. Find the image of the line $y = 1$ under $w = z^2$, and the point where it crosses the real axis of the $w$ plane.
2. Under $w = 1/z$, what is the image of the circle $|z| = 2$, and of the point $2i$?
3. Compute $e^{\ln 2 + i\pi/2}$.
4. Give the principal value of $\ln(-e)$ and of $\sqrt{-9}$.
5. A walk goes twice round the origin. By how much does the smooth $\ln z$ change on it, and what does the smooth $\sqrt{z}$ end at if it starts at $1$?
:::
