---
title: The Jacobian
---

The factors $r$, $s$ and $r^2\sin\theta$ came from three pictures, one for each system of coordinates. A body that is an ellipse, a sheared box or a region between two curves needs coordinates of its own, and for them there may be no picture with sides that are easy to read. This section finds the factor for any change of coordinates from one rule: a small square of the new coordinates becomes a small parallelogram, and the factor is its area.

## A small square becomes a parallelogram

Take new coordinates $u$ and $v$, with the old ones given as functions of them, $x(u, v)$ and $y(u, v)$. In this section $u$ and $v$ are pure numbers unless the text says otherwise, and $x$ and $y$ are lengths. A small rectangle of the $uv$ plane with the corners $(u, v)$ and $(u + \mathrm{d}u, v + \mathrm{d}v)$ is mapped onto a small region of the $xy$ plane (@fig:mul-jacobian-cell). Its edges are short, so over them the map is close to its linear part, and the region is close to a parallelogram. When $u$ grows by $\mathrm{d}u$ at fixed $v$, the point moves by the vector
$$ \mathbf{a} = \left( \frac{\partial x}{\partial u},\ \frac{\partial y}{\partial u} \right) \mathrm{d}u , $$
and when $v$ grows by $\mathrm{d}v$ at fixed $u$, it moves by
$$ \mathbf{b} = \left( \frac{\partial x}{\partial v},\ \frac{\partial y}{\partial v} \right) \mathrm{d}v . $$
The symbol $\partial x/\partial u$ is a partial derivative: the rate of change of $x$ with $u$ while $v$ is held fixed. The two vectors are the edges of the parallelogram. Its area is the length of their cross product, by @sec:vec-cross-product, and for two vectors in the $xy$ plane that is the absolute value of $a_x b_y - a_y b_x$. So the area element is
$$ \mathrm{d}A = \lvert J \rvert\,\mathrm{d}u\,\mathrm{d}v , \qquad J = \frac{\partial x}{\partial u}\frac{\partial y}{\partial v} - \frac{\partial x}{\partial v}\frac{\partial y}{\partial u} . $$ {#eq:mul-jacobian}
The number $J$ is the Jacobian of the change, named after Carl Jacobi, who studied it in 1841 [@jacobi1841]. It is the determinant of the matrix of the four partial derivatives, and math3:N2, Chapter 4, treats it as such. Its meaning is the one of the picture: $\lvert J \rvert$ is the area of the small parallelogram divided by the area $\mathrm{d}u\,\mathrm{d}v$ of the rectangle it came from. It says how much the map stretches areas at each point.

::: figure fig:mul-jacobian-cell {fig=f3-04-jacobian-cell width=1}
(a) A small rectangle with the sides $\mathrm{d}u$ and $\mathrm{d}v$ in the $uv$ plane. (b) Its image in the $xy$ plane: a small region that is close to the parallelogram (accent) with the edges $\mathbf{a} = (\partial x/\partial u,\ \partial y/\partial u)\,\mathrm{d}u$ and $\mathbf{b} = (\partial x/\partial v,\ \partial y/\partial v)\,\mathrm{d}v$. Its area is $\lvert J \rvert\,\mathrm{d}u\,\mathrm{d}v$. The curved grid lines are lines of constant $u$ and of constant $v$.
:::

With the element, any double integral can be moved to the new coordinates. For the mass of a plate,
$$ \iint_D \sigma\,\mathrm{d}x\,\mathrm{d}y = \iint_{D'} \sigma\,\lvert J \rvert\,\mathrm{d}u\,\mathrm{d}v , $$ {#eq:mul-change-of-variables}
where $D'$ is the region of the $uv$ plane that the map sends onto $D$, and $\sigma$ is written as a function of $u$ and $v$. Chapter 11 of math3:N2 gives the proof of this rule, with the conditions that the map be one to one and smooth. The proof makes exact what the picture shows: the curved images of the small rectangles tile the region $D$, and the error of each parallelogram is small next to its area.

## The polar factor again

Test the rule on polar coordinates, $x = r\cos\varphi$ and $y = r\sin\varphi$, with $u = r$ and $v = \varphi$. The four derivatives are $\partial x/\partial r = \cos\varphi$, $\partial y/\partial r = \sin\varphi$, $\partial x/\partial\varphi = -r\sin\varphi$ and $\partial y/\partial\varphi = r\cos\varphi$. So
$$ J = \cos\varphi \cdot r\cos\varphi - (-r\sin\varphi)\sin\varphi = r\left(\cos^2\varphi + \sin^2\varphi\right) = r , $$
the factor of @eq:mul-polar-element. Here $u = r$ is a length, so $J$ is a length, and $\lvert J \rvert\,\mathrm{d}r\,\mathrm{d}\varphi$ is again an area. The two edge vectors are $(\cos\varphi, \sin\varphi)\,\mathrm{d}r$ along the ray and $(-\sin\varphi, \cos\varphi)\,r\,\mathrm{d}\varphi$ along the circle: they are at a right angle, and their lengths are the sides $\mathrm{d}r$ and $r\,\mathrm{d}\varphi$ of @fig:mul-polar-element.

In three dimensions the same rule has three edge vectors, one for each coordinate, and the small box they span has the volume of their triple product, @eq:vec-triple. That is the determinant of the 3 by 3 matrix of the nine partial derivatives. For cylindrical and spherical coordinates there is a short cut. Their three edge vectors are at right angles to each other, so the box is a rectangular box, and its volume is the product of the lengths of its edges. For spherical coordinates these are $1$, $r$ and $r\sin\theta$, times $\mathrm{d}r$, $\mathrm{d}\theta$ and $\mathrm{d}\varphi$, and the factor is $r^2\sin\theta$, as @eq:mul-spherical-element found from the picture. Coordinates whose edge vectors are at right angles are called orthogonal, and Chapter 9 uses them for the gradient and the divergence.

## The ellipse

An ellipse with the semi-axes $a$ and $b$ is the region $x^2/a^2 + y^2/b^2 \le 1$. In Cartesian coordinates its area needs the same substitution as the half disc of @sec:mul-double. Instead, stretch a disc. Put
$$ x = a\xi , \qquad y = b\eta , $$ {#eq:mul-stretch}
where $\xi$ and $\eta$ are pure numbers. The ellipse becomes the unit disc $\xi^2 + \eta^2 \le 1$, whose area is $\pi$. The derivatives are $\partial x/\partial\xi = a$, $\partial y/\partial\eta = b$ and zero for the other two, so $J = ab$: every small square of the $\xi\eta$ plane is stretched by $a$ along $x$ and by $b$ along $y$ (@fig:mul-ellipse-map). Then
$$ A = \iint_\mathrm{disc} ab\,\mathrm{d}\xi\,\mathrm{d}\eta = \pi ab . $$ {#eq:mul-ellipse-area}
For $a = b$ this is the disc, $\pi a^2$. The stretch also gives the centre of mass of a half ellipse at once. The half disc has it at $4/(3\pi)$ of its radius, and the stretch along $y$ multiplies every height by $b$, so the half ellipse has it at $4b/(3\pi)$.

::: figure fig:mul-ellipse-map {fig=f3-04-ellipse-map width=1}
(a) The unit disc in the $\xi\eta$ plane with a grid of small squares; one square of area $\mathrm{d}\xi\,\mathrm{d}\eta$ (accent). (b) Its image under $x = a\xi$, $y = b\eta$, an ellipse with the semi-axes $a$ and $b$; the square becomes a rectangle of area $ab\,\mathrm{d}\xi\,\mathrm{d}\eta$ (accent). Every cell is stretched by the same factor $ab$, so the area of the ellipse is $\pi ab$.
:::

::: example ex:mul-ellipse (The area swept by the Earth in a year)
In @ex:vec-earth-orbit the nearest distance of the Earth from the Sun in 2025 (strictly, of the centre of mass of the Earth and the Moon) was $r_\mathrm{min} = \qty{1.471009e11}{m}$ and the largest was $r_\mathrm{max} = \qty{1.520893e11}{m}$. The orbit is an ellipse with the Sun at a focus. Find its area, and compare the area swept in each second with half of the value $\qty{4.4551e15}{m^2/s}$ of $\lvert \mathbf{r} \times \mathbf{v} \rvert$ found there.

*Semi-axes.* For an ellipse with the Sun at a focus, the major axis is $r_\mathrm{min} + r_\mathrm{max}$, and the semi-minor axis is the geometric mean of the two distances. So $a = (r_\mathrm{min} + r_\mathrm{max})/2 = \qty{1.495951e11}{m}$ and $b = \sqrt{r_\mathrm{min} r_\mathrm{max}} = \qty{1.495743e11}{m}$.

*Area.* By @eq:mul-ellipse-area, $A = \pi a b = \qty{7.0295e22}{m^2}$. The orbit is close to a circle: $b$ is shorter than $a$ by only 1.4 parts in $10^4$.

*Rate.* The Earth goes once round this ellipse, from one nearest point to the next, in $t = \qty{3.155843e7}{s}$, an anomalistic year of 365.2596 days. The line from the Sun sweeps $A/t = \qty{2.2275e15}{m^2/s}$.

*Check.* By Kepler's second law the rate is constant and equal to half of $\lvert \mathbf{r} \times \mathbf{v} \rvert$, $\qty{2.2276e15}{m^2/s}$. The two values agree to 4 parts in $10^5$. The rest is not an error of the integral: the orbit is not an exact ellipse, because the other planets pull on the Earth too. The area of the ellipse came from the area of a circle and one factor $ab$.
:::

## Turns and shears

Two maps leave every area unchanged. A turn by a fixed angle $\varphi_0$, $x = u\cos\varphi_0 - v\sin\varphi_0$ and $y = u\sin\varphi_0 + v\cos\varphi_0$, has $J = \cos^2\varphi_0 + \sin^2\varphi_0 = 1$. A shear, $x = u + kv$ and $y = v$ with a constant $k$, slides each horizontal line sideways by an amount that grows with its height, and it also has $J = 1 \cdot 1 - k \cdot 0 = 1$. A square becomes a parallelogram with the same base and the same height, and the same area (@fig:mul-shear-rotate). Push a deck of cards sideways and it keeps its volume, whatever the slant; this is the principle that Cavalieri stated in 1635 [@cavalieri1635]. A stretch by $a$ and $b$, as for the ellipse, multiplies every area by $ab$, and any linear map multiplies every area by the absolute value of its determinant.

::: figure fig:mul-shear-rotate {fig=f3-04-shear-rotate width=1}
A unit square with a circle drawn in it, under three linear maps. (a) A turn by $30^\circ$: $J = 1$, the same square turned. (b) A shear with $k = 0.6$: $J = 1$, a parallelogram with the same base and height, and the circle becomes an ellipse of the same area. (c) A stretch by 2 along $x$ and 0.5 along $y$: $J = 1$ too. Each grey shape has the area of the unit square.
:::

## Why the factor is never forgotten

The most common mistake with a change of coordinates is to leave out the factor, and write $\mathrm{d}r\,\mathrm{d}\varphi$ for $\mathrm{d}A$. Four habits catch it. The first is the picture: draw one element and read its sides, and the factor is in the drawing. The second is the unit: $\mathrm{d}A$ is an area and $\mathrm{d}V$ a volume, and an angle has no unit, so $\mathrm{d}r\,\mathrm{d}\varphi$ cannot be an area. The third is a known case: compute the area of a disc or the volume of a ball with the element before using it for anything else. The fourth is the sign. When the new coordinates run the other way round, as for $x = v$ and $y = u$, the determinant is negative, and the element takes its absolute value; a mass is never negative.

The rule also has limits. The map must be one to one on the region: if $\varphi$ runs from 0 to $4\pi$, each point of the disc is counted twice, and the area comes out as $2\pi R^2$. Where $J = 0$, as at $r = 0$ in polar coordinates or on the axis $\theta = 0$ in spherical ones, the map squeezes a line to a point, and the angle has no value there. A line has no area, so the integral does not change, but a formula that divides by $J$, or by $\sin\theta$, fails on that line. The same factors appear far from mechanics. The distribution of the speeds of the molecules of a gas has the factor $4\pi$ times the square of the speed. It is the shell element of @eq:mul-shell-element, in a space whose axes are the three components of the velocity.

::: check chk:mul-jacobian
1. Find $J$ for $x = (u + v)\ell$ and $y = (u - v)\ell$, where $\ell$ is a fixed length. What is the area of the image of the square $0 \le u \le 1$, $0 \le v \le 1$? Draw it.
2. Find the three edge vectors of cylindrical coordinates, @eq:mul-cylindrical, and show that their box has the volume $s\,\mathrm{d}s\,\mathrm{d}\varphi\,\mathrm{d}z$.
3. An elliptical plate has the semi-axes \qty{0.30}{m} and \qty{0.20}{m} and the uniform mass per area \qty{5.0}{kg/m^2}. Find its mass, and its moment of inertia about the axis at a right angle to it through the centre, with @eq:mul-stretch.
:::
