---
title: Double integrals
---

A rod has a mass per length that can change along it, and Chapter 3 found its mass by cutting it into short pieces and adding them with an integral (@sec:itg-elements). A plate is the same problem with one more direction. This section cuts a plate into small rectangles, adds them in two steps, and finds the mass and the centre of mass of plates of three shapes.

## The mass of a plate

Take a thin flat plate in the $xy$ plane. Its mass per unit area, $\sigma$ in $\mathrm{kg/m^2}$, can change from place to place: the plate may be thicker on one side, or made of two materials. If $\sigma$ is the same everywhere, the mass is $\sigma$ times the area. If it changes, cut the plate into small rectangles with sides $\mathrm{d}x$ and $\mathrm{d}y$ (@fig:mul-plate-element). Over one rectangle $\sigma$ hardly changes, so the mass of the rectangle is
$$ \mathrm{d}m = \sigma(x, y)\,\mathrm{d}A , \qquad \mathrm{d}A = \mathrm{d}x\,\mathrm{d}y . $$ {#eq:mul-area-element}
The small area $\mathrm{d}A$ is the **area element**: the area of one small piece of a surface, written in the coordinates that describe the surface. In $x$ and $y$ it is the rectangle $\mathrm{d}x\,\mathrm{d}y$. In other coordinates it has other shapes, and finding its area is most of the work of this chapter.

::: figure fig:mul-plate-element {fig=f3-04-plate-element width=0.85}
A plate in the $xy$ plane over a region $D$, shaded darker where its mass per area $\sigma$ is larger. One small rectangle with the sides $\mathrm{d}x$ and $\mathrm{d}y$ at the point $(x, y)$ is the area element $\mathrm{d}A$ (accent); its mass is $\sigma\,\mathrm{d}A$.
:::

The mass of the plate is the sum of the masses of all the rectangles. When the rectangles get smaller and their number grows, the sum tends to a limit, the double integral over the region $D$ of the plate:
$$ M = \iint_D \sigma\,\mathrm{d}A . $$ {#eq:mul-plate-mass}
The two integral signs say that the sum runs over two directions. The same sum with a weight gives the centre of mass. Each rectangle pulls the centre of mass towards itself in proportion to its mass, so
$$ x_\mathrm{cm} = \frac{1}{M}\iint_D x\,\sigma\,\mathrm{d}A , \qquad y_\mathrm{cm} = \frac{1}{M}\iint_D y\,\sigma\,\mathrm{d}A . $$ {#eq:mul-centre-of-mass}
For the moment of inertia about an axis at a right angle to the plate through the origin, each rectangle counts with the square of its distance from the axis, $x^2 + y^2$:
$$ I = \iint_D \left(x^2 + y^2\right)\sigma\,\mathrm{d}A . $$ {#eq:mul-plate-inertia}
These three integrals are the whole physics of the section. The mathematics is how to compute them.

## Two integrals in a row

A double integral is computed as two integrals of one variable, one inside the other. Take a rectangular plate, $0 \le x \le a$ and $0 \le y \le b$. Fix $x$ and add the rectangles of the thin strip at that $x$, from $y = 0$ to $y = b$. This is an integral over $y$, and it gives the mass of the strip divided by its width $\mathrm{d}x$. Then add the strips, from $x = 0$ to $x = a$:
$$ M = \int_0^a \left( \int_0^b \sigma(x, y)\,\mathrm{d}y \right) \mathrm{d}x . $$ {#eq:mul-iterated}
In the inner integral $x$ is a constant. Its result depends on $x$ only, and the outer integral is an ordinary integral of Chapter 3. You could as well cut the plate into strips along $x$ first, at fixed $y$, and add those strips over $y$. Both orders add the same rectangles, so for a plate of finite mass they give the same answer. This is Fubini's theorem, and math3:N2, Chapter 10, gives its proof. The brackets of @eq:mul-iterated are usually left out: the inner integral sign goes with the inner $\mathrm{d}y$.

::: example ex:mul-square-plate (A plate that is heavier on one side)
A square plate has the side $a = \qty{0.30}{m}$. It is made thicker towards one edge, so that its mass per area grows evenly from $\sigma_0 = \qty{4.0}{kg/m^2}$ at the edge $x = 0$ to twice that at the edge $x = a$: $\sigma = \sigma_0(1 + x/a)$. Find its mass and its centre of mass.

*Estimate.* The mean of $\sigma$ is $1.5\,\sigma_0$, so the mass is near $1.5\,\sigma_0 a^2$, about \qty{0.5}{kg}. The centre of mass is a little past the middle, towards the heavy edge.

*Mass.* The density does not depend on $y$, so the inner integral over a strip is $\sigma_0(1 + x/a)\,a$. Then
$$ M = \int_0^a \int_0^a \sigma_0\left(1 + \frac{x}{a}\right) \mathrm{d}y\,\mathrm{d}x = \sigma_0 a \int_0^a \left(1 + \frac{x}{a}\right) \mathrm{d}x = \sigma_0 a \left(a + \frac{a}{2}\right) , $$
so $M = \tfrac32 \sigma_0 a^2 = \qty{0.540}{kg}$.

*Centre of mass.* The integral of $x\,\sigma$ is $\sigma_0 a \int_0^a (x + x^2/a)\,\mathrm{d}x = \sigma_0 a (a^2/2 + a^2/3) = \tfrac56\sigma_0 a^3$. Divide by $M$: $x_\mathrm{cm} = 5a/9 = \qty{0.167}{m}$. Nothing changes along $y$, so $y_\mathrm{cm} = a/2 = \qty{0.150}{m}$.

*Check.* A uniform plate has its centre of mass at $a/2$, \qty{0.150}{m}. The heavy edge pulls it \qty{0.017}{m} towards itself, a small shift, because the heavy half is only $\tfrac{7}{5}$ times as heavy as the light half. The unit of $\sigma_0 a^2$ is $(\mathrm{kg/m^2})(\mathrm{m^2}) = \mathrm{kg}$.
:::

## Limits that depend on $x$

Most plates are not rectangles. Take a right triangle with its legs on the axes: one leg of length $b$ along $x$, the other of length $h$ along $y$. Its slanted side is the line $y = h(1 - x/b)$. A strip at fixed $x$ now runs from $y = 0$ up to that line, so the upper limit of the inner integral depends on $x$:
$$ \iint_D f\,\mathrm{d}A = \int_0^b \int_0^{h(1 - x/b)} f(x, y)\,\mathrm{d}y\,\mathrm{d}x . $$
The rule for the limits is in the picture. Draw the region, draw one strip of the inner variable, and read where the strip enters and leaves the region; those are the inner limits, and they are functions of the outer variable. Then read the smallest and the largest value of the outer variable over the whole region; those are the outer limits, and they are numbers.

In the other order the strips lie along $x$ at fixed $y$. Each runs from $x = 0$ to the slanted side, $x = b(1 - y/h)$, and $y$ goes from 0 to $h$:
$$ \iint_D f\,\mathrm{d}A = \int_0^h \int_0^{b(1 - y/h)} f(x, y)\,\mathrm{d}x\,\mathrm{d}y . $$
Both orders cover the same triangle with the same small rectangles (@fig:mul-order). Only the bookkeeping differs. A common slip is to keep the limits of one order and swap the differentials; then the inner limits contain the variable of the inner integral, and the result is wrong. The inner limits may contain only the outer variable.

::: figure fig:mul-order {fig=f3-04-order width=1 interactive=integration-order}
A right triangle with legs $b$ along $x$ and $h$ along $y$, covered in two ways. (a) Strips at fixed $x$ (accent) run from $y = 0$ to the slanted side $y = h(1 - x/b)$, and $x$ goes from 0 to $b$. (b) Strips at fixed $y$ (accent) run from $x = 0$ to $x = b(1 - y/h)$, and $y$ goes from 0 to $h$. On the site the reader drags the strip across the region, and its two limits update, for both orders and for two other shapes.
:::

::: example ex:mul-triangle (The centre of mass of a triangle)
A uniform plate has the shape of a right triangle with the legs $b = \qty{0.20}{m}$ along $x$ and $h = \qty{0.10}{m}$ along $y$ (@fig:mul-triangle). Find its centre of mass.

*Estimate.* The plate is wide near the right angle and thin near the far corners, so the centre of mass is closer to the legs than the middle of each leg. It lies at less than \qty{0.10}{m} along $x$, and less than \qty{0.05}{m} along $y$.

*Area.* With strips at fixed $x$, each strip has the length $h(1 - x/b)$, and
$$ A = \int_0^b h\left(1 - \frac{x}{b}\right) \mathrm{d}x = \frac{bh}{2} , $$
so $A = bh/2 = \qty{0.0100}{m^2}$. The plate is uniform, so $\sigma$ cancels from @eq:mul-centre-of-mass: the centre of mass is the mean of $x$ and of $y$ over the area.

*Along $x$.* Keep the strips at fixed $x$: each strip has its whole length at the same $x$. The integral of $x$ over the area is $\int_0^b x\,h(1 - x/b)\,\mathrm{d}x = h(b^2/2 - b^2/3) = hb^2/6$. Divide by $A$: $x_\mathrm{cm} = b/3 = \qty{0.0667}{m}$.

*Along $y$.* Now the other order is easier. A strip at fixed $y$ has the length $b(1 - y/h)$, so the integral of $y$ is $\int_0^h y\,b(1 - y/h)\,\mathrm{d}y = bh^2/6$, and $y_\mathrm{cm} = h/3 = \qty{0.0333}{m}$.

*Check.* Both coordinates are a third of the leg, and both are below the estimate. The point $(b/3, h/3)$ is the mean of the three corners $(0, 0)$, $(b, 0)$ and $(0, h)$; school geometry calls it the centroid, where the three lines from the corners to the middles of the opposite sides meet. The order of integration was chosen for each coordinate to keep the inner integral simple.
:::

::: figure fig:mul-triangle {fig=f3-04-triangle width=0.8}
The right triangle of @ex:mul-triangle, with $b = \qty{0.20}{m}$ and $h = \qty{0.10}{m}$. The centre of mass $(b/3, h/3) = (0.0667, 0.0333)$ m (accent dot) is where the three lines from the corners to the middles of the opposite sides cross (dashed).
:::

The limits need not be straight lines. A plate under the parabola $y = h(1 - x^2/b^2)$, from $x = -b$ to $x = b$, has strips at fixed $x$ that end on the parabola. Its area is
$$ A = \int_{-b}^{b} h\left(1 - \frac{x^2}{b^2}\right) \mathrm{d}x = \frac{4bh}{3} , $$
two thirds of the box $2b \times h$ round it. In the other order a strip at fixed $y$ runs between the two branches of the parabola, from $x = -b\sqrt{1 - y/h}$ to $x = +b\sqrt{1 - y/h}$ (@fig:mul-parabola-limits). Both orders work. The first has the simpler inner limits, and the reader who must pick an order picks the one whose strips enter and leave the region on one curve each.

::: figure fig:mul-parabola-limits {fig=f3-04-parabola-limits width=1}
A plate under the parabola $y = h(1 - x^2/b^2)$. (a) A strip at fixed $x$ from $y = 0$ to the parabola. (b) A strip at fixed $y$ between the two branches, $x = \pm b\sqrt{1 - y/h}$ (accent). The area is $4bh/3$, two thirds of the box $2b \times h$ (dotted).
:::

## Counting squares

Before any formula, a double integral is a count. Draw a half disc of radius $R = \qty{10}{cm}$ on squared paper and count the squares whose centres are inside it (@fig:mul-grid-count). With squares of \qty{2}{cm}, 40 squares are inside, an area of \qty{160}{cm^2}, 1.9 percent more than the exact $\pi R^2/2 = \qty{157.08}{cm^2}$. With squares of \qty{1}{cm}, 158 squares give \qty{158}{cm^2}, 0.6 percent too much, and with squares of \qty{0.25}{cm}, 2512 squares give \qty{157.0}{cm^2}. The count also gives the centre of mass: add the heights $y$ of the centres of the counted squares and divide by their number. The three grids give \qty{4.30}{cm}, \qty{4.26}{cm} and \qty{4.242}{cm}. The exact value is \qty{4.244}{cm}, as @sec:mul-polar shows. The lab of this chapter does this count on a cardboard shape and tests it against a plumb line.

::: figure fig:mul-grid-count {fig=f3-04-grid-count width=1}
A half disc of radius \qty{10}{cm} on squared paper. (a) Squares of \qty{2}{cm}: the 40 squares whose centres are inside (grey) give \qty{160}{cm^2}. (b) Squares of \qty{1}{cm}: 158 squares give \qty{158}{cm^2}. The exact area is \qty{157.08}{cm^2}, and the centre of mass from the count (accent cross) approaches the exact one at $4R/(3\pi) = \qty{4.244}{cm}$ (accent dot).
:::

The half disc is also a fair test of Cartesian coordinates. The strips at fixed $x$ run from $y = 0$ to the circle, $y = \sqrt{R^2 - x^2}$. The moment of the area about the $x$ axis is then short:
$$ \int_{-R}^{R} \int_0^{\sqrt{R^2 - x^2}} y\,\mathrm{d}y\,\mathrm{d}x = \int_{-R}^{R} \frac{R^2 - x^2}{2}\,\mathrm{d}x = \frac{2R^3}{3} . $$
But the area itself, $\int_{-R}^{R} \sqrt{R^2 - x^2}\,\mathrm{d}x$, needs a substitution with a sine, and the moment of inertia needs another. The rectangles do not fit a round edge. @sec:mul-polar replaces them with elements that do.

## When the order matters

Fubini's theorem has a condition: the integral of the absolute value $\lvert f \rvert$ over the region must be finite. A density, a mass or an area is never negative, and a body has a finite mass, so in physics the condition almost always holds. When it fails, the two orders can give different answers. The standard example is
$$ f(x, y) = \frac{x^2 - y^2}{\left(x^2 + y^2\right)^2} $$
on the square $0 \le x \le 1$, $0 \le y \le 1$. Its integral over $y$ at fixed $x$ is $1/(1 + x^2)$, because $f$ is the derivative of $y/(x^2 + y^2)$ with respect to $y$, and then the integral over $x$ is $\pi/4$. In the other order the roles of $x$ and $y$ swap, $f$ changes sign, and the answer is $-\pi/4$. The function is positive near the $x$ axis and negative near the $y$ axis, and near the corner at the origin it grows like $1/r^2$, where $r$ is the distance from the corner. Its positive and negative parts are each infinite, and the order decides how the two infinities cancel. A double integral of a physical density does not have this problem, but a field that grows without limit at a point, as the field of a point charge, needs care.

::: check chk:mul-double
1. A rectangular plate, $0 \le x \le \qty{0.40}{m}$ and $0 \le y \le \qty{0.20}{m}$, has $\sigma = \sigma_0 (y/b)$ with $b = \qty{0.20}{m}$ and $\sigma_0 = \qty{6.0}{kg/m^2}$. Find its mass and $y_\mathrm{cm}$.
2. Write the area of the triangle with the corners $(0, 0)$, $(2, 0)$ and $(2, 1)$, in metres, as a double integral in both orders, with the limits. Compute one of them.
3. Find $y_\mathrm{cm}$ of the uniform plate under the parabola $y = h(1 - x^2/b^2)$. Is it above or below $h/2$, and why?
:::
