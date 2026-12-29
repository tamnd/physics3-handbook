---
title: The carbon atom that rings on its own
---

Silicon for chips is grown from a melt, and a few carbon atoms from the graphite parts of the furnace end up in the crystal. Each one takes the place of a silicon atom. In 1965 Newman and Willis shone infrared light through such crystals and found a sharp absorption line at 607 waves per centimetre [@newman1965]. Pure silicon has no vibration that fast. Its highest one, measured by Raman scattering, is at 520.2 per centimetre [@parker1967]. A vibration above all the vibrations of the crystal cannot travel through it. So the light carbon atom rings on its own, and its neighbours hardly follow. This is a *local mode*.

The physics is in Volume F3. A set of masses joined by springs has modes, and their frequencies are the eigenvalues of a matrix, as in @sec:eig-tower. A model of the crystal near the carbon atom needs many atoms, so the matrix is large. We want only one of its eigenvalues, the largest. This section shows how a program finds it without solving for the rest, and how such a program can stop too soon.

## A chain with one light atom

Take a row of $N = 101$ atoms between two fixed walls, joined by $N + 1$ equal springs $k$. All the atoms have the mass $M$ of silicon, except the one in the middle, which has the mass $\mu M$ of carbon. For carbon-12, $\mu = 12/28.0855 = 0.4273$. The equations of motion are $\mathsf{K}\mathbf{a} = \omega^2\mathsf{M}\mathbf{a}$, as in @eq:eig-generalized. Scaling by $\mathsf{M}^{-1/2}$ on both sides gives the symmetric form @eq:eig-mass-weighted. In units of $k/M$ its matrix is
$$ \mathsf{A} = \mathsf{M}^{-1/2}\,\mathsf{K}\,\mathsf{M}^{-1/2} , \qquad A_{nn} = \frac{2}{m_n} , \qquad A_{n,n\pm1} = \frac{-1}{\sqrt{m_n m_{n\pm1}}} , $$ {#eq:lin-chain}
with $m_n = 1$ for silicon and $m_n = \mu$ for carbon. Its eigenvalues $\lambda$ are the values of $\omega^2$ in units of $k/M$.

Without the carbon atom, every $m_n = 1$, and the modes are known exactly. Put $x_n = \sin(nj\pi/102)$ into row $n$ of $\mathsf{A}\mathbf{x} = \lambda\mathbf{x}$. The identity $\sin(\theta - \phi) + \sin(\theta + \phi) = 2\sin\theta\cos\phi$ turns the row into $\lambda = 2 - 2\cos(j\pi/102)$. The walls hold, because $x_0 = x_{102} = 0$. So the pure chain has
$$ \lambda_j = 2 - 2\cos\frac{j\pi}{102} , \qquad j = 1, \dots, 101 . $$ {#eq:lin-band}
These lie between 0 and 4. For a long chain they fill the band from 0 to 4 densely. We set the top of the band, $\omega = 2\sqrt{k/M}$, to the 520.2 per centimetre of silicon. That fixes $k$.

## The mode above the band

Now put the carbon atom at $n = 0$, and count the atoms on each side from it. Let the chain be so long that the walls are far away. Try a mode whose shifts shrink by a factor $z$ from atom to atom and change sign:
$$ u_n = (-z)^{\lvert n\rvert}\,u_0 , \qquad 0 < z < 1 . $$ {#eq:lin-local-shape}
Here $u_n$ is the shift of atom $n$ itself, and the equation of motion of that atom reads $m_n\lambda u_n = 2u_n - u_{n-1} - u_{n+1}$.

For a silicon atom, with $n \neq 0$, divide that equation by $u_n$. The two neighbours give $-1/z$ and $-z$ times $u_n$, with the minus sign from the change of sign. So
$$ \lambda = 2 + z + \frac{1}{z} = \frac{(1 + z)^2}{z} . $$ {#eq:lin-local-band}
This is larger than 4 for every $z$ between 0 and 1, so the mode lies above the band.

For the carbon atom, both neighbours have $u_{\pm1} = -z u_0$. Its equation becomes $\mu\lambda = 2 + 2z$. Put @eq:lin-local-band into it and divide by $1 + z$. That leaves $\mu(1 + z) = 2z$, so $z = \mu/(2 - \mu)$. Then
$$ \lambda_\mathrm{L} = \frac{(1 + z)^2}{z} = \frac{4}{\mu(2 - \mu)} . $$ {#eq:lin-local}
The mode exists only when $z < 1$, that is, when $\mu < 1$. A heavier atom has no mode above the band.

For carbon-12, $z = 0.2717$ and $\lambda_\mathrm{L} = 5.9526$. Each neighbour moves about a quarter as much as the atom before it. So the vibration stays within two or three atoms of the carbon. The frequency is $520.2\sqrt{\lambda_\mathrm{L}/4} = 635$ per centimetre. The measured line is at 607. A chain of springs is not a crystal, so 5 percent is a fair result. The model also puts the line where it belongs, above the band, and it gets the isotopes in the right order, as we shall see.

## The power method

A matrix of size 101 is small. But the same question comes with $10^6$ atoms in three dimensions, and there one cannot compute every eigenvalue. The *power method* finds the largest one without the others. Start from any vector $\mathbf{x}_0$, multiply by $\mathsf{A}$ again and again, and scale to length 1 after each step.

Why does it work? $\mathsf{A}$ is symmetric, so its eigenvectors $\mathbf{v}_j$ are at right angles, and any start is a sum of them (@eq:eig-spectral). Write $\mathbf{x}_0 = \sum_j c_j\mathbf{v}_j$. Each multiplication multiplies the part along $\mathbf{v}_j$ by $\lambda_j$:
$$ \mathsf{A}^k\mathbf{x}_0 = \lambda_1^k\Big( c_1\mathbf{v}_1 + \sum_{j \geq 2} c_j\Big(\frac{\lambda_j}{\lambda_1}\Big)^k\mathbf{v}_j \Big) . $$ {#eq:lin-power}
Let $\lambda_1$ be the eigenvalue of largest size, and $\lambda_2$ the next. Every ratio in the sum is at most $\lvert\lambda_2/\lambda_1\rvert$ in size. So the other parts shrink like $\lvert\lambda_2/\lambda_1\rvert^k$, and the vector turns toward $\mathbf{v}_1$. The start only needs some of $\mathbf{v}_1$ in it, $c_1 \neq 0$.

The estimate of the eigenvalue is the *Rayleigh quotient* $\rho = \mathbf{x}^\mathsf{T}\mathsf{A}\mathbf{x}/\mathbf{x}^\mathsf{T}\mathbf{x}$. Suppose $\mathbf{x} = \mathbf{v}_1 + \varepsilon\mathbf{v}_2$, with unit eigenvectors. The two are at right angles, so
$$ \rho = \frac{\lambda_1 + \varepsilon^2\lambda_2}{1 + \varepsilon^2} = \lambda_1 - \varepsilon^2(\lambda_1 - \lambda_2) + \dots . $$ {#eq:lin-rayleigh}
The error of $\rho$ goes with $\varepsilon^2$, the square of the error of the vector. So for a symmetric matrix the estimate gains digits twice as fast, by $(\lambda_2/\lambda_1)^2$ a step.

::: example ex:lin-power (The power method by hand)
Three equal masses between two walls, joined by four equal springs, have the matrix below, in units of $k/m$. Volume F3 asks for its eigenvalues in @exr:eig-three-masses. They are $2 - \sqrt{2}$, 2 and $2 + \sqrt{2} = 3.4142$. Find the largest one by the power method from $\mathbf{x}_0 = (1, 0, 0)$.
$$ \mathsf{A} = \begin{pmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{pmatrix} . $$

*Estimate.* The ratio $\lambda_2/\lambda_1$ is $2/3.4142 = 0.586$, and its square is 0.343. So the error of the estimate should shrink about three times a step.

*Steps.* Skip the scaling: it changes no direction, and the quotient does not care about the length. Then $\mathbf{x}_1 = \mathsf{A}\mathbf{x}_0 = (2, -1, 0)$, and $\mathbf{x}_2 = \mathsf{A}\mathbf{x}_1 = (5, -4, 1)$. The quotient of $\mathbf{x}_1$ is $\mathbf{x}_1 \cdot \mathbf{x}_2/\mathbf{x}_1 \cdot \mathbf{x}_1 = (10 + 4)/5 = 2.8$. `Example_threeMasses` goes on:

```go file=examples/F5/linsolve/eigen_test.go region=threemasses
// Three equal masses between two walls, joined by four equal springs: the matrix of -k/m times the second
// difference. The power method from (1, 0, 0), step by step, against the largest eigenvalue 2 + √2.
func Example_threeMasses() {
    a := [][]float64{{2, -1, 0}, {-1, 2, -1}, {0, -1, 2}}
    x := []float64{1, 0, 0}
    for k := 0; k <= 5; k++ {
        y := MatVec(a, x)
        fmt.Printf("x%d = (%4.0f, %4.0f, %4.0f)   Rayleigh quotient %.4f\n", k, x[0], x[1], x[2], dot(x, y)/dot(x, x))
        x = y
    }
    fmt.Printf("2 + sqrt 2 = %.4f\n", 2+math.Sqrt2)
    // Output:
    // x0 = (   1,    0,    0)   Rayleigh quotient 2.0000
    // x1 = (   2,   -1,    0)   Rayleigh quotient 2.8000
    // x2 = (   5,   -4,    1)   Rayleigh quotient 3.1429
    // x3 = (  14,  -14,    6)   Rayleigh quotient 3.3084
    // x4 = (  42,  -48,   26)   Rayleigh quotient 3.3761
    // x5 = ( 132, -164,  100)   Rayleigh quotient 3.4009
    // 2 + sqrt 2 = 3.4142
}
```

*Check.* The errors are $3.4142 - 3.3761 = 0.0381$ at step 4 and $3.4142 - 3.4009 = 0.0133$ at step 5. Their ratio is 0.35, close to the 0.343 we expected. The vector tends to $(1, -\sqrt{2}, 1)$, the fastest mode: the middle mass moves against the outer two.
:::

`Power` stops when two estimates in a row agree to a relative tolerance:

```go file=examples/F5/linsolve/lsqeig.go region=power
// Power applies the symmetric matrix A to x again and again, and scales x to length 1 after each step. Its
// estimate of the eigenvalue of largest size is the Rayleigh quotient xᵀ A x. It stops when two estimates in a
// row agree to tol in relative size, or after max steps, and returns the estimate, x and the number of steps.
func Power(a [][]float64, x []float64, tol float64, max int) (float64, []float64, int) {
    x = unit(x)
    lam := math.Inf(1)
    for k := 1; k <= max; k++ {
        y := MatVec(a, x)
        est := dot(x, y)
        x = unit(y)
        if math.Abs(est-lam) <= tol*math.Abs(est) {
            return est, x, k
        }
        lam = est
    }
    return lam, x, max
}

// InverseIter does the same with (A - shift I)⁻¹, from one LU factoring and one solve per step. It finds the
// eigenvalue of A nearest to the shift, and its vector.
func InverseIter(a [][]float64, shift float64, x []float64, tol float64, max int) (float64, []float64, int, error) {
    s := clone(a)
    for i := range s {
        s[i][i] -= shift
    }
    f, err := Factor(s)
    if err != nil {
        return 0, nil, 0, err
    }
    x = unit(x)
    lam := math.Inf(1)
    for k := 1; k <= max; k++ {
        x = unit(f.Solve(x))
        est := dot(x, MatVec(a, x))
        if math.Abs(est-lam) <= tol*math.Abs(est) {
            return est, x, k, nil
        }
        lam = est
    }
    return lam, x, max, nil
}

func dot(x, y []float64) float64 {
    s := 0.0
    for i := range x {
        s += x[i] * y[i]
    }
    return s
}

func unit(x []float64) []float64 {
    n := math.Sqrt(dot(x, x))
    y := make([]float64, len(x))
    for i := range x {
        y[i] = x[i] / n
    }
    return y
}
```

## The local mode, and a test that lies

`Example_localMode` runs `Power` on the chain with each isotope of carbon, and then on the pure chain:

```go file=examples/F5/linsolve/eigen_test.go region=localmode
// A chain of 101 atoms, all silicon but the one in the middle, which is carbon. The power method finds the highest
// mode, which lies above the band of the pure chain. The top of the band, 4 k/M, is set to 520.2 per cm, the
// highest vibration of pure silicon (Parker, Feldman and Ashkin, 1967). The measured lines are those of Newman
// and Willis (1965).
func Example_localMode() {
    const mSi, top = 28.0855, 520.2
    start := make([]float64, 101)
    for i := range start {
        start[i] = 1 / float64(1+i%7) // any start with some of the highest mode in it
    }
    for _, c := range []struct {
        name    string
        m, meas float64
    }{{"12C", 12.0000, 607}, {"13C", 13.0034, 586}, {"14C", 14.0032, 572}} {
        mu := c.m / mSi
        lam, _, steps := Power(chain(101, mu), start, 1e-14, 10000)
        exact := 4 / (mu * (2 - mu)) // the local mode of an endless chain
        fmt.Printf("%s: lambda = %.12f in %3d steps, endless chain %.12f, %.0f per cm, measured %.0f\n",
            c.name, lam, steps, exact, top*math.Sqrt(lam/4), c.meas)
    }
    lam, _, steps := Power(chain(101, 1), start, 1e-14, 100000)
    fmt.Printf("pure chain: lambda = %.12f in %d steps, exact %.12f\n", lam, steps, 2+2*math.Cos(math.Pi/102))
    // Output:
    // 12C: lambda = 5.952588125316 in  47 steps, endless chain 5.952588125316, 635 per cm, measured 607
    // 13C: lambda = 5.620946934413 in  51 steps, endless chain 5.620946934413, 617 per cm, measured 586
    // 14C: lambda = 5.343380191793 in  57 steps, endless chain 5.343380191793, 601 per cm, measured 572
    // pure chain: lambda = 3.999051439396 in 13839 steps, exact 3.999051439427
}
```

With carbon, the method agrees with @eq:lin-local to all 12 printed digits after 47 steps. The walls 50 atoms away change nothing, since $0.27^{50}$ is far below the rounding. The three isotopes give 635, 617 and 601 per centimetre, against 607, 586 and 572 measured [@newman1965]. The model is about 5 percent high for each. Its ratio for carbon-12 against carbon-13 is $635/617 = 1.029$, and the measured ratio is $607/586 = 1.036$. A carbon atom on springs held fixed would give $\sqrt{13.0034/12} = 1.041$. The real neighbours move a little, so the shift is smaller than that, but not as small as in the chain.

The pure chain is the warning. The method took 13 839 steps, and it stopped with the wrong eleventh digit: $3.999051439396$ instead of $3.999051439427$ from @eq:lin-band. Both effects come from the ratio of the two top eigenvalues. With carbon it is $3.996/5.953 = 0.671$, and the error shrinks by $0.671^2 = 0.45$ a step. In the pure chain it is 0.9993, and the error shrinks by $0.9986$ a step.

Now look at the test. Let the error after step $k$ be $e_k$, with $e_{k+1} = r e_k$ and $r = 0.9986$. The change of the estimate in that step is $e_k - e_{k+1} = (1 - r)e_k$, only 0.14 percent of the error. The test stopped when the change fell below $10^{-14}$ times the estimate, about $4 \times 10^{-14}$. At that moment the error was about $1/(1 - r) = 700$ times larger, $3.0 \times 10^{-11}$. @fig:lin-power (a) shows the two curves. A small change per step means a small error only when the method converges fast.

A safer test asks how well the vector satisfies its equation. For a symmetric matrix and a unit vector $\mathbf{x}$, some eigenvalue lies within $\lVert\mathsf{A}\mathbf{x} - \rho\mathbf{x}\rVert$ of $\rho$ [@golub2013]. That bound does not depend on how fast the steps go.

::: figure fig:lin-power {fig=f5-08-power width=1}
The power method on a chain of 101 atoms. (a) The error of the estimate against the step, both on logarithmic scales. Accent: with one carbon atom in the middle, against @eq:lin-local; the method stops after 47 steps. Black: the pure chain, against @eq:lin-band. The dashed curve is the change of the estimate per step, which the method tests. It reaches the tolerance (dotted) after 13 839 steps, when the error is still $3.0 \times 10^{-11}$. (b) The local mode of carbon-12, from the vector of the power method. It shows the shifts of the 21 atoms around the carbon atom, scaled to 1 at the carbon. They change sign from atom to atom and shrink by $z = 0.2717$, the dashed envelope of @eq:lin-local-shape.
:::

## Inverse iteration

The power method finds only the eigenvalue of largest size. To find the one nearest to a number $s$, apply it to $(\mathsf{A} - s\mathsf{I})^{-1}$ instead. That matrix has the same eigenvectors, with the eigenvalues $1/(\lambda_j - s)$. The largest of these belongs to the $\lambda_j$ nearest to $s$. This is *inverse iteration*.

No inverse is formed. As in @sec:lin-lu, the program factors $\mathsf{A} - s\mathsf{I}$ once, and each step is one forward and one back substitution:

```go file=examples/F5/linsolve/eigen_test.go region=inverse
// Inverse iteration on the chain with carbon: one LU factoring of A - shift I, then one solve per step. A shift
// of 0 finds the lowest mode, a shift of 6 the local mode.
func Example_inverseIter() {
    a := chain(101, 12/28.0855)
    start := make([]float64, 101)
    for i := range start {
        start[i] = 1 / float64(1+i%7)
    }
    for _, shift := range []float64{0, 6} {
        lam, _, steps, err := InverseIter(a, shift, start, 1e-14, 1000)
        if err != nil {
            fmt.Println(err)
            return
        }
        fmt.Printf("shift %g: lambda = %.12f in %d steps\n", shift, lam, steps)
    }
    // Output:
    // shift 0: lambda = 0.000959303089 in 9 steps
    // shift 6: lambda = 5.952588125316 in 7 steps
}
```

The shift 0 finds the slowest mode, $\lambda = 0.000959$, in 9 steps. The shift 6 finds the local mode in 7 steps. Speed now depends on the ratio $\lvert\lambda_1 - s\rvert/\lvert\lambda_2 - s\rvert$, where $\lambda_1$ is the eigenvalue nearest to $s$ and $\lambda_2$ the next. For the shift 6 that is $0.047/2.004 = 0.024$. A good guess of the eigenvalue makes the method fast, and @eq:lin-local gives a close one.

## All the modes: Jacobi's rotations

Sometimes every mode is wanted, for example to add up the heat stored in all the vibrations. Jacobi found a way in 1846 [@jacobi1846]. A rotation in the plane of the axes $p$ and $q$ changes only rows and columns $p$ and $q$ of $\mathsf{A}$. Choose its angle so that the new $A_{pq}$ is zero. The sum of the squares of all the entries stays the same, and the diagonal takes the $2A_{pq}^2$ that leaves the off-diagonal part. A *sweep* does this once for each pair $p < q$. A zero made early is spoiled by later rotations, but the off-diagonal part shrinks with every sweep, and near the end it shrinks quadratically. Volume F3 used this method in its programs. Here is a version that also keeps the eigenvectors:

```go file=examples/F5/linsolve/lsqeig.go region=jacobi
// Jacobi makes the symmetric A diagonal by plane rotations. A sweep visits every entry above the diagonal once and
// turns the plane of its row and column by the angle that sets it to zero. Jacobi stops after the first sweep that
// leaves the entries off the diagonal below tol times the size of A, in the root of the sum of squares. It returns
// the diagonal, the eigenvectors as the columns of v, and the number of sweeps.
func Jacobi(a [][]float64, tol float64) ([]float64, [][]float64, int) {
    n := len(a)
    b, v := clone(a), make([][]float64, n)
    size := 0.0
    for i := range v {
        v[i] = make([]float64, n)
        v[i][i] = 1
        for j := range b[i] {
            size += b[i][j] * b[i][j]
        }
    }
    size = math.Sqrt(size)
    sweeps := 0
    for ; sweeps < 100; sweeps++ {
        off := 0.0
        for p := 0; p < n; p++ {
            for q := p + 1; q < n; q++ {
                off += 2 * b[p][q] * b[p][q]
            }
        }
        if math.Sqrt(off) <= tol*size {
            break
        }
        for p := 0; p < n; p++ {
            for q := p + 1; q < n; q++ {
                if b[p][q] == 0 {
                    continue
                }
                // tan t solves t² + 2θ t - 1 = 0 with θ = (b_qq - b_pp)/(2 b_pq); the smaller root keeps |angle| <= 45°
                th := (b[q][q] - b[p][p]) / (2 * b[p][q])
                t := math.Copysign(1, th) / (math.Abs(th) + math.Sqrt(th*th+1))
                c := 1 / math.Sqrt(t*t+1)
                s := t * c
                for k := 0; k < n; k++ { // columns p and q
                    bp, bq := b[k][p], b[k][q]
                    b[k][p], b[k][q] = c*bp-s*bq, s*bp+c*bq
                }
                for k := 0; k < n; k++ { // rows p and q
                    bp, bq := b[p][k], b[q][k]
                    b[p][k], b[q][k] = c*bp-s*bq, s*bp+c*bq
                }
                b[p][q], b[q][p] = 0, 0
                for k := 0; k < n; k++ {
                    vp, vq := v[k][p], v[k][q]
                    v[k][p], v[k][q] = c*vp-s*vq, s*vp+c*vq
                }
            }
        }
    }
    d := make([]float64, n)
    for i := range d {
        d[i] = b[i][i]
    }
    return d, v, sweeps
}
```

The tangent $t$ of the angle comes from a quadratic. Its smaller root keeps the angle within $45^\circ$, which keeps each rotation small and the method stable. `Example_jacobiChain` checks the result against the exact pure chain, then finds all 101 modes with carbon:

```go file=examples/F5/linsolve/eigen_test.go region=jacobi
// All 101 modes of the chain with carbon, by Jacobi rotations: the sweeps and the check against the
// pure chain, whose eigenvalues 2 - 2 cos(j pi/102) are known exactly.
func Example_jacobiChain() {
    for _, mu := range []float64{1, 12.0 / 28.0855} {
        d, _, sweeps := Jacobi(chain(101, mu), 1e-15)
        sort.Float64s(d)
        if mu == 1 {
            worst := 0.0
            for j := range d {
                worst = math.Max(worst, math.Abs(d[j]-(2-2*math.Cos(float64(j+1)*math.Pi/102))))
            }
            fmt.Printf("pure chain: %d sweeps, largest error of an eigenvalue %.0e\n", sweeps, worst)
        } else {
            fmt.Printf("with carbon: %d sweeps, top two %.6f and %.6f\n", sweeps, d[100], d[99])
        }
    }
    // Output:
    // pure chain: 11 sweeps, largest error of an eigenvalue 1e-13
    // with carbon: 10 sweeps, top two 5.952588 and 3.996207
}
```

All 101 eigenvalues of the pure chain agree with @eq:lin-band to $10^{-13}$, after 11 sweeps. With carbon, the top eigenvalue is the local mode again, 5.952588. The next is 3.996207, which is $\lambda_{100}$ of the pure chain. That is no accident. Mode $j$ of @eq:lin-band has a node at the middle atom when $j$ is even. There the carbon atom does not move, so its mass does not matter. Half the modes of the chain do not feel the carbon atom at all.

The cost is high. A rotation changes two rows, two columns and two columns of $\mathsf{V}$, about $18N$ operations, and a sweep has $N(N - 1)/2$ rotations. So a sweep costs about $9N^3$, and 10 sweeps cost about 140 times one LU factoring. Library programs reduce the matrix to tridiagonal form first and then use the QR algorithm, for about $9N^3$ in all, with the vectors [@golub2013]. Jacobi's method remains the simplest to write and to check. As the pure chain showed, its eigenvalues are right to the rounding.

::: check chk:lin-eigen
1. The two largest eigenvalues of a symmetric matrix are 10 and 9. About how many steps does the power method need to gain one more digit of the eigenvalue?
2. A heavier atom, $\mu > 1$, replaces one in the chain. Why is there no mode above the band?
3. Inverse iteration with the shift 4.5 runs on the chain with carbon. Which mode does it find, and about how fast?
:::
