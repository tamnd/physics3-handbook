---
title: Stokes' theorem
---

The divergence theorem came from small boxes whose shared faces cancel. Stokes' theorem comes from small loops whose shared edges cancel. Chapter 6 gave the curl of a field through the circulation around a small loop, per unit area of the loop. Here we add up many small loops on a surface, and the sum becomes the circulation around the edge of the surface.

## The circulation around a small loop

Take a field $\mathbf{F}$ and a small rectangle in the $xy$ plane, with the corner $(x, y)$ and the sides $\Delta x$ and $\Delta y$, run counterclockwise as seen from $+z$. The bottom edge, run along $+x$, gives about $F_x(x, y)\,\Delta x$, and the top edge, run along $-x$, gives about $-F_x(x, y + \Delta y)\,\Delta x$. Together they give $-(\partial F_x/\partial y)\,\Delta x\,\Delta y$. The right and left edges give $(\partial F_y/\partial x)\,\Delta x\,\Delta y$ in the same way. So the circulation around the small loop is
$$ \oint_\text{loop} \mathbf{F}\cdot\mathrm{d}\mathbf{r} \approx \left( \frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y} \right) \Delta x\,\Delta y = (\nabla\times\mathbf{F})\cdot\hat{\mathbf{z}}\,\Delta A , $$ {#eq:ith-loop-circulation}
with $\Delta A = \Delta x\,\Delta y$. For a small loop with any tilt, the same holds with $\hat{\mathbf{z}}$ replaced by the unit normal $\hat{\mathbf{n}}$ of the loop. The normal is chosen by the right-hand rule: curl the fingers of your right hand along the loop, and your thumb points along $\hat{\mathbf{n}}$. This is the definition of the curl of Chapter 6, read backward. The component of the curl along a normal is the circulation per unit area of a small loop at a right angle to it.

## Two loops that share an edge

Put two small loops side by side, both run counterclockwise, so that they share an edge, as in @fig:ith-two-loops. The left loop runs up the shared edge, and the right loop runs down it. The two contributions of the shared edge are the same integral with opposite signs, so they cancel when you add the two loops. What is left is the circulation around the outer edge of the pair, which is the loop around the rectangle that the two make together.

::: figure fig:ith-two-loops {fig=f3-08-two-loops width=0.8}
Two small loops that share an edge, both run counterclockwise. The left loop runs up the shared edge and the right loop runs down it (accent), so the shared edge cancels in the sum. The sum of the two circulations is the circulation around the outer edge of the pair.
:::

Cut a surface into a net of small loops, all run the same way, as in @fig:ith-loop-splitter. Each inner edge belongs to two loops and is run once each way, so it cancels. Each edge on the outer boundary belongs to one loop and stays. The sum of the circulations of the small loops is the circulation around the boundary. By @eq:ith-loop-circulation, each small loop gives $(\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}}\,\Delta A$, and as the loops shrink, the sum becomes the flux of the curl through the surface.

::: figure fig:ith-loop-splitter {fig=f3-08-loop-splitter width=0.8 interactive=loop-splitter}
A square in the plane field $\mathbf{F} = (-y + 0.3x^2,\ x)$, cut into $1$, $4$, $16$ and $64$ small squares, each run counterclockwise. In the panels of 1, 4 and 16 squares, each small square shows its circulation, and each inner edge carries two arrows that point opposite ways. The moving version has a slider for the number of cuts: the sum of the small circulations stays equal to the circulation around the outer edge (accent), 2 times the area of the square.
:::

## Green's theorem in the plane

