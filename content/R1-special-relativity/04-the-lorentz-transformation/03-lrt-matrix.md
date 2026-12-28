---
title: The transformation as a matrix
---

A linear map is a matrix, and the algebra of matrices does much of the work that the last two sections did by hand. The inverse of a boost, the product of two boosts and the light that a boost keeps all become short calculations. The matrix also shows a symmetry between time and space that the four lines of @eq:lrt-boost hide.

## Time in metres

The coordinates $x$ and $t$ have different units. Measure time by the distance that light covers in it, $ct$, and both coordinates are in metres. With $\beta = v/c$ the time line of @eq:lrt-boost reads $ct' = \gamma(ct - \beta x)$, and the space line reads $x' = \gamma(x - \beta ct)$. In matrix form,

$$
\begin{pmatrix} ct' \\ x' \end{pmatrix} = \Lambda(\beta) \begin{pmatrix} ct \\ x \end{pmatrix} , \qquad \Lambda(\beta) = \begin{pmatrix} \gamma & -\beta\gamma \\ -\beta\gamma & \gamma \end{pmatrix} .
$$ {#eq:lrt-matrix}

The coordinates $y$ and $z$ do not change. So the full matrix on $(ct, x, y, z)$ has $\Lambda(\beta)$ in its upper left corner, 1 twice on the rest of the diagonal and zeros elsewhere. Chapter 7 uses that form. Here the $2 \times 2$ block is enough.

$\Lambda(\beta)$ is symmetric. The time $ct$ feeds into $x'$ with the same weight $-\beta\gamma$ as the place $x$ feeds into $ct'$. The Galilean rule has no such symmetry: time feeds into place, as $x' = x - vt$, but place never feeds into time. At small $\beta$ the entry $\beta\gamma$ is close to $\beta$, and $\gamma$ is close to 1 (@fig:lrt-beta-gamma). As $\beta$ goes to 1, both grow without limit. Their squares always differ by 1, since $\gamma^2 - \beta^2\gamma^2 = \gamma^2(1 - \beta^2) = 1$.

::: figure fig:lrt-beta-gamma {fig=r1-04-beta-gamma width=1}
The two entries of the matrix of a boost. (a) $\gamma$ and $\beta\gamma$ against $\beta$. At small $\beta$, $\gamma$ stays near 1 and $\beta\gamma$ follows the line $\beta$. Near $\beta = 1$ both grow without limit. Dots mark $\beta = 0.6$, where $\gamma = 1.25$ and $\beta\gamma = 0.75$. (b) Each boost is a point $(\beta\gamma, \gamma)$ on the curve $\gamma^2 - (\beta\gamma)^2 = 1$. The dots are $\beta = 0$, 0.6, 0.8 and 0.9.
:::

::: example ex:lrt-matrix-flash (The flash by the matrix)
*Problem.* Redo @ex:lrt-flash with the matrix. The flash has $x = \qty{1200}{m}$ and $t = \qty{10.0}{\micro s}$ in the frame of the Earth, and the rocket moves at $0.6c$.

*Solution.* In metres, $ct = 299.79 \times 10.0 = \qty{2997.9}{m}$. At $\beta = 0.6$, $\gamma = 1.25$ and $\beta\gamma = 0.75$. So

$$
\begin{pmatrix} ct' \\ x' \end{pmatrix} = \begin{pmatrix} 1.25 & -0.75 \\ -0.75 & 1.25 \end{pmatrix} \begin{pmatrix} 2997.9 \\ 1200 \end{pmatrix} = \begin{pmatrix} 3747.4 - 900 \\ -2248.4 + 1500 \end{pmatrix} = \begin{pmatrix} 2847.4 \\ -748.4 \end{pmatrix} \mathrm{m} .
$$

Then $t' = 2847.4/299.79 = \qty{9.50}{\micro s}$ and $x' = \qty{-748}{m}$.

*Check.* These are the numbers of @ex:lrt-flash. The matrix holds the same arithmetic in a tidier form.
:::

## The determinant and the light

The determinant of a boost is

$$
\det \Lambda(\beta) = \gamma^2 - \beta^2\gamma^2 = 1 .
$$ {#eq:lrt-det}

By math3:A1 the determinant is the factor by which a linear map changes areas. So a boost changes the shape of a region of events in the plane of $ct$ and $x$, but not its area.

The light rays show how the shape changes. A flash from the origin sends light forward along $x = ct$ and backward along $x = -ct$. Apply the matrix to an event on each ray:

$$
\Lambda(\beta) \begin{pmatrix} 1 \\ 1 \end{pmatrix} = \gamma\,(1 - \beta) \begin{pmatrix} 1 \\ 1 \end{pmatrix} , \qquad \Lambda(\beta) \begin{pmatrix} 1 \\ -1 \end{pmatrix} = \gamma\,(1 + \beta) \begin{pmatrix} 1 \\ -1 \end{pmatrix} .
$$ {#eq:lrt-light-rays}

Each event on a light ray lands on the same ray, as @sec:lrt-derivation demanded. Only its distance from the origin changes. At $\beta = 0.6$ the factors are $1.25 \times 0.4 = 0.5$ and $1.25 \times 1.6 = 2$. The forward ray shrinks by half and the backward ray stretches by two (@fig:lrt-light-rays). Their product is 1, the determinant. Chapter 10 meets the factor $\gamma(1 - \beta) = \sqrt{(1 - \beta)/(1 + \beta)}$ again as the Doppler factor of light.

::: figure fig:lrt-light-rays {fig=r1-04-light-rays width=1}
A boost of $0.6c$ acting on events in the plane of $ct$ and $x$. (a) The origin, one event on each light ray, and the square that they span. (b) The same events in the moving frame. The event on the forward ray $x = ct$ comes half as far out, and the one on the backward ray $x = -ct$ twice as far. The square becomes a long thin rectangle along the light rays, with the same area.
:::

## The inverse

The rule back from $S'$ to $S$ must undo the boost. Multiply $\Lambda(\beta)$ by $\Lambda(-\beta)$:

$$
\begin{pmatrix} \gamma & -\beta\gamma \\ -\beta\gamma & \gamma \end{pmatrix} \begin{pmatrix} \gamma & \beta\gamma \\ \beta\gamma & \gamma \end{pmatrix} = \begin{pmatrix} \gamma^2 - \beta^2\gamma^2 & \beta\gamma^2 - \beta\gamma^2 \\ -\beta\gamma^2 + \beta\gamma^2 & \gamma^2 - \beta^2\gamma^2 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} .
$$

So the inverse of $\Lambda(\beta)$ is $\Lambda(-\beta)$, the boost at the opposite speed. Written out, it is @eq:lrt-inverse. The rule for the inverse of a $2 \times 2$ matrix in math3:A1 gives the same at once. Swap the diagonal, change the signs of the other two entries, and divide by the determinant, which is 1. The inverse has the same form as the boost, as the principle of relativity requires. A transformation whose inverse had another form would single out one of the two frames.

## Two boosts make one boost

Let $S'$ move at $\beta_1 c$ along $S$, and let $S''$ move at $\beta_2 c$ along $S'$, in the same direction. The coordinates in $S''$ follow from those in $S$ by two boosts in turn, so the matrix from $S$ to $S''$ is the product $\Lambda(\beta_2)\Lambda(\beta_1)$.

::: derivation der:lrt-two-boosts (The product of two boosts)
Multiply the two matrices, row by column:

$$
\begin{pmatrix} \gamma_2 & -\beta_2\gamma_2 \\ -\beta_2\gamma_2 & \gamma_2 \end{pmatrix} \begin{pmatrix} \gamma_1 & -\beta_1\gamma_1 \\ -\beta_1\gamma_1 & \gamma_1 \end{pmatrix} = \gamma_1\gamma_2 \begin{pmatrix} 1 + \beta_1\beta_2 & -(\beta_1 + \beta_2) \\ -(\beta_1 + \beta_2) & 1 + \beta_1\beta_2 \end{pmatrix} .
$$

The product is symmetric and has equal entries on its diagonal, as a boost does. Its determinant is the product of the two determinants, which is 1. So it is a boost $\Lambda(\beta)$, with

$$
\gamma = \gamma_1\gamma_2\,(1 + \beta_1\beta_2) , \qquad \beta\gamma = \gamma_1\gamma_2\,(\beta_1 + \beta_2) .
$$

Divide the second equation by the first:

$$
\beta = \frac{\beta_1 + \beta_2}{1 + \beta_1\beta_2} .
$$ {#eq:lrt-two-boosts}
:::

The formula is symmetric in $\beta_1$ and $\beta_2$, so two boosts along one line give the same result in either order. For small speeds the denominator is close to 1 and $\beta$ is close to $\beta_1 + \beta_2$, the Galilean sum. For large speeds the denominator holds the sum back.

::: example ex:lrt-two-halves (Two boosts of half the speed of light)
*Problem.* A frame $S'$ moves at $0.5c$ along $S$, and $S''$ moves at $0.5c$ along $S'$. How fast does $S''$ move along $S$?

*Solution.* By @eq:lrt-two-boosts, $\beta = (0.5 + 0.5)/(1 + 0.25) = 0.8$. So $S''$ moves at $0.8c$, not at $c$ (@fig:lrt-two-boosts).

*Check.* At $0.5c$, $\gamma_1 = \gamma_2 = 1.1547$. The product formula gives $\gamma = 1.1547^2 \times 1.25 = 1.667$, and @eq:pst-gamma gives $1/\sqrt{1 - 0.64} = 1/0.6 = 1.667$ at $0.8c$. The two agree.
:::

::: figure fig:lrt-two-boosts {fig=r1-04-two-boosts width=1}
Two boosts of $0.5c$ in a row. The frame $S'$ moves at $0.5c$ along $S$, and $S''$ moves at $0.5c$ along $S'$. The product of the two matrices is the boost of $0.8c$, so $S''$ moves at $0.8c$ along $S$. The Galilean rule would give $1.0c$.
:::

The probe of @fig:lrt-opening is at rest in a frame two boosts of $0.6c$ away from the Earth. By @eq:lrt-two-boosts it moves at $1.2/1.36 = 0.88c$ for the Earth, below $c$. The fourth section of the chapter derives the same rule for a body with any velocity, without frames attached to it.

::: check chk:lrt-matrix
1. Write $\Lambda(0.8)$ with fractions, and find its determinant.
2. Apply $\Lambda(0.8)$ to the columns $(1, 1)$ and $(1, -1)$.
3. Combine two boosts of $0.6c$ into one. Find its $\beta$ and its $\gamma$.
4. Why must $\Lambda(\beta)\Lambda(-\beta)$ be the unit matrix, before any calculation?
:::
