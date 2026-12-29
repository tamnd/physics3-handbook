---
title: Solutions
---

## Check yourself

::: answer chk:lin-ready
1. Add the two equations to get $2x = 4$, so $x = 2$ and $y = 1$.
2. $(2 \times 1 + 1 \times 2,\ 1 \times 1 + 3 \times 2) = (4, 7)$.
3. The currents into the node sum to zero: $(5 - v) + (2 - v) + (0 - v) = 0$ in units of 1 mA. So $v = 7/3$ V, about 2.33 V.
4. About 16, since $\epsilon_\mathrm{m} = 2.2 \times 10^{-16}$.
:::

::: answer chk:lin-elimination
1. It swaps the two rows, so that 3 becomes the pivot and the multiplier is $10^{-12}/3$.
2. Elimination takes $2\sum_{m=1}^{99} m^2 = 656\,700$ operations, close to $2 \times 100^3/3 = 666\,667$. Back substitution takes about $N^2 = 10\,000$.
3. The size grows 4 times, so the work grows $4^3 = 64$ times: $0.037 \times 64 \approx 2.4$ s. The server took 2.9 s, because the rate falls for large matrices.
:::

::: answer chk:lin-lu
1. A forward and a back substitution, $2N^2 = 8 \times 10^6$ operations.
2. Lines 1-2 and 1-5, the only lines that leave bus 1. They take 0.652 and 0.348 of it.
3. $3v_1 - v_2 = 1$ and $-v_1 + 2v_2 = 0$. The second gives $v_1 = 2v_2$, and the first then $5v_2 = 1$. So $v_2 = 0.2$, $v_1 = 0.4$ and $R_\mathrm{in} = R/0.6 = 5R/3$.
:::

::: answer chk:lin-condition
1. $\log_{10}10^9 = 9$, so at least about $16 - 9 = 7$ digits in float64. In float32 the bound allows the loss of all 7 digits, so you cannot count on any.
2. $\lVert\mathsf{A}\rVert_\infty = 1$ and $\lVert\mathsf{A}^{-1}\rVert_\infty = 10^6$, so $\kappa_\infty = 10^6$. The solve is easy all the same: each unknown comes from one division, with one rounding. The large $\kappa$ only says this. A small change of the second right side, measured against the larger first one, changes $x_2$ by a large amount. Multiply the second equation by $10^6$ and $\kappa_\infty$ becomes 1.
3. The condition number, or an estimate of it, and how accurate the data are. A small residual means only that the answer solves a nearby system.
:::

## Elimination

::: answer exr:lin-predict-check
(a) About 2.5 s predicted, 2.9 s measured. (b) Hilbert: none. Grid: about 15. (c) Yes, if the lines cross at less than about 0.06 degrees.
:::

::: solution exr:lin-predict-check
(a) The work grows as $N^3$, so doubling $N$ multiplies the time by 8: $8 \times 0.32 = 2.6$ s, the third choice. With the more exact 0.3157 s the prediction is 2.5 s. The server of @fig:lin-time took 2.9 s. A matrix of size 1600 holds 20 MB of numbers, far more than the caches. Panel (b) shows the rate falling from 1.1 to 0.95 billion operations a second.

(b) It depends on the matrix, through $\kappa$. The Hilbert matrix of size 12 has $\log_{10}\kappa_\infty = 16.6$, and `Example_hilbert` loses 15.6 digits: no digit is right. The reduced matrix of the grid has $\kappa_\infty = 180$ and loses about 1 digit, so about 15 are right. In both cases the residual is at the level of rounding.

(c) Move one line by $s$ without turning it. The crossing slides along the other line by $s/\sin\varphi$, where $\varphi$ is the angle between them. It moves by 1000 times $s$ when $\sin\varphi = 0.001$, at an angle of 0.057 degrees.
:::

::: answer exr:lin-pivot-float
(c) About $2 \times 10^{-12}$, $2 \times 10^{-8}$ and $2 \times 10^{-4}$. The program gives $2.8 \times 10^{-13}$, $5.0 \times 10^{-9}$ and $2.2 \times 10^{-5}$. No digit is right for $\epsilon$ near $10^{-16}$ and below.
:::

