---
title: Exercises
---

## Elimination

::: exercise exr:lin-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) How long does elimination take for 1600 equations, if it takes 0.32 s for 800? What did the server of @fig:lin-time measure, and why is the measured time longer? (b) A solve of 12 equations has a residual at the level of rounding. How many digits of the answer are right? Answer for the Hilbert matrix of size 12 and for the reduced matrix of the 14-bus grid. (c) Two lines cross at a small angle. Can moving one of them by 0.001 move the crossing by 1000 times as much?
:::

::: exercise exr:lin-pivot-float {level=2 kind=computation}
Solve @eq:lin-tiny-pivot with $\epsilon$ in place of 0.0001, in float64 and without a row exchange. (a) Follow the steps of @sec:lin-elimination. Show that the computed $y$ has an error of about $\epsilon_\mathrm{m}$. (b) Row 1 then gives $x = (1 - y)/\epsilon$. Explain why the error of $x$ is about $\epsilon_\mathrm{m}/\epsilon$. (c) Predict the error of $x$ for $\epsilon = 10^{-4}$, $10^{-8}$ and $10^{-12}$. For which $\epsilon$ is no digit of $x$ right? (d) Change `Example_smallPivot` to check your predictions.
:::

::: exercise exr:lin-count {level=1 kind=derivation}
(a) Step $k$ of elimination clears column $k$ below the pivot. Show that it needs $N - k$ divisions for the multipliers. Show that it then needs $(N - k)^2$ multiplications and as many subtractions in the rest of the matrix. (b) Sum over $k$ and check @eq:lin-cost. Use $\sum_{m=1}^{M} m^2 = M(M + 1)(2M + 1)/6$. (c) Show that back substitution needs about $N^2$ operations. (d) For which $N$ is the elimination 100 times as costly as the back substitution?
:::

::: exercise exr:lin-growth {level=3 kind=derivation}
Wilkinson's example has 1 on the diagonal, $-1$ everywhere below it, 1 in the last column, and 0 elsewhere. (a) Write it for $N = 4$. (b) Eliminate with partial pivoting. Show that no rows swap, and that the last column becomes $(1, 2, 4, 8)$. (c) Show that for size $N$ the last entry is $2^{N-1}$, the largest growth that @sec:lin-elimination allows. (d) For which $N$ does this growth eat all the 16 digits of a float64?
:::

::: exercise exr:lin-time-own {level=2 kind=computation}
Run `TestTime` on your own computer with `LINSOLVE_TIME=1 go test -run TestTime`. (a) Fit a straight line to $\log t$ against $\log N$, once for all $N$ and once for $N \ge 400$ only. Compare the two slopes with the 3 of @eq:lin-cost. (b) Find the rate in operations per second for each $N$. At which $N$ does it fall, and what is the size of the matrix in bytes there? Compare it with the size of the caches of your processor. (c) Predict the time for $N = 6400$ from your fit.
:::

::: exercise exr:lin-arrow {level=2 kind=derivation}
An *arrow matrix* of size $N$ has nonzero entries on its diagonal, in its first row and in its first column, and zeros elsewhere. Take the diagonal large enough that no rows swap. (a) Eliminate column 1. Which entries become nonzero? (b) Count the nonzeros of $\mathsf{U}$ for this order. (c) Now number the unknowns in reverse, so that the full row and column come last. Show that nothing fills in. (d) Which order would you choose for the 14-bus grid, and why does @fig:lin-elim choose the buses with few lines first?
:::

## LU and many right sides

::: exercise exr:lin-lu-hand {level=1 kind=computation}
Take the matrix with the rows $(2, 1, 1)$, $(4, 3, 3)$ and $(8, 7, 9)$. (a) Find $\mathsf{L}$ and $\mathsf{U}$ by elimination without row exchanges. Check that $\mathsf{L}\mathsf{U} = \mathsf{A}$. (b) Solve $\mathsf{A}\mathbf{x} = (4, 10, 24)$ by a forward and a back substitution. (c) Solve again for the right side $(1, 0, 0)$ with the same factors. Which column of $\mathsf{A}^{-1}$ have you found? (d) Partial pivoting would choose another first pivot. Which one?
:::

