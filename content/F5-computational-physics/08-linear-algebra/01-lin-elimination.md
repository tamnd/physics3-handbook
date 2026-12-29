---
title: Elimination and pivoting
---

Volume F3 solved linear systems by Gaussian elimination (@sec:mtx-elimination). In column $k$ the diagonal entry is the *pivot*. For each row $i$ below it, take the *multiplier* $l_{ik} = a_{ik}/a_{kk}$, and subtract $l_{ik}$ times row $k$ from row $i$. That clears the entry below the pivot. After $N - 1$ columns the matrix is upper triangular, and back substitution finds the unknowns from the last up. This section asks what goes wrong when the arithmetic keeps only a fixed number of digits, and what the method costs.

## A zero pivot

A pivot can be zero even when the system has exactly one solution.

::: example ex:lin-zero-pivot (A zero pivot)
Solve
$$ x + y + z = 6, \qquad x + y + 2z = 9, \qquad x + 2y + 2z = 11 . $$ {#eq:lin-zero-pivot}

*Step 1.* The first pivot is 1. Subtract row 1 from row 2 and from row 3. The augmented matrix becomes
$$ \left(\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 0 & 0 & 1 & 3 \\ 0 & 1 & 1 & 5 \end{array}\right) . $$
*Step 2.* The second pivot, in row 2 and column 2, is 0. No multiple of row 2 can clear the 1 below it. Swap rows 2 and 3. The matrix is now upper triangular, with the pivots 1, 1 and 1.

*Back substitution.* Row 3 gives $z = 3$. Row 2 gives $y = 5 - z = 2$, and row 1 gives $x = 6 - y - z = 1$.

*Check.* The second equation gives $1 + 2 + 6 = 9$, and the third gives $1 + 4 + 6 = 11$.

*By computer.* `SolveNoPivot` eliminates without swaps and stops at the zero. `Solve` swaps and finds the answer:

```go file=examples/F5/linsolve/linsolve_test.go region=zeropivot
// A zero pivot after the first step: without row exchanges the elimination stops, with them it goes on.
func Example_zeroPivot() {
    a := [][]float64{{1, 1, 1}, {1, 1, 2}, {1, 2, 2}}
    b := []float64{6, 9, 11}
    _, err := SolveNoPivot(a, b)
    fmt.Println("no exchanges:", err)
    x, _ := Solve(a, b)
    fmt.Println("partial pivoting:", x)
    // Output:
    // no exchanges: linsolve: zero pivot, the matrix is singular
    // partial pivoting: [1 2 3]
}
```
:::

The zero pivot was an accident of the order of the equations. The determinant of the matrix of @eq:lin-zero-pivot is $-1$, not 0, so the system has exactly one solution. Written in the order 1, 3, 2 it needs no swap at all.

## A tiny pivot

A pivot that is not zero but tiny is worse, because nothing stops the elimination. To see why, do the arithmetic with three significant digits, rounding after each operation. Solve
$$ 0.0001\,x + y = 1, \qquad x + y = 2 . $$ {#eq:lin-tiny-pivot}
The true solution is $x = 1/0.9999 = 1.0001$ and $y = 0.9998/0.9999 = 0.9999$. To three digits both are 1.00.

*Without a swap.* The pivot is 0.0001, so the multiplier is $l = 1/0.0001 = 10\,000$. Subtract $10\,000$ times row 1 from row 2:

- the coefficient of $y$ becomes $1 - 10\,000 = -9999$, which rounds to $-1.00 \times 10^4$;
- the right side becomes $2 - 10\,000 = -9998$, which also rounds to $-1.00 \times 10^4$.

So $y = 1.00$. Row 1 then gives $x = (1 - y)/0.0001 = 0$. The value of $y$ is right, but $x$ is wrong in every digit.

*With a swap.* Take $x + y = 2$ as the first row, since its entry in the first column is larger. The multiplier is now $l = 0.0001$. Row 2 becomes

- the coefficient of $y$: $1 - 0.0001 = 0.9999$, which rounds to 1.00;
- the right side: $1 - 0.0002 = 0.9998$, which rounds to 1.00.

So $y = 1.00$, and then $x = 2 - y = 1.00$. Both are right to three digits.

What went wrong without the swap? The multiplier $10\,000$ made row 1 so large that the numbers of row 2, the 1 and the 2, fell below the last kept digit. They were lost. The answer is then the solution of a system that no longer contains row 2. With the swap, the multiplier is small, and row 2 survives.

A `float64` keeps about 16 digits instead of 3, so the same failure needs a smaller pivot. With $10^{-20}$ in place of 0.0001, elimination without a swap again gives $x = 0$:

```go file=examples/F5/linsolve/linsolve_test.go region=smallpivot
// A tiny pivot: the multiplier 1e20 swamps the second row, and x comes out 0 instead of 1.
func Example_smallPivot() {
    a := [][]float64{{1e-20, 1}, {1, 1}}
    b := []float64{1, 2}
    x, _ := SolveNoPivot(a, b)
    fmt.Println("no exchanges:     x =", x[0], " y =", x[1])
    x, _ = Solve(a, b)
    fmt.Println("partial pivoting: x =", x[0], " y =", x[1])
    // Output:
    // no exchanges:     x = 0  y = 1
    // partial pivoting: x = 1  y = 1
}
```

## Partial pivoting

The cure is **partial pivoting**. Before clearing column $k$, look at the entries on and below the diagonal in that column. Swap the row with the largest size into the pivot position. Then every multiplier has $\lvert l_{ik} \rvert \le 1$, and no row is multiplied up before it is subtracted. This is the elimination in `Solve` and `SolveNoPivot`:

```go file=examples/F5/linsolve/linsolve.go region=elim
// Solve returns the solution of A x = b by Gaussian elimination with partial pivoting. A and b are not changed.
func Solve(a [][]float64, b []float64) ([]float64, error) {
    return eliminate(a, b, true)
}

// SolveNoPivot does the same without row exchanges: it fails at a zero pivot and goes on through a tiny one.
func SolveNoPivot(a [][]float64, b []float64) ([]float64, error) {
    return eliminate(a, b, false)
}

func eliminate(a [][]float64, b []float64, pivot bool) ([]float64, error) {
    n := len(b)
    m, x := clone(a), append([]float64(nil), b...)
    for k := 0; k < n; k++ {
        if pivot { // bring up the row with the largest |m[i][k]| on or below the diagonal
            p := k
            for i := k + 1; i < n; i++ {
                if math.Abs(m[i][k]) > math.Abs(m[p][k]) {
                    p = i
                }
            }
            m[k], m[p] = m[p], m[k]
            x[k], x[p] = x[p], x[k]
        }
        if m[k][k] == 0 {
            return nil, ErrSingular
        }
        for i := k + 1; i < n; i++ { // subtract l times row k from row i
            l := m[i][k] / m[k][k]
            for j := k; j < n; j++ {
                m[i][j] -= l * m[k][j]
            }
            x[i] -= l * x[k]
        }
    }
    for i := n - 1; i >= 0; i-- { // back substitution
        s := x[i]
        for j := i + 1; j < n; j++ {
            s -= m[i][j] * x[j]
        }
        x[i] = s / m[i][i]
    }
    return x, nil
}
```

With every $\lvert l_{ik} \rvert \le 1$, one step of elimination can at most double the largest entry of the matrix. So after $N - 1$ steps the entries are at most $2^{N-1}$ times as large as at the start. Wilkinson proved this bound and showed that it can be reached [@wilkinson1961]. The matrices that reach it are rare, and in practice the growth stays small [@trefethen1997].

Some matrices need no swaps at all. A matrix is *diagonally dominant* if in each column the diagonal entry is at least as large as the other entries together, counted by size. Then the diagonal entry is already the largest in its column, and it stays so at every step [@golub2013]. The matrix $\mathsf{B}$ of the grid is of this kind. Each entry off the diagonal is $-1/x_{ij}$, and each diagonal entry is the sum of these $1/x_{ij}$ in its column. So `Solve` swaps no rows for the grid.

## The cost

Count the operations. Clearing column $k$ changes the block of rows and columns below and to the right of the pivot, $(N - k) \times (N - k)$ entries. Each change is one multiplication and one subtraction. Over all columns,
$$ 2\sum_{k=1}^{N-1} (N - k)^2 = 2\sum_{m=1}^{N-1} m^2 \approx \frac{2N^3}{3} $$ {#eq:lin-cost}
operations, the multiplications and subtractions counted separately [@golub2013]. The right side and the multipliers add only about $N^2$ more. Back substitution takes about $N^2$ operations: row $i$ needs one multiplication and one subtraction for each unknown after it.

So for large $N$ the work grows as $N^3$, and doubling $N$ multiplies it by 8. @fig:lin-time shows `Solve` timed on random matrices from $N = 25$ to $N = 3200$, on one core of a small server. Each time is the best of five runs. A straight line on the log-log plot means a power law, and its slope is the power.

::: figure fig:lin-time {fig=f5-08-time width=1}
`Solve` timed on random matrices of size $N$, on one core of a virtual server with an AMD EPYC processor (29 December 2026, Go 1.27). Each point is the best of five runs. (a) The time against $N$, both scales logarithmic. The line is the fit to the points with $N \ge 400$, of slope 3.1. (b) The rate, $2N^3/3$ operations divided by the time. It rises to 1.44 billion operations a second at $N = 200$ and falls to 0.90 billion at $N = 3200$.
:::

The fit uses only the points with $N \ge 400$, and its slope is 3.1. The small sizes are left out on purpose, for two reasons. First, a small solve also pays for the call, the copy of the matrix and the setting up of the loops. These costs do not grow as $N^3$. Second, a matrix up to $N = 200$, 320 kB of numbers, fits in the fast memory of 512 kB beside the core, its *cache*. Panel (b) shows the effect. The rate is highest for matrices that fit. Larger ones spill into slower caches and then into the main memory, and each step waits for its numbers. That fall is why the slope of the large sizes is a little above 3.

With the time of one size you can predict another. At $N = 800$ `Solve` takes 0.32 s. Doubling $N$ multiplies the work by 8, so $N = 1600$ should take about 2.5 s, and it takes 2.9 s, slowed by the cache. The grid of 13 unknowns takes microseconds. A dense solve of the European case of 13,659 buses, at the rate of $N = 3200$, would take $2 \times 13\,659^3/3 / (0.9 \times 10^9) \approx 1900$ s, more than half an hour.

A grid matrix is not dense. Each bus has only a few neighbours, so most entries of $\mathsf{B}$ are zero. @fig:lin-elim shows the 13 rows of the grid. Of its 169 entries, 49 are not zero. Elimination fills in some of the zeros. When row $k$ is subtracted from row $i$, every nonzero entry of row $k$ lands in row $i$. In the order of the bus numbers, the factors have 44 new entries. Eliminate first the buses with the fewest neighbours, and only 8 appear. Solvers for large sparse systems choose such an order and store only the entries that are not zero [@golub2013]. They solve grids of thousands of buses far faster than the dense count says.

::: figure fig:lin-elim {fig=f5-08-elim width=1}
The nonzero entries of the matrix $\mathsf{B}$ of the 14-bus grid, with bus 1 fixed (rows and columns for buses 2 to 14). Each dark square is an entry that is not zero. (a) $\mathsf{B}$ itself: 49 of the 169 entries. (b) The triangular factors of elimination in the order of the bus numbers. The 44 accent squares are zeros that elimination fills in. (c) The same after reordering the buses so that those with the fewest neighbours come first: 8 entries are filled in.
:::

::: check chk:lin-elimination
1. A system has the pivot $10^{-12}$ in its first column, and the largest entry below it is 3. What does partial pivoting do?
2. How many operations does elimination need for $N = 100$, and how many does back substitution need?
3. `Solve` takes 0.037 s for $N = 400$. Estimate the time for $N = 1600$.
:::