Let $D$ be a flat bounded region in the $xy$ plane whose boundary curve $C$ is closed and smooth in pieces. Run $C$ counterclockwise, so that $D$ is on your left as you walk along it. For a field whose components have continuous first partial derivatives on $D$ and on $C$, the sum of the small loops gives
$$ \oint_C \left( F_x\,\mathrm{d}x + F_y\,\mathrm{d}y \right) = \iint_D \left( \frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y} \right) \mathrm{d}x\,\mathrm{d}y . $$ {#eq:ith-green}
This is Green's theorem in the plane. It carries the name of George Green, whose essay of 1828 has results of this kind in space. Cauchy stated the form in the plane in 1846, and Riemann proved it in 1851 [@katz1979]. Math 3.0 gives the proof (math3:N2, Chapter 13). @fig:ith-green-region shows the region and the direction of the boundary.

::: figure fig:ith-green-region {fig=f3-08-green-region width=0.8}
A region $D$ in the plane with its boundary $C$ run counterclockwise, so that $D$ is on the left of the arrows. A region with a hole has a second boundary, the edge of the hole, which is run clockwise (accent), so that the region is still on the left.
:::

For a rectangle the proof takes a few lines, and @fig:ith-green-rectangle shows it. Take the rectangle $a \le x \le b$, $c \le y \le d$, and look first at the term with $F_x$. On the bottom edge, at $y = c$, the curve runs along $+x$, and on the top edge, at $y = d$, it runs along $-x$. On the two side edges $x$ does not change, and $\mathrm{d}x = 0$. So the left side gives
$$ \int_a^b F_x(x, c)\,\mathrm{d}x - \int_a^b F_x(x, d)\,\mathrm{d}x = -\int_a^b\!\int_c^d \frac{\partial F_x}{\partial y}\,\mathrm{d}y\,\mathrm{d}x , $$
by the fundamental theorem of calculus in $y$. That is the second term on the right of @eq:ith-green. The term with $F_y$ gives the first term in the same way, with the roles of $x$ and $y$ exchanged. A region of another shape is cut into rectangles, as in @fig:ith-loop-splitter, or into strips whose top and bottom are curves.

::: figure fig:ith-green-rectangle {fig=f3-08-green-rectangle width=0.7}
Green's theorem on a rectangle. For the term with $F_x$, only the bottom edge (along $+x$) and the top edge (along $-x$, accent) count. The difference of $F_x$ between the top and the bottom edge, at each $x$, is the integral of $\partial F_x/\partial y$ up the strip between them (shaded).
:::

## An area from its edge

Choose a field whose curl is 1 in the plane, as $\mathbf{F} = \tfrac{1}{2}(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$: then $\partial F_y/\partial x - \partial F_x/\partial y = \tfrac{1}{2} + \tfrac{1}{2} = 1$. Green's theorem gives the area of $D$ as an integral around its edge:
$$ A = \frac{1}{2} \oint_C \left( x\,\mathrm{d}y - y\,\mathrm{d}x \right) . $$ {#eq:ith-area}
A planimeter is a tool that does this integral by hand: you trace the edge of a field on a map with its pointer, and a wheel adds up the integral and reads the area. The app on a phone that gives the area of a field from the points that you walk round does the same sum, over the straight pieces between the points.

::: example ex:ith-planimeter (The area of an ellipse from its edge)
An ellipse has the semi-axes $a = \qty{0.20}{m}$ and $b = \qty{0.10}{m}$. Find its area from @eq:ith-area.

*Estimate.* The ellipse fits in a rectangle of $\qty{0.40}{m} \times \qty{0.20}{m} = \qty{0.080}{m^2}$, and it fills a bit more than three quarters of it, so the area is near \qty{0.06}{m^2}.

*Edge.* Run the edge as $x = a\cos\theta$, $y = b\sin\theta$, with $\theta$ from 0 to $2\pi$. Then $\mathrm{d}x = -a\sin\theta\,\mathrm{d}\theta$ and $\mathrm{d}y = b\cos\theta\,\mathrm{d}\theta$, and
$$ x\,\mathrm{d}y - y\,\mathrm{d}x = ab\,(\cos^2\theta + \sin^2\theta)\,\mathrm{d}\theta = ab\,\mathrm{d}\theta . $$

*Area.* The integral around the edge is $2\pi ab$, so
$$ A = \frac{1}{2} \times 2\pi ab = \pi a b = \qty{0.06283}{m^2} . $$

*Check.* For $a = b$ the ellipse is a circle and the area is $\pi a^2$. The ellipse fills $\pi/4 = 0.785$ of its rectangle, as the estimate guessed. The units: $x\,\mathrm{d}y$ is a length times a length, an area.
:::

## The theorem

A surface in space that is not flat is cut into small loops in the same way, each with its own normal, and the inner edges cancel as before. The result is the theorem that Kelvin wrote to Stokes in a letter in 1850, and that Stokes set as a question in the Smith's Prize examination at Cambridge in 1854 [@katz1979].

::: theorem thm:ith-stokes (Stokes' theorem) {lean="none: the divergence and Stokes theorems on curved surfaces in R^3 are not in Mathlib at the pin"}
Let $S$ be an oriented surface, smooth in pieces, with the unit normal $\hat{\mathbf{n}}$, whose edge is a closed curve $C$, smooth in pieces, run in the direction that the right-hand rule gives with $\hat{\mathbf{n}}$. Let $\mathbf{F}$ be a vector field whose components have continuous first partial derivatives on $S$ and on $C$. Then
$$ \oint_C \mathbf{F}\cdot\mathrm{d}\mathbf{r} = \int_S (\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:ith-stokes}
:::

The left side is the circulation of Chapter 7 around the edge. The right side is the flux of the curl through the surface. "Oriented" means that the surface has two sides and that we choose one of them, with $\hat{\mathbf{n}}$ pointing out of that side, continuously over the whole surface. The direction of $C$ goes with this choice: walk along $C$ upright, with your head along $\hat{\mathbf{n}}$, and the surface is on your left. Green's theorem is the case of a flat surface in the $xy$ plane with $\hat{\mathbf{n}} = \hat{\mathbf{z}}$. E1 uses the theorem for the magnetic field in @eq:bsv-stokes. Math 3.0 gives the proof (math3:N2, Chapter 15). [@schey2005, Chapter III] builds the theorem from small loops as we did, and [@griffiths2017, Chapter 1], [@boas2006, Chapter 6] and [@riley2006, Chapter 11] give more worked cases of both theorems.

## Any surface with the same edge

The theorem has a surprise in it. The left side depends only on the curve $C$. So the right side must be the same for each surface with the edge $C$: a flat disc, a bowl, or a long sock with $C$ as its opening. @fig:ith-bowl-disc shows a disc and a bowl on the same circle.

::: figure fig:ith-bowl-disc {fig=f3-08-bowl-disc width=0.8 interactive=bowl-disc}
A circle $C$ of radius $R$ in the plane $z = 0$, with two surfaces that have it as their edge: the flat disc and a bowl (a half sphere) below it. The field is the curl of the flow of a turntable, $2\omega\,\hat{\mathbf{z}}$, drawn as arrows. Its flux through the disc and through the bowl (accent) is $2\omega\pi R^2$ for both. The moving version lets you change the depth of the bowl, from a flat disc to a long sock: the flux stays the same.
:::

The divergence theorem says why. Take the disc and the bowl together. They close a region, and on this closed surface the outward normal is the normal of one of them and minus the normal of the other. The flux of $\nabla\times\mathbf{F}$ out of the closed surface is therefore the difference of the two fluxes. By the divergence theorem it is the integral of $\nabla\cdot(\nabla\times\mathbf{F})$ over the region, and Chapter 6 found that the divergence of a curl is zero for a field with continuous second derivatives. So the difference is zero, and the two theorems of this chapter agree with each other.

The flow on a turntable in @fig:ith-circle-circulation is a field whose curl you can see.

::: figure fig:ith-circle-circulation {fig=f3-08-circle-circulation width=0.8}
The flow on a turntable of radius \qty{0.15}{m} that turns at 33⅓ turns per minute, as arrows of $\mathbf{v} = \omega(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$. The speed grows in proportion to the distance from the centre. The circulation around the rim (accent) is $2\pi\omega R^2$. The curl is $2\omega$ at each point, also at points far from the centre, where a small paddle wheel on the surface would turn at the rate $\omega$.
:::

::: example ex:ith-turntable (The circulation of a turntable)
A turntable of radius $R = \qty{0.15}{m}$ turns at $\omega = \qty{3.4907}{rad/s}$, which is 33⅓ turns per minute. The velocity of its surface is $\mathbf{v} = \omega(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$. Find the circulation of $\mathbf{v}$ around the rim in two ways, and the flux of the curl through a bowl with the rim as its edge.

*Estimate.* The rim moves at about $\qty{3.5}{rad/s} \times \qty{0.15}{m} = \qty{0.5}{m/s}$, and the rim is about \qty{1}{m} long, so the circulation is near \qty{0.5}{m^2/s}.

*Around the rim.* On the rim $\mathbf{v}$ is along the rim, with the size $\omega R$, so the circulation is the speed times the length of the rim:
$$ \Gamma = \omega R \times 2\pi R = 2\pi\omega R^2 = \qty{0.4935}{m^2/s} . $$

*Curl.* The curl of $\mathbf{v}$ has the $z$ component $\partial v_y/\partial x - \partial v_x/\partial y = \omega + \omega = 2\omega$, which is \qty{6.981}{1/s} at each point. The flux of the curl through the disc is $2\omega \times \pi R^2 = \qty{0.4935}{m^2/s}$, as @eq:ith-stokes says.

*Bowl.* The curl is the constant vector $2\omega\,\hat{\mathbf{z}}$. Its flux through any surface with the rim as its edge is $2\omega$ times the signed area of the shadow of the surface on the plane of the rim. A part that folds back counts with a minus sign. For a bowl that shadow is the disc. So the bowl has the same flux, \qty{0.4935}{m^2/s}.

*Check.* The curl $2\omega$ is twice the rate of turning, as Chapter 6 found for a body that turns as a whole. The units: $(\mathrm{1/s})\,\mathrm{m^2} = \mathrm{m^2/s}$, the unit of a circulation of a velocity.
:::

## Where the theorem fails

Stokes' theorem needs a surface with two sides. A Möbius strip, a band with one half twist, has one side: a normal carried once around the band comes back pointing the other way. There is no choice of $\hat{\mathbf{n}}$ that is continuous over the strip, and the flux through it has no meaning. Each surface that a closed curve bounds can be replaced by one with two sides, so this limit is about the choice of the surface, not about the curve.

The theorem also needs a field that is smooth on the whole surface. The magnetic field of a long straight wire has zero curl at each point outside the wire, yet its circulation around the wire is not zero. A surface with a loop round the wire as its edge must cross the wire, where the field is not smooth, or where the curl is not zero if the wire has a thickness. @sec:ith-faraday-ampere works this out, and @fig:ith-wire-hole shows it.

The same point decides when a field has a potential. If $\nabla\times\mathbf{F} = \mathbf{0}$ in a region, and each closed loop in the region bounds a surface inside the region, then the circulation around each loop is zero by Stokes' theorem. A region of this kind is simply connected: a ball, a box, or all of space. In such a region the work of $\mathbf{F}$ from one point to another does not depend on the path, and $\mathbf{F} = -\nabla U$ for a potential $U$, as Chapter 7 built. Take a region with a hole through it, as the space about a wire. A loop round the hole bounds no surface in the region, and a field with zero curl can still have a circulation.

::: check chk:ith-stokes
1. Use @eq:ith-area to find the area of the triangle with the corners $(0, 0)$, $(a, 0)$ and $(0, b)$.
2. Find the circulation of $\mathbf{F} = y\,\hat{\mathbf{x}}$ around the unit circle in the $xy$ plane, run counterclockwise, in two ways: by the integral around the circle and by Stokes' theorem.
3. Show, with the divergence theorem, that the flux of a curl $\nabla\times\mathbf{F}$ out of any closed surface is zero, and say what this means for the edge of a closed surface.
:::