::: solution exr:lin-pivot-float
(a) The multiplier is $1/\epsilon$. Row 2 becomes $(1 - 1/\epsilon)\,y = 2 - 1/\epsilon$, and both numbers are rounded. Each rounding changes a number by a relative amount of at most $\epsilon_\mathrm{m}/2$, so the quotient $y$ is off by about $\epsilon_\mathrm{m}$. This is the error of a well-solved problem.

(b) The true $y$ is close to 1, so $1 - y$ is small, about $\epsilon$. The subtraction loses the leading digits, and the absolute error $\epsilon_\mathrm{m}$ of $y$ stays. Dividing by $\epsilon$ makes it $\epsilon_\mathrm{m}/\epsilon$ in $x$, which is about 1.

(c) The estimate $\epsilon_\mathrm{m}/\epsilon$ gives $2.2 \times 10^{-12}$, $2.2 \times 10^{-8}$ and $2.2 \times 10^{-4}$. The float64 run gives errors between 1/10 and 1/4 of that, since the estimate takes the worst rounding. For $\epsilon = 10^{-16}$ the run returns $x = 2.22$, and for $\epsilon = 10^{-20}$ it returns $x = 0$: no digit is right.

(d) Replace $10^{-20}$ in `Example_smallPivot` by each $\epsilon$, call `SolveNoPivot`, and print $x - 1/(1 - \epsilon)$.
:::

::: answer exr:lin-count
(d) $N \approx 150$.
:::

::: solution exr:lin-count
(a) Below the pivot there are $N - k$ rows, and each needs one multiplier, one division. Each of these rows has $N - k$ entries right of column $k$. Each entry is changed by one multiplication and one subtraction. That makes $(N - k)^2$ of each.

(b) Summing $2(N - k)^2$ over $k = 1, \ldots, N - 1$ gives $2\sum_{m=1}^{N-1} m^2 = (N - 1)N(2N - 1)/3$. For large $N$ this is $2N^3/3$. The divisions add only $N^2/2$. The right side adds about $N^2$ more.

(c) Row $i$ from the bottom needs $i - 1$ multiplications, as many subtractions, and one division. The sum over the rows is about $N^2$.

(d) $(2N^3/3)/N^2 = 2N/3 = 100$ gives $N = 150$.
:::

::: answer exr:lin-growth
(b) The last column becomes $(1, 2, 4, 8)$. (d) Near $N = 53$.
:::

::: hint exr:lin-growth
At each step, add the pivot row to every row below it. Watch only the last column, since the other entries do not change.
:::

::: solution exr:lin-growth
(a) The rows are $(1, 0, 0, 1)$, $(-1, 1, 0, 1)$, $(-1, -1, 1, 1)$ and $(-1, -1, -1, 1)$.

(b) In column 1 the pivot and the entries below it all have the size 1. Partial pivoting keeps the first of equal entries, so no rows swap. Adding row 1 to each row below turns their last entries into 2, and their other entries are unchanged. Now column 2 has 1 on the diagonal and $-1$ below it. Adding row 2 to the rows below doubles their last entries to 4. Step 3 makes the last entry 8. The last column of $\mathsf{U}$ is $(1, 2, 4, 8)$.

(c) Each of the $N - 1$ steps doubles the last entries of the rows below the pivot. So the last entry is $2^{N-1}$. All other entries stay 0 or 1.

(d) The error bound grows with the growth. It reaches 1 in relative size when $2^{N-1}\epsilon_\mathrm{m} = 2^{N-1-52} \approx 1$, so near $N = 53$. Matrices from real problems almost never grow like this [@trefethen1997].
:::

::: answer exr:lin-time-own
The answers depend on the computer. On the server of @fig:lin-time the slopes are 3.07 for all $N$ and 3.12 for $N \ge 400$.
:::

::: solution exr:lin-time-own
(a) On the server of @fig:lin-time the fit over all $N$ has the slope 3.07, and the fit for $N \ge 400$ has 3.12. Between neighbouring sizes the slope wanders: 2.8 from 50 to 100, 2.9 from 100 to 200 and 3.3 from 200 to 400. Fixed costs and the cache lower it for small $N$. The slower memory raises it for large $N$. In a fit over all sizes the two partly cancel, so its slope near 3 is partly luck. Your values will differ, and only the fit for large $N$ measures the growth of the work.

