---
title: The Minkowski metric and the scalar product
---

The components of a four-vector change from frame to frame. Some combinations of them do not. Chapter 5 found one for the displacement between two events, the interval. This section writes the interval with a matrix, the Minkowski metric, and with it builds a product of two four-vectors that every frame agrees on.

## The interval as a sum with signs

In the notation of @eq:fvc-event the interval of @eq:std-interval reads

$$
s^2 = (\Delta x^0)^2 - (\Delta x^1)^2 - (\Delta x^2)^2 - (\Delta x^3)^2 .
$$

Each square comes with the sign $+1$ or $-1$. Collect the signs on the diagonal of a matrix.

::: definition def:fvc-metric (Minkowski metric)
The **Minkowski metric** is the matrix

$$
\eta_{\mu\nu} = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & -1 & 0 & 0 \\ 0 & 0 & -1 & 0 \\ 0 & 0 & 0 & -1 \end{pmatrix} .
$$ {#eq:fvc-metric}
:::

Both indices of $\eta_{\mu\nu}$ are low. With the summation convention the interval is

$$
s^2 = \eta_{\mu\nu}\,\Delta x^\mu\,\Delta x^\nu .
$$ {#eq:fvc-interval}

Here both $\mu$ and $\nu$ are summed, so the right side has 16 terms. The 12 terms with $\mu \neq \nu$ are zero, since $\eta_{\mu\nu}$ is zero off its diagonal. The four that are left are the four squares, with their signs. The pattern of the signs, $(+, -, -, -)$, is called the signature of the metric. Some books use the opposite signs, $(-, +, +, +)$, as @sec:std-interval warned for the interval. This book writes $\eta$ for this matrix only, and always with its two indices.

## The scalar product

The same matrix combines two different four-vectors. For two four-vectors $A$ and $B$, the scalar product is

$$
A \cdot B = \eta_{\mu\nu}\,A^\mu B^\nu = A^0 B^0 - A^1 B^1 - A^2 B^2 - A^3 B^3 .
$$ {#eq:fvc-scalar}

The scalar product of a four-vector with itself, $A \cdot A$, is its norm. For a displacement the norm is the interval. The scalar product is symmetric, $A \cdot B = B \cdot A$, and it is linear in each factor, as the dot product of two arrows in space is. It differs in the signs. The space parts enter with a minus, so the norm of a four-vector can be positive, zero or negative.

::: derivation der:fvc-invariant (The scalar product is the same in every frame)
Let $S'$ move at $\beta c$ along $x$. By @eq:fvc-boost the time components and the $x$ components of $A$ change to

$$
A'^0 = \gamma\,(A^0 - \beta A^1) , \qquad A'^1 = \gamma\,(A^1 - \beta A^0) ,
$$

and those of $B$ change in the same way. Multiply the two time components:

$$
A'^0 B'^0 = \gamma^2 \left( A^0 B^0 - \beta A^0 B^1 - \beta A^1 B^0 + \beta^2 A^1 B^1 \right) .
$$

Multiply the two $x$ components:

$$
A'^1 B'^1 = \gamma^2 \left( A^1 B^1 - \beta A^1 B^0 - \beta A^0 B^1 + \beta^2 A^0 B^0 \right) .
$$

Subtract the second line from the first. The terms with one factor of $\beta$ are the same in both lines, so they cancel. The rest has the factor $\gamma^2 (1 - \beta^2) = 1$:

$$
A'^0 B'^0 - A'^1 B'^1 = \gamma^2 (1 - \beta^2) \left( A^0 B^0 - A^1 B^1 \right) = A^0 B^0 - A^1 B^1 .
$$

The components 2 and 3 do not change in this boost, so neither do the last two terms of @eq:fvc-scalar. Hence $A' \cdot B' = A \cdot B$. A turn of the space axes leaves $A^0$ and $B^0$ as they are and keeps the dot product of the space parts, as for any two arrows in space. Every Lorentz transformation is made of boosts and turns, so none of them changes the scalar product.
:::

For $A = B$ the derivation is the invariance of the interval, @der:std-interval, once more. The result also works the other way. The matrices that keep the scalar product of every pair of four-vectors are exactly the Lorentz transformations, once those that mirror space or reverse time are left out. Many books take this as their definition.

Quantities that every frame agrees on have a name.

::: definition def:fvc-invariant (Lorentz invariant)
A **Lorentz invariant** is a quantity that has the same value in every inertial frame.
:::

The speed of light is a Lorentz invariant, and so are the interval between two events, the proper time along a world line and the scalar product of two four-vectors. The time between two events, the length of a rod and the component $A^0$ of a four-vector are not. Do not confuse an invariant with a conserved quantity. A conserved quantity keeps its value from before a process to after it, in one frame. An invariant has one value in all frames at once. The kinetic energy of two balls is conserved in an elastic collision, but its value depends on the frame in which the balls are watched.

## Three kinds of four-vectors

The sign of the norm is the same in every frame, so it sorts four-vectors as @sec:std-interval sorted pairs of events. A four-vector with $A \cdot A > 0$ is timelike, and its arrow lies inside the light cone. With $A \cdot A = 0$ it is lightlike, and its arrow lies on the cone. With $A \cdot A < 0$ it is spacelike, and its arrow lies outside the cone. Whether a timelike or lightlike arrow points into the upper or the lower half of the cone is told by the sign of $A^0$. No boost changes that sign, by @sec:std-causality. For a spacelike four-vector the sign of $A^0$ depends on the frame, as for the beacon of @fig:fvc-opening.

A lightlike four-vector shows how far the scalar product is from the dot product of arrows in space. The displacement $L = (4, 4, 0, 0)$ of the flash in @fig:fvc-opening has the norm $16 - 16 = 0$, but it is not zero. In space only the zero arrow has length zero. In spacetime a whole cone of four-vectors has norm zero.

::: example ex:fvc-three-arrows (The three arrows of the opening)
*Problem.* In $S$ the arrows of @fig:fvc-opening are $A = (5, 4, 0, 0)$, $L = (4, 4, 0, 0)$ and $B = (2, 4, 0, 0)$, in years and light years. In the frame $S'$ at $0.6c$ they are $A = (3.25, 1.25, 0, 0)$, $L = (2, 2, 0, 0)$ and $B = (-0.5, 3.5, 0, 0)$. Find the norms of the three, and $A \cdot B$ and $A \cdot L$, in both frames.

*Solution.* Leave out the zero components. In $S$, $A \cdot A = 25 - 16 = 9$, $L \cdot L = 16 - 16 = 0$ and $B \cdot B = 4 - 16 = -12$ square years. The products are $A \cdot B = 5 \times 2 - 4 \times 4 = -6$ and $A \cdot L = 5 \times 4 - 4 \times 4 = 4$. In $S'$, $A \cdot A = 10.5625 - 1.5625 = 9$, $L \cdot L = 4 - 4 = 0$ and $B \cdot B = 0.25 - 12.25 = -12$. The products are $A \cdot B = 3.25 \times (-0.5) - 1.25 \times 3.5 = -1.625 - 4.375 = -6$ and $A \cdot L = 3.25 \times 2 - 1.25 \times 2 = 4$. $A$ is timelike, $L$ lightlike and $B$ spacelike in both frames.

*Check.* The sum of the squares without the sign is not invariant. For $A$ it is $25 + 16 = 41$ in $S$ and $10.5625 + 1.5625 = 12.125$ in $S'$.
:::

## Orthogonal four-vectors

Two four-vectors with $A \cdot B = 0$ are called orthogonal. Take the frame $S'$ at $\beta c$, and the arrows from the origin to the first marks on its axes. By @sec:std-moving-axes the unit of the $ct'$ axis is the event $(x, ct) = (\beta\gamma, \gamma)$, and the unit of the $x'$ axis is $(\gamma, \beta\gamma)$. As four-vectors, with the time component first,

$$
e'_0 = (\gamma, \beta\gamma, 0, 0) , \qquad e'_1 = (\beta\gamma, \gamma, 0, 0) .
$$

Their scalar product is $\gamma \times \beta\gamma - \beta\gamma \times \gamma = 0$. On the paper the two arrows are not perpendicular. They lie on either side of the ray of light, each the mirror image of the other in it (@fig:fvc-orthogonal). Orthogonal four-vectors look like this on every diagram, and the axes of $S$ are the case $\beta = 0$. The ray of light is its own mirror image, so a lightlike four-vector is orthogonal to itself. The norms are $e'_0 \cdot e'_0 = \gamma^2 - \beta^2\gamma^2 = 1$ and $e'_1 \cdot e'_1 = -1$.

::: figure fig:fvc-orthogonal {fig=r1-07-orthogonal width=0.7}
Two pairs of orthogonal four-vectors on the diagram of $S$, in metres. The axes of $S$ give $e_0$ and $e_1$. The axes of a frame at $0.6c$ give $e'_0$ and $e'_1$, which end at $(x, ct) = (0.75, 1.25)$ and $(1.25, 0.75)$, mirror images of each other in the dashed ray of light. The upper hyperbola holds the tips of the arrows of norm 1, and the side hyperbola those of norm $-1$. The dotted line touches the upper hyperbola at the tip of $e'_0$, parallel to $e'_1$.
:::

The scalar product reads the components of a four-vector in $S'$. Take $A \cdot e'_0$ with the components of $A$ in $S'$, where $e'_0 = (1, 0, 0, 0)$. It is $A'^0$. In the same way $A \cdot e'_1 = -A'^1$. The scalar product is the same in every frame, so it may be worked out in $S$. For the ship, $A \cdot e'_0 = 5 \times 1.25 - 4 \times 0.75 = 3.25$ and $A \cdot e'_1 = 5 \times 0.75 - 4 \times 1.25 = -1.25$. These are the components of @ex:fvc-ship.

## Indices up and down

The metric can be folded into one of the two factors. Define the components with a low index by

$$
A_\mu = \eta_{\mu\nu}\,A^\nu = (A^0, -A^1, -A^2, -A^3) .
$$ {#eq:fvc-lower}

Then $A \cdot B = A_\mu B^\mu$, a sum with one index high and one low, as the summation convention requires. Lowering the index changes the signs of the space components and nothing else. Yet $A_\mu$ and $A^\mu$ transform by different matrices, and an equation is true in every frame only if each term has the same free indices, in the same places. A sum such as $A^\mu B^\mu$, with both indices high, breaks the rule, and it is not the same in every frame.

::: check chk:fvc-scalar-product
1. Find $A \cdot B$ for $A = (2, 1, 0, 0)$ and $B = (3, 0, 1, 1)$.
2. Find the norm of $(5, 3, 4, 0)$. Which kind of four-vector is it?
3. Find a four-vector orthogonal to $(2, 1, 0, 0)$ whose last two components are zero.
4. The kinetic energy of two balls is conserved in an elastic collision. Is it a Lorentz invariant?
:::
