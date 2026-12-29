---
title: How many digits survive
---

The angles of the grid in @fig:lin-opening came out with about 15 correct digits. A Hilbert matrix of size 13, a matrix with entries $1/(i + j - 1)$, gives an answer with no correct digit at all. Both solves used the same program with partial pivoting. The difference lies in the matrices, and one number measures it. Volume F3 met this number, the condition number $\kappa$, in @sec:mtx-ill-conditioned. It defined it by the stretch factors of the matrix, in @eq:mtx-condition. This section adds two things that a program needs. The first is a $\kappa$ that is cheap to compute. The second is what $\kappa$ says about the rounding inside the solve.

## A residual that hides the error

Recall the nearly parallel lines of @eq:mtx-near-parallel, $x + y = 2$ and $x + 1.01y = 2.01$. They cross at $(1, 1)$. Change the second right side by 0.01, to 2, and they cross at $(2, 0)$. Turn it round: put the wrong answer $(2, 0)$ into the first system. The residual $\mathbf{b} - \mathsf{A}\mathbf{x}$ of @eq:mtx-residual is $(0, 0.01)$, which looks small. Yet the error is 1 in each part, as large as the answer. `Example_nearlyParallel` does the two solves and finds the residual:

```go file=examples/F5/linsolve/linsolve_test.go region=parallel
// The nearly parallel lines x + y = 2, x + 1.01 y = 2.01 of Volume F3: a change of 0.01 in one right side moves the
// crossing by 1, and the residual of the wrong answer is only 0.01.
func Example_nearlyParallel() {
    a := [][]float64{{1, 1}, {1, 1.01}}
    x, _ := Solve(a, []float64{2, 2.01})
    fmt.Printf("b = (2, 2.01): x = %.6f, y = %.6f\n", x[0], x[1])
    w, _ := Solve(a, []float64{2, 2})
    fmt.Printf("b = (2, 2):    x = %.6f, y = %.6f\n", w[0], w[1])
    aw := MatVec(a, w)
    fmt.Printf("residual of the second for the first b: %.6f\n", math.Max(math.Abs(aw[0]-2), math.Abs(aw[1]-2.01)))
    k, _ := Cond(a)
    fmt.Printf("kappa = %.2f\n", k)
    // Output:
    // b = (2, 2.01): x = 1.000000, y = 1.000000
    // b = (2, 2):    x = 2.000000, y = 0.000000
    // residual of the second for the first b: 0.010000
    // kappa = 404.01
}
```

A small residual says that $\mathbf{x}$ solves a system close to the one we posed. It does not say that $\mathbf{x}$ is close to the answer. How far the two can differ depends on the matrix.

## A condition number a program can compute

