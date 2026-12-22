---
title: The differential forms
---

A leaf that floats near the bank of a stream turns as it goes. The water on one side of it is faster than on the other. So a flow can turn at a point, even where the stream runs straight. In this section you measure how much a field turns at a point, with the curl, the circulation for each unit of area. Ampère's law, @eq:bsv-ampere, speaks about a whole curve and the current through it. Chapter 3 turned Gauss's law about a whole surface into a statement at each point, $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$, with the divergence. With the curl you can do the same for Ampère's law. The result is two equations at each point: one says what makes $\mathbf{B}$ turn, and the other says that its lines have no ends.

## The curl

Take a small flat loop round a point, with the area $A$ and the unit normal $\hat{\mathbf{n}}$, the normal and the direction round the loop linked by the right-hand rule. Make the loop smaller and smaller. Its circulation goes to zero, but the circulation divided by the area has a limit.

::: definition def:bsv-curl (Curl)
The **curl** of a vector field $\mathbf{F}$ at a point is the vector $\nabla\times\mathbf{F}$ whose part along any unit vector $\hat{\mathbf{n}}$ is the circulation for each unit of area round a small loop at right angles to $\hat{\mathbf{n}}$:
$$ (\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}} = \lim_{A\to 0}\frac{1}{A}\oint \mathbf{F}\cdot\mathrm{d}\boldsymbol{\ell} . $$ {#eq:bsv-curl-def}
:::

::: derivation der:bsv-curl-square (The curl in Cartesian coordinates)
Take a small square with the sides $\mathrm{d}x$ and $\mathrm{d}y$ and the lower left corner at $(x, y)$, in the $xy$ plane, counterclockwise, so that $\hat{\mathbf{n}} = \hat{\mathbf{z}}$, as in @fig:bsv-curl-square. The bottom side goes along $+x$ and gives $F_x(x, y)\,\mathrm{d}x$. The top side goes along $-x$ and gives $-F_x(x, y + \mathrm{d}y)\,\mathrm{d}x$. Together they give
$$ -\left[F_x(x, y + \mathrm{d}y) - F_x(x, y)\right]\mathrm{d}x = -\frac{\partial F_x}{\partial y}\,\mathrm{d}x\,\mathrm{d}y . $$
The right side and the left side give in the same way $+(\partial F_y/\partial x)\,\mathrm{d}x\,\mathrm{d}y$. Divide by the area $\mathrm{d}x\,\mathrm{d}y$:
$$ (\nabla\times\mathbf{F})_z = \frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y} . $$
The squares in the $yz$ and $zx$ planes give the other two parts, by the cyclic change $x \to y \to z \to x$. Together,
$$ \nabla\times\mathbf{F} = \left(\frac{\partial F_z}{\partial y} - \frac{\partial F_y}{\partial z},\ \frac{\partial F_x}{\partial z} - \frac{\partial F_z}{\partial x},\ \frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y}\right) , $$ {#eq:bsv-curl}
which is the cross product of the operator $\nabla = (\partial_x, \partial_y, \partial_z)$ with $\mathbf{F}$.
:::

::: figure fig:bsv-curl-square {fig=e1-08-curl-square width=0.9}
A small square in the $xy$ plane, taken counterclockwise, in a field $\mathbf{F}$ whose $x$ part grows with $y$. The top side, taken along $-x$, gives more than the bottom side, taken along $+x$, so their sum is $-(\partial F_x/\partial y)\,\mathrm{d}x\,\mathrm{d}y$. A small paddle wheel at the square would turn clockwise.
:::

Think of the leaf again, or better, put a small [paddle wheel]{.idx} in the field, with its axis along $\hat{\mathbf{n}}$, and think of $\mathbf{F}$ as the velocity of a fluid. The wheel turns when the fluid pushes one side of it harder than the other, and its rate of turning is proportional to $(\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}}$. @fig:bsv-curl-fields shows two fields that both go round in circles. The first, $\mathbf{F} = (-y, x)$, turns like a rigid wheel, and its curl is $(0, 0, 2)$ everywhere. The second, $\mathbf{F} = (-y, x)/(x^2 + y^2)$, goes round with a speed that falls as $1/r$. A paddle wheel away from the centre does not turn, because the faster flow on its inner side turns it one way, and the longer path on its outer side turns it the other way by the same amount. Its curl is zero everywhere except at the origin. Field lines that go round in circles do not by themselves mean a curl.