(b) The rate is $(2N^3/3)/t$. On that server it rose to 1.44 billion operations a second at $N = 200$ and fell beyond. At $N = 200$ the matrix holds $200^2 \times 8 = 320$ kB, and the cache beside each core holds 512 kB. Look up the cache sizes of your processor and find where your rate falls.

(c) Multiply the time of the largest measured size by $(6400/N)^p$, with $p$ the slope of the fit for large $N$. On that server, $24.25 \times 2^{3.1} \approx 208$ s, if the rate does not fall further.
:::

::: answer exr:lin-arrow
(b) $N(N + 1)/2$ nonzeros: $\mathsf{U}$ is full. (c) No fill: $\mathsf{U}$ keeps $2N - 1$ nonzeros.
:::

::: solution exr:lin-arrow
(a) Row 1 has nonzeros in every column. Subtracting a multiple of it from row $i$ puts nonzeros at every place of row $i$ right of column 1. So every entry below row 1 and right of column 1 becomes nonzero.

(b) $\mathsf{U}$ is then a full upper triangle, with $N(N + 1)/2$ nonzeros.

(c) In the reversed order, each of the first $N - 1$ rows has only its diagonal entry and an entry in the last column. Eliminating its column changes only the last row, at its last entry, which is already nonzero. Nothing fills in. $\mathsf{U}$ has the $N$ diagonal entries and $N - 1$ entries in the last column.

(d) Eliminate first the buses with few lines, as the arrow taught: they fill in little. This is the idea of the minimum degree order of @fig:lin-elim, which cuts the fill of the grid from 44 to 8.
:::

## LU and many right sides

::: answer exr:lin-lu-hand
(b) $\mathbf{x} = (1, 1, 1)$. (c) $(1.5, -3, 1)$, the first column of $\mathsf{A}^{-1}$. (d) The 8.
:::

::: solution exr:lin-lu-hand
(a) Step 1 uses the multipliers $l_{21} = 2$ and $l_{31} = 4$. Rows 2 and 3 become $(0, 1, 1)$ and $(0, 3, 5)$. Step 2 uses $l_{32} = 3$, and row 3 becomes $(0, 0, 2)$. So $\mathsf{L}$ has the rows $(1, 0, 0)$, $(2, 1, 0)$ and $(4, 3, 1)$. $\mathsf{U}$ has the rows $(2, 1, 1)$, $(0, 1, 1)$ and $(0, 0, 2)$. Row 3 of $\mathsf{L}\mathsf{U}$ is $4(2, 1, 1) + 3(0, 1, 1) + (0, 0, 2) = (8, 7, 9)$, as it should be.

(b) Forward: $y_1 = 4$, $y_2 = 10 - 2 \times 4 = 2$, $y_3 = 24 - 4 \times 4 - 3 \times 2 = 2$. Back: $x_3 = 2/2 = 1$, $x_2 = 2 - 1 = 1$, $x_1 = (4 - 1 - 1)/2 = 1$.

(c) Forward: $\mathbf{y} = (1, -2, 2)$. Back: $x_3 = 1$, $x_2 = -2 - 1 = -3$, $x_1 = (1 + 3 - 1)/2 = 1.5$. The solution of $\mathsf{A}\mathbf{x} = \mathbf{e}_1$ is the first column of $\mathsf{A}^{-1}$.

(d) The largest entry of column 1 is the 8, in row 3. Partial pivoting would swap rows 1 and 3.
:::

::: answer exr:lin-triangle
(c) $\theta_2 = -2x/3$ and $\theta_3 = -x/3$. Line 1-2 carries 2/3, line 1-3 carries 1/3, and line 3-2 carries 1/3. (d) Two thirds.
:::

::: solution exr:lin-triangle
(a) Each bus has two lines, so $\mathsf{B}$ has $2/x$ on the diagonal and $-1/x$ elsewhere. Each row of $\mathsf{B}$ sums to 0, so $\mathsf{B}(1, 1, 1) = \mathbf{0}$. A matrix that sends a nonzero vector to zero is singular.

(b) With $\theta_1 = 0$, drop row and column 1. The reduced matrix is $(1/x)$ times the matrix with the rows $(2, -1)$ and $(-1, 2)$.

