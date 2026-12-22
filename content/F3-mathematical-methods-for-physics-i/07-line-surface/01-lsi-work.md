---
title: Work along a path
---

In @ex:vec-work-sledge you pulled a sledge along a straight track. Now pull it along a path that winds through a park. The angle between the rope and the path changes, and so does your pull. On one short, straight step $\Delta\mathbf{r}$ the work is easy: it is the dot product $\mathbf{F} \cdot \Delta\mathbf{r}$ of @eq:vec-dot. So we cut the whole path into short steps and add the work of each.

## Small steps along a path

Cut a path $C$ from A to B into $n$ short pieces. The vector $\Delta\boldsymbol{\ell}_i$ goes from the start to the end of the piece $i$, and $\mathbf{F}_i$ is the force at a point of that piece. On a short piece the force hardly changes and the piece is nearly straight, so the work is close to $\mathbf{F}_i \cdot \Delta\boldsymbol{\ell}_i$. The total work is close to the sum
$$ W \approx \sum_{i=1}^{n} \mathbf{F}_i \cdot \Delta\boldsymbol{\ell}_i . $$ {#eq:lsi-work-sum}
As the pieces get shorter, the sum tends to a limit, like the sums of @eq:itg-definition. This limit is the line integral of $\mathbf{F}$ along $C$:
$$ W = \int_C \mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell} . $$ {#eq:lsi-line-integral}
The line element $\mathrm{d}\boldsymbol{\ell}$ is a small step along the path. It points the way that the body moves, and its length is the length of the step. @fig:lsi-elements shows eight pieces of a path and the work of each.

::: figure fig:lsi-elements {fig=f3-07-elements width=1}
A path cut into pieces. (a) A curved path from A to B in a force field, cut into eight pieces $\Delta\boldsymbol{\ell}_i$ (accent arrows), with the force $\mathbf{F}_i$ at the middle of each (ink arrows). (b) The work of each piece, $\mathbf{F}_i \cdot \Delta\boldsymbol{\ell}_i$ (bars), and the running sum (dots). The sum of the eight is 3.98, and the line integral is 4.00.
:::

Each term of the sum is $F_i\,\Delta\ell_i \cos\theta_i$, with $\theta_i$ the angle between the force and the step. Only the part of the force along the path does work. A force at a right angle to the path does no work at all. The pull of a string on a ball that moves in a circle is an example. A force against the motion does negative work. The sign of $W$ also depends on which way you go along the path. For the same field, every step from B to A is reversed, and the work changes its sign.

## A path as a moving point

To compute a line integral you need the path as a formula. Think of a point that moves along it, and write its position at each time $t$, the parameter: $\mathbf{r}(t) = x(t)\,\hat{\mathbf{x}} + y(t)\,\hat{\mathbf{y}} + z(t)\,\hat{\mathbf{z}}$, with $t$ from $t_0$ to $t_1$. In a small time $\mathrm{d}t$ the point moves by $\mathrm{d}\boldsymbol{\ell} = \mathbf{r}'(t)\,\mathrm{d}t$, to first order. Put this step in @eq:lsi-line-integral:
$$ \int_C \mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell} = \int_{t_0}^{t_1} \mathbf{F}\bigl(\mathbf{r}(t)\bigr) \cdot \mathbf{r}'(t)\,\mathrm{d}t . $$ {#eq:lsi-parametric}
The right side is an ordinary integral over one variable, and you can use the tools of Chapter 3. @fig:lsi-parametric shows the steps $\mathbf{r}'(t)\,\mathrm{d}t$ and the field along a parabola, and the integrand as a curve.

::: figure fig:lsi-parametric {fig=f3-07-parametric width=1 interactive=path-builder}
A path as a moving point. (a) The parabola $\mathbf{r}(t) = t\,\hat{\mathbf{x}} + 2t^2\,\hat{\mathbf{y}}$ from O to P, with the point at five values of $t$. At each point the accent arrow is the step $\mathbf{r}'(t)\,\mathrm{d}t$ with $\mathrm{d}t = 0.25$, and the ink arrow is the field $\mathbf{F} = 2xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}}$, at a reduced length. (b) The integrand $\mathbf{F} \cdot \mathbf{r}' = 8t^3$ against $t$. The shaded area is the line integral, 2.
:::