::: exercise exr:lin-triangle {level=2 kind=derivation}
Three buses form a triangle. Each of the lines 1-2, 1-3 and 2-3 has the reactance $x$. (a) Write the $3 \times 3$ matrix $\mathsf{B}$ of @eq:lin-balance. Show that $(1, 1, 1)$ solves $\mathsf{B}\boldsymbol{\theta} = \mathbf{0}$, so $\mathsf{B}$ is singular. (b) Fix $\theta_1 = 0$ and write the reduced $2 \times 2$ matrix. (c) Add a load of 1 per-unit at bus 2. Solve for the angles and find the flow on each line. (d) What share goes straight along line 1-2? Explain it with the two paths and their reactances $x$ and $2x$.
:::

::: exercise exr:lin-det {level=3 kind=derivation}
(a) Show from @eq:lin-plu that $\det\mathsf{A} = \pm u_{11}u_{22}\cdots u_{NN}$. What fixes the sign? (b) Find the determinant of the reduced matrix of @exr:lin-triangle with $x = 1$. (c) A *spanning tree* of a network is a set of its lines that joins all its buses and has no loop. Count the spanning trees of the triangle. Kirchhoff found in 1847 that, for lines with $x = 1$, the two numbers always agree [@kirchhoff1847]. (d) Why would you never compute a determinant to test whether a matrix of size 1000 is nearly singular? Hint: multiply the matrix by 0.1.
:::

::: exercise exr:lin-ladder-error {level=2 kind=computation}
In the ladder of @eq:lin-ladder, let $e_N$ be the error $R_\mathrm{in}/R - (1 + \sqrt 5)/2$ with $N$ rungs. (a) Use the values printed by `Example_ladder` to find $e_1$ to $e_5$, and the ratios $e_{N+1}/e_N$. (b) Compare the ratio with $\varphi^{-4}$, where $\varphi = (1 + \sqrt 5)/2$. (c) How many digits does each rung add? How many rungs bring $R_\mathrm{in}$ to the golden ratio within float64 rounding? (d) Check your answer with the program.
:::

::: exercise exr:lin-inverse {level=2 kind=derivation}
(a) The factors of $\mathsf{A}$ are known. Show that finding $\mathsf{A}^{-1}$ column by column takes $N$ solves of $2N^2$ operations each. How does the total compare with the cost of the factors? (b) A program must solve with 5 right sides. Compare the costs of the factors with 5 solves, and of the inverse with 5 products $\mathsf{A}^{-1}\mathbf{b}$. (c) Name one more reason to prefer the factors.
:::

## How many digits survive

::: exercise exr:lin-cond-family {level=1 kind=derivation}
Take $\mathsf{A}$ with the rows $(1, 1)$ and $(1, 1 + d)$, with $d > 0$. (a) Find $\mathsf{A}^{-1}$. (b) Show that $\kappa_\infty = (2 + d)^2/d$, and check the value 404.01 for $d = 0.01$. (c) For which $d$ is $\kappa_\infty$ equal to $1/\epsilon_\mathrm{m}$? (d) What do the two lines look like then?
:::

::: exercise exr:lin-hilbert-two {level=1 kind=computation}
(a) Write the Hilbert matrix of size 2 and find its inverse by hand. (b) Find $\kappa_\infty$, and compare $\log_{10}\kappa_\infty$ with the first row printed by `Example_hilbert`. (c) The inverse of every Hilbert matrix has whole numbers as entries. Why can a float64 solve not give them exactly for $N = 12$?
:::

::: exercise exr:lin-scaling {level=2 kind=derivation}
Take $\mathsf{A}$ with the rows $(10^6, 10^6)$ and $(1, 2)$. (a) Find $\kappa_\infty$. (b) Divide the first equation by $10^6$, and find $\kappa_\infty$ again. (c) The two systems have the same solution. Why do their condition numbers differ by a factor of about $2 \times 10^5$? (d) Units can do the same: a network written in volts and microamperes is the same circuit as one in volts and amperes. What should you do before you read meaning into a large $\kappa$?
:::

::: exercise exr:lin-grid-kappa {level=2 kind=computation}
(a) Change `Example_gridRounding` so that it moves each load and each generation at random by up to 0.05 MW. That is half a unit in the last decimal of the case file. Find the largest change of a flow. (b) Compare it with the bound of @eq:lin-cond, with $\kappa_\infty = 180$. (c) Now move the reactances by 1 percent each. Is the largest change of a flow still small next to the 9 MW by which the DC model misses?
:::
