---
title: Stokes' theorem
---

A farm is cut into fields by hedges. Walk once round each field in turn, always counterclockwise. You pass every hedge between two fields twice, once each way, and the hedge round the farm only once.

Now let the walk add up a circulation. On the inner hedges the two passes cancel, and the circulations of all the fields add up to the circulation round the farm. This is the idea of Stokes' theorem. The divergence theorem came from small boxes whose shared faces cancel, and Stokes' theorem comes from small loops whose shared edges cancel.

## The circulation around a small loop

Take a field $\mathbf{F}$ and a small rectangle in the $xy$ plane, with the corner $(x, y)$ and the sides $\Delta x$ and $\Delta y$, run counterclockwise as seen from $+z$. You run the bottom edge along $+x$, and it gives about $F_x(x, y)\,\Delta x$. You run the top edge along $-x$, and it gives about $-F_x(x, y + \Delta y)\,\Delta x$. Together they give $-(\partial F_x/\partial y)\,\Delta x\,\Delta y$. The right and left edges give $(\partial F_y/\partial x)\,\Delta x\,\Delta y$ in the same way. So the circulation around the small loop is
$$ \oint_\text{loop} \mathbf{F}\cdot\mathrm{d}\mathbf{r} \approx \left( \frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y} \right) \Delta x\,\Delta y = (\nabla\times\mathbf{F})\cdot\hat{\mathbf{z}}\,\Delta A , $$ {#eq:ith-loop-circulation}
with $\Delta A = \Delta x\,\Delta y$. For a small loop with any tilt, put the unit normal $\hat{\mathbf{n}}$ of the loop in place of $\hat{\mathbf{z}}$. The right-hand rule gives its direction: curl the fingers of your right hand along the loop, and your thumb points along $\hat{\mathbf{n}}$. This is the definition of the curl in Chapter 6, read backward.

## Two loops that share an edge

Two small loops side by side, both run counterclockwise, share an edge (@fig:ith-two-loops). The left loop runs up this edge and the right loop runs down it, so the two contributions cancel. What is left is the circulation around the outer edge of the pair.

::: figure fig:ith-two-loops {fig=f3-08-two-loops width=0.8}
Two small loops that share an edge, both run counterclockwise. The left loop runs up the shared edge and the right loop runs down it (accent), so the shared edge cancels in the sum. The sum of the two circulations is the circulation around the outer edge of the pair.
:::

Cut a surface into a net of small loops, all run the same way, as in @fig:ith-loop-splitter. Each inner edge is run once each way and cancels; each edge on the boundary belongs to one loop and stays. So the sum of the small circulations is the circulation around the boundary. By @eq:ith-loop-circulation each small loop gives $(\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}}\,\Delta A$, and as the loops shrink, the sum becomes the flux of the curl through the surface.

::: figure fig:ith-loop-splitter {fig=f3-08-loop-splitter width=0.8 interactive=loop-splitter}
A square in the plane field $\mathbf{F} = (-y + 0.3x^2,\ x)$, cut into $1$, $4$, $16$ and $64$ small squares, each run counterclockwise. In the panels of 1, 4 and 16 squares, each small square shows its circulation, and each inner edge carries two arrows that point opposite ways. For each number of cuts, the sum of the small circulations is the circulation around the outer edge (accent), 2 times the area of the square.
:::

## Green's theorem in the plane