You can describe the same path in many ways. The point can run along it fast or slowly, and $\mathbf{r}'(t)$ is then large or small. But a fast point needs less time for the same step. A change of variable in the integral shows that the line integral stays the same. It depends on the path and on the direction in which you follow it.

::: example ex:lsi-parabola (Work along a parabola)
Find the line integral of $\mathbf{F} = 2xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}}$ along the parabola $y = 2x^2$ from O $= (0, 0)$ to P $= (1, 2)$.

*Estimate.* Near O the field is small. Near P it is about $4\,\hat{\mathbf{x}} + \hat{\mathbf{y}}$, and the path goes up and to the right. The force helps the motion at each point, so the work is positive, a few units in size.

*Parameter.* Take $x = t$, $y = 2t^2$ with $t$ from 0 to 1. Then $\mathbf{r}'(t) = \hat{\mathbf{x}} + 4t\,\hat{\mathbf{y}}$, and on the path $\mathbf{F} = 4t^3\,\hat{\mathbf{x}} + t^2\,\hat{\mathbf{y}}$.

*Integral.* By @eq:lsi-parametric,
$$ \int_C \mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell} = \int_0^1 \bigl(4t^3 + 4t^3\bigr)\,\mathrm{d}t = \bigl[2t^4\bigr]_0^1 = 2 . $$

*Check.* Let the point move in another way, $x = s^2$ with $s$ from 0 to 1. Then $y = 2s^4$, $\mathbf{r}' = 2s\,\hat{\mathbf{x}} + 8s^3\,\hat{\mathbf{y}}$ and $\mathbf{F} \cdot \mathbf{r}' = 8s^7 + 8s^7$. The integral is $16/8 = 2$, as before.
:::

The work of a spring in @eq:itg-spring-work and the work against gravity in @eq:itg-escape-work are line integrals too. There the path is a straight line and the force points along it, so the dot product is the force times the step.

## Gravity on two routes

Now go back to the walker on the hill. Now go back to the walker on the hill. Near the ground the weight $\mathbf{F} = -mg\,\hat{\mathbf{z}}$ is the same at each point. With $\mathrm{d}\boldsymbol{\ell} = \mathrm{d}x\,\hat{\mathbf{x}} + \mathrm{d}y\,\hat{\mathbf{y}} + \mathrm{d}z\,\hat{\mathbf{z}}$ the dot product is $\mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell} = -mg\,\mathrm{d}z$. The horizontal part of a step does not count, and the rises add up:
$$ W = -mg \int_C \mathrm{d}z = -mg\,(z_\mathrm{B} - z_\mathrm{A}) . $$ {#eq:lsi-gravity-work}
The work of gravity depends on the heights of the two ends and not on the path between them. @fig:lsi-gravity-paths compares a ramp with a flight of steps.

::: figure fig:lsi-gravity-paths {fig=f3-07-gravity-paths width=1}
Gravity on two paths from A to B, seen from the side. (a) A straight ramp: the weight makes the same angle with each step, and each step gives $-mg\,\mathrm{d}h$. (b) A path of steps: on the level pieces the weight is at a right angle to the path and does no work, and on each rise it does $-mg$ times the rise. The rises add to $\Delta h$ on both paths.
:::

::: example ex:lsi-walker (Two routes up the hill)
A walker of the mass $m = \qty{70}{kg}$ climbs the hill of @fig:lsi-opening, from the foot S to the top T, \qty{120}{m} higher. The steep route is \qty{0.811}{km} long along the ground, and the easy route is \qty{3.31}{km}. Find the work of gravity on each route, and the mean pull of gravity along each route.

*Estimate.* The weight is about \qty{700}{N} and the rise about \qty{100}{m}, so the work is near \qty{-70}{kJ} on both routes.

*Work.* By @eq:lsi-gravity-work, with $g = \const{g}$,
$$ W = -mg\,\Delta z = -(\qty{70}{kg})(\const{g})(\qty{120}{m}) = \qty{-82.4}{kJ} $$
on each route.

*Mean pull.* The work divided by the length of the route is the mean of the part of the weight along the path. It is $\qty{82.4}{kJ}/\qty{811}{m} = \qty{102}{N}$ on the steep route, and $\qty{82.4}{kJ}/\qty{3310}{m} = \qty{24.9}{N}$ on the easy route.

*Check.* The steepest slope of this hill is $13.3^\circ$, and $\sin 13.3^\circ \times \qty{687}{N} = \qty{158}{N}$. This is more than the mean on the steep route. It must be, because the slope is less steep near the foot and the top.
:::

Your legs feel the difference between the routes. On the easy route each step needs a small push, and on the steep route a large one. The total work against gravity is the same. Your body still uses more food on the long route, because walking costs energy on level ground too. That energy is not work against gravity.

## Friction depends on the path

Push a box across a level floor. Kinetic friction has the size $\mu m g$ and points against the motion at each point. With $\mathrm{d}\boldsymbol{\ell}$ along the motion, $\mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell} = -\mu m g\,\mathrm{d}\ell$, and the work is $-\mu m g$ times the length of the path. A longer path costs more, as in @fig:lsi-friction-paths.

