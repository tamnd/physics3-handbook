---
title: Interpolation
---

The central differences of @sec:drv-differences give Bolt's speed at the marks 10, 20, ..., 90 m. The laser put his top speed at 67.9 m, between two marks. To ask where the speed was highest, you need the time at every distance, not only at the marks. A curve through the tabulated points supplies it, and its slope then gives the speed everywhere. Drawing such a curve is called *interpolation*. This section builds two kinds of curve: one polynomial through all the points, and a chain of cubics.

## The polynomial through the points

Let $x_0, x_1, \dots, x_n$ be distinct numbers, the *nodes*, and let $y_0, \dots, y_n$ be any values. There is exactly one polynomial $p$ of degree at most $n$ with $p(x_j) = y_j$ for every $j$. Lagrange wrote it as a sum:

$$ p(x) = \sum_{j=0}^{n} y_j L_j(x), \qquad L_j(x) = \prod_{k \ne j} \frac{x - x_k}{x_j - x_k}. $$ {#eq:drv-lagrange}

Each $L_j$ is a product of $n$ factors, so it is a polynomial of degree $n$. At $x_j$ every factor is 1, and at any other node one factor is 0. So $L_j$ is 1 at its own node and 0 at the others, and $p(x_j) = y_j$.

No other polynomial does the same. Suppose $q$ also has degree at most $n$ and passes through the points. Then $p - q$ has degree at most $n$ and vanishes at $n + 1$ nodes. A polynomial of degree at most $n$ that is not zero has at most $n$ roots. So $p - q$ is zero.

In Go, @eq:drv-lagrange becomes two loops:

```go file=examples/F5/spline/spline.go region=lagrange
// Lagrange returns the value at x of the polynomial of degree n-1 through the
// n points (xs[i], ys[i]). The nodes xs must be distinct.
func Lagrange(xs, ys []float64, x float64) float64 {
    s := 0.0
    for i := range xs {
        l := 1.0 // the basis polynomial of node i, 1 at xs[i] and 0 at the others
        for j := range xs {
            if j != i {
                l *= (x - xs[j]) / (xs[i] - xs[j])
            }
        }
        s += ys[i] * l
    }
    return s
}
```

Each value costs about $n^2$ operations. That is cheap for the few nodes used here.

## The error of interpolation

How far is $p$ from the function $f$ that gave the values $y_j = f(x_j)$? Let $f$ have $n + 1$ continuous derivatives on an interval $I$ that holds the nodes and the point $x$. Then there is a $\xi$ in $I$ with

$$ f(x) - p(x) = \frac{f^{(n+1)}(\xi)}{(n + 1)!} \prod_{j=0}^{n} (x - x_j). $$ {#eq:drv-interp-error}

It looks like the remainder of Taylor's theorem, with the $n + 1$ factors $x - x_j$ in place of $(x - x_0)^{n+1}$.

The proof uses Rolle's theorem: between two zeros of a smooth function lies a zero of its derivative. At a node both sides of @eq:drv-interp-error are 0, so take $x$ away from the nodes. Write $w(s) = \prod_j (s - x_j)$ for the *node product*. Choose the constant $K$ so that the function $g(s) = f(s) - p(s) - K w(s)$ vanishes at $s = x$. Then $g$ vanishes at $n + 2$ points: the $n + 1$ nodes and $x$. By Rolle's theorem, $g'$ has $n + 1$ zeros in $I$, $g''$ has $n$, and $g^{(n+1)}$ has at least one, at some $\xi$. The polynomial $p$ has degree at most $n$, so its derivative of order $n + 1$ is 0. The node product starts with $s^{n+1}$, so its derivative of that order is $(n + 1)!$. Hence $0 = g^{(n+1)}(\xi) = f^{(n+1)}(\xi) - K (n + 1)!$. This gives $K$, and $g(x) = 0$ becomes @eq:drv-interp-error.

The error has two factors. The derivative depends on $f$. The node product depends only on where the nodes are, and that part you can choose.

## Runge's function

In 1901 Carl Runge took the function $f(x) = 1/(1 + 25x^2)$ on $[-1, 1]$ [@trefethen2019, Chapter 13]. It is a smooth bump with no corner. He put polynomials through it at more and more equally spaced nodes, and they got worse. The test below repeats his experiment. It prints the largest error on 2001 points of $[-1, 1]$, for 5 to 21 nodes. In the code, `n` counts the nodes, so the degree is `n - 1`. The other columns are explained below.

```go file=examples/F5/spline/spline_test.go region=rungeexample
func ExampleLagrange() {
    fmt.Println("n   equal     Chebyshev  spline")
    for _, n := range []int{5, 9, 13, 17, 21} {
        xe, xc := Equal(-1, 1, n), Chebyshev(-1, 1, n)
        ye, yc := make([]float64, n), make([]float64, n)
        for i := range n {
            ye[i], yc[i] = runge(xe[i]), runge(xc[i])
        }
        pe := func(x float64) float64 { return Lagrange(xe, ye, x) }
        pc := func(x float64) float64 { return Lagrange(xc, yc, x) }
        fmt.Printf("%2d  %.2e  %.2e  %.2e\n", n, worst(runge, pe), worst(runge, pc), worst(runge, Natural(xe, ye).At))
    }
    // Output:
    // n   equal     Chebyshev  spline
    //  5  4.38e-01  4.02e-01  2.79e-01
    //  9  1.05e+00  1.71e-01  5.61e-02
    // 13  3.66e+00  6.92e-02  6.91e-03
    // 17  1.44e+01  3.26e-02  3.75e-03
    // 21  5.98e+01  1.53e-02  3.18e-03
}
```

With equal spacing the error grows with every row. @fig:drv-runge (a) shows why. With 11 nodes the polynomial matches $f$ well in the middle. Near the ends it swings, up to 1.96 at $x = -0.94$, where $f$ is 0.043.

Both factors of @eq:drv-interp-error play a part. The function has the series $f(x) = \sum_k (-25x^2)^k$ near 0, so its even derivatives there are $f^{(2k)}(0) = (2k)!\,(-25)^k$. Take $n + 1$ even and $\xi = 0$. Then the factorial cancels the $(n + 1)!$ of the error formula, and the factor $5^{n+1}$ remains. The series converges only for $\lvert x \rvert < 1/5$. That limit comes from the complex points $x = \pm \mathrm{i}/5$, where $1 + 25x^2 = 0$.

The node product makes it worse near the ends. For 11 equal nodes, $\lvert w(x) \rvert$ reaches $8.53 \times 10^{-3}$ at $x = \pm 0.943$. That is 87 times its largest value for $\lvert x \rvert \le 0.1$. So the error is largest between the outer nodes.

::: figure fig:drv-runge {fig=f5-04-runge width=1}
Interpolating Runge's function $1/(1 + 25x^2)$ on $[-1, 1]$. (a) The function (black) and the polynomial of degree 10 through 11 equally spaced nodes (hollow dots, dashed curve). The accent dots and curve show the polynomial through 11 Chebyshev nodes. (b) The largest error on $[-1, 1]$ against the number of nodes. Hollow dots: polynomial on equally spaced nodes. Accent dots: polynomial on Chebyshev nodes. Black dots: natural cubic spline on equally spaced nodes.
:::

## Chebyshev nodes

If you may choose the nodes, choose them to make the largest $\lvert w \rvert$ small. On $[-1, 1]$ the best choice for $n + 1$ nodes is

$$ x_k = \cos \frac{(2k + 1)\pi}{2n + 2}, \qquad k = 0, 1, \dots, n. $$ {#eq:drv-chebyshev}

These are the *Chebyshev nodes*. They are the shadows on the axis of $n + 1$ points spread evenly over a half circle, so they crowd towards the ends. For them, $\lvert w(x) \rvert \le 2^{-n}$ on the whole interval. No other choice of nodes gives a smaller maximum. For 11 nodes the bound is $2^{-10} = 9.77 \times 10^{-4}$, nearly nine times below the $8.53 \times 10^{-3}$ of equal spacing. On another interval $[a, b]$, map each node to $(a + b)/2 + (b - a) x_k/2$:

```go file=examples/F5/spline/spline.go region=nodes
// Equal returns n equally spaced nodes from a to b, both ends included.
func Equal(a, b float64, n int) []float64 {
    xs := make([]float64, n)
    for k := range xs {
        xs[k] = a + (b-a)*float64(k)/float64(n-1)
    }
    return xs
}

// Chebyshev returns the n Chebyshev nodes on [a, b] in increasing order. They
// are the projections onto the axis of n equally spaced points on a half
// circle, and they crowd towards the ends.
func Chebyshev(a, b float64, n int) []float64 {
    xs := make([]float64, n)
    for k := range xs {
        c := math.Cos(math.Pi * float64(2*(n-1-k)+1) / float64(2*n))
        xs[k] = (a+b)/2 + (b-a)/2*c
    }
    return xs
}
```

In the table above, the Chebyshev error falls with every row, from 0.40 with 5 nodes to 0.015 with 21. Panel (a) of @fig:drv-runge shows no swing at the ends. The derivatives of $f$ are as large as before, but the node product no longer piles up at the ends. Chebyshev nodes help only when you choose where to sample. A sprinter passes the marks at 10 m intervals, and a data logger reads at equal times. Such data need another tool.

## Cubic splines

Instead of one polynomial of high degree, join many of low degree. A *cubic spline* is a cubic on each interval $[x_i, x_{i+1}]$. Each cubic passes through the values at both ends of its interval. At each inner node, the first and second derivatives of the two cubics agree. So the curve has no corner and no jump in its curvature. The name comes from the thin strips of wood that draughtsmen bent through pegs to draw smooth curves.

Count the conditions. There are $n$ intervals with 4 coefficients each, $4n$ unknowns. The values give $2n$ conditions, and the derivatives give $2(n - 1)$ at the inner nodes. Two conditions are missing. The *natural* spline takes a second derivative of 0 at both ends.

The unknowns are best taken as the second derivatives $m_i$ at the nodes [@press2007, Section 3.3]. On each interval the second derivative of a cubic is linear, so it runs from $m_i$ to $m_{i+1}$. Integrate it twice, and fix the two constants by the values $y_i$ and $y_{i+1}$. With $h_i = x_{i+1} - x_i$, $A = (x_{i+1} - x)/h_i$ and $B = 1 - A$, the cubic on $[x_i, x_{i+1}]$ is

$$ s(x) = A y_i + B y_{i+1} + \left[(A^3 - A) m_i + (B^3 - B) m_{i+1}\right] \frac{h_i^2}{6}. $$ {#eq:drv-spline-piece}

The first derivative must agree at each inner node. Setting the slopes of the two neighbouring pieces equal at $x_i$ gives one equation for each $i = 1, \dots, n - 1$:

$$ h_{i-1} m_{i-1} + 2(h_{i-1} + h_i) m_i + h_i m_{i+1} = 6 \left( \frac{y_{i+1} - y_i}{h_i} - \frac{y_i - y_{i-1}}{h_{i-1}} \right), $$ {#eq:drv-spline-system}

with $m_0 = m_n = 0$. Each equation links only three neighbours, so the matrix is tridiagonal. Its diagonal entry $2(h_{i-1} + h_i)$ is larger than the sum $h_{i-1} + h_i$ of the other two. For such a matrix, elimination without row swaps is stable. Its cost grows only in proportion to $n$:

```go file=examples/F5/spline/spline.go region=natural
// Spline is a natural cubic spline: a cubic on each interval between nodes,
// with continuous first and second derivatives, and a second derivative of 0
// at both ends.
type Spline struct {
    x, y, m []float64 // the nodes, the values and the second derivatives there
}

// Natural builds the natural cubic spline through the points (x[i], y[i]).
// The nodes x must increase, and there must be at least two.
func Natural(x, y []float64) *Spline {
    n := len(x) - 1
    m := make([]float64, n+1)
    // Row i of the system, for i = 1 to n-1, is
    // h[i-1] m[i-1] + 2(h[i-1] + h[i]) m[i] + h[i] m[i+1] = 6(d[i] - d[i-1]),
    // with h[i] = x[i+1] - x[i] and d[i] = (y[i+1] - y[i])/h[i], and m[0] = m[n] = 0.
    // Elimination down the diagonal, then back substitution.
    diag := make([]float64, n+1)
    rhs := make([]float64, n+1)
    for i := 1; i < n; i++ {
        hl, hr := x[i]-x[i-1], x[i+1]-x[i]
        diag[i] = 2 * (hl + hr)
        rhs[i] = 6 * ((y[i+1]-y[i])/hr - (y[i]-y[i-1])/hl)
        if i > 1 {
            w := hl / diag[i-1]
            diag[i] -= w * hl
            rhs[i] -= w * rhs[i-1]
        }
    }
    for i := n - 1; i >= 1; i-- {
        m[i] = (rhs[i] - (x[i+1]-x[i])*m[i+1]) / diag[i]
    }
    return &Spline{x, y, m}
}

// piece returns the index k of the interval [x[k], x[k+1]] that holds t, its
// length h and the weights A = (x[k+1] - t)/h and B = (t - x[k])/h.
func (s *Spline) piece(t float64) (k int, h, a, b float64) {
    k = sort.SearchFloat64s(s.x, t) - 1
    k = max(0, min(k, len(s.x)-2))
    h = s.x[k+1] - s.x[k]
    a = (s.x[k+1] - t) / h
    return k, h, a, 1 - a
}

// At returns the value of the spline at t.
func (s *Spline) At(t float64) float64 {
    k, h, a, b := s.piece(t)
    return a*s.y[k] + b*s.y[k+1] + ((a*a*a-a)*s.m[k]+(b*b*b-b)*s.m[k+1])*h*h/6
}

// Slope returns the first derivative of the spline at t.
func (s *Spline) Slope(t float64) float64 {
    k, h, a, b := s.piece(t)
    return (s.y[k+1]-s.y[k])/h - (3*a*a-1)*h*s.m[k]/6 + (3*b*b-1)*h*s.m[k+1]/6
}
```

How good is a spline? Let $f$ have four continuous derivatives, and let the end conditions hold for $f$ as well. Then the error of the spline falls as $h^4$ and the error of its slope as $h^3$, where $h$ is the largest interval. For the sine on $[0, \pi]$ the natural conditions hold, since $\sin'' = -\sin$ vanishes at both ends. With 11, 21, 41 and 81 nodes the largest value error falls by a factor of about 16 at each halving of $h$. The largest slope error falls by about 8. For the cosine on the same interval the natural conditions are false, since $\cos''$ is $-1$ at 0. There the largest errors sit at the ends and fall only by 4 and 2. A wrong end condition spoils the spline near the ends.

On Runge's function the spline does well; see the last column of the table. Its error is below the Chebyshev error in every row, with equally spaced nodes.

## The sprint by a spline

Now return to the sprinter. Put a natural spline through the eleven points (distance, time) of Bolt's run, including the reaction time at 0 m. Its slope is $\mathrm{d}t/\mathrm{d}x$, the inverse of the speed, and it exists at every distance. The test prints the speed at each mark and searches every 0.1 m for the largest:

```go file=examples/F5/spline/spline_test.go region=sprintexample
func ExampleSpline_Slope() {
    x, t, err := diff.Splits("../../../data/M1/berlin-2009-100m/extract/splits_10m.csv", "Bolt")
    if err != nil {
        fmt.Println(err)
        return
    }
    s := Natural(x, t)
    for xx := 10.0; xx <= 100; xx += 10 {
        fmt.Printf("%.0f m: %.2f m/s\n", xx, 1/s.Slope(xx))
    }
    top, at := 0.0, 0.0
    for k := 0; k <= 1000; k++ { // every 0.1 m
        if v := 1 / s.Slope(float64(k)/10); v > top {
            top, at = v, float64(k)/10
        }
    }
    fmt.Printf("top speed %.2f m/s at %.1f m\n", top, at)
    // Output:
    // 10 m: 7.39 m/s
    // 20 m: 11.59 m/s
    // 30 m: 11.17 m/s
    // 40 m: 11.94 m/s
    // 50 m: 12.12 m/s
    // 60 m: 12.31 m/s
    // 70 m: 12.28 m/s
    // 80 m: 12.21 m/s
    // 90 m: 12.07 m/s
    // 100 m: 11.83 m/s
    // top speed 12.37 m/s at 64.6 m
}
```

The top speed of the spline is 12.37 m/s at 64.6 m. The laser gave 12.34 m/s at 67.9 m. At 50 m the spline gives 12.12 m/s, the same as the central difference to two decimals.

The speeds near the start are wrong. The spline gives 11.59 m/s at 20 m, 10.98 m/s at 25 m and 11.17 m/s at 30 m, as in @fig:drv-spline-speed. Bolt did not slow down at 25 m. The fault lies in the point at 0 m. There Bolt left the blocks from rest, so $\mathrm{d}t/\mathrm{d}x$ was infinite. No cubic can follow that. The spline spreads the misfit over the next intervals, as a wave that changes sign and shrinks from node to node. A spline through the points from 10 m on has no dip. It gives 9.76, 10.51 and 11.48 m/s at 10, 20 and 30 m. From 40 m on the two splines differ by less than 0.1 m/s, and from 60 m on by less than 0.01 m/s.

::: figure fig:drv-spline-speed {fig=f5-04-sprint width=1}
Bolt's speed from a natural cubic spline through his splits in Berlin, 2009. (a) The whole race. The accent curve is the inverse slope of the spline through all eleven points, from 0 m. The dashed black curve uses the points from 10 m on. The dots are the mean speeds over each 10 m, as in @fig:drv-opening. (b) From 40 m to 100 m, the spline through all points. The dotted curves lie one standard uncertainty above and below it. The accent dot is the top of the spline, and the hollow dot is the laser's top speed.
:::

## The uncertainty of a spline slope

Each split time has the standard uncertainty 0.02 s, and the eleven times are independent. The spline depends linearly on its values: the spline through $y + z$ is the spline through $y$ plus the spline through $z$. So its slope at a point $x$ is a weighted sum of the times, $s'(x) = \sum_j w_j t_j$. The weight $w_j$ is the slope at $x$ of the spline through 1 at node $j$ and 0 at the others. For independent times,

$$ u\big(s'(x)\big) = u(t) \sqrt{\sum_j w_j^2}. $$ {#eq:drv-spline-u}

The speed is $v = 1/s'$, so its uncertainty is $u(v) = v^2\,u(s')$, as in @sec:drv-differences. In Go:

```go file=examples/F5/spline/spline.go region=weights
// SlopeWeights returns the weights w for which Slope(t) is the sum of w[i] y[i],
// for every natural spline on the nodes x. A spline is linear in its values, so
// w[i] is the slope at t of the spline through 1 at node i and 0 at the others.
func SlopeWeights(x []float64, t float64) []float64 {
    w := make([]float64, len(x))
    e := make([]float64, len(x))
    for i := range x {
        e[i] = 1
        w[i] = Natural(x, e).Slope(t)
        e[i] = 0
    }
    return w
}
```

```go file=examples/F5/spline/spline_test.go region=weightsexample
func ExampleSlopeWeights() {
    x, t, err := diff.Splits("../../../data/M1/berlin-2009-100m/extract/splits_10m.csv", "Bolt")
    if err != nil {
        fmt.Println(err)
        return
    }
    s := Natural(x, t)
    for _, at := range []float64{50, 64.6} {
        w := SlopeWeights(x, at)
        sum := 0.0
        for _, wi := range w {
            sum += wi * wi
        }
        v := 1 / s.Slope(at)
        fmt.Printf("%.1f m: v = %.2f m/s, u(v) = %.2f m/s\n", at, v, v*v*0.02*math.Sqrt(sum))
    }
    fmt.Printf("weights at 50 m (1/m): %.4f\n", SlopeWeights(x, 50))
    // Output:
    // 50.0 m: v = 12.12 m/s, u(v) = 0.35 m/s
    // 64.6 m: v = 12.37 m/s, u(v) = 0.56 m/s
    // weights at 50 m (1/m): [-0.0002 0.0014 -0.0057 0.0215 -0.0804 0.0000 0.0804 -0.0215 0.0057 -0.0014 0.0002]
}
```

At 50 m the spline speed has the uncertainty 0.35 m/s. The central difference with $h = 10$ m gave the same speed with 0.21 m/s. The weights show why. The central difference gives the times at 40 m and 60 m the weights $\mp 1/20 = \mp 0.05$ per metre. The spline gives them $\mp 0.0804$, and it adds smaller weights of alternating sign further out. The smooth curve costs a larger uncertainty.

Between the marks the uncertainty is larger still. At 64.6 m it is 0.56 m/s, so the top speed of the spline is $12.37 \pm 0.56$ m/s. The laser's 12.34 m/s lies well inside. The place of the top is less certain than its value. From 55 m to 85 m every speed of the spline lies within 0.25 m/s of the top, well inside the uncertainty. So the splits agree with the laser's 67.9 m, but they would also agree with 60 m or 80 m. They cannot place the top speed between two marks.

::: check chk:drv-interpolation
1. Find the polynomial of degree at most 2 through the points $(0, 1)$, $(1, 3)$ and $(2, 7)$.
2. How many Chebyshev nodes on $[-1, 1]$ keep $\lvert w(x) \rvert$ below $10^{-6}$?
3. A natural spline is put through points of $f(x) = x^2$ on $[0, 1]$. Is the spline equal to $x^2$? Why?
:::