Let $D$ be a flat bounded region in the $xy$ plane whose boundary curve $C$ is closed and smooth in pieces. Run $C$ counterclockwise, so that $D$ is on your left as you walk along it (@fig:ith-green-region). For a field whose components have continuous first partial derivatives on $D$ and on $C$, the sum of the small loops gives
$$ \oint_C \left( F_x\,\mathrm{d}x + F_y\,\mathrm{d}y \right) = \iint_D \left( \frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y} \right) \mathrm{d}x\,\mathrm{d}y . $$ {#eq:ith-green}
This is Green's theorem in the plane. George Green's essay of 1828 has results of this kind in space. Cauchy stated the form in the plane in 1846, and Riemann proved it in 1851 [@katz1979]. Math 3.0 gives the proof (math3:N2, Chapter 13).

For a rectangle $a \le x \le b$, $c \le y \le d$ the proof is short (@fig:ith-green-rectangle). Take the term with $F_x$ first. The bottom edge $y = c$ runs along $+x$ and the top edge $y = d$ along $-x$, and on the side edges $\mathrm{d}x = 0$. So this term gives
$$ \int_a^b F_x(x, c)\,\mathrm{d}x - \int_a^b F_x(x, d)\,\mathrm{d}x = -\int_a^b\!\int_c^d \frac{\partial F_x}{\partial y}\,\mathrm{d}y\,\mathrm{d}x , $$
by the fundamental theorem of calculus in $y$. That is the second term on the right of @eq:ith-green. The term with $F_y$ gives the first term in the same way, with $x$ and $y$ exchanged. A region of another shape is cut into rectangles, as in @fig:ith-loop-splitter, or into strips whose top and bottom are curves.

::: figure fig:ith-green-region {fig=f3-08-green-region width=0.8}
A region $D$ in the plane with its boundary $C$ run counterclockwise, so that $D$ is on the left of the arrows. A region with a hole has a second boundary, the edge of the hole, which is run clockwise (accent), so that the region is still on the left.
:::

::: figure fig:ith-green-rectangle {fig=f3-08-green-rectangle width=0.7}
Green's theorem on a rectangle. For the term with $F_x$, only the bottom edge (along $+x$) and the top edge (along $-x$, accent) count. The difference of $F_x$ between the top and the bottom edge, at each $x$, is the integral of $\partial F_x/\partial y$ up the strip between them (shaded).
:::

## An area from its edge

The field $\mathbf{F} = \tfrac{1}{2}(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$ has $\partial F_y/\partial x - \partial F_x/\partial y = \tfrac{1}{2} + \tfrac{1}{2} = 1$. So Green's theorem gives the area of $D$ as an integral around its edge:
$$ A = \frac{1}{2} \oint_C \left( x\,\mathrm{d}y - y\,\mathrm{d}x \right) . $$ {#eq:ith-area}
So you can find the area of a field by walking round it. A phone app does this: it notes points on your way and adds up the integral over the straight pieces between them. A planimeter does it on a map, where you trace the edge of the field and a wheel adds up the integral. For an ellipse with the semi-axes $a$ and $b$, the edge $x = a\cos\theta$, $y = b\sin\theta$ gives $x\,\mathrm{d}y - y\,\mathrm{d}x = ab\,\mathrm{d}\theta$, so $A = \pi a b$.

## The theorem

A curved surface is cut into small loops in the same way, each with its own normal, and gives the theorem below. Kelvin wrote it to Stokes in a letter in 1850, and Stokes set it as a question in the Smith's Prize examination at Cambridge in 1854 [@katz1979].

::: theorem thm:ith-stokes (Stokes' theorem) {lean="none: the divergence and Stokes theorems on curved surfaces in R^3 are not in Mathlib at the pin"}
Let $S$ be an oriented surface, smooth in pieces, with the unit normal $\hat{\mathbf{n}}$, whose edge is a closed curve $C$, smooth in pieces, run in the direction that the right-hand rule gives with $\hat{\mathbf{n}}$. Let $\mathbf{F}$ be a vector field whose components have continuous first partial derivatives on $S$ and on $C$. Then
$$ \oint_C \mathbf{F}\cdot\mathrm{d}\mathbf{r} = \int_S (\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:ith-stokes}
:::

The left side is the circulation of Chapter 7; the right side is the flux of the curl. "Oriented" means that the surface has two sides and that we choose one of them. The normal $\hat{\mathbf{n}}$ points out of this side everywhere, without a jump. Walk along $C$ with your head along $\hat{\mathbf{n}}$, and the surface is on your left. Green's theorem is the case of a flat surface with $\hat{\mathbf{n}} = \hat{\mathbf{z}}$. @eq:bsv-stokes uses the theorem for the magnetic field. Math 3.0 gives the proof (math3:N2, Chapter 15), and [@schey2005, Chapter III] also builds it from small loops. You find more worked cases in [@griffiths2017, Chapter 1], [@boas2006, Chapter 6] and [@riley2006, Chapter 11].

## Any surface with the same edge

The left side depends only on the curve $C$. So the right side must be the same for each surface with the edge $C$: a flat disc, a bowl as in @fig:ith-bowl-disc, or a long sock with $C$ as its opening.

::: figure fig:ith-bowl-disc {fig=f3-08-bowl-disc width=0.8 interactive=bowl-disc}
A circle $C$ of radius $R$ in the plane $z = 0$, with two surfaces that have it as their edge: the flat disc and a bowl (a half sphere) below it. The field is the curl of the flow of a turntable, $2\omega\,\hat{\mathbf{z}}$, drawn as arrows. Its flux through the disc and through the bowl (accent) is $2\omega\pi R^2$ for both. A deeper bowl, or a long sock, would have the same flux.
:::

The divergence theorem says why. The disc and the bowl together close a region. The outward normal of this closed surface is the normal of one of them and minus the normal of the other. So the difference of the two fluxes of $\nabla\times\mathbf{F}$ is the integral of $\nabla\cdot(\nabla\times\mathbf{F})$ over the region. Chapter 6 found that the divergence of a curl is zero, for a field with continuous second derivatives. So the difference is zero, and the two theorems of this chapter agree.

::: figure fig:ith-circle-circulation {fig=f3-08-circle-circulation width=0.8}
The flow on a turntable of radius \qty{0.15}{m} that turns at 33⅓ turns per minute, as arrows of $\mathbf{v} = \omega(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$. The speed grows in proportion to the distance from the centre. The circulation around the rim (accent) is $2\pi\omega R^2$. The curl is $2\omega$ at each point, also far from the centre, where a small paddle wheel on the surface would turn at the rate $\omega$.
:::

::: example ex:ith-turntable (The circulation of a turntable)
A turntable of radius $R = \qty{0.15}{m}$ turns at $\omega = \qty{3.4907}{rad/s}$, which is 33⅓ turns per minute (@fig:ith-circle-circulation). The velocity of its surface is $\mathbf{v} = \omega(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$. Find the circulation of $\mathbf{v}$ around the rim in two ways, and the flux of the curl through a bowl with the rim as its edge.

*Estimate.* The rim, about \qty{1}{m} long, moves at about $\qty{3.5}{rad/s} \times \qty{0.15}{m} = \qty{0.5}{m/s}$, so the circulation is near \qty{0.5}{m^2/s}.

*Around the rim.* On the rim $\mathbf{v}$ runs along it with the size $\omega R$, so
$$ \Gamma = \omega R \times 2\pi R = 2\pi\omega R^2 = \qty{0.4935}{m^2/s} . $$

*Curl.* The curl of $\mathbf{v}$ has the $z$ component $\partial v_y/\partial x - \partial v_x/\partial y = \omega + \omega = 2\omega$, which is \qty{6.981}{1/s} at each point. The flux of the curl through the disc is $2\omega \times \pi R^2 = \qty{0.4935}{m^2/s}$, as @eq:ith-stokes says.

*Bowl.* The flux of the constant $2\omega\,\hat{\mathbf{z}}$ through a surface on the rim is $2\omega$ times the signed area of its shadow on the plane of the rim. The shadow of a bowl is the disc, so the bowl has the same flux, \qty{0.4935}{m^2/s}.

*Check.* The curl $2\omega$ is twice the rate of turning, as Chapter 6 found for a body that turns as a whole. The units: $(\mathrm{1/s})\,\mathrm{m^2} = \mathrm{m^2/s}$.
:::

## Where the theorem fails

Stokes' theorem needs a surface with two sides. Give a strip of paper one half twist and glue its ends: this Möbius strip has only one side. Carry a normal once around it, and it comes back pointing the other way, so the flux through the strip has no meaning. But each closed curve also bounds a surface with two sides. So the limit is on the surface you choose, not on the curve.

The theorem also needs a field that is smooth on the whole surface. A surface on a loop round a wire must cross the wire, where the curl of its magnetic field is not zero (@sec:ith-faraday-ampere).

This decides when a field has a potential. A region is simply connected if each closed loop in it bounds a surface that also lies in the region, as in a ball, a box, or all of space. If $\nabla\times\mathbf{F} = \mathbf{0}$ in such a region, the circulation around each loop is zero by Stokes' theorem. In it the work of $\mathbf{F}$ does not depend on the path, and $\mathbf{F} = -\nabla U$ for a potential $U$, as in Chapter 7. In a region with a hole through it, as the space about a wire, a loop round the hole bounds no surface in the region. There a field with zero curl can still have a circulation, as the field of a wire does (@fig:ith-wire-hole).

::: check chk:ith-stokes
1. Use @eq:ith-area to find the area of the triangle with the corners $(0, 0)$, $(a, 0)$ and $(0, b)$.
2. Find the circulation of $\mathbf{F} = y\,\hat{\mathbf{x}}$ around the unit circle in the $xy$ plane, run counterclockwise, in two ways: by the integral around the circle and by Stokes' theorem.
3. Show, with the divergence theorem, that the flux of a curl $\nabla\times\mathbf{F}$ out of any closed surface is zero, and say what this means for the edge of a closed surface.
:::
