---
title: Vectors for motion
---

Say only how far away a drone is, and nobody can find it in the sky. It may be east or north, low over the grass or high above the trees. On the line of Chapter 1 one number $x$ was enough. A drone over a field, a ball in flight or a car on a mountain road needs more. We fix a point $O$, the origin, and three axes through it at right angles to each other. Three numbers then give the place of the body, and one arrow from $O$ to the body holds all three.

## The position vector

::: definition def:position-vector (Position vector)
Fix an origin $O$ and three axes $x$, $y$ and $z$ at right angles. The **position vector** $\mathbf{r}$ of a point $P$ is the arrow from $O$ to $P$. Its components $x$, $y$ and $z$ are the coordinates of $P$, and

$$ \mathbf{r} = x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}, $$ {#eq:position-components}

where $\hat{\mathbf{x}}$, $\hat{\mathbf{y}}$ and $\hat{\mathbf{z}}$ are the unit vectors along the axes. Its size is the distance from $O$ to $P$, $r = \lvert\mathbf{r}\rvert = \sqrt{x^2 + y^2 + z^2}$. Its SI unit is the metre.
:::

@fig:position-vector shows the parts. A [unit vector]{.idx} has length 1 and no unit: it only gives a direction. The component $x$ carries the unit, so $x\,\hat{\mathbf{x}}$ is an arrow of length $\lvert x\rvert$ metres along the $x$ axis, forward when $x > 0$ and backward when $x < 0$. The three axes are right-handed: turn the fingers of your right hand from $x$ to $y$, and the thumb points along $z$. In this volume the axis $z$ points up when we work in space. For motion in a vertical plane we use only $x$ and $y$, and $y$ points up.

::: figure fig:position-vector {fig=m1-02-position-vector width=0.6}
The position vector $\mathbf{r}$ of the point $P$ is the arrow from the origin $O$ to $P$. The dashed lines give its components $x$, $y$ and $z$. The short arrows at $O$ are the unit vectors, each of length 1.
:::

The vector $\mathbf{r}$ and the list of numbers $(x, y, z)$ are two views of one thing. You compute with the list and you look at the arrow. Math 3.0 builds both views with full proofs (math3:A1, Chapter 1, and math3:S23, Chapters 1 and 2). Here we use the rules for sums, multiples and lengths, and we do not prove them again.

## Displacement

A change of place is an arrow too: it starts where the body was and ends where the body is now. When a body moves from the point with position $\mathbf{r}_1$ to the point with position $\mathbf{r}_2$, its displacement is

$$ \Delta\mathbf{r} = \mathbf{r}_2 - \mathbf{r}_1 = \Delta x\,\hat{\mathbf{x}} + \Delta y\,\hat{\mathbf{y}} + \Delta z\,\hat{\mathbf{z}}. $$ {#eq:displacement-vector}

As in Chapter 1, $\Delta$ always means the final value minus the initial value. The displacement does not depend on where we put the origin. Move $O$, and $\mathbf{r}_1$ and $\mathbf{r}_2$ both change by the same arrow, which cancels in the difference. A trip in several legs has a displacement that is the sum of the displacements of the legs. Draw the legs head to tail, and the sum goes from the tail of the first to the head of the last. The distance travelled $s$ is the length of the path. It is never less than $\lvert\Delta\mathbf{r}\rvert$, because a straight line is the shortest way between two points. It is equal only for a straight path that does not turn back.

::: example ex:drone-displacement (The displacement of a drone)
A drone takes off from a point in a field. It flies $\qty{30}{m}$ east, then $\qty{40}{m}$ north, then climbs $\qty{12}{m}$. Find its displacement, its size and the distance travelled.

Take $x$ east, $y$ north and $z$ up, with the origin at the take-off point. The three legs are $\qty{30}{m}\,\hat{\mathbf{x}}$, $\qty{40}{m}\,\hat{\mathbf{y}}$ and $\qty{12}{m}\,\hat{\mathbf{z}}$, and their sum is $\Delta\mathbf{r} = (30\,\hat{\mathbf{x}} + 40\,\hat{\mathbf{y}} + 12\,\hat{\mathbf{z}})\ \mathrm{m}$. Its size is $\lvert\Delta\mathbf{r}\rvert = \sqrt{30^2 + 40^2 + 12^2}\ \mathrm{m} = \sqrt{2644}\ \mathrm{m} = \qty{51.4}{m}$.

The distance travelled is $s = (30 + 40 + 12)\ \mathrm{m} = \qty{82}{m}$. A flight straight to the end point covers only $\qty{51.4}{m}$. @fig:displacement-sum shows the three legs and their sum.
:::

::: figure fig:displacement-sum {fig=m1-02-displacement-sum width=0.6}
The three legs of the flight of the drone, head to tail, and their sum $\Delta\mathbf{r}$. The sum is shorter than the path: $\qty{51.4}{m}$ against $\qty{82}{m}$.
:::

## A vector does not depend on the axes

The axes are our choice; the motion is not. Turn the axes, and the arrow $\Delta\mathbf{r}$ stays the same arrow, but its components change. @fig:components-two-axes shows one displacement in the plane on two sets of axes. The axes $x'$ and $y'$ are the axes $x$ and $y$ turned by an angle $\varphi$ counterclockwise. The new components are the projections of the arrow on the new axes:

$$ x' = x\cos\varphi + y\sin\varphi, \qquad y' = -x\sin\varphi + y\cos\varphi. $$ {#eq:rotate-components}

Square the two components and add them. The products $xy$ cancel, and since $\cos^2\varphi + \sin^2\varphi = 1$, what remains is $x'^2 + y'^2 = x^2 + y^2$. The length of the arrow does not change, and neither does the angle between two arrows. These are properties of the arrow itself.

::: figure fig:components-two-axes {fig=m1-02-components-two-axes width=0.65}
One displacement $\Delta\mathbf{r}$ on two sets of axes. On the axes $x$, $y$ its components are $(4, 3)\ \mathrm{m}$. On the axes $x'$, $y'$, turned by $\varphi = 30^\circ$, they are $(4.96, 0.60)\ \mathrm{m}$. The length is $\qty{5.00}{m}$ in both.
:::

::: example ex:rotated-axes (The same arrow on turned axes)
A displacement has the components $x = \qty{4.0}{m}$ and $y = \qty{3.0}{m}$ on the axes $x$, $y$. Find its components on axes turned by $\varphi = 30^\circ$, and check its length.

With $\cos 30^\circ = 0.8660$ and $\sin 30^\circ = 0.5000$, @eq:rotate-components gives $x' = \qty{4.0}{m} \times 0.8660 + \qty{3.0}{m} \times 0.5000 = \qty{4.96}{m}$ and $y' = -\qty{4.0}{m} \times 0.5000 + \qty{3.0}{m} \times 0.8660 = \qty{0.60}{m}$.

The length is $\sqrt{x'^2 + y'^2} = \qty{5.00}{m}$ on the new axes, and $\sqrt{x^2 + y^2} = \qty{5.0}{m}$ on the old ones.
:::

This is why physics writes its laws with vectors. A law in the form "vector equals vector" holds in every set of axes at once, because both sides turn in the same way. You may then choose the axes that make a problem short. For a thrown ball, a vertical axis $y$ makes the acceleration have one component, and @sec:projectiles uses this choice. For a body on a slope, Chapter 4 takes one axis along the slope.

::: pitfall
Sizes do not add; vectors do. The drone of @ex:drone-displacement flies legs of $\qty{30}{m}$, $\qty{40}{m}$ and $\qty{12}{m}$, but it does not end $\qty{82}{m}$ from its start. Add the components, then take the length of the sum.
:::

::: pitfall
A component can be negative, and a size never is. A ball that moves to the left has $v_x < 0$ when $x$ points to the right. Its speed is still positive. Keep the sign of each component, and say which way each axis points.
:::

::: check chk:vectors-for-motion
1. A body moves from $(2.0, -1.0, 0)\ \mathrm{m}$ to $(5.0, 3.0, 0)\ \mathrm{m}$. Find $\Delta\mathbf{r}$ and $\lvert\Delta\mathbf{r}\rvert$.
2. A runner goes once around a circular track of length $\qty{400}{m}$ and stops at the start. Find her displacement and the distance she travelled.
3. Turn the axes by $\varphi = 90^\circ$. What are the new components of the arrow $(4.0, 3.0)\ \mathrm{m}$?
:::
