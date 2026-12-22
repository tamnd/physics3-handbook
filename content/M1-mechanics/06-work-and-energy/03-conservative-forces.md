---
title: Conservative forces and potential energy
---

Lift a book onto a shelf, and your work is not lost. If the book falls off later, gravity gives the same amount of work back as kinetic energy. Now slide the book along the table. You work again, but when you let go, the book just stays there: friction gives nothing back. @sec:work showed where the difference comes from. The work of gravity from A to B is the same on every path, while the work of friction grows with the length of the path. This section makes the difference exact and defines the potential energy.

## Work that does not depend on the path

::: definition def:conservative-force (Conservative force)
Let a force $\mathbf{F}(\mathbf{r})$ depend only on the position of the body. The force is a **conservative force** when its work from any point A to any point B is the same for every path from A to B. In the same words: its work around every closed path is zero,
$$ \oint \mathbf{F}\cdot\mathrm{d}\mathbf{r} = 0 . $$ {#eq:closed-path}
:::

To see why the second form follows from the first, take two paths from A to B, call them 1 and 2. Make a loop: out along path 1 and back along path 2. Going back along a path reverses each $\mathrm{d}\mathbf{r}$ and changes the sign of the work. So the work around the loop is $W_1 - W_2$, and it is zero only when $W_1 = W_2$. @fig:conservative-loop-test shows the test.

::: figure fig:conservative-loop-test {fig=m1-06-conservative-loop-test width=1}
The closed-path test. (a) Two paths from A to B make a loop. When the force is conservative, the work along path 1 equals the work along path 2, and the work around the loop is zero. (b) Friction on a loop: every piece of the loop gives negative work, so the sum cannot be zero.
:::

Gravity near the ground passes the test: by @eq:work-gravity its work around a loop is $-mg$ times the total change of height, which is zero. The spring force $F_x = -kx$ passes it too: its work from $x_A$ to $x_B$ is $-\tfrac12 k(x_B^2 - x_A^2)$ and depends only on the end points. Kinetic friction fails it, because it always points against the motion. Air drag fails it for the same reason. The normal force of a fixed surface is a special case. It is at a right angle to the motion and does no work at all, so it does not enter the energy account.

::: example ex:loop-test (Two fields in the plane)
<!-- phb:allow U003 c is the constant of the two fields, in N/m, not the speed of light -->
Find the work of the force $\mathbf{F}_1 = c\,(y, x)$ and of the force $\mathbf{F}_2 = c\,(-y, x)$, with $c = \qty{1}{N/m}$, around the circle of radius $R = \qty{1}{m}$ about the origin, taken once against the clock.

<!-- phb:allow U003,U004 u is the angle that marks the point on the circle, a pure number -->
*Solution.* Write the circle as $x = R\cos u$, $y = R\sin u$ for $0 \le u \le 2\pi$, so $\mathrm{d}x = -R\sin u\,\mathrm{d}u$ and $\mathrm{d}y = R\cos u\,\mathrm{d}u$. For $\mathbf{F}_1$,
<!-- phb:allow U003,U004 u is the angle that marks the point on the circle, a pure number -->
$$ \oint (y\,\mathrm{d}x + x\,\mathrm{d}y) = \int_0^{2\pi} R^2\left(-\sin^2 u + \cos^2 u\right)\mathrm{d}u = \int_0^{2\pi} R^2\cos 2u\,\mathrm{d}u = 0 . $$
For $\mathbf{F}_2$,
<!-- phb:allow U003,U004 u is the angle that marks the point on the circle, a pure number -->
$$ \oint (-y\,\mathrm{d}x + x\,\mathrm{d}y) = \int_0^{2\pi} R^2\left(\sin^2 u + \cos^2 u\right)\mathrm{d}u = 2\pi R^2 . $$
So $W_1 = 0$ and $W_2 = 2\pi\,\mathrm{J} = \qty{6.28}{J}$.

*Check.* $\mathbf{F}_2$ points along the circle at every point, with size $cR$, so its work is $cR$ times the length $2\pi R$. That is $2\pi\,\mathrm{J}$. $\mathbf{F}_2$ is not conservative. One loop does not prove that $\mathbf{F}_1$ is conservative, but the next part of this section does.
:::

## Potential energy

When a force is conservative, its work from a fixed point O to any point P depends only on P. So it is a function of the position, and we can give it a name.

::: definition def:potential-energy (Potential energy)
Choose a [reference point]{.idx sub="of potential energy"} O. The **potential energy** of a conservative force $\mathbf{F}$ at the point P is minus the work of the force from O to P:
$$ U(\mathbf{r}_P) = -\int_{O}^{P} \mathbf{F}\cdot\mathrm{d}\mathbf{r} . $$ {#eq:potential-energy}
Then the work of the force from A to B on any path is minus the change of $U$:
$$ W_{A\to B} = -\left[U(\mathbf{r}_B) - U(\mathbf{r}_A)\right] = -\Delta U . $$ {#eq:work-minus-delta-u}
:::

To get @eq:work-minus-delta-u, go from A to B through O: first from A back to O, then from O to B. That path gives $U(\mathbf{r}_A) - U(\mathbf{r}_B)$, and every other path gives the same.

The minus sign is a choice that makes the accounts read well. When gravity does positive work on a falling ball, the potential energy falls, and the kinetic energy grows by the same amount. The work that the force does is taken from $U$.

Only differences of $U$ have a meaning. A new reference point adds the same constant to $U$ everywhere and leaves every $\Delta U$ the same. Gravity near the ground shows it well.

::: derivation der:u-gravity (Potential energy of gravity near the ground)
Take $y$ up and the reference at $y = 0$. By @eq:work-gravity the work of gravity from $y = 0$ to the height $y$ is $-mgy$. So
$$ U_g(y) = mgy . $$ {#eq:u-gravity}
:::

::: lean der:u-gravity
Lean checks @eq:u-gravity. It defines the potential energy of a force $F(y)$ along one axis as $U(y) = -\int_0^y F(y')\,\mathrm{d}y'$, with the reference at $0$, and calculates it for the constant force $-mg$.
:::

@fig:gravity-u-zero shows a ball on a shelf with two choices of zero, the floor and the table. The values of $U_g$ differ, but the change of $U_g$ when the ball falls from the shelf to the table is the same for both. Pick the zero that makes your sums short.

::: figure fig:gravity-u-zero {fig=m1-06-gravity-u-zero width=1}
A ball of \qty{0.50}{kg} falls from a shelf at \qty{1.8}{m} to a table at \qty{0.8}{m}. With the zero of $U_g$ at the floor, $U_g$ goes from \qty{8.8}{J} to \qty{3.9}{J}. With the zero at the table, it goes from \qty{4.9}{J} to \qty{0}{J}. The change is $-\qty{4.9}{J}$ in both cases.
:::

::: derivation der:u-spring (Potential energy of a spring)
A spring obeys $F_x = -kx$, where $x$ is the stretch from the natural length. Take the reference at $x = 0$. Then
$$ U_s(x) = -\int_0^x (-kx')\,\mathrm{d}x' = \tfrac12 k x^2 . $$ {#eq:u-spring}
:::

::: lean der:u-spring
Lean checks @eq:u-spring with the same definition of the potential energy, $U(x) = -\int_0^x F(x')\,\mathrm{d}x'$, for the force $F_x = -kx$.
:::

The spring has a natural zero: the unstretched length. A squeezed spring and a stretched spring both store energy, so $U_s$ is the same for $+x$ and $-x$. @fig:spring-u shows the parabola and the force at three points.

::: figure fig:spring-u {fig=m1-06-spring-u width=0.9}
The potential energy $U_s = \tfrac12 kx^2$ of a spring. The arrows show the force $F_x = -kx$: it points down the slope of $U$, toward $x = 0$, and it is largest where the slope is steepest.
:::

## The force from the potential energy

@eq:potential-energy finds $U$ from $\mathbf{F}$. We can also go back and find $\mathbf{F}$ from $U$. Move the body along the axis $x$ by a short $\mathrm{d}x$. The work of the force is $F_x\,\mathrm{d}x$, and it equals $-\mathrm{d}U$. So
$$ F_x = -\frac{\mathrm{d}U}{\mathrm{d}x} . $$ {#eq:force-from-u}
The force is minus the slope of the potential energy curve, as @fig:u-from-f shows. Where $U$ rises to the right, the force points to the left. Where $U$ is flat, the force is zero. Check it on the spring: $-\mathrm{d}(\tfrac12kx^2)/\mathrm{d}x = -kx$. On gravity: $-\mathrm{d}(mgy)/\mathrm{d}y = -mg$, a force down.

::: figure fig:u-from-f {fig=m1-06-u-from-f width=1}
(a) A potential energy curve $U(x)$ with its tangent at three points. (b) The force $F_x = -\mathrm{d}U/\mathrm{d}x$. Where $U$ rises, $F_x$ is negative; where $U$ has a minimum or a maximum, $F_x$ is zero.
:::

In three dimensions, the same argument along each axis gives three equations, $F_x = -\partial U/\partial x$, $F_y = -\partial U/\partial y$, $F_z = -\partial U/\partial z$. Together they say that the force is minus the [gradient]{.idx} of $U$:
$$ \mathbf{F} = -\nabla U . $$ {#eq:force-gradient}
The gradient points in the direction in which $U$ grows fastest. The force points the other way, down the steepest slope of the energy hill.

Now we can finish @ex:loop-test. The force $\mathbf{F}_1 = c\,(y, x)$ is $-\nabla U$ for $U = -cxy$, since $-\partial U/\partial x = cy$ and $-\partial U/\partial y = cx$. A force with a potential has zero work around every loop, so $\mathbf{F}_1$ is conservative. The work along $y = x$ from $(0,0)$ to $(\qty{1}{m}, \qty{1}{m})$ is $U(0,0) - U(1,1) = \qty{1}{J}$, the answer to the third question of "Are you ready?".

## A test without loops: the curl

You cannot check every loop one by one, but you can test a force field point by point. Take a small square loop of sides $\mathrm{d}x$ and $\mathrm{d}y$ in the plane. Go around it against the clock and add the work on the four sides. The bottom side gives $F_x(x, y)\,\mathrm{d}x$, and the top side, taken backwards, gives $-F_x(x, y + \mathrm{d}y)\,\mathrm{d}x$. Together they give $-(\partial F_x/\partial y)\,\mathrm{d}y\,\mathrm{d}x$. In the same way the right and the left sides give $(\partial F_y/\partial x)\,\mathrm{d}x\,\mathrm{d}y$. So the work of $\mathbf{F}$ around the square is $\left(\partial F_y/\partial x - \partial F_x/\partial y\right)\mathrm{d}x\,\mathrm{d}y$. This combination is the $z$ part of the [curl]{.idx} of $\mathbf{F}$, written $\nabla\times\mathbf{F}$. For $\mathbf{F}_1$ it is $c - c = 0$. For $\mathbf{F}_2$ it is $c - (-c) = 2c$. Multiply $2c$ by the area $\pi R^2$ of the circle, and you get the $2\pi\,\mathrm{J}$ of @ex:loop-test. The theorem behind this is in math3:N2, Chapter 15: on a region with no holes, a force with zero curl everywhere has a potential, and so it is conservative. @fig:field-arrows-curl shows the two fields. @exr:curl-free-potential asks you to prove it in the plane.

::: figure fig:field-arrows-curl {fig=m1-06-field-arrows-curl width=1}
Two force fields in the plane. (a) $\mathbf{F}_1 = c\,(y, x)$ has zero curl and is conservative; the thin curves are lines of constant $U = -cxy$, and the arrows cross them at right angles. (b) $\mathbf{F}_2 = c\,(-y, x)$ turns around the origin. Its curl is $2c$ everywhere, and its work around the circle is not zero.
:::

The potential energy belongs to a [pair of bodies]{.idx key="potential energy!of a pair of bodies"}, not to one. The energy $mgy$ is the energy of the ball and the Earth together, held by the force between them. We say "the potential energy of the ball" for short. @sec:energy-of-systems returns to this.

::: check chk:conservative
1. A force does $-\qty{3}{J}$ of work from A to B along one path and $-\qty{5}{J}$ along another. Is it conservative?
2. Find the force for $U(x) = 4x^3 - 2x$ (in joules, with $x$ in metres) at $x = \qty{1}{m}$.
3. A ball of \qty{0.20}{kg} is \qty{3.0}{m} above the floor and \qty{2.2}{m} above a table. Find its $U_g$ for each zero, and the change of $U_g$ when it falls to the table.
4. Is the force $\mathbf{F} = (2x, 2y)\,\mathrm{N/m}$ conservative? If it is, give a potential energy.
:::