::: figure fig:lsi-friction-paths {fig=f3-07-friction-paths width=1}
Friction on a box pushed from A to B, seen from above, by two paths: straight, \qty{5.0}{m}, or along the walls, \qty{4.0}{m} and then \qty{3.0}{m}. The friction (accent arrows) points against the motion at each point.
:::

::: example ex:lsi-friction (Pushing a box two ways)
A box of the mass \qty{20}{kg} slides across a floor with the friction coefficient $\mu = 0.30$, from A to B, \qty{4.0}{m} east and \qty{3.0}{m} north. Find the work of friction on the straight path and on the path along the walls.

*Estimate.* The friction is about $0.3 \times \qty{200}{N} = \qty{60}{N}$, and the paths are 5 and 7 metres long, so the work is about \qty{-300}{J} and \qty{-420}{J}.

*Force.* The friction has the size $\mu m g = 0.30 \times \qty{20}{kg} \times \const{g} = \qty{58.9}{N}$.

*Work.* The straight path is $\sqrt{4.0^2 + 3.0^2}\ \mathrm{m} = \qty{5.0}{m}$ long, so $W = -\qty{58.9}{N} \times \qty{5.0}{m} = \qty{-294}{J}$. Along the walls, $W = -\qty{58.9}{N} \times \qty{7.0}{m} = \qty{-412}{J}$.

*Check.* The ratio of the works is $7/5$, the ratio of the lengths. This is right for a force of constant size that always points against the motion.
:::

Friction turns when the motion turns, so its direction depends on the velocity. At one and the same point it can point in any direction along the floor. It is therefore not a field, which has one value at each point, and it has no potential energy. The next section shows which fields give the same work on every path.

::: check chk:lsi-work
1. A constant force $\mathbf{F} = (\qty{2.0}{N})\,\hat{\mathbf{x}} + (\qty{5.0}{N})\,\hat{\mathbf{y}}$ moves a body from $(0, 0)$ to $(\qty{3.0}{m}, \qty{1.0}{m})$ along a curved path. Find the work. Does the shape of the path matter here?
2. A path is $\mathbf{r}(t) = t\,\hat{\mathbf{x}} + t^3\,\hat{\mathbf{y}}$. Find the step $\mathrm{d}\boldsymbol{\ell}$ at $t = 1$.
3. A charged bead moves in a magnetic field, and the magnetic force is at a right angle to its velocity at each point. Find the work of the magnetic force along any path.
:::