::: figure fig:bsv-curl-fields {fig=e1-08-curl-fields width=1}
(a) The field $(-y, x)$, a rigid rotation, with curl $2\hat{\mathbf{z}}$ at every point. A paddle wheel anywhere turns counterclockwise. (b) The field $(-y, x)/(x^2 + y^2)$, which has the shape of the field of a long wire, with zero curl away from the origin. A paddle wheel at a point away from the centre goes round the centre but does not turn about its own axis.
:::

## Stokes' theorem

The circulation round a large loop is the sum of the circulations round small loops that tile a surface inside it, @fig:bsv-stokes-tiles. Each inner edge belongs to two tiles and is taken once in each direction, so its two parts cancel. Only the outer edge is left. Each small tile gives $(\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}}\,\mathrm{d}A$, by @eq:bsv-curl-def. This gives [Stokes' theorem]{.idx} (math3:N2, Chapter 15):
$$ \oint_C \mathbf{F}\cdot\mathrm{d}\boldsymbol{\ell} = \int_S (\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}}\,\mathrm{d}A , $$ {#eq:bsv-stokes}
for any surface $S$ whose edge is $C$, with $\hat{\mathbf{n}}$ and the direction round $C$ linked by the right-hand rule. In the plane it is [Green's theorem]{.idx} (math3:N2, Chapter 13). It plays the part for the curl that the divergence theorem played for the divergence in Chapter 3.

::: figure fig:bsv-stokes-tiles {fig=e1-08-stokes-tiles width=1}
(a) A surface with the edge $C$, cut into small tiles, each taken in the same direction. On each inner edge the two neighbouring tiles go in opposite directions, and their contributions cancel. (b) A field with a numerical check: the circulation round $C$ and the sum of the curl over the tiles agree to the accuracy of the sum.
:::

## Ampère's law at a point

::: derivation der:bsv-curl-b (The curl of the magnetic field)
Let the current be spread through space with the current density $\mathbf{J}$, the current through each unit of area at right angles to the flow. The current through a surface $S$ is $\int_S \mathbf{J}\cdot\hat{\mathbf{n}}\,\mathrm{d}A$. Ampère's law, @eq:bsv-ampere, and Stokes' theorem, @eq:bsv-stokes, give for every surface $S$ with its edge $C$
$$ \int_S (\nabla\times\mathbf{B})\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \oint_C \mathbf{B}\cdot\mathrm{d}\boldsymbol{\ell} = \mu_0\int_S \mathbf{J}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$
This holds for every surface, also for a small one round any point with any normal. So the integrands are equal at every point:
$$ \nabla\times\mathbf{B} = \mu_0\mathbf{J} . $$ {#eq:bsv-curl-b}
:::

The field turns only where a current flows, and the current is the axis of the turning. Outside the currents, $\nabla\times\mathbf{B} = 0$, even where the field lines are circles. The field of a long wire is the second field of @fig:bsv-curl-fields, times $\mu_0 I/(2\pi)$. Its curl is zero everywhere outside the wire, and all its circulation comes from the wire itself.

::: example ex:bsv-curl-thick-wire (The curl inside and outside a thick wire)
Check @eq:bsv-curl-b for the thick wire of @der:bsv-thick-wire, with the current along $+z$.

*Solution.* Inside, $B = \mu_0 I r/(2\pi a^2)$ along $\hat{\boldsymbol{\phi}} = (-y, x)/r$, so
$$ \mathbf{B} = \frac{\mu_0 I}{2\pi a^2}\,(-y, x, 0), \qquad (\nabla\times\mathbf{B})_z = \frac{\mu_0 I}{2\pi a^2}\,(1 + 1) = \frac{\mu_0 I}{\pi a^2} = \mu_0 J . $$
The other parts are zero, because $\mathbf{B}$ does not depend on $z$ and has no $z$ part. Outside, $\mathbf{B} = \mu_0 I\,(-y, x, 0)/(2\pi(x^2 + y^2))$. With $r^2 = x^2 + y^2$,
$$ \frac{\partial}{\partial x}\frac{x}{r^2} = \frac{r^2 - 2x^2}{r^4}, \qquad \frac{\partial}{\partial y}\frac{-y}{r^2} = -\frac{r^2 - 2y^2}{r^4} , $$
and the curl is $(\mu_0 I/2\pi)\,(r^2 - 2x^2 + r^2 - 2y^2)/r^4 = 0$, where $J = 0$.

*Check.* The circulation round a circle of radius $r$ outside is $\mu_0 I$ for every $r$. Between two such circles there is no current, so no curl, as found.
:::

## No sources of B

The field of one current element, @eq:bsv-element, goes round the line of the element in circles. It has no part toward the element or away from it. So its field lines do not start or end anywhere, and the same holds for the sum over a circuit. In the language of Chapter 3, $\mathbf{B}$ has no sources.

::: derivation der:bsv-div-b (The divergence of the magnetic field)
For an element $I\,\mathrm{d}\boldsymbol{\ell}$ at the origin, $\mathrm{d}\mathbf{B} = (\mu_0 I/4\pi)\,\mathrm{d}\boldsymbol{\ell}\times\mathbf{G}$, with $\mathbf{G} = \hat{\mathbf{r}}/r^2$, the field of a point charge up to a constant. For a constant vector $\mathbf{a}$ the rule for the divergence of a cross product gives $\nabla\cdot(\mathbf{a}\times\mathbf{G}) = \mathbf{G}\cdot(\nabla\times\mathbf{a}) - \mathbf{a}\cdot(\nabla\times\mathbf{G})$. The first term is zero because $\mathbf{a}$ is constant. The second is zero because $\mathbf{G}$ is the field of a point charge, which has no curl: its circulation round every closed curve is zero (Chapter 4). So $\nabla\cdot\mathrm{d}\mathbf{B} = 0$ away from the element, and the sum over a circuit gives
$$ \nabla\cdot\mathbf{B} = 0 . $$ {#eq:bsv-div-b}
With the divergence theorem (Chapter 3), the flux of $\mathbf{B}$ through every closed surface $S$ is zero:
$$ \oint_S \mathbf{B}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = 0 . $$ {#eq:bsv-gauss-b}
:::

Compare Gauss's law. The flux of $\mathbf{E}$ through a closed surface counts the charge inside. The flux of $\mathbf{B}$ is always zero, so there is no magnetic charge to count: no **magnetic monopole**, a single north pole or south pole by itself. Every field line of $\mathbf{B}$ that enters a closed surface leaves it again. The lines close on themselves, as the lines of the loop in @fig:bsv-loop-dipole do, or they go on for ever without an end.

@fig:bsv-magnet-cut shows what this means for a [bar magnet]{.idx sub="cut in two"}. Cut it in two, and each half is a whole magnet with a north end and a south end. Cut again, and the same happens, down to the atoms. Inside the magnet the field lines run from the south end to the north end and close the lines outside. Chapter 9 shows that the field of a magnet comes from small loops of current in its atoms, and the field of a loop has no ends.

::: figure fig:bsv-magnet-cut {fig=e1-08-magnet-cut width=1}
(a) A bar magnet, modelled as a short solenoid, with its field lines computed from the Biot-Savart law: the lines leave the north end, go round outside, enter the south end and close inside. (b) The magnet cut in two: each half has its own north and south ends, and its own closed lines. A closed surface round one end has as many lines going in as going out.
:::

Physicists have looked for [magnetic monopoles]{.idx key="magnetic monopole!searches for"} for a century, because some theories of the forces between particles predict them. Searches in cosmic rays, in old rock and in the collisions of accelerators have found none. If one is found, @eq:bsv-div-b gets a source term, as Gauss's law has one. Until then, $\nabla\cdot\mathbf{B} = 0$ is a law, tested with every field ever measured.

There is one more check of the two equations. The divergence of a curl is always zero, $\nabla\cdot(\nabla\times\mathbf{F}) = 0$, as you can check from @eq:bsv-curl: the mixed second derivatives cancel in pairs. So @eq:bsv-curl-b gives $\nabla\cdot\mathbf{J} = 0$: no charge collects at any point. This is the condition "steady" of Ampère's law. When charge does collect, as on the plates of a capacitor, @eq:bsv-curl-b cannot be complete. Chapter 12 finds the missing term.

::: check chk:bsv-differential
1. Find the curl of $\mathbf{F} = (y, 0, 0)$. Which way does a paddle wheel at the origin turn?
2. A field is $\mathbf{B} = (B_0 x/L, B_0 y/L, 0)$. Can it be a magnetic field? Why?
3. The field lines of a field go in circles round the $z$ axis. Must its curl be different from zero somewhere?
4. Why does $\nabla\cdot\mathbf{B} = 0$ mean that the field lines of a solenoid close outside it?
:::
