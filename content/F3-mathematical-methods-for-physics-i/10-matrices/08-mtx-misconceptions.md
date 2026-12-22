---
title: Misconceptions
---

Each of these six ideas has something in its favour: it holds for plain numbers, or for one loop, or it sounds like good sense. Find the case in which it fails before you read the text.

::: misconception mis:mtx-commute (The order of a product does not matter)
For numbers $ab = ba$, but for matrices the order is the order of the maps (@sec:mtx-matrices). In @eq:mtx-order the quarter turn and the stretch give $\mathsf{S}\mathsf{R}$ with the first row $(0, -2)$ and $\mathsf{R}\mathsf{S}$ with the first row $(0, -1)$. The two flags of @fig:mtx-predict differ: one pole has the length 4, the other the length 2. In space two turns about different axes also give different results (@fig:mtx-rotation-cube). The order is free only in special cases, such as two turns about one axis.
:::

::: misconception mis:mtx-loop-current (A loop current is the current in a resistor)
A loop current is the current in a resistor only when the resistor is in one loop. A resistor that two loops share carries the difference of their loop currents (@sec:mtx-circuits). In the opening, $I_3 = \qty{4.41}{mA}$ and $I_4 = \qty{4.59}{mA}$, but the shared $R_8$ carries only \qty{0.19}{mA}. The lab reads \qty{0.217}{mA} in $R_8$, where the system with the measured values gives \qty{0.218}{mA} (@lab:mtx-network). A negative difference is no error either: the current flows against the arrow of the first loop.
:::

::: misconception mis:mtx-small-det (A small determinant means a fragile system)
The determinant measures the size of a map, and the condition number measures its shape (@sec:mtx-ill-conditioned). For two unknowns the matrix $0.1\,\mathsf{I}$ has the determinant 0.01, as the matrix of @eq:mtx-near-parallel. But $0.1\,\mathsf{I}$ only shrinks each vector by the factor 10, so its condition number is 1, and an error of 1 percent in the data gives an error of 1 percent in the answer. The near-parallel matrix has $\kappa = 402$ (@fig:mtx-misc-det). For 10 unknowns, $0.1\,\mathsf{I}$ has the determinant $10^{-10}$ and is still as safe as $\mathsf{I}$.
:::

::: figure fig:mtx-misc-det {fig=f3-10-misc-det width=1}
Two maps with the same determinant 0.01, drawn on the same scale over the unit square (grey). (a) The map $0.1\,\mathsf{I}$ gives a small square, and $\kappa = 1$. (b) The matrix of @eq:mtx-near-parallel gives a parallelogram so thin that it looks like a line, and $\kappa = 402$.
:::

::: misconception mis:mtx-small-residual (A small residual shows a good answer)
The residual says how well an answer fits the equations, not how close it is to the true answer (@sec:mtx-ill-conditioned). For @eq:mtx-near-parallel, take the wrong answer $x = 2$, $y = 0$. Its residual is $(0, 0.01)$, a misfit of 0.5 percent of the data, but the true answer is $(1, 1)$. Each unknown is wrong by 1, an error of 100 percent. For an ill-conditioned system, also change the data by their errors and see how far the answer moves.
:::

::: misconception mis:mtx-too-many (More equations than unknowns have no answer)
In general such a system has no exact answer, but it has a best one. The 31 years of carbon dioxide of @ex:mtx-co2 give 31 equations for two unknowns, the intercept and the slope. No line goes through all 31 points. The normal equations @eq:mtx-normal of @sec:mtx-structures give the line of least squares, with the slope \qty{2.01}{µmol/mol} per year. In a measurement you want more data than unknowns, because only then can you see the scatter.
:::

::: misconception mis:mtx-inverse (Solve a system by computing the inverse)
The answer is $\mathbf{x} = \mathsf{A}^{-1}\mathbf{b}$, but you do not need $\mathsf{A}^{-1}$ to find it. Elimination needs about $n^3/3$ multiplications (@sec:mtx-elimination), and the inverse needs about $n^3$, three times as many. The inverse also adds rounding errors, and it loses the zeros of a sparse matrix such as the ladder of @fig:mtx-three-loop. A program solves the system with elimination. Compute the inverse only when you need its entries.
:::