(c) The right side is $(P_2, P_3) = (-1, 0)$. The second equation gives $\theta_2 = 2\theta_3$. The first then gives $3\theta_3 = -x$. So $\theta_3 = -x/3$ and $\theta_2 = -2x/3$. By @eq:lin-dc-flow line 1-2 carries $(0 + 2x/3)/x = 2/3$, line 1-3 carries $1/3$, and line 3-2 carries $(-x/3 + 2x/3)/x = 1/3$.

(d) Two thirds go straight along 1-2. The other path, 1-3-2, has the reactance $2x$, twice as much. The power divides like a current between two resistors in parallel, in inverse proportion to the reactances: $2/3$ and $1/3$.
:::

::: answer exr:lin-det
(b) 3. (c) 3. (d) Its size says nothing about how close the matrix is to singular.
:::

::: hint exr:lin-det
The determinant of a product is the product of the determinants. For (d), ask how the determinant and $\kappa$ change when every entry is multiplied by 0.1.
:::

::: solution exr:lin-det
(a) The determinant of a product is the product of the determinants. $\det\mathsf{L} = 1$, since $\mathsf{L}$ is triangular with 1 on its diagonal. $\det\mathsf{U}$ is the product of its diagonal. A permutation matrix has the determinant $+1$ or $-1$, by whether it makes an even or an odd number of swaps. So $\det\mathsf{A} = \det\mathsf{U}/\det\mathsf{P} = \pm u_{11}\cdots u_{NN}$.

(b) $2 \times 2 - (-1)(-1) = 3$.

(c) The triangle has three lines, and any two of them join all three buses without a loop. There are 3 such pairs, so 3 spanning trees, equal to the determinant.

(d) Multiplying a matrix of size 1000 by 0.1 multiplies its determinant by $10^{-1000}$, which a float64 cannot even hold. Yet the scaled system is exactly as easy to solve, and its $\kappa$ is unchanged. The size of the determinant depends on the units. The condition number does not.
:::

::: answer exr:lin-ladder-error
(b) The ratios tend to $\varphi^{-4} = 0.146$. (c) 0.84 digits a rung, about 20 rungs.
:::

::: solution exr:lin-ladder-error
(a) With $\varphi = 1.6180339887$: $e_1 = 0.382$, $e_2 = 0.0486$, $e_3 = 0.00697$, $e_4 = 0.00101$, $e_5 = 0.000148$. The ratios are 0.127, 0.143, 0.146 and 0.146.

(b) $\varphi^{-4} = 0.1459$. The ratios approach it after a few rungs.

(c) Each rung multiplies the error by 0.146, which adds $-\log_{10}0.146 = 0.84$ digits. To go from $e_1 = 0.38$ down to $2 \times 10^{-16}$ takes $\log_{10}(0.38/(2 \times 10^{-16}))/0.84 \approx 18$ more rungs, about 20 in all.

(d) A run with $N = 1, \ldots, 24$ gives an error of $4.4 \times 10^{-16}$ at $N = 19$. From $N = 20$ on, $R_\mathrm{in}/R$ stays within $2.2 \times 10^{-16}$ of the golden ratio, the rounding of a float64.
:::

::: answer exr:lin-inverse
(a) $2N^3$, three times the factors. (b) About $2N^3/3$ against $8N^3/3$. (c) The inverse of a sparse matrix is full, and it is less accurate.
:::

::: solution exr:lin-inverse
(a) Column $j$ of $\mathsf{A}^{-1}$ solves $\mathsf{A}\mathbf{x} = \mathbf{e}_j$, which costs $2N^2$ with the factors. $N$ columns cost $2N^3$, three times the $2N^3/3$ of the factors.

(b) The factors and 5 solves cost $2N^3/3 + 10N^2$. The inverse costs $2N^3/3 + 2N^3$, and each of the 5 products adds $2N^2$. For large $N$ that is $8N^3/3$, four times as much.

(c) The ladder's matrix is tridiagonal, but its inverse has no zero entries. Its factors need $3N$ numbers, and the inverse $N^2$. And a solve through the inverse is less accurate than one through the factors [@higham2002].
:::

## How many digits survive

::: answer exr:lin-cond-family
(b) $\kappa_\infty = (2 + d)^2/d$. (c) $d \approx 4\epsilon_\mathrm{m} = 9 \times 10^{-16}$. (d) Two lines whose slopes differ in the 16th digit.
:::

