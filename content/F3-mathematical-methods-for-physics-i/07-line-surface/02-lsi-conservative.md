---
title: Fields with a potential
---

The work of gravity on the walker did not depend on the route, and the work of friction did. Here we find which fields give the same work on every path, and we show that they are the gradients of Chapter 5.

## Three paths in two fields

Take two fields in the plane and three paths from O $= (0, 0)$ to P $= (1, 2)$. The paths are the straight line $C_1$, the parabola $C_2$ of @ex:lsi-parabola, and the path $C_3$ along the $x$ axis to $(1, 0)$ and then up to P. @fig:lsi-two-fields shows them.

::: figure fig:lsi-two-fields {fig=f3-07-two-fields width=1}
Three paths from O to P: the straight line $C_1$, the parabola $C_2$ and the two legs $C_3$. (a) In the field $\mathbf{F} = 2xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}}$ the line integral is 2 on each path. (b) In the swirl $\mathbf{F} = -y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}$ it is 0 on $C_1$, $2/3$ on $C_2$ and 2 on $C_3$.
:::

In the first field, $\mathbf{F} = 2xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}}$, the line integral is 2 on $C_2$ by @ex:lsi-parabola. On $C_1$, take $\mathbf{r} = t\,\hat{\mathbf{x}} + 2t\,\hat{\mathbf{y}}$: then $\mathbf{F} \cdot \mathbf{r}' = 4t^2 + 2t^2$, with the integral 2. On $C_3$, the first leg has $y = 0$, so $F_x = 0$ and the leg gives 0. The second leg has $x = 1$ and $F_y = 1$, and it gives $1 \times 2 = 2$. All three paths give 2.

In the swirl, $\mathbf{F} = -y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}$, the field on $C_1$ is at a right angle to the path at each point, and the integral is 0. On $C_2$ the integrand is $-2t^2 + 4t^2$, with the integral $2/3$. On $C_3$ the first leg gives 0 and the second gives $1 \times 2 = 2$. The three paths give three values.

## The drop of the potential

The first field is a gradient: $\mathbf{F} = \nabla\varphi$ with $\varphi = x^2 y$. Along any path $\mathbf{r}(t)$, the chain rule of @eq:grd-rate-path gives the rate of change of $\varphi$ along the path:
$$ \frac{\mathrm{d}}{\mathrm{d}t}\,\varphi\bigl(\mathbf{r}(t)\bigr) = \nabla\varphi \cdot \mathbf{r}'(t) . $$
The right side is the integrand of @eq:lsi-parametric. So the line integral is the integral of a derivative, and it gives the change of $\varphi$ between the ends:
$$ \int_C \nabla\varphi \cdot \mathrm{d}\boldsymbol{\ell} = \varphi(\mathrm{B}) - \varphi(\mathrm{A}) . $$ {#eq:lsi-gradient-theorem}
The path between A and B does not enter. For $\varphi = x^2 y$, $\varphi(\mathrm{P}) - \varphi(\mathrm{O}) = 2 - 0 = 2$, the value on each of the three paths.

A force from a potential has $\mathbf{F} = -\nabla U$ by @eq:grd-force-potential. Its work from A to B is then
$$ W = U(\mathrm{A}) - U(\mathrm{B}) , $$ {#eq:lsi-work-potential}
the drop of the potential energy between the ends. With $U = mgz$ this is @eq:lsi-gravity-work. The work does not depend on the path. This is **path independence**: a field has it when the line integral between any two points is the same on every path between them.

A closed loop starts and ends at one point, so for a gradient the two values of @eq:lsi-gradient-theorem cancel:
$$ \oint_C \nabla\varphi \cdot \mathrm{d}\boldsymbol{\ell} = 0 . $$ {#eq:lsi-closed-zero}
The circle on the integral sign marks a closed path. The integral is not zero step by step. On some parts of the loop the field helps the motion and on others it works against it, and the parts cancel, as in @fig:lsi-closed-loop.

::: figure fig:lsi-closed-loop {fig=f3-07-closed-loop width=1}
A closed loop in a field with a potential. (a) The circle of radius 0.6 round $(1, 1)$, run anticlockwise from S, in the field $\mathbf{F} = 2xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}}$. Where $\mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell} > 0$ the loop is solid (accent), and where it is negative it is dashed. (b) The running work against the angle $t$ round the loop: up to 0.44, down to $-2.41$, and back to 0 at $t = 2\pi$.
:::

The two statements are the same. If the integral is the same on every path from A to B, then the loop from A to B on one path and back on the other gives zero. If every loop gives zero, two paths from A to B give the same value. In @fig:lsi-two-fields b, the path $C_3$ out and $C_1$ back is a loop with the integral $2 - 0 = 2$, so the swirl is not a gradient.

## Finding the potential

The converse also holds. Let a field $\mathbf{F}$ have path independence. Fix a point O, and define $\varphi(\mathrm{Q})$ as the line integral from O to Q, on any path. A short step from Q along $x$ adds $F_x\,\mathrm{d}x$ to $\varphi$, so $\partial\varphi/\partial x = F_x$, and the same holds along $y$ and $z$. Then $\nabla\varphi = \mathbf{F}$: the field is a gradient. This also tells you how to find $\varphi$. Integrate along a path that makes the integral easy, as the two legs along the axes of @fig:lsi-potential-legs.

::: figure fig:lsi-potential-legs {fig=f3-07-potential-legs width=0.8}
The potential of $\mathbf{F} = 2xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}}$ found along two legs to the point Q $= (1.2, 1.5)$. On the $x$ axis the field is along $y$ and the first leg gives 0. On the second leg $F_y = 1.44$, and the leg gives $1.44 \times 1.5 = 2.16$. The thin lines are the contour lines of $\varphi = x^2 y$, and the arrows cross them at a right angle.
:::