The stretch factors of @eq:mtx-condition need the singular values, which cost more than the solve. A program measures size with a simpler *norm*. For a vector take the largest part in size, $\lVert\mathbf{x}\rVert_\infty = \max_i \lvert x_i \rvert$. For a matrix take the largest sum of sizes along a row:
$$ \lVert\mathsf{A}\rVert_\infty = \max_i \sum_j \lvert a_{ij} \rvert . $$ {#eq:lin-norm}
This is the most that $\mathsf{A}$ can stretch a vector, measured by $\lVert\cdot\rVert_\infty$. So $\lVert\mathsf{A}\mathbf{x}\rVert_\infty \le \lVert\mathsf{A}\rVert_\infty \lVert\mathbf{x}\rVert_\infty$ for every $\mathbf{x}$.

Now derive the bound. Let $\mathsf{A}\mathbf{x} = \mathbf{b}$, and let the data change by $\delta\mathbf{b}$. The answer changes by $\delta\mathbf{x}$, with $\mathsf{A}(\mathbf{x} + \delta\mathbf{x}) = \mathbf{b} + \delta\mathbf{b}$. Subtract the first equation to get $\mathsf{A}\,\delta\mathbf{x} = \delta\mathbf{b}$, so $\delta\mathbf{x} = \mathsf{A}^{-1}\delta\mathbf{b}$. The stretch property gives $\lVert\delta\mathbf{x}\rVert \le \lVert\mathsf{A}^{-1}\rVert\,\lVert\delta\mathbf{b}\rVert$. It also gives $\lVert\mathbf{b}\rVert \le \lVert\mathsf{A}\rVert\,\lVert\mathbf{x}\rVert$, so $1/\lVert\mathbf{x}\rVert \le \lVert\mathsf{A}\rVert/\lVert\mathbf{b}\rVert$. Multiply the two inequalities:
$$ \frac{\lVert\delta\mathbf{x}\rVert}{\lVert\mathbf{x}\rVert} \le \kappa_\infty \frac{\lVert\delta\mathbf{b}\rVert}{\lVert\mathbf{b}\rVert} , \qquad \kappa_\infty = \lVert\mathsf{A}\rVert_\infty \lVert\mathsf{A}^{-1}\rVert_\infty . $$ {#eq:lin-cond}
The number $\kappa_\infty$ is the **condition number** of $\mathsf{A}$ in this norm. It has the same form as @eq:mtx-condition, with another norm. The two condition numbers differ, but by at most a factor $N$. A rule of thumb that counts digits does not notice the difference.

For the nearly parallel lines, $\lVert\mathsf{A}\rVert_\infty = 1 + 1.01 = 2.01$. The inverse is
$$ \mathsf{A}^{-1} = \frac{1}{0.01}\begin{pmatrix} 1.01 & -1 \\ -1 & 1 \end{pmatrix} , $$
with $\lVert\mathsf{A}^{-1}\rVert_\infty = 201$. So $\kappa_\infty = 404.01$, close to the $\kappa = 402$ of Volume F3. The change $\delta\mathbf{b} = (0, -0.01)$ has the relative size $0.01/2.01$. The bound allows a relative change of $404.01 \times 0.01/2.01 = 2.01$ in the answer. The true change $(1, -1)$ has the relative size 1, half the bound.

`Cond` computes $\kappa_\infty$ from the LU factors. It solves for the inverse one column at a time, which costs about three times as much as the factors. Libraries estimate $\kappa$ with a few extra solves instead, for a few $N^2$ operations [@higham2002]:

```go file=examples/F5/linsolve/linsolve.go region=cond
// NormInf is the largest |x[i]|.
func NormInf(x []float64) float64 {
    s := 0.0
    for _, v := range x {
        s = math.Max(s, math.Abs(v))
    }
    return s
}

// MatNormInf is the largest sum of |a[i][j]| along a row, the norm that goes with NormInf.
func MatNormInf(a [][]float64) float64 {
    s := 0.0
    for _, row := range a {
        r := 0.0
        for _, v := range row {
            r += math.Abs(v)
        }
        s = math.Max(s, r)
    }
    return s
}

// Cond returns the condition number ||A|| ||A⁻¹|| in the norm MatNormInf. It finds the inverse column by column
// from the LU factors, which costs about three times as much as the factors; libraries estimate it more cheaply.
func Cond(a [][]float64) (float64, error) {
    f, err := Factor(a)
    if err != nil {
        return math.Inf(1), err
    }
    n := len(a)
    inv := make([][]float64, n)
    for i := range inv {
        inv[i] = make([]float64, n)
    }
    e := make([]float64, n)
    for j := 0; j < n; j++ {
        e[j] = 1
        col := f.Solve(e)
        e[j] = 0
        for i := 0; i < n; i++ {
            inv[i][j] = col[i]
        }
    }
    return MatNormInf(a) * MatNormInf(inv), nil
}

// Hilbert returns the n×n Hilbert matrix, h[i][j] = 1/(i + j + 1) counting from 0.
func Hilbert(n int) [][]float64 {
    h := make([][]float64, n)
    for i := range h {
        h[i] = make([]float64, n)
        for j := range h[i] {
            h[i][j] = 1 / float64(i+j+1)
        }
    }
    return h
}
```

## What rounding does to a solve

Now the data are exact, and only the rounding of each operation errs. Wilkinson showed in 1961 how to think about this [@wilkinson1961]. Do not ask how wrong the computed $\hat{\mathbf{x}}$ is. Ask which problem it solves exactly. For elimination with partial pivoting, $\hat{\mathbf{x}}$ solves exactly a system $(\mathsf{A} + \mathsf{E})\hat{\mathbf{x}} = \mathbf{b}$. The change $\mathsf{E}$ is tiny: $\lVert\mathsf{E}\rVert/\lVert\mathsf{A}\rVert$ is a modest multiple of $\epsilon_\mathrm{m}$ of @eq:flt-epsilon, times the growth of @sec:lin-elimination [@higham2002]. Such a method is called *backward stable*. Its error comes from a change of the data no larger than the rounding of the data themselves.

A change of $\mathsf{A}$ moves the answer as a change of $\mathbf{b}$ does, by up to $\kappa$ times as much in relative size. So, for the computed answer,
$$ \frac{\lVert\hat{\mathbf{x}} - \mathbf{x}\rVert}{\lVert\mathbf{x}\rVert} \lesssim \kappa\,\epsilon_\mathrm{m} . $$ {#eq:lin-digits}
A float64 carries about 16 digits. Take $\log_{10}$ of @eq:lin-digits: the answer may lose up to $\log_{10}\kappa$ of them. This is an upper estimate, not the loss each time. The bound adds every rounding error with the worst sign, and real errors partly cancel.

The Hilbert matrices test the rule hard. Hilbert met them in 1894, in a problem of fitting polynomials [@hilbert1894]. Their condition number grows about 30 times with each step in size. `Example_hilbert` solves $\mathsf{H}\mathbf{x} = \mathsf{H}\mathbf{1}$, whose exact answer has every part equal to 1. It counts how many digits are lost:

```go file=examples/F5/linsolve/linsolve_test.go region=hilbert
// Solve H x = H 1 for Hilbert matrices: the digits lost against log10 of the condition number.
func Example_hilbert() {
    fmt.Println(" n   log10 kappa   digits lost   residual")
    for n := 2; n <= 13; n++ {
        h := Hilbert(n)
        ones := make([]float64, n)
        for i := range ones {
            ones[i] = 1
        }
        b := MatVec(h, ones)
        x, _ := Solve(h, b)
        err, res := 0.0, 0.0
        hx := MatVec(h, x)
        for i := range x {
            err = math.Max(err, math.Abs(x[i]-1))
            res = math.Max(res, math.Abs(hx[i]-b[i]))
        }
        k, _ := Cond(h)
        lost := 16 + math.Log10(math.Max(err, 1e-16)) // 16 digits minus the digits still right
        fmt.Printf("%2d %10.1f %13.1f %12.0e\n", n, math.Log10(k), lost, res/NormInf(b))
    }
    // Output:
    // n   log10 kappa   digits lost   residual
    //  2        1.4           0.8        0e+00
    //  3        2.9           2.0        1e-16
    //  4        4.5           3.8        5e-17
    //  5        6.0           3.8        2e-16
    //  6        7.5           6.7        0e+00
    //  7        9.0           8.4        9e-17
    //  8       10.5           9.6        2e-16
    //  9       12.0          11.3        2e-16
    // 10       13.5          12.5        8e-17
    // 11       15.1          14.0        1e-16
    // 12       16.6          15.6        3e-16
    // 13       17.7          16.6        3e-16
}
```

@fig:lin-hilbert plots the two columns. The loss stays below $\log_{10}\kappa$ at every size, by 0.6 to 2.2 digits. For $N = 5$ the computed solution happened to be luckier than for $N = 4$. At $N = 12$ the bound passes 16 and the loss reaches 15.6 digits. At $N = 13$ the error is larger than the answer itself. For $N \ge 12$ even the computed $\kappa$ is only rough, since it comes from an inverse that has itself lost all its digits. Through all of this the residual column stays near $10^{-16}$. The program solved a nearby system every time, as Wilkinson's analysis promises. The residual cannot show whether that was good enough.

::: figure fig:lin-hilbert {fig=f5-08-hilbert width=1}
Digits lost in solving $\mathsf{H}\mathbf{x} = \mathsf{H}\mathbf{1}$ in float64, for Hilbert matrices of size $N = 2$ to 13. Squares: the upper estimate $\log_{10}\kappa_\infty$. Dots: the digits lost in fact, 16 plus $\log_{10}$ of the largest error. The dashed line at 16 marks all the digits of a float64. The two triangles at $N = 13$ belong to the reduced matrix of the 14-bus grid. The hollow one is its estimate, $\log_{10} 180 = 2.3$; the filled one is the 0.9 digit it loses in fact.
:::

## What it means for the grid

The reduced matrix of the grid has $\kappa_\infty = 180$, so $\log_{10}\kappa_\infty = 2.3$. The rounding of the solve may cost up to 2.3 of the 16 digits. In fact it costs a little less than 1. The angles of `Example_grid` differ by $7.4 \times 10^{-16}$ in relative size from the exact solution for the same stored numbers, computed with fractions.

The data matter more. The case file prints each reactance to 4 or 5 decimals. So each may be off by up to half a unit in its last decimal. For line 9-10, printed as 0.0845, that is a relative change of $5.9 \times 10^{-4}$. A change of the reactances is a change of $\mathsf{A}$, and the rule of @eq:lin-cond holds for it too, as the section above said. The bound is for the largest angle, not for each flow. So the angles could move by up to $180 \times 5.9 \times 10^{-4} \approx 11$ percent of the largest angle. A flow that moved as much would change by 16 MW on line 1-2, which carries 148 MW. `Example_gridRounding` moves every reactance at random within its rounding, 2000 times, and solves again each time:

```go file=examples/F5/linsolve/grid_test.go region=rounding
// The case file prints each reactance to 4 or 5 decimals. Move each one at random by up to half a unit in its last
// decimal, 2000 times, and record the largest change of any DC flow.
func Example_gridRounding() {
    g, err := readGrid()
    if err != nil {
        fmt.Println(err)
        return
    }
    fh, err := os.Open(caseDir + "branches.csv")
    if err != nil {
        fmt.Println(err)
        return
    }
    rows, err := csv.NewReader(fh).ReadAll()
    fh.Close()
    if err != nil {
        fmt.Println(err)
        return
    }
    half, rel := make([]float64, len(g.br)), 0.0
    for i, r := range rows[1:] {
        s := strings.TrimSpace(r[3]) // x_pu as printed
        half[i] = 0.5 * math.Pow(10, -float64(len(s)-strings.Index(s, ".")-1))
        rel = math.Max(rel, half[i]/g.br[i].X)
    }
    flows := func(br []Branch) []float64 {
        f, err := Factor(reduce(DCMatrix(14, br)))
        if err != nil {
            return nil
        }
        theta := append([]float64{0}, f.Solve(g.p[1:])...)
        out := make([]float64, len(br))
        for i, e := range br {
            out[i] = 100 * DCFlow(e, theta)
        }
        return out
    }
    f0 := flows(g.br)
    rng := rand.New(rand.NewPCG(1, 2))
    br, worst := make([]Branch, len(g.br)), 0.0
    for k := 0; k < 2000; k++ {
        copy(br, g.br)
        for i := range br {
            br[i].X += half[i] * (2*rng.Float64() - 1)
        }
        for i, v := range flows(br) {
            worst = math.Max(worst, math.Abs(v-f0[i]))
        }
    }
    fmt.Printf("largest relative rounding of a reactance: %.1e\n", rel)
    fmt.Printf("bound from kappa = 180: %.0f percent\n", 180*rel*100)
    fmt.Printf("largest change of a flow in 2000 draws: %.3f MW\n", worst)
    // Output:
    // largest relative rounding of a reactance: 5.9e-04
    // bound from kappa = 180: 11 percent
    // largest change of a flow in 2000 draws: 0.004 MW
}
```

No flow moves by more than 0.004 MW. The bound is safe but far too pessimistic here. The DC model itself is off by up to 9 MW, as panel (b) of @fig:lin-opening showed. That is the error worth worrying about, not the digits of the solve.

Now the first singular matrix of the chapter. Before we fixed $\theta_1 = 0$, $\mathsf{B}$ had all 14 buses. Each row summed to zero, because only differences of angle carry power. In exact arithmetic the last pivot would be 0. `Example_gridSingular` factors it in float64:

```go file=examples/F5/linsolve/grid_test.go region=singular
// With all 14 buses the matrix is singular: each row sums to 0, so adding one angle to every bus changes nothing.
// In floating point the last pivot comes out tiny instead of 0.
func Example_gridSingular() {
    g, err := readGrid()
    if err != nil {
        fmt.Println(err)
        return
    }
    b := DCMatrix(14, g.br)
    f, err := Factor(b)
    if err != nil {
        fmt.Println(err)
        return
    }
    swaps := 0
    for i, p := range f.Perm {
        if p != i {
            swaps++
        }
    }
    fmt.Printf("rows moved by pivoting: %d\n", swaps)
    fmt.Printf("first pivot %.2f, last pivot %.1e\n", f.M[0][0], f.M[13][13])
    k, _ := Cond(b)
    fmt.Printf("kappa of the full matrix: %.0e\n", k)
    k, _ = Cond(reduce(b))
    fmt.Printf("kappa with bus 1 fixed:   %.0f\n", k)
    // Output:
    // rows moved by pivoting: 0
    // first pivot 21.38, last pivot 9.8e-15
    // kappa of the full matrix: 1e+17
    // kappa with bus 1 fixed:   180
}
```

The last pivot comes out as $9.8 \times 10^{-15}$, a few times $\epsilon_\mathrm{m}$ times the size of the entries, instead of 0. The program raises no error, since the pivot is not exactly 0. A solve would divide by it and return huge angles that mean nothing. The computed $\kappa$ of $10^{17}$ is the warning: it exceeds $1/\epsilon_\mathrm{m} = 4.5 \times 10^{15}$, so no digit of an answer can be trusted. Some library routines report such a $\kappa$ next to the answer. A careful program checks it, and does not test only for a zero pivot.

## The picture of an ill-conditioned system

Each equation of a $2 \times 2$ system is a line, and the answer is where the lines cross. If each right side is known only to $\pm\delta$, each line becomes a band. The answer can lie anywhere in the patch where the two bands overlap. @fig:lin-lines draws it for two angles between the lines. When the lines cross at a wide angle, the patch is small. When they are nearly parallel, it stretches far along them, in the direction where the answer is least certain.

::: figure fig:lin-lines {fig=f5-08-lines width=1 interactive=lin-condition}
Two lines through $(1, 1)$, each with a band of $\pm 0.15$ for the error of its right side. The answer can lie anywhere in the coloured patch where the bands overlap. (a) The lines cross at 60 degrees: the patch is a small diamond, 0.6 long, and $\kappa_\infty = 2.4$. (b) They cross at 8 degrees: the patch stretches 4.3 along the lines and $\kappa_\infty = 16.2$. In the moving figure a slider turns the second line between 6 and 90 degrees. The readout gives $\kappa_\infty$ and the length of the patch. The slider stops at 6 degrees, where the patch is 5.7 long and still fits in the plot.
:::

::: check chk:lin-condition
1. A matrix has $\kappa_\infty = 10^{9}$. About how many correct digits can you count on in a float64 solve? In a float32 solve, with $\epsilon_\mathrm{m} \approx 10^{-7}$?
2. Find $\kappa_\infty$ of the diagonal matrix with entries 1 and $10^{-6}$. Is the system hard to solve?
3. A solve returns a residual of $10^{-16}$ in relative size. What else must you know before you trust the answer?
:::
