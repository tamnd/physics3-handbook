---
title: LU and many right sides
---

An operator of the grid of @fig:lin-opening asks: if the load at one bus grows by 1 MW, how much more does each line carry? To answer it for every bus takes 13 solves of $\mathsf{B}\boldsymbol{\theta} = \mathbf{P}$, one for each bus. The matrix is the same each time, and only the right side changes. Elimination does the same row operations on $\mathsf{B}$ every time, whatever $\mathbf{P}$ is. So it pays to do them once and keep the record.

## The LU factors

The record is the set of multipliers. Store each $l_{ik}$ in the place of the entry $a_{ik}$ that it cleared. Suppose first that no rows swap. Let $\mathsf{L}$ be the lower triangular matrix with 1 on its diagonal and $l_{ik}$ below it, and $\mathsf{U}$ the upper triangular matrix that elimination leaves. Then
$$ \mathsf{A} = \mathsf{L}\mathsf{U} . $$ {#eq:lin-lu}
To see why, follow row $i$. Elimination subtracts $l_{ik}$ times row $k$ of $\mathsf{U}$ from it, for each $k < i$. What is left is row $i$ of $\mathsf{U}$. So row $i$ of $\mathsf{A}$ is row $i$ of $\mathsf{U}$ plus the sum of $l_{ik}$ times row $k$ of $\mathsf{U}$. That sum, with the 1 on the diagonal, is row $i$ of $\mathsf{L}\mathsf{U}$. Writing $\mathsf{A}$ as this product is its **LU factorization**. Turing wrote elimination in this form in 1948 [@turing1948].

With partial pivoting the rows swap on the way. Record the swaps in a *permutation matrix* $\mathsf{P}$, the identity with its rows in the new order. Then the factors belong to the matrix with its rows in that order:
$$ \mathsf{P}\mathsf{A} = \mathsf{L}\mathsf{U} . $$ {#eq:lin-plu}

::: example ex:lin-lu (The factors of a system with a zero pivot)
Find $\mathsf{P}$, $\mathsf{L}$ and $\mathsf{U}$ for the matrix of @eq:lin-zero-pivot.

*Solution.* Step 1 of @ex:lin-zero-pivot subtracted row 1 from rows 2 and 3, so $l_{21} = l_{31} = 1$. Step 2 swapped rows 2 and 3, together with their stored multipliers. The entry below the new pivot was then already 0, so $l_{32} = 0$. Hence
$$ \mathsf{P} = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix}, \quad \mathsf{L} = \begin{pmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \\ 1 & 0 & 1 \end{pmatrix}, \quad \mathsf{U} = \begin{pmatrix} 1 & 1 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{pmatrix} . $$

*Check.* Row 2 of $\mathsf{L}\mathsf{U}$ is row 1 of $\mathsf{U}$ plus row 2 of $\mathsf{U}$, which is $(1, 2, 2)$. Row 3 is row 1 plus row 3, which is $(1, 1, 2)$. These are rows 3 and 2 of $\mathsf{A}$, in the order that $\mathsf{P}$ gives.
:::

To solve $\mathsf{A}\mathbf{x} = \mathbf{b}$ with the factors, multiply by $\mathsf{P}$ to get $\mathsf{L}(\mathsf{U}\mathbf{x}) = \mathsf{P}\mathbf{b}$. Solve it in two triangular steps:

- solve $\mathsf{L}\mathbf{y} = \mathsf{P}\mathbf{b}$ from the top down, by *forward substitution*;
- solve $\mathsf{U}\mathbf{x} = \mathbf{y}$ from the bottom up, by back substitution.

Each step takes about $N^2$ operations. `Factor` does the elimination of `Solve` once and keeps the multipliers. The method `Solve` of the factors does the two triangular steps:

```go file=examples/F5/linsolve/linsolve.go region=lu
// LU holds the factors of P A = L U in one matrix: U on and above the diagonal, and below it the multipliers l of
// L, whose diagonal is 1. Row i of P A is row Perm[i] of A.
type LU struct {
    M    [][]float64
    Perm []int
}

// Factor does the elimination of Solve once, with partial pivoting, and keeps the multipliers.
func Factor(a [][]float64) (*LU, error) {
    n := len(a)
    m, perm := clone(a), make([]int, n)
    for i := range perm {
        perm[i] = i
    }
    for k := 0; k < n; k++ {
        p := k
        for i := k + 1; i < n; i++ {
            if math.Abs(m[i][k]) > math.Abs(m[p][k]) {
                p = i
            }
        }
        m[k], m[p] = m[p], m[k]
        perm[k], perm[p] = perm[p], perm[k]
        if m[k][k] == 0 {
            return nil, ErrSingular
        }
        for i := k + 1; i < n; i++ {
            m[i][k] /= m[k][k]
            for j := k + 1; j < n; j++ {
                m[i][j] -= m[i][k] * m[k][j]
            }
        }
    }
    return &LU{m, perm}, nil
}

// Solve solves A x = b with the factors: L y = P b forward, then U x = y backward. It costs about 2N² operations.
func (f *LU) Solve(b []float64) []float64 {
    n := len(b)
    x := make([]float64, n)
    for i := 0; i < n; i++ {
        s := b[f.Perm[i]]
        for j := 0; j < i; j++ {
            s -= f.M[i][j] * x[j]
        }
        x[i] = s
    }
    for i := n - 1; i >= 0; i-- {
        s := x[i]
        for j := i + 1; j < n; j++ {
            s -= f.M[i][j] * x[j]
        }
        x[i] = s / f.M[i][i]
    }
    return x
}
```

The factors cost $2N^3/3$ operations once, and each right side then costs $2N^2$. For $N = 1000$ that is $6.7 \times 10^8$ operations for the factors and $2 \times 10^6$ for each solve, less than 1/300 of that. The inverse $\mathsf{A}^{-1}$ also gives every solution, as $\mathsf{A}^{-1}\mathbf{b}$. But to compute it costs about three times as much as the factors, and it gives no better answer [@higham2002]. A program that needs many solutions keeps the factors, not the inverse.

## The shares of the grid's lines

Back to the question of the operator. More load at bus $k$ lowers its net power $P_k$ by 1 MW, 0.01 per-unit. Solve for the change of the angles, and put it into @eq:lin-dc-flow to get the change of each flow. `ExampleLU_sensitivity` factors $\mathsf{B}$ once and solves 13 times. It prints the extra flow on the two lines that leave bus 1, per megawatt of extra load. The program adds 1 per-unit of load instead of 0.01. The model is linear, so the shares are the same:

```go file=examples/F5/linsolve/grid_test.go region=sensitivity
// Factor once, then solve once for each bus: the share of 1 MW of extra load at that bus that the lines 1-2 and
// 1-5 carry. The extra power all comes from bus 1, so the two shares add up to 1.
func ExampleLU_sensitivity() {
    g, err := readGrid()
    if err != nil {
        fmt.Println(err)
        return
    }
    f, err := Factor(reduce(DCMatrix(14, g.br)))
    if err != nil {
        fmt.Println(err)
        return
    }
    fmt.Println("bus  line 1-2  line 1-5   sum")
    for k := 1; k < 14; k++ {
        dp := make([]float64, 13)
        dp[k-1] = -1 // 1 per-unit more load at bus k+1; the model is linear, so the share does not depend on the size
        theta := append([]float64{0}, f.Solve(dp)...)
        s12, s15 := DCFlow(g.br[0], theta), DCFlow(g.br[1], theta)
        fmt.Printf("%3d %9.3f %9.3f %6.3f\n", k+1, s12, s15, s12+s15)
    }
    // Output:
    // bus  line 1-2  line 1-5   sum
    //   2     0.838     0.162  1.000
    //   3     0.747     0.253  1.000
    //   4     0.667     0.333  1.000
    //   5     0.611     0.389  1.000
    //   6     0.629     0.371  1.000
    //   7     0.657     0.343  1.000
    //   8     0.657     0.343  1.000
    //   9     0.652     0.348  1.000
    //  10     0.648     0.352  1.000
    //  11     0.639     0.361  1.000
    //  12     0.631     0.369  1.000
    //  13     0.632     0.368  1.000
    //  14     0.643     0.357  1.000
}
```

The two shares always add up to 1. Bus 1 is the reference, so it supplies every extra megawatt, and the only lines that leave it are 1-2 and 1-5. The model is linear, so 10 MW more at a bus moves 10 times as much. A megawatt at bus 2 goes 84 percent along line 1-2, as you would expect. More surprising is bus 5. Line 1-5 runs straight to it, yet 61 percent of its megawatt goes round by bus 2. Line 1-2 has the reactance 0.059, about a quarter of the 0.223 of line 1-5. From bus 2, three lines lead on towards bus 5: line 2-5 directly, and lines 2-4 and 2-3 by way of bus 4. So the way round by bus 2 is several paths side by side, and together they are easier than the one direct line. The power divides like a current between resistors in parallel, and more of it takes the easier way. Grid operators call such shares *distribution factors*, and keep tables of them to check quickly whether a change will overload a line.

## A ladder of resistors

Some matrices have so many zeros that elimination hardly needs to work. Take a ladder of $N$ rungs, built from equal resistors $R$. Node $i$ joins node $i - 1$ and node $i + 1$ through one resistor each, and the ground through a third. A source of 1 V drives node 1 through the first resistor. The last node $N$ joins only node $N - 1$ and the ground. The current into each node sums to zero. At node $i$ that gives $(v_{i-1} - v_i) + (v_{i+1} - v_i) - v_i = 0$, after multiplying by $R$. With the source $v_0 = 1$, the $N$ equations are
$$ 3v_1 - v_2 = 1, \qquad -v_{i-1} + 3v_i - v_{i+1} = 0, \qquad -v_{N-1} + 2v_N = 0 . $$ {#eq:lin-ladder}
Each row has at most three entries: on the diagonal and next to it. Such a matrix is *tridiagonal*.

In elimination each pivot has only one entry below it. So each step has one multiplier and changes only two numbers: the next diagonal entry and the next right side. No zero is filled in. The diagonal is dominant, since $3 \ge 1 + 1$ and $2 \ge 1$, so no swaps are needed. Write the equations as $a_i v_{i-1} + d_i v_i + c_i v_{i+1} = r_i$. The forward sweep divides each row by its pivot and keeps two numbers per row. Back substitution then takes one multiplication and one subtraction per row. In all it is about $8N$ operations, against $2N^3/3$ for a full matrix [@golub2013]:

```go file=examples/F5/linsolve/linsolve.go region=tridiag
// Tridiag solves lo[i] x[i-1] + di[i] x[i] + up[i] x[i+1] = r[i] for i = 0, ..., n-1 (lo[0] and up[n-1] are not
// used) in about 8n operations. It eliminates without row exchanges, which is safe when each |di[i]| is at least
// |lo[i]| + |up[i]|, as for a ladder of resistors.
func Tridiag(lo, di, up, r []float64) []float64 {
    n := len(di)
    c, d := make([]float64, n), make([]float64, n)
    c[0], d[0] = up[0]/di[0], r[0]/di[0]
    for i := 1; i < n; i++ {
        w := di[i] - lo[i]*c[i-1]
        if i < n-1 {
            c[i] = up[i] / w
        }
        d[i] = (r[i] - lo[i]*d[i-1]) / w
    }
    x := make([]float64, n)
    x[n-1] = d[n-1]
    for i := n - 2; i >= 0; i-- {
        x[i] = d[i] - c[i]*x[i+1]
    }
    return x
}
```

The input resistance of the ladder is the voltage of the source over the current it gives, $R_\mathrm{in} = R/(1 - v_1)$:

```go file=examples/F5/linsolve/linsolve_test.go region=ladder
// ladder solves a ladder of N equal resistors in series, with one equal resistor from each node to the ground,
// driven at 1 V. It returns the input resistance in units of R and the voltage at the last node.
func ladder(n int) (rin, vlast float64) {
    lo, di, up, r := make([]float64, n), make([]float64, n), make([]float64, n), make([]float64, n)
    for i := range di {
        lo[i], di[i], up[i] = -1, 3, -1
    }
    di[n-1] = 2 // the last node has no resistor beyond it
    r[0] = 1    // the source of 1 V pushes current into node 1 through the first resistor
    v := Tridiag(lo, di, up, r)
    return 1 / (1 - v[0]), v[n-1]
}

// The input resistance of the ladder tends to the golden ratio times R.
func Example_ladder() {
    for _, n := range []int{1, 2, 3, 4, 10, 1000000} {
        rin, _ := ladder(n)
        fmt.Printf("N = %7d  R_in/R = %.10f\n", n, rin)
    }
    fmt.Printf("golden ratio      %.10f\n", (1+math.Sqrt(5))/2)
    // Output:
    // N =       1  R_in/R = 2.0000000000
    // N =       2  R_in/R = 1.6666666667
    // N =       3  R_in/R = 1.6250000000
    // N =       4  R_in/R = 1.6190476190
    // N =      10  R_in/R = 1.6180339985
    // N = 1000000  R_in/R = 1.6180339887
    // golden ratio      1.6180339887
}
```

With one rung, $R_\mathrm{in} = 2R$: the first resistor and the rung to the ground are in series. Each rung added at the end brings two resistors in series: the next resistor and its rung to the ground. This pair lies in parallel with the old last rung, and so lowers $R_\mathrm{in}$. The values $2$, $5/3$, $13/8$, $34/21$ are ratios of Fibonacci numbers. They tend to the golden ratio $(1 + \sqrt 5)/2 \approx 1.618$. For an endless ladder this follows in one line. Adding one more rung at the front does not change an endless ladder. So $R_\mathrm{in}$ is $R$ in series with $R$ and $R_\mathrm{in}$ in parallel:
$$ R_\mathrm{in} = R + \frac{R\,R_\mathrm{in}}{R + R_\mathrm{in}} , \qquad\text{so}\qquad R_\mathrm{in}^2 - R\,R_\mathrm{in} - R^2 = 0 . $$ {#eq:lin-ladder-limit}
Its positive root is $R_\mathrm{in} = R(1 + \sqrt 5)/2$. Ten rungs already give it to 8 digits.

A million rungs take 0.02 s on the server of @fig:lin-time. A dense solve of the same system would need $2 \times (10^6)^3/3 \approx 7 \times 10^{17}$ operations, about 20 years at the rate of panel (b). The tridiagonal solver returns in a later chapter, which steps the heat equation on a grid and solves one such system at each step.

::: check chk:lin-lu
1. The factors of a matrix of size $N = 2000$ are known. How many operations does one more right side cost?
2. Which two lines carry the extra megawatt of a load at bus 9, and in what shares?
3. Write @eq:lin-ladder for $N = 2$ and solve it. What is $R_\mathrm{in}$?
:::