::: solution exr:lin-cond-family
(a) The determinant is $(1 + d) - 1 = d$. So $\mathsf{A}^{-1}$ is $1/d$ times the matrix with the rows $(1 + d, -1)$ and $(-1, 1)$.

(b) The rows of $\mathsf{A}$ sum to 2 and $2 + d$ in size, so $\lVert\mathsf{A}\rVert_\infty = 2 + d$. The rows of $\mathsf{A}^{-1}$ sum to $(2 + d)/d$ and $2/d$, so $\lVert\mathsf{A}^{-1}\rVert_\infty = (2 + d)/d$. Their product is $(2 + d)^2/d$. For $d = 0.01$ it is $2.01^2/0.01 = 404.01$.

(c) For small $d$, $\kappa_\infty \approx 4/d$. It equals $1/\epsilon_\mathrm{m}$ when $d = 4\epsilon_\mathrm{m} = 8.9 \times 10^{-16}$.

(d) The second line has the slope $-1/(1 + d)$, which differs from the slope $-1$ of the first only in the 16th digit. On any drawing the two lines are one.
:::

::: answer exr:lin-hilbert-two
(b) $\kappa_\infty = 27$, $\log_{10}27 = 1.43$, as printed. (c) The matrix and the right side cannot be stored exactly.
:::

::: solution exr:lin-hilbert-two
(a) $\mathsf{H}$ has the rows $(1, 1/2)$ and $(1/2, 1/3)$. Its determinant is $1/3 - 1/4 = 1/12$. So $\mathsf{H}^{-1}$ has the rows $(4, -6)$ and $(-6, 12)$.

(b) $\lVert\mathsf{H}\rVert_\infty = 3/2$ and $\lVert\mathsf{H}^{-1}\rVert_\infty = 18$, so $\kappa_\infty = 27$. Its logarithm is 1.43, which `Example_hilbert` prints as 1.4.

(c) Entries such as $1/3$ have no exact float64. So the stored matrix already differs from $\mathsf{H}$ by about $\epsilon_\mathrm{m}$ in relative size. With $\kappa_\infty \approx 10^{16.6}$ that change by itself can move the answer by more than its own size, whatever the method.
:::

::: answer exr:lin-scaling
(a) About $2.0 \times 10^6$. (b) 9.
:::

::: solution exr:lin-scaling
(a) $\lVert\mathsf{A}\rVert_\infty = 2 \times 10^6$. The determinant is $2 \times 10^6 - 10^6 = 10^6$. So $\mathsf{A}^{-1}$ is $10^{-6}$ times the matrix with the rows $(2, -10^6)$ and $(-1, 10^6)$. Its norm is $1.000002$, and $\kappa_\infty = 2.000004 \times 10^6$.

(b) The new matrix has the rows $(1, 1)$ and $(1, 2)$. Its inverse has the rows $(2, -1)$ and $(-1, 1)$. Both have the norm 3, so $\kappa_\infty = 9$.

(c) The norm compares the sizes of numbers in different rows. A small change of the second right side is small next to $10^6$, but large for the second equation. Scaling the rows changes which changes count as small.

(d) Write the equations in units that make the rows of similar size, and the unknowns too. Only then does a large $\kappa$ say that the problem itself is fragile. Library routines often scale the rows first for this reason.
:::

::: answer exr:lin-grid-kappa
(a) About 0.3 MW. (b) The bound allows about 19 percent of the largest angle. (c) About 1 MW, a ninth of the model error.
:::

::: solution exr:lin-grid-kappa
(a) A run with 2000 draws moved the 11 loads and the 4 generators outside bus 1 by up to 0.05 MW each. It changed no flow by more than 0.33 MW. Another seed gives a slightly different largest change. The changes add up at bus 1, which balances them all, and so the largest are on lines 1-2 and 1-5.

(b) The net power of a bus can change by up to 0.1 MW, where both a load and a generator sit. The largest net power in the reduced system is 94.2 MW, at bus 3. So $\lVert\delta\mathbf{P}\rVert_\infty/\lVert\mathbf{P}\rVert_\infty \le 0.1/94.2$. Times $\kappa_\infty = 180$, that allows 19 percent of the largest angle. The changes found are far smaller.

(c) Moving every reactance by up to 1 percent, 2000 times, changed no flow by more than 1.0 MW. That is still only a ninth of the 9 MW by which the DC model misses on line 1-2.
:::