::: example ex:lsi-find-potential (A potential from two legs)
Find a potential $\varphi$ of $\mathbf{F} = 2xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}}$ with $\varphi(0, 0) = 0$, by the line integral along two legs.

*Estimate.* The field grows as the square of the distance from O, so $\varphi$ grows as the cube. A guess of the form $x^2 y$ has the right size.

*Legs.* Go from O along the $x$ axis to $(X, 0)$, and then up to $(X, Y)$, as in @fig:lsi-potential-legs. On the first leg $y = 0$ and $\mathrm{d}\boldsymbol{\ell} = \hat{\mathbf{x}}\,\mathrm{d}x$, so the integrand is $F_x = 0$. On the second leg $x = X$ and $\mathrm{d}\boldsymbol{\ell} = \hat{\mathbf{y}}\,\mathrm{d}y$, with the integrand $F_y = X^2$.

*Potential.* The sum is
$$ \varphi(X, Y) = 0 + \int_0^Y X^2\,\mathrm{d}y = X^2 Y . $$
At Q $= (1.2, 1.5)$ this gives $1.44 \times 1.5 = 2.16$.

*Check.* $\partial(x^2y)/\partial x = 2xy = F_x$ and $\partial(x^2y)/\partial y = x^2 = F_y$.
:::

This construction gives a potential only if the field has path independence. For the swirl it gives $\varphi(X, Y) = XY$ along these legs, but along the legs in the other order, up the $y$ axis first and then across, it gives $-XY$. Two answers mean that there is no potential.

## A test in the plane

You cannot try every path. A test on the field itself is faster. Let $\mathbf{F} = F_x\,\hat{\mathbf{x}} + F_y\,\hat{\mathbf{y}}$ be a gradient, $F_x = \partial\varphi/\partial x$ and $F_y = \partial\varphi/\partial y$. The mixed second derivatives of $\varphi$ are equal, so
$$ \frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y} = 0 . $$ {#eq:lsi-curl-test}
For $\mathbf{F} = 2xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}}$ the left side is $2x - 2x = 0$. For the swirl it is $1 - (-1) = 2$, so the swirl fails the test and has no potential. Chapter 6 calls the left side of @eq:lsi-curl-test the $z$ part of the curl of $\mathbf{F}$.

The test is necessary. It is also enough on a region with no holes: if @eq:lsi-curl-test holds at each point of such a region, the field is a gradient there. Chapter 8 gives the proof, with the theorem of Green. A hole breaks it. The field of a long straight wire along $z$, of the form
$$ \mathbf{F} = \frac{-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}}{x^2 + y^2} , $$ {#eq:lsi-wire-field}
passes the test at each point but the origin, where it is not defined. Round the unit circle $\mathbf{r} = \cos t\,\hat{\mathbf{x}} + \sin t\,\hat{\mathbf{y}}$ the field is $-\sin t\,\hat{\mathbf{x}} + \cos t\,\hat{\mathbf{y}} = \mathbf{r}'(t)$, so $\mathbf{F} \cdot \mathbf{r}' = 1$, and the loop gives $2\pi$, not zero. @fig:lsi-wire-loops shows this loop and a second loop that does not go round the wire.

::: figure fig:lsi-wire-loops {fig=f3-07-wire-loops width=1 interactive=loop-test}
The field of @eq:lsi-wire-field, with the wire at the origin (dot). Its test @eq:lsi-curl-test gives 0 at each point but the origin. (a) The loop $C_1$ round the wire, and the loop $C_2$ beside it, both anticlockwise. (b) The running line integral round each loop against the angle: $C_1$ grows at a steady rate to $2\pi$, and $C_2$ goes up and down and ends at 0.
:::

::: example ex:lsi-wire-test (The test and a hole)
For the field of @eq:lsi-wire-field, (a) check @eq:lsi-curl-test away from the origin, and (b) explain why the loop $C_2$ of @fig:lsi-wire-loops gives zero and $C_1$ does not.

*Estimate.* The field goes round the origin, as the swirl does, so a loop round the origin should give a value that is not zero.

*Test.* With $r^2 = x^2 + y^2$, the quotient rule gives
$$ \frac{\partial F_y}{\partial x} = \frac{r^2 - 2x^2}{r^4} = \frac{y^2 - x^2}{r^4} , \qquad \frac{\partial F_x}{\partial y} = \frac{-r^2 + 2y^2}{r^4} = \frac{y^2 - x^2}{r^4} , $$
and the difference is zero at each point with $r \neq 0$.

*Loops.* Round $C_2$ the field and its derivatives are defined at each point inside the loop, a disc with no holes. On that disc the field is a gradient, and @eq:lsi-closed-zero gives zero. Inside $C_1$ is the origin, where the field is not defined, and no potential exists on a region round it. In polar coordinates, $\mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell} = \mathrm{d}\theta$, the change of the polar angle. The angle grows by $2\pi$ once round the origin, and comes back to its start value round $C_2$.

*Check.* The polar angle $\theta$ is a potential on any region that does not go round the origin. It cannot be one on a region that does, because it jumps by $2\pi$ once round.
:::

::: check chk:lsi-conservative
1. A force is $\mathbf{F} = -\nabla U$ with $U = \qty{5.0}{J}$ at A and $U = \qty{2.0}{J}$ at B. Find the work of the force from A to B, and from B back to A.
2. Test the field $\mathbf{F} = y^2\,\hat{\mathbf{x}} + 2xy\,\hat{\mathbf{y}}$ with @eq:lsi-curl-test, and find a potential.
3. A field passes @eq:lsi-curl-test at each point of the plane but one. Must its line integral round every loop be zero?
:::
