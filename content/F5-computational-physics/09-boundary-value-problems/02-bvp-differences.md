---
title: Finite differences
---

Shooting builds the solution from one end, one step after another. Finite differences find all of it at once. They replace the differential equation by one linear equation at each point of a grid, and solve the whole system.

## A pin fin

An LED of a few watts sits on a heat sink, a block of aluminium with pins standing on it. Each pin carries heat from its base along its length and gives it to the air through its surface. Let $\theta(x)$ be the temperature of the pin above the air, at the distance $x$ from the base. Take a slice of length $\mathrm{d}x$. Heat flows into it along the pin by conduction, $-kA\,\theta'$ at each face, where $k$ is the conductivity and $A$ the cross-section. The difference between the two faces, $kA\,\theta''\,\mathrm{d}x$, must equal what the surface gives to the air, $\alpha P\,\theta\,\mathrm{d}x$. Here $\alpha$ is the heat transfer coefficient and $P$ the perimeter. For a round pin of diameter $D$, $P/A = 4/D$, and
$$ \theta'' = \mu^2\theta , \qquad \mu^2 = \frac{\alpha P}{kA} = \frac{4\alpha}{kD} . $$ {#eq:bvp-fin}
The base is held at $\theta(0) = \theta_\mathrm{b}$. The tip is small and gives little heat, so take it as insulated: $\theta'(L) = 0$. Then the solution is
$$ \theta(x) = \theta_\mathrm{b}\,\frac{\cosh\mu(L - x)}{\cosh\mu L} . $$ {#eq:bvp-fin-exact}

Take a pin of aluminium alloy, $k = 200$ W/(m K), 5 mm across and 50 mm long, in still air with $\alpha = 10$ W/(m$^2$ K), and its base 40 K above the air. Then $\mu = 6.3246$ per m and $\mu L = 0.3162$. The tip is at 38.080076 K, only 1.9 K cooler than the base. The pin is short compared with $1/\mu = 16$ cm, so nearly all of it works at the temperature of the base.

## Rows of a tridiagonal system

Put the points $x_i = ih$ on the pin, with $h = L/n$ and $i$ from 0 to $n$, and let $\theta_i$ stand for $\theta(x_i)$. At each point replace $\theta''$ by the second difference @eq:drv-second of Chapter 4. Multiplied by $h^2$, the equation at point $i$ reads
$$ \theta_{i-1} - (2 + \mu^2h^2)\,\theta_i + \theta_{i+1} = 0 . $$ {#eq:bvp-fin-row}
At $i = 1$ the neighbour $\theta_0 = \theta_\mathrm{b}$ is known, so it moves to the right side. At the tip the row needs $\theta_{n+1}$, a point beyond the end of the pin. Such a *ghost point* is not a temperature of anything. It only helps to write the condition at the tip. The central difference of the slope at $x_n$ is $(\theta_{n+1} - \theta_{n-1})/2h$, and the insulated tip sets it to zero. So $\theta_{n+1} = \theta_{n-1}$, and the last row becomes $2\theta_{n-1} - (2 + \mu^2h^2)\,\theta_n = 0$. With $q = \mu^2h^2$ and $n = 3$ the system is
$$ \begin{pmatrix} -(2 + q) & 1 & 0 \\ 1 & -(2 + q) & 1 \\ 0 & 2 & -(2 + q) \end{pmatrix} \begin{pmatrix} \theta_1 \\ \theta_2 \\ \theta_3 \end{pmatrix} = \begin{pmatrix} -\theta_\mathrm{b} \\ 0 \\ 0 \end{pmatrix} . $$ {#eq:bvp-fin-matrix}

The matrix is tridiagonal, like the ladder of resistors of @sec:lin-lu, and the same elimination solves it in about $8n$ operations. In each row the diagonal entry is at least the sum of the other two in size, $2 + q \ge 2$, so no rows need to swap. The package of this chapter has its own copy of the solver, which reports a zero pivot instead of dividing by it:

```go file=examples/F5/eigen/eigen.go region=tridiag
// Tridiag solves the tridiagonal system with the sub-diagonal a, the
// diagonal b and the super-diagonal c for the right side d, by elimination
// without row exchanges. Row i reads a[i] x[i-1] + b[i] x[i] + c[i] x[i+1] =
// d[i]; a[0] and c[n-1] are not used. The inputs are left unchanged.
func Tridiag(a, b, c, d []float64) ([]float64, error) {
    n := len(b)
    cp, x := make([]float64, n), make([]float64, n)
    piv := b[0]
    for i := 0; i < n; i++ {
        if i > 0 {
            piv = b[i] - a[i]*cp[i-1]
        }
        if piv == 0 {
            return nil, errors.New("eigen: zero pivot")
        }
        if i < n-1 {
            cp[i] = c[i] / piv
        }
        x[i] = d[i]
        if i > 0 {
            x[i] -= a[i] * x[i-1]
        }
        x[i] /= piv
    }
    for i := n - 2; i >= 0; i-- {
        x[i] -= cp[i] * x[i+1]
    }
    return x, nil
}
```

`Fin` builds the rows @eq:bvp-fin-row with the ghost point and calls the solver:

```go file=examples/F5/eigen/eigen.go region=fin
// Fin solves the equation of a fin, whose second derivative is μ²θ, on
// [0, L], with θ(0) = θb at the base and θ'(L) = 0 at the tip, by central
// differences on n intervals. The tip row uses a ghost point at L + h with
// θ = θ(L - h). It returns θ at the n + 1 points.
func Fin(mu, l, thb float64, n int) ([]float64, error) {
    h := l / float64(n)
    a, b, c, d := make([]float64, n), make([]float64, n), make([]float64, n), make([]float64, n)
    for i := range b { // the unknown i is θ at x = (i+1)h
        a[i], b[i], c[i] = 1, -(2 + mu*mu*h*h), 1
    }
    d[0] = -thb // θ0 = θb moves to the right side
    a[n-1] = 2  // the ghost point doubles the left neighbour of the tip
    th, err := Tridiag(a, b, c, d)
    if err != nil {
        return nil, err
    }
    return append([]float64{thb}, th...), nil
}
```

## The error falls as h squared

`Example_fin` solves the pin with 5 to 80 intervals and compares the tip with @eq:bvp-fin-exact:

```go file=examples/F5/eigen/diff_test.go region=fin
// A pin fin of aluminium alloy on the heat sink of an LED: 5 mm across and
// 50 mm long, k = 200 W/(m K), in still air with α = 10 W/(m² K), its base
// 40 K above the air. The tip is taken as insulated.
func Example_fin() {
    k, alpha, dia, l, thb := 200.0, 10.0, 0.005, 0.05, 40.0
    mu := math.Sqrt(4 * alpha / (k * dia)) // per m
    exact := thb / math.Cosh(mu*l)
    fmt.Printf("mu = %.4f per m, mu L = %.4f, tip %.6f K\n", mu, mu*l, exact)
    prev := 0.0
    for _, n := range []int{5, 10, 20, 40, 80} {
        th, _ := Fin(mu, l, thb, n)
        err := th[n] - exact
        if prev == 0 {
            fmt.Printf("n = %2d: tip %.6f K, error %.3e K\n", n, th[n], err)
        } else {
            fmt.Printf("n = %2d: tip %.6f K, error %.3e K, ratio %.3f\n", n, th[n], err, prev/err)
        }
        prev = err
    }
    // Output:
    // mu = 6.3246 per m, mu L = 0.3162, tip 38.080076 K
    // n =  5: tip 38.080690 K, error 6.140e-04 K
    // n = 10: tip 38.080230 K, error 1.536e-04 K, ratio 3.998
    // n = 20: tip 38.080115 K, error 3.839e-05 K, ratio 4.000
    // n = 40: tip 38.080086 K, error 9.599e-06 K, ratio 4.000
    // n = 80: tip 38.080079 K, error 2.400e-06 K, ratio 4.000
}
```

::: figure fig:bvp-fin {fig=f5-09-fin width=1}
The pin fin of @eq:bvp-fin, 50 mm long with $\mu = 6.3246$ per m and its base 40 K above the air. (a) The temperature along the pin: the exact solution @eq:bvp-fin-exact (accent) and the grid of 5 intervals (dots). The grid lies on the curve within $10^{-3}$ K. (b) The error of the tip against the number of intervals $n$ from 5 to $10^6$, on logarithmic scales. With the ghost point (accent) the error falls as $h^2$, along the dotted line of slope $-2$, to $1.8 \times 10^{-8}$ K at $n = 1000$. Up to $n = 5000$ the points scatter, and beyond that rounding makes the error grow again. With the first-order tip row (dashed) it falls only as $h$.
:::

Each doubling of $n$ divides the error by 4.000. The error is of order $h^2$, as the second difference is. Here is why. Put the exact values $\theta(x_i)$ into @eq:bvp-fin-row. Each row then misses zero by $h^4\theta''''/12$, from the error term of @eq:drv-second. Let $e_i$ be the grid value minus the exact value at $x_i$. The errors $e_i$ then obey the same rows, with that small miss on the right side and its sign turned. Divided by $h^2$, they are the difference form of $e'' = \mu^2 e - (h^2/12)\,\theta''''$: the equation of the same pin with a small source of heat of size $h^2$ spread along it. A pin answers a source of size $h^2$ with a temperature of size $h^2$. So the error of the whole solution is of order $h^2$, and not larger, even though $n$ rows each add their bit.

The argument needs every row to be of second order, the tip row too. `Example_finOneSided` writes the tip condition as $\theta_n = \theta_{n-1}$, the slope by the one-sided difference of first order:

```go file=examples/F5/eigen/diff_test.go region=onesided
// The fin again, with the tip condition written as θ_n = θ_(n-1), a
// difference of the first order, instead of the ghost point.
func Example_finOneSided() {
    mu, l, thb := math.Sqrt(40.0), 0.05, 40.0
    exact := thb / math.Cosh(mu*l)
    for _, n := range []int{10, 20, 40, 80} {
        h := l / float64(n)
        a, b, c, d := make([]float64, n), make([]float64, n), make([]float64, n), make([]float64, n)
        for i := range b {
            a[i], b[i], c[i] = 1, -(2 + mu*mu*h*h), 1
        }
        d[0] = -thb
        a[n-1], b[n-1] = 1, -1 // the last row says θ_n - θ_(n-1) = 0
        th, _ := Tridiag(a, b, c, d)
        fmt.Printf("n = %2d: tip error %.3e K\n", n, th[n-1]-exact)
    }
    // Output:
    // n = 10: tip error 1.853e-01 K
    // n = 20: tip error 9.241e-02 K
    // n = 40: tip error 4.614e-02 K
    // n = 80: tip error 2.305e-02 K
}
```

The error is now 0.185 K for $n = 10$, more than a thousand times that of the ghost point, and it only halves with each doubling of $n$. One poor row spoils the solution everywhere, because its error acts like a source of heat at the tip that does not shrink fast enough.

## Too small a step

How far can the step go down? `Example_finRounding` takes the pin from 10 to a million intervals:

```go file=examples/F5/eigen/diff_test.go region=finround
// The same fin on finer and finer grids: the error of the tip falls as h²
// until rounding takes over.
func Example_finRounding() {
    mu, l, thb := math.Sqrt(40.0), 0.05, 40.0
    exact := thb / math.Cosh(mu*l)
    for _, n := range []int{10, 100, 1000, 10000, 100000, 1000000} {
        th, _ := Fin(mu, l, thb, n)
        h := l / float64(n)
        m2 := mu * mu * h * h
        stored := (2 + m2) - 2 // the part of the diagonal that carries μ²
        fmt.Printf("n = %7d: error %+.1e K, mu^2 h^2 = %.0e stored off by %+.1e\n", n, th[n]-exact, m2,
            (stored-m2)/m2)
    }
    // Output:
    // n =      10: error +1.5e-04 K, mu^2 h^2 = 1e-03 stored off by -1.1e-13
    // n =     100: error +1.5e-06 K, mu^2 h^2 = 1e-05 stored off by +6.6e-12
    // n =    1000: error +1.8e-08 K, mu^2 h^2 = 1e-07 stored off by -1.6e-09
    // n =   10000: error -1.5e-07 K, mu^2 h^2 = 1e-09 stored off by +8.3e-08
    // n =  100000: error -1.0e-07 K, mu^2 h^2 = 1e-11 stored off by +8.3e-08
    // n = 1000000: error +1.5e-03 K, mu^2 h^2 = 1e-13 stored off by -8.0e-04
}
```

The error falls as $h^2$ down to $1.8 \times 10^{-8}$ K at $n = 1000$. Between 1000 and 5000 intervals the error of the formula and the error of rounding are of the same size, and the points of panel (b) of @fig:bvp-fin scatter. Beyond that the error rises, to $1.5 \times 10^{-7}$ K at $n = 10^4$ and $1.5 \times 10^{-3}$ K at $n = 10^6$. The cause is the diagonal $2 + \mu^2h^2$. All the physics of the pin, the loss to the air, sits in the small part $\mu^2h^2$. At $n = 10^6$ it is $10^{-13}$, while the float64 numbers near 2 are $4.4 \times 10^{-16}$ apart. So the sum keeps only about three digits of $\mu^2h^2$. The program prints how far the stored part is off: 0.08 percent too small at $n = 10^6$. That is the same as a pin with $\mu^2$ 0.08 percent smaller. From @eq:bvp-fin-exact, the tip changes with $\mu^2$ by
$$ \frac{\partial\theta(L)}{\partial\ln\mu^2} = -\frac{\theta(L)\,\mu L\tanh\mu L}{2} = -1.843\ \text{K} , $$ {#eq:bvp-fin-sensitivity}
so the tip comes out $1.843 \times 8.0 \times 10^{-4} = 1.5 \times 10^{-3}$ K too warm, which is the error printed. At $n = 10^4$ the stored part is $8.3 \times 10^{-8}$ too large, which predicts $-1.5 \times 10^{-7}$ K, again as printed. At $n = 10^5$ the rounding of the elimination adds to it.

This is the balance of @sec:drv-best-step once more: a smaller step cuts the error of the formula, but leaves the numbers that carry the answer fewer digits. The cure is not to take $h$ so small. A thousand intervals give the tip to $2 \times 10^{-8}$ K, far beyond anything a thermometer can check. On a processor that fuses a multiplication and an addition into one rounding, the last digits of the errors below $10^{-6}$ K may differ, but the pattern does not.

::: check chk:bvp-differences
1. Write the rows of the pin for $n = 2$, with the ghost point, and solve them for $\theta_1$ and $\theta_2$ in terms of $\theta_\mathrm{b}$ and $q = \mu^2h^2$.
2. With 40 intervals the error of the tip is $9.6 \times 10^{-6}$ K. Predict it for 160 intervals.
3. The ghost point lies outside the pin. Why does it not appear among the unknowns of @eq:bvp-fin-matrix?
:::
