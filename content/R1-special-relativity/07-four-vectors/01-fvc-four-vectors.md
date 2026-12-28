---
title: Events, displacements and the Lorentz matrix
---

Chapter 4 wrote a boost as a $2 \times 2$ matrix acting on the column $(ct, x)$ (@eq:lrt-matrix). An event has four coordinates, and the matrix that acts on all four is hardly harder to write. This section puts the four coordinates in one column and the boost in one $4 \times 4$ matrix. It then defines a four-vector as a set of four numbers that change from frame to frame by that matrix.

## Four coordinates in one column

Measure time by the distance that light covers in it, as in @sec:lrt-matrix, so that all four coordinates of an event are in metres. Number them from 0 to 3:

$$
x^\mu = (x^0, x^1, x^2, x^3) = (ct, x, y, z) .
$$ {#eq:fvc-event}

The index $\mu$ is written high, and it is a label, not a power: $x^2$ is the coordinate $y$, not $x$ squared. A Greek index such as $\mu$ or $\nu$ runs over 0, 1, 2 and 3. A Latin index such as $i$ or $j$ runs over the space coordinates 1, 2 and 3, so $x^i$ is the position $(x, y, z)$.

Let a frame $S'$ move at $\beta c$ along the $x$ axis of $S$. The time line and the space line of the boost act on $x^0$ and $x^1$ through the matrix $\Lambda(\beta)$, and $y$ and $z$ do not change. As a $4 \times 4$ matrix,

$$
\begin{pmatrix} x'^0 \\ x'^1 \\ x'^2 \\ x'^3 \end{pmatrix} = \begin{pmatrix} \gamma & -\beta\gamma & 0 & 0 \\ -\beta\gamma & \gamma & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix} \begin{pmatrix} x^0 \\ x^1 \\ x^2 \\ x^3 \end{pmatrix} .
$$ {#eq:fvc-boost}

Call the entry in row $\mu$ and column $\nu$ of the matrix $\Lambda^\mu{}_\nu$, with the row index high and the column index low. A row times the column gives one coordinate in $S'$:

$$
x'^\mu = \sum_{\nu = 0}^{3} \Lambda^\mu{}_\nu\,x^\nu .
$$

Sums like this one fill the rest of relativity, so physicists leave out the sign of the sum. An index that appears twice in one term, once high and once low, is summed from 0 to 3. This rule is the summation convention, and with it the transformation reads

$$
x'^\mu = \Lambda^\mu{}_\nu\,x^\nu .
$$ {#eq:fvc-transform}

The index $\nu$ is summed, and $\mu$ is free. A free index appears once on each side, so @eq:fvc-transform is four equations, one for each value of $\mu$. For $\mu = 0$ it reads $x'^0 = \Lambda^0{}_0 x^0 + \Lambda^0{}_1 x^1 = \gamma x^0 - \beta\gamma x^1$, the other two terms being zero. This is $ct' = \gamma(ct - \beta x)$, the time line of @eq:lrt-boost.

A boost is not the only change of frame. Turn the space axes of $S$ about the $z$ axis by an angle, and $x^1$ and $x^2$ mix as on a map, while $x^0$ and $x^3$ stay. Its matrix has 1 in the places of $x^0$ and $x^3$ on the diagonal, and a $2 \times 2$ block of sines and cosines that mixes $x^1$ and $x^2$. The changes between inertial frames with a common origin are boosts, turns of the axes and products of the two. They are the Lorentz transformations, and each has a $4 \times 4$ matrix $\Lambda^\mu{}_\nu$. For numbers this chapter uses the boost along $x$ of @eq:fvc-boost.

## Displacements

The coordinates of one event depend on where the origin is. Two events have a displacement, the four differences $\Delta x^\mu$ of their coordinates. Move the origin, and both events gain the same numbers, so $\Delta x^\mu$ does not change. The matrix is linear, so the differences transform as the coordinates do, as in @eq:lrt-differences:

$$
\Delta x'^\mu = \Lambda^\mu{}_\nu\,\Delta x^\nu .
$$

On a diagram the displacement is the arrow from the first event to the second. The arrow is drawn once, and each frame reads its own components off it. In $S$ the components are the steps along the axes of $S$. In $S'$ they are the steps along the axes of $S'$, which @sec:std-moving-axes drew as tilted lines with stretched marks (@fig:fvc-components).

::: figure fig:fvc-components {fig=r1-07-components width=1}
The displacement $A$ of the ship of @fig:fvc-opening, from the departure to the arrival, on the diagram of the Earth in years and light years. (a) $A$ is the sum of 4 light years along the $x$ axis and 5 years along the $ct$ axis, the dashed steps. (b) The axes of a frame $S'$ that moves at $0.6c$, with their marks at each unit of $S'$. The same arrow is the sum of 3.25 units along the $ct'$ axis, up to the dot, and 1.25 units along the $x'$ axis, the dashed step.
:::

## Four-vectors

The displacement is the model for a whole class of quantities.

::: definition def:fvc-four-vector (Four-vector)
A **four-vector** $A$ has four components $A^\mu$ in each inertial frame, which change from one frame to another by the same matrix as the displacement between two events:

$$
A'^\mu = \Lambda^\mu{}_\nu\,A^\nu .
$$ {#eq:fvc-four-vector}
:::

$A^0$ is the time component of $A$, and $A^1$, $A^2$ and $A^3$ are its space components. The four-vector is one object, like the road on the map. Only its components belong to a frame.

The matrix is linear. So the sum of two four-vectors is a four-vector, and so is a four-vector times a number that every frame agrees on. A four-vector times a number that changes from frame to frame is not a four-vector in general. The time $\Delta t$ between two events is such a number, and this matters for velocities.

::: example ex:fvc-ship (The ship in three frames)
*Problem.* The displacement of the ship of @fig:fvc-opening is $\Delta x^\mu = (5, 4, 0, 0)$ in $S$, with $c\,\Delta t$ in years and $\Delta x$ in light years. Find its components in a frame $S'$ that moves at $0.6c$ and in the frame of the ship, which moves at $0.8c$. Compare $c^2\Delta t^2 - \Delta x^2$ in the three frames.

*Solution.* At $0.6c$, $\gamma = 1.25$ and $\beta\gamma = 0.75$. By @eq:fvc-boost the time component is $\Delta x'^0 = 1.25 \times 5 - 0.75 \times 4 = 3.25$ years. The space component is $\Delta x'^1 = -0.75 \times 5 + 1.25 \times 4 = 1.25$ light years. The other two stay zero. At $0.8c$, $\gamma = 5/3$ and $\beta\gamma = 4/3$. The time component is $\tfrac{5}{3} \times 5 - \tfrac{4}{3} \times 4 = 3$ years, and the space component is $-\tfrac{4}{3} \times 5 + \tfrac{5}{3} \times 4 = 0$. In its own frame the ship stays at one place, and its clock reads 3 years at the arrival.

*Check.* In $S$, $5^2 - 4^2 = 9$. In $S'$, $3.25^2 - 1.25^2 = 10.5625 - 1.5625 = 9$. In the frame of the ship, $3^2 - 0^2 = 9$. The three frames agree, as @der:std-interval demands.
:::

## Four numbers that are not a four-vector

Four numbers do not make a four-vector because someone writes them in a column. Try the numbers of the prediction. A body moves at $0.8c$ along $x$, and the four numbers are $(c, u_x, u_y, u_z) = (c, 0.8c, 0, 0)$. Apply the boost at $0.6c$ of @eq:fvc-boost to them. The last two numbers stay zero, and the first two become

$$
\begin{pmatrix} 1.25 \times (1 - 0.6 \times 0.8) \\ 1.25 \times (0.8 - 0.6) \end{pmatrix} c = \begin{pmatrix} 0.65 \\ 0.25 \end{pmatrix} c .
$$

In $S'$ the body moves at $(0.8 - 0.6)/(1 - 0.48)\,c = 0.385c$, by @eq:lrt-add-inverse. If the numbers formed a four-vector, the boost would have given $(c, 0.385c)$. It gave $(0.65c, 0.25c)$, so the four numbers $(c, u_x, u_y, u_z)$ are not a four-vector. Yet $0.25/0.65 = 0.385$, so the ratio of the two components is right, and only a common factor is wrong. The velocity is the displacement divided by $\Delta t$, and $\Delta t$ changes from frame to frame. @sec:fvc-four-velocity divides by a time that every frame agrees on.

::: check chk:fvc-four-vectors
1. Write the $4 \times 4$ matrix of a boost at $0.8c$ along $x$, with its numbers.
2. An event has $(ct, x, y, z) = (5, 3, 2, 0)$ metres in $S$. Find its coordinates in a frame that moves at $0.6c$ along $x$.
3. Write $x'^1 = \Lambda^1{}_\nu x^\nu$ out as a sum of four terms for the boost of @eq:fvc-boost.
4. Is the displacement between two events, times the time $\Delta t$ between them in $S$, a four-vector? Why?
:::
