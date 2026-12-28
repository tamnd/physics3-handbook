---
title: Any well with a matrix
---

The circle works for one kind of well. Real wells have round edges, steps, slopes and neighbours, and for most of them no formula exists. A computer does not mind. It replaces the line by a row of points and the Schrödinger equation by a matrix. This section builds the smallest case by hand, turns it into a short program, and shows how far you may trust the answer.

## A row of points

Put points on the $x$ axis with the step $h$ between neighbours. Write $\psi_j$ for the value of the wave function at the point number $j$. The computer knows only these values, so the second derivative must come from them.

Go one step to the right and one step to the left, with the Taylor series:
$$ \psi_{j\pm1} = \psi_j \pm h\psi'_j + \frac{h^2}{2}\psi''_j \pm \frac{h^3}{6}\psi'''_j + \frac{h^4}{24}\psi''''_j \pm \dots $$
Add the two lines. The odd terms cancel, and
$$ \psi''_j \approx \frac{\psi_{j+1} - 2\psi_j + \psi_{j-1}}{h^2} . $$ {#eq:sst-second-difference}
You can read this without any algebra. The mean of the two neighbours is $\tfrac12(\psi_{j+1} + \psi_{j-1})$. If $\psi_j$ lies above this mean, the curve is bent down there, and the second derivative is negative (@fig:sst-second-difference).

::: figure fig:sst-second-difference {fig=q2-02-second-difference width=0.8}
Three neighbouring points of a curve. The middle point lies above the straight line through its neighbours by the height $s$. The second difference is $-2s/h^2$.
:::

Put @eq:sst-second-difference into @eq:sst-tise. At each point,
$$ -\varepsilon\psi_{j-1} + (2\varepsilon + U_j)\,\psi_j - \varepsilon\psi_{j+1} = E\psi_j , \qquad \varepsilon = \frac{\hbar^2}{2mh^2} . $$ {#eq:sst-grid}
Here $U_j$ is the potential energy at the point. The energy $\varepsilon$ belongs to the grid and not to the particle. For an electron and a step of $\qty{0.1}{nm}$ it is $\qty{3.81}{eV}$.

You have seen this equation. A chain of blocks between two walls obeys @eq:chn-chain, and its matrix has 2 on the diagonal and $-1$ beside it. The electron on a grid is the same chain. The value $\psi_j$ takes the place of the displacement, $E$ takes the place of $\omega^2$, and $U_j$ acts as an extra spring that holds block $j$ to its own place. The states of a well are the modes of a chain.

## Four points by hand

Take the box of $\qty{1}{nm}$ from @ex:sst-nanobox and only four points inside it, so $h = \qty{0.2}{nm}$ and $\varepsilon = \qty{0.952}{eV}$. The walls are the points 0 and 5, where $\psi = 0$. With $U = 0$ inside, @eq:sst-grid becomes
$$ \varepsilon\begin{pmatrix} 2 & -1 & 0 & 0 \\ -1 & 2 & -1 & 0 \\ 0 & -1 & 2 & -1 \\ 0 & 0 & -1 & 2 \end{pmatrix} \begin{pmatrix} \psi_1 \\ \psi_2 \\ \psi_3 \\ \psi_4 \end{pmatrix} = E \begin{pmatrix} \psi_1 \\ \psi_2 \\ \psi_3 \\ \psi_4 \end{pmatrix} . $$ {#eq:sst-four}
The levels are the eigenvalues of this matrix.

::: example ex:sst-four-points (A box with four points)
Find the four levels, and compare them with those of the real box.

The box has a mirror in its middle, so each state is even or odd. An even state has the values $(u, v, v, u)$. The first two rows of @eq:sst-four give, with $\lambda = E/\varepsilon$,
$$ 2u - v = \lambda u , \qquad -u + v = \lambda v . $$
From the first one $v = (2 - \lambda)u$. Put this into the second: $\lambda^2 - 3\lambda + 1 = 0$, so $\lambda = \tfrac12(3 \mp \sqrt5) = 0.382$ and 2.618. An odd state has the values $(u, v, -v, -u)$. The same steps give $\lambda^2 - 5\lambda + 5 = 0$, so $\lambda = 1.382$ and 3.618.

The levels in order are 0.364, 1.32, 2.49 and $\qty{3.45}{eV}$. The real ones are 0.376, 1.50, 3.38 and $\qty{6.02}{eV}$. @fig:sst-four-points shows three of the four states.
:::

::: figure fig:sst-four-points {fig=q2-02-four-points width=1}
The states of a box on a grid of four points (dots), with the true states (curves). (a) The first state. (b) The second state. (c) The fourth state, where two neighbouring dots lie on opposite sides of the axis and the grid cannot follow the bends.
:::

The lowest level is wrong by only 3 percent, from four numbers. The fourth is wrong by 43 percent. @fig:sst-four-points shows why. The first state is one wide arch, and four points draw it well. The fourth state has two full waves in the box, and between two points it turns around. A grid sees only what is wider than a few steps.

## A program that counts

For a hundred points nobody works by hand. A program library can find all the eigenvalues of a matrix with one call. But for a grid there is a shorter way, and it uses what you know about nodes.

Solve @eq:sst-grid for the value on the right:
$$ \psi_{j+1} = \left(2 + \frac{U_j - E}{\varepsilon}\right)\psi_j - \psi_{j-1} . $$ {#eq:sst-step}
This is shooting, as in @fig:sst-shooting. Choose $E$, start at the left wall with $\psi_0 = 0$ and $\psi_1 = 1$, and compute one value after the other. Then count how often the sign changes on the way to the right wall. Each level below $E$ has brought one node into the box. So the number of sign changes is the number of levels below $E$.

The function `Below` of the example `wells` does this. `Level` then finds the level number $n$ by halving an interval. If at least $n$ levels lie below the middle, the level is in the lower half. If not, it is in the upper half.

```go file=examples/Q2/wells/wells.go region=level
// Below counts the levels below the energy e. The list u holds the potential
// at the inner points of the grid, and eps is hbar^2/(2 m h^2).
func Below(e float64, u []float64, eps float64) int {
    n, last, psi := 0, 0.0, 1.0
    for _, uj := range u {
        next := (2+(uj-e)/eps)*psi - last // one step of the recurrence
        if (next < 0) != (psi < 0) {
            n++ // a node between two points
        }
        last, psi = psi, next
    }
    return n
}

// Level finds the level number n between the energies lo and hi.
func Level(n int, u []float64, eps, lo, hi float64) float64 {
    for i := 0; i < 60; i++ {
        mid := (lo + hi) / 2
        if Below(mid, u, eps) >= n {
            hi = mid
        } else {
            lo = mid
        }
    }
    return lo
}
```

Sixty halvings shrink the interval by a factor of $10^{18}$. For a thousand points the computer needs less than a millisecond. The list `u` holds the potential at the points, and you can put any potential into it.

## How good is the answer?

A program always gives a number. You must find out how many of its digits are true. There are three sources of error here, and each has its test.

*The step.* The first term that @eq:sst-second-difference leaves out is $h^2\psi''''/12$. For a wave with the wave number $k$ this makes the kinetic energy too small by the part
$$ \frac{\Delta E}{E} \approx -\frac{(kh)^2}{12} = -\frac{\pi^2}{3}\left(\frac{h}{\lambda}\right)^2 . $$ {#eq:sst-grid-error}
With 20 points on each wavelength the error is 0.8 percent. The square is the useful part. Half the step gives a quarter of the error. So run the program twice, with $h$ and with $h/2$. The difference between the two answers is about three quarters of the error of the first one.

*The far walls.* The grid must end somewhere, and there $\psi = 0$. That is a hard wall that the real well does not have. Put it several tail lengths $1/\kappa$ away from the edge of the well. Then move it farther out and see if the digits change.

*The edges.* If the potential jumps at a grid point, which value do you put there? @tbl:sst-grid shows it for the well of $\qty{0.5}{nm}$ and $\qty{10}{eV}$. When the point at the edge gets the full $\qty{10}{eV}$, the well is too narrow by a part of a step, and the levels are too high. This error falls only in proportion to $h$. When the point gets the mean of both sides, $\qty{5}{eV}$, the error falls with $h^2$ again (@fig:sst-grid-error).

| Step $h$ (nm) | $E_1$, edge at 10 eV | $E_1$, edge at 5 eV | $E_3$, edge at 5 eV |
| --- | --- | --- | --- |
| 0.05 | 1.093 | 0.984 | 7.822 |
| 0.01 | 0.991 | 0.962 | 7.945 |
| 0.005 | 0.976 | 0.961 | 7.949 |
| circle (@ex:sst-well) | 0.961 | 0.961 | 7.950 |

: Levels in eV from the program, for an electron in a well of $\qty{0.5}{nm}$ and $\qty{10}{eV}$. The grid ends at hard walls $\qty{1}{nm}$ from the middle. {#tbl:sst-grid}

::: figure fig:sst-grid-error {fig=q2-02-grid-error width=0.8}
The error of the lowest level of the well of @tbl:sst-grid against the step, on logarithmic scales. With the full $\qty{10}{eV}$ at the edge (squares) the error falls with $h$. With the mean of both sides (dots) it falls with $h^2$.
:::

The last line of the table is the best test of all: a second method that shares nothing with the first. The circle knows no grid, and the grid knows no tangent. When both give $\qty{0.961}{eV}$, you can trust the program on a well for which there is no circle.

::: check chk:sst-matrix
1. Three neighbouring values of a wave function are 0.50, 0.60 and 0.50, with the step $\qty{0.1}{nm}$. Find $\psi''$ at the middle point.
2. A state has the wavelength $\qty{0.4}{nm}$. Which step do you need for an error of about 1 percent?
3. The program says that 4 levels lie below $\qty{5}{eV}$ and 3 levels below $\qty{4}{eV}$. What do you know about the level number 4?
:::
