---
title: Least squares without lost digits
---

In 1990 the FIRAS instrument on the COBE satellite measured the spectrum of the cosmic microwave background. The final spectrum has 43 points, from 2.27 to 21.33 waves per centimetre [@fixsen1996]. Its peak is 383 MJy/sr, and the smallest standard uncertainty is 10 kJy/sr, about $3 \times 10^{-5}$ of the peak. A black body has one free number, its temperature. Fitted to the 43 points, it gives $T = 2.725$ K and $\chi^2 = 45.1$ for 42 degrees of freedom. Section @sec:bbg-firas-lab of Volume A1 does this fit.

Here is another question. Suppose we did not know the law of black bodies. How many terms of a polynomial would we need to describe the spectrum as well? This is a fair test of how much the law says. It is also a numerical trap, and this section shows where it is.

## More equations than unknowns

A polynomial of degree $p$ has $p + 1$ coefficients:
$$ I(\nu) \approx c_0 + c_1 \nu + c_2 \nu^2 + \dots + c_p \nu^p . $$ {#eq:lin-poly}
Each of the 43 points gives one equation for the coefficients. Divide equation $i$ by the uncertainty $\sigma_i$ of its point, as in the weighted fits of @sec:lsq-weighted. Then row $i$ of a matrix $\mathsf{A}$ holds $\nu_i^j/\sigma_i$ for $j = 0, \dots, p$, and the vector $\mathbf{y}$ holds $I_i/\sigma_i$. The 43 equations read $\mathsf{A}\mathbf{c} \approx \mathbf{y}$.

There are more equations than unknowns, so in general no $\mathbf{c}$ satisfies them all. Least squares asks for the $\mathbf{c}$ that makes the length of the residual smallest. With the rows divided by $\sigma_i$, the squared length is the chi-square of the fit:
$$ \chi^2 = \lVert\mathsf{A}\mathbf{c} - \mathbf{y}\rVert^2 = \sum_i \left( \frac{I_i - I(\nu_i)}{\sigma_i} \right)^2 . $$ {#eq:lin-chi2}

Volume F2 found the best straight line in @sec:lsq-least-squares. It set the derivatives of the sum of squares to zero and got the normal equations @eq:lsq-normal. It also saw the fit as an orthogonal projection: the residual is at a right angle to every column of $\mathsf{A}$. The same holds for any number of columns. A right angle to every column means $\mathsf{A}^\mathsf{T}(\mathbf{y} - \mathsf{A}\mathbf{c}) = \mathbf{0}$. Move the known part to the right:
$$ \mathsf{A}^\mathsf{T}\mathsf{A}\,\mathbf{c} = \mathsf{A}^\mathsf{T}\mathbf{y} . $$ {#eq:lin-normal}
These are the *normal equations*. $\mathsf{A}^\mathsf{T}\mathsf{A}$ is a square matrix of size $p + 1$, so the solvers of @sec:lin-elimination apply. `NormalEquations` forms it and calls `Solve`:

```go file=examples/F5/linsolve/lsqeig.go region=normal
// NormalEquations returns the c that makes |A c - y| smallest by solving the normal equations Aᵀ A c = Aᵀ y with
// Solve. It also returns Aᵀ A, whose condition number is about the square of that of A.
func NormalEquations(a [][]float64, y []float64) ([]float64, [][]float64, error) {
    n := len(a[0])
    g, h := make([][]float64, n), make([]float64, n)
    for j := range g {
        g[j] = make([]float64, n)
        for k := range g[j] {
            for i := range a {
                g[j][k] += a[i][j] * a[i][k]
            }
        }
        for i := range a {
            h[j] += a[i][j] * y[i]
        }
    }
    c, err := Solve(g, h)
    return c, g, err
}
```

## The normal equations square the condition number

Volume F3 defined $\kappa$ by the stretch factors of a matrix, in @eq:mtx-condition. Let $\mathsf{A}$ stretch unit vectors by factors between $\sigma_\mathrm{min}$ and $\sigma_\mathrm{max}$. For a unit vector $\mathbf{x}$,
$$ \mathbf{x}^\mathsf{T}\mathsf{A}^\mathsf{T}\mathsf{A}\,\mathbf{x} = \lVert\mathsf{A}\mathbf{x}\rVert^2 . $$ {#eq:lin-square}
So this quadratic form of $\mathsf{A}^\mathsf{T}\mathsf{A}$ runs between $\sigma_\mathrm{min}^2$ and $\sigma_\mathrm{max}^2$. For a symmetric matrix with no negative eigenvalues, these extremes of the form are its smallest and largest stretch factors. Hence
$$ \kappa(\mathsf{A}^\mathsf{T}\mathsf{A}) = \frac{\sigma_\mathrm{max}^2}{\sigma_\mathrm{min}^2} = \kappa(\mathsf{A})^2 . $$ {#eq:lin-kappa-square}
By @eq:lin-digits, a solve of the normal equations may lose up to $2\log_{10}\kappa(\mathsf{A})$ digits. A method that works on $\mathsf{A}$ itself loses only about $\log_{10}\kappa(\mathsf{A})$ when the fit is good. A good fit here means a residual that is small next to $\mathbf{y}$ [@higham2002].

Läuchli gave the smallest example in 1961 [@lauchli1961]. Take two columns that differ only a little:
$$ \mathsf{A} = \begin{pmatrix} 1 & 1 \\ \delta & 0 \\ 0 & \delta \end{pmatrix} , \qquad \mathsf{A}^\mathsf{T}\mathsf{A} = \begin{pmatrix} 1 + \delta^2 & 1 \\ 1 & 1 + \delta^2 \end{pmatrix} . $$ {#eq:lin-lauchli}
For $\delta = 10^{-8}$ the matrix $\mathsf{A}$ is fine, with $\kappa \approx 1.4 \times 10^{8}$. But $\delta^2 = 10^{-16}$ is below half of $\epsilon_\mathrm{m}$. So $1 + \delta^2$ rounds to 1, and the stored $\mathsf{A}^\mathsf{T}\mathsf{A}$ has two equal rows. It is singular, and the information in $\delta$ is gone before the solve begins. `Example_lauchli` shows it:

```go file=examples/F5/linsolve/lsq_test.go region=lauchli
// Läuchli's matrix: two columns that differ by delta = 1e-8. The normal equations hold 1 + delta², which rounds
// to 1 in float64, so A^T A is singular there; QR never forms it.
func Example_lauchli() {
    d := 1e-8
    a := [][]float64{{1, 1}, {d, 0}, {0, d}}
    y := []float64{2, d, d} // the exact fit is c = (1, 1), with zero residual
    fmt.Printf("1 + delta^2 == 1 in float64: %v\n", 1+d*d == 1)
    if _, _, err := NormalEquations(a, y); err != nil {
        fmt.Println("normal equations:", err)
    }
    c, _, _ := QRSolve(a, y)
    fmt.Printf("QR: c = (%.10f, %.10f)\n", c[0], c[1])
    // Output:
    // 1 + delta^2 == 1 in float64: true
    // normal equations: linsolve: zero pivot, the matrix is singular
    // QR: c = (1.0000000000, 1.0000000000)
}
```

## QR: turn the problem, keep the lengths

The cure is to change the problem without changing any length. A reflection in a plane through the origin keeps every length. For a vector $\mathbf{v}$, the reflection in the plane at right angles to it is
$$ \mathsf{H} = \mathsf{I} - \frac{2\,\mathbf{v}\mathbf{v}^\mathsf{T}}{\mathbf{v}^\mathsf{T}\mathbf{v}} . $$ {#eq:lin-householder}
Householder used such reflections in 1958 [@householder1958]. Choose $\mathbf{v}$ as the first column $\mathbf{a}_1$ minus a vector of the same length along the first axis, $\alpha\mathbf{e}_1$ with $\lvert\alpha\rvert = \lVert\mathbf{a}_1\rVert$. Then $\mathsf{H}$ swaps the two, and sends $\mathbf{a}_1$ to $\alpha\mathbf{e}_1$. The first column now has zeros below its first entry. Do the same to the second column from row 2 down, and so on. After $p + 1$ reflections the matrix is upper triangular on top, with zeros below:
$$ \mathsf{Q}^\mathsf{T}\mathsf{A} = \begin{pmatrix} \mathsf{R} \\ \mathsf{0} \end{pmatrix} , \qquad \mathsf{Q}^\mathsf{T}\mathbf{y} = \begin{pmatrix} \mathbf{y}_1 \\ \mathbf{y}_2 \end{pmatrix} . $$ {#eq:lin-qr}
Here $\mathsf{Q}^\mathsf{T}$ is the product of the reflections, and $\mathsf{R}$ is square, of size $p + 1$. The reflections keep lengths, so the residual has the same length after them:
$$ \lVert\mathsf{A}\mathbf{c} - \mathbf{y}\rVert^2 = \lVert\mathsf{R}\mathbf{c} - \mathbf{y}_1\rVert^2 + \lVert\mathbf{y}_2\rVert^2 . $$ {#eq:lin-qr-split}
The second term does not depend on $\mathbf{c}$. The first is zero when $\mathsf{R}\mathbf{c} = \mathbf{y}_1$, a back substitution. So that $\mathbf{c}$ is the least-squares fit, and $\lVert\mathbf{y}_2\rVert^2$ is its chi-square.

Reflections also keep the stretch factors, so $\kappa(\mathsf{R}) = \kappa(\mathsf{A})$. Nothing is squared. Golub showed in 1965 that this way of fitting is stable in floating point [@golub1965]. It costs about $2mn^2 - 2n^3/3$ operations for $m$ rows and $n$ columns, against about $mn^2$ to form $\mathsf{A}^\mathsf{T}\mathsf{A}$. For a tall matrix that is twice the work, a small price. The sign of $\alpha$ is chosen opposite to the first entry of the column, so that the subtraction in $\mathbf{v}$ never cancels:

```go file=examples/F5/linsolve/lsqeig.go region=qr
// QRSolve returns the c that makes |A c - y| smallest, for A with more rows than columns, by Householder
// reflections. Reflection k sends column k, from row k down, to a multiple of the unit vector, and keeps every
// length. After all of them, A has become R, square and upper triangular above rows of zeros, and y has become
// Qᵀ y. QRSolve then solves R c = (Qᵀ y)[:n] backward, and returns R as well.
func QRSolve(a [][]float64, y []float64) ([]float64, [][]float64, error) {
    m, n := len(a), len(a[0])
    r, b := clone(a), append([]float64(nil), y...)
    v := make([]float64, m)
    for k := 0; k < n; k++ {
        s := 0.0
        for i := k; i < m; i++ {
            s += r[i][k] * r[i][k]
        }
        if s == 0 {
            return nil, nil, ErrSingular
        }
        alpha := -math.Copysign(math.Sqrt(s), r[k][k]) // the sign that avoids a cancellation in v[k]
        for i := k; i < m; i++ {
            v[i] = r[i][k]
        }
        v[k] -= alpha
        vv := s - r[k][k]*r[k][k] + v[k]*v[k]
        reflect := func(col func(i int) *float64) { // x -> x - 2 v (v·x)/(v·v), rows k to m-1
            d := 0.0
            for i := k; i < m; i++ {
                d += v[i] * *col(i)
            }
            d *= 2 / vv
            for i := k; i < m; i++ {
                *col(i) -= d * v[i]
            }
        }
        for j := k; j < n; j++ {
            reflect(func(i int) *float64 { return &r[i][j] })
        }
        reflect(func(i int) *float64 { return &b[i] })
    }
    c := make([]float64, n)
    for i := n - 1; i >= 0; i-- {
        s := b[i]
        for j := i + 1; j < n; j++ {
            s -= r[i][j] * c[j]
        }
        c[i] = s / r[i][i]
    }
    return c, r[:n], nil
}
```

## The spectrum, fitted both ways

`Example_firas` fits polynomials of even degree from 6 to 16 to the 43 points. It uses QR and the normal equations. For a reference, it also solves the normal equations exactly, in fractions, from the decimal numbers of the file:

```go file=examples/F5/linsolve/lsq_test.go region=firas
// Polynomial fits of degree p to the FIRAS spectrum, weighted by 1/sigma, in the powers of nu itself and in the
// powers of x = (nu - 11.8)/9.53, which runs from -1 to 1. For each fit: the condition number of R, the
// chi-square by QR, by the normal equations and exactly, from fractions, and the digits of the coefficients
// that QR and the normal equations lose.
func Example_firas() {
    nu, in, sig, raw, err := readFIRAS()
    if err != nil {
        fmt.Println(err)
        return
    }
    x := make([]float64, len(nu))
    mid, half := (nu[0]+nu[len(nu)-1])/2, (nu[len(nu)-1]-nu[0])/2
    for i := range nu {
        x[i] = (nu[i] - mid) / half
    }
    fmt.Printf("%d points, from %.2f to %.2f per cm\n", len(nu), nu[0], nu[len(nu)-1])
    for _, scaled := range []bool{false, true} {
        t := nu
        if scaled {
            t = x
            fmt.Println("powers of x, from -1 to 1")
        } else {
            fmt.Println("powers of nu")
        }
        fmt.Println(" p   kappa(R)    chi2 QR   chi2 normal   chi2 exact   lost QR   lost normal")
        for p := 6; p <= 16; p += 2 {
            a, b := design(t, in, sig, p)
            cq, r, _ := QRSolve(a, b)
            kr, _ := Cond(r)
            cn, _, _ := NormalEquations(a, b)
            ce, ex := exactFit(raw, p, scaled)
            fmt.Printf("%2d %10.1e %10.2f %13.2f %12.2f %9.1f %13.1f\n", p, kr, chi2(a, b, cq), chi2(a, b, cn), ex,
                lost(cq, ce), lost(cn, ce))
        }
    }
    // Output:
    // 43 points, from 2.27 to 21.33 per cm
    // powers of nu
    //  p   kappa(R)    chi2 QR   chi2 normal   chi2 exact   lost QR   lost normal
    //  6    8.3e+08  365222.16     365222.16    365222.16       1.9           7.8
    //  8    9.9e+11     856.98        856.98       856.98       5.3          10.4
    // 10    1.6e+15      56.71         56.71        56.71       6.4          13.3
    // 12    2.6e+18      39.87         44.05        39.87       8.1          15.7
    // 14    4.8e+21      36.99         40.77        36.99      10.2          15.9
    // 16    9.7e+24      36.80         39.80        36.80      12.5          15.8
    // powers of x, from -1 to 1
    //  p   kappa(R)    chi2 QR   chi2 normal   chi2 exact   lost QR   lost normal
    //  6    2.4e+02  365222.16     365222.16    365222.16       1.6           3.9
    //  8    1.4e+03     856.98        856.98       856.98       2.1           5.2
    // 10    7.0e+03      56.71         56.71        56.71       2.7           6.4
    // 12    4.2e+04      39.87         39.87        39.87       3.6           7.9
    // 14    2.5e+05      36.99         36.99        36.99       4.2           9.7
    // 16    1.5e+06      36.80         36.80        36.80       6.1          11.3
}
```

Read the first table, in the powers of $\nu$ itself. Its $\kappa(\mathsf{R})$, which equals $\kappa_\infty(\mathsf{A})$ up to a modest factor, grows about 40 times with each degree. At degree 12 it is $2.6 \times 10^{18}$, past $1/\epsilon_\mathrm{m}$. The last two columns compare the computed coefficients with the exact ones. At degree 6 the normal equations already lose 7.8 of the 16 digits, and QR loses 1.9. From degree 12 on, the normal equations have lost all 16.

The chi-square tells a milder story. Up to degree 10 both methods give the exact chi-square, although the normal equations have lost 13 digits of the coefficients there. The reason is that the chi-square is flat near its lowest point. Let $\mathbf{c}^*$ be the exact fit, so that $\mathsf{R}\mathbf{c}^* = \mathbf{y}_1$. Put $\mathbf{c} = \mathbf{c}^* + \boldsymbol{\delta}$ into @eq:lin-qr-split. The first term becomes $\lVert\mathsf{R}\boldsymbol{\delta}\rVert^2$, which equals $\lVert\mathsf{A}\boldsymbol{\delta}\rVert^2$ because the reflections keep lengths. So an error in the coefficients raises the chi-square only by the square of how far it moves the curve at the points. Wrong coefficients can still draw nearly the right curve.

From degree 12 on, the curve itself goes wrong. The normal equations give a chi-square of 44.05 instead of 39.87. Their curve is not the best one, and it misses the points by more. The gap of 4.2 is larger than 3.84. In @sec:gof-model-choice of Volume F2, a drop of 3.84 for one added coefficient is the evidence that the coefficient is real. So the rounding error of the normal equations is as large as a real effect in the data.

QR gives the exact chi-square at every degree, even at degree 16, where $\kappa(\mathsf{R}) = 10^{25}$. Its coefficients have then lost 12.5 digits, but its curve has not. Wilkinson's idea of @sec:lin-condition explains it: QR solves a nearby problem exactly, and a nearby problem has nearly the same best curve.

@fig:lin-lsq (a) shows the residuals of the two degree-12 fits. Point by point they differ by up to $0.66\sigma$, enough to add 4.2 to the chi-square.

::: figure fig:lin-lsq {fig=f5-08-lsq width=1}
Polynomial fits to the 43 points of the FIRAS spectrum. (a) The residuals, data less curve in units of the uncertainty of each point, of the fits of degree 12 in the powers of $\nu$. Dots: QR, with $\chi^2 = 39.87$, the exact value. Hollow circles: the normal equations, with $\chi^2 = 44.05$. (b) The digits of the coefficients lost against the exact fit, for the degrees 1 to 16 in the powers of $x = (\nu - 11.80)/9.53$, against $\log_{10}\kappa_\infty(\mathsf{R})$. Dots: QR. Hollow circles: the normal equations. The solid line has slope 1 and the dashed line slope 2.
:::

## A better basis

The second table fits the same polynomials, written in the powers of $x = (\nu - 11.80)/9.53$ instead. This $x$ runs from $-1$ to 1 over the data. The curves are the same, since a polynomial in $\nu$ is a polynomial in $x$ of the same degree. So the exact chi-squares agree with the first table. But $\kappa(\mathsf{R})$ at degree 12 drops from $2.6 \times 10^{18}$ to $4.2 \times 10^4$, and now both methods find the best curve.

@fig:lin-lsq (b) shows the digits lost in this basis at every degree from 1 to 16. QR loses about $\log_{10}\kappa$ digits, and the normal equations about twice as many, as @eq:lin-kappa-square predicts. At degree 16, with $\log_{10}\kappa = 6.2$, QR loses 6.1 digits and the normal equations 11.3. The normal equations keep about 5 digits, and here the chi-square shows that this is enough.

In the powers of $\nu$ the losses were smaller than $\log_{10}\kappa$ suggests. At degree 16 QR lost 12.5 digits, where $\log_{10}\kappa = 25.0$. Much of that $\kappa$ comes from the sizes of the columns: the column of $\nu^{16}$ is about $10^{20}$ times longer than the column of 1. Rounding in QR harms each column in proportion to its own length [@higham2002]. So the $\kappa$ that counts is that of $\mathsf{A}$ with its columns scaled to equal length. At degree 16 its logarithm is 12.5, the loss we found.

Why does a shift and a scale help so much? Between 2 and 21, the powers $\nu^{10}$ and $\nu^{11}$ both grow fast and are dominated by the last few points. Their columns point in nearly the same direction, like the nearly parallel lines of @sec:lin-condition. On $[-1, 1]$ the even powers are symmetric and the odd ones change sign, so the columns differ more. The centred form @eq:lsq-b-centred of a line in Volume F2 uses the same trick. A basis of Chebyshev polynomials, met in @sec:drv-interpolation, does better still. Choose the basis first, then let QR protect the digits that are left.

## What the fit says

Degree 12 has 13 coefficients and brings the chi-square to 39.9, for $43 - 13 = 30$ degrees of freedom. Degree 16 brings it to 36.8, for 26. The black body did as well with one number, 45.1 for 42 degrees of freedom. A polynomial can describe the spectrum. Only the law explains it, and with one temperature. The FIRAS team's own fit also used the correlations between the points [@fixsen1996]. Here we left them out, since this section is about the arithmetic.

::: check chk:lin-lsq
1. A matrix $\mathsf{A}$ has $\kappa = 10^{6}$. About how many digits can a solve of the normal equations lose in float64? A QR fit, when the fit is good?
2. Why does the chi-square of a polynomial fit never rise when the degree goes up by one?
3. You fit a cubic to temperatures measured from 1900 to 2020, in powers of the year. What would you do first?
:::
