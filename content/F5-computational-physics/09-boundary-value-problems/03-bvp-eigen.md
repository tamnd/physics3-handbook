---
title: Eigenvalues of a differential equation
---

The equation of the pin had a source, the hot base, and the grid turned it into a linear system with one solution. The Schrödinger equation @eq:bvp-schrodinger has no source. Its solutions are zero, except at the levels. On a grid it becomes the eigenvalue problem of a matrix, the problem of @sec:lin-eigen.

## The matrix of minus the second derivative

Begin with the box @eq:bvp-box, written as $-\psi'' = \lambda\psi$ with $\psi(0) = \psi(1) = 0$. Its eigenvalues are $\lambda_k = (k\pi)^2$ and its eigenfunctions $\sin k\pi x$, for $k = 1, 2, 3$ and so on. Put $N$ points inside, $x_j = jh$ with $h = 1/(N + 1)$, so that the walls are the points 0 and $N + 1$, where $\psi = 0$. The second difference at each inner point gives
$$ \frac{-\psi_{j-1} + 2\psi_j - \psi_{j+1}}{h^2} = \lambda\,\psi_j , \qquad 1 \le j \le N . $$ {#eq:bvp-box-grid}
These are $N$ equations for $N$ values: the matrix with $2/h^2$ on its diagonal and $-1/h^2$ next to it, times the vector of the $\psi_j$, equals $\lambda$ times that vector. The matrix is symmetric and tridiagonal. It is the matrix of the chain of masses of @sec:lin-eigen, divided by $h^2$. Volume Q2 builds it by hand for four points.

For the box the eigenvalues of the matrix are known exactly. Try the sampled sine, $\psi_j = \sin(k\pi jh)$. Since $\sin(a - b) + \sin(a + b) = 2\sin a\cos b$, the two neighbours add up to $2\cos(k\pi h)\,\psi_j$, and @eq:bvp-box-grid holds with
$$ \lambda_k^{(h)} = \frac{2 - 2\cos k\pi h}{h^2} = \frac{4}{h^2}\sin^2\frac{k\pi h}{2} , \qquad 1 \le k \le N . $$ {#eq:bvp-box-exact}
The walls hold too: $\sin 0 = 0$, and at $j = N + 1$ the sine is $\sin k\pi = 0$. So the eigenvectors of the grid are the true sines, sampled at the points. Only the eigenvalues are off.

::: example ex:bvp-box (The levels of a box from 10 points)
Find the eigenvalues of the matrix of @eq:bvp-box-grid for $N = 10$, and compare them with $(k\pi)^2$.

*Estimate.* The step is $h = 1/11$. The lowest sine spans the box with ten points, so it should be close. The highest, $k = 10$, changes sign from each point to the next, and cannot be right.

*Solution.* `Example_box` builds the matrix and asks for each eigenvalue in turn, with the function `Eigenvalue` of the next part of this section:

```go file=examples/F5/eigen/eigen_test.go region=box
// The levels of a box on a grid of 10 inner points: the matrix of minus the
// second derivative, with ψ = 0 at both walls, against the levels (kπ)² of
// the box.
func Example_box() {
    n := 10
    h := 1 / float64(n+1)
    d, e := make([]float64, n), make([]float64, n-1)
    for i := range d {
        d[i] = 2 / (h * h)
        if i < n-1 {
            e[i] = -1 / (h * h)
        }
    }
    for k := 0; k < n; k++ {
        lam := Eigenvalue(d, e, k)
        exact := math.Pow(float64(k+1)*math.Pi, 2)
        fmt.Printf("k = %2d: %8.3f, exact %8.3f, ratio %.3f\n", k+1, lam, exact, lam/exact)
    }
    u := Vector(d, e, Eigenvalue(d, e, 0))
    fmt.Printf("ground state: %.4f\n", u[:5])
    // Output:
    // k =  1:    9.803, exact    9.870, ratio 0.993
    // k =  2:   38.417, exact   39.478, ratio 0.973
    // k =  3:   83.524, exact   88.826, ratio 0.940
    // k =  4:  141.470, exact  157.914, ratio 0.896
    // k =  5:  207.560, exact  246.740, ratio 0.841
    // k =  6:  276.440, exact  355.306, ratio 0.778
    // k =  7:  342.530, exact  483.611, ratio 0.708
    // k =  8:  400.476, exact  631.655, ratio 0.634
    // k =  9:  445.583, exact  799.438, ratio 0.557
    // k = 10:  474.197, exact  986.960, ratio 0.480
    // ground state: [0.1201 0.2305 0.3223 0.3879 0.4221]
}
```

*Check.* For $k = 1$, @eq:bvp-box-exact gives $4 \times 121 \times \sin^2(\pi/22) = 9.803$, as printed. The ground state is $\sqrt{2/11}\,\sin(j\pi/11)$, the sampled sine with the length 1: 0.1201 at $j = 1$ and 0.4221 at $j = 5$.
:::

The lowest level is 0.7 percent low, the third 6 percent, and the tenth less than half the true value. The ratio of the two is $[\sin(k\pi h/2)/(k\pi h/2)]^2$, which falls as $kh$ grows. No eigenvalue of the grid exceeds $4/h^2 = 484$, while the true levels grow without end. The wavelength of level $k$ is $2/k$, so it spans $2(N + 1)/k$ steps. Level 10 has 2.2 points per wavelength, and the grid cannot tell its sine from a pattern of $+$ and $-$. Only the levels with many points per wavelength are right. For small $kh$, expand the sine:
$$ \lambda_k^{(h)} - (k\pi)^2 \approx -\frac{(k\pi)^4h^2}{12} . $$ {#eq:bvp-box-error}

`Example_boxError` checks this for the lowest level:

```go file=examples/F5/eigen/eigen_test.go region=boxerror
// The error of the lowest level of the box against the step h, with the
// leading term -π⁴h²/12.
func Example_boxError() {
    for _, n := range []int{10, 20, 40, 80, 160} {
        h := 1 / float64(n+1)
        d, e := make([]float64, n), make([]float64, n-1)
        for i := range d {
            d[i] = 2 / (h * h)
            if i < n-1 {
                e[i] = -1 / (h * h)
            }
        }
        err := Eigenvalue(d, e, 0) - math.Pi*math.Pi
        fmt.Printf("n = %3d, h = %.5f: error %.4e, -pi^4 h^2/12 = %.4e\n", n, h, err, -math.Pow(math.Pi, 4)*h*h/12)
    }
    // Output:
    // n =  10, h = 0.09091: error -6.6904e-02, -pi^4 h^2/12 = -6.7086e-02
    // n =  20, h = 0.04762: error -1.8393e-02, -pi^4 h^2/12 = -1.8407e-02
    // n =  40, h = 0.02439: error -4.8280e-03, -pi^4 h^2/12 = -4.8289e-03
    // n =  80, h = 0.01235: error -1.2372e-03, -pi^4 h^2/12 = -1.2372e-03
    // n = 160, h = 0.00621: error -3.1316e-04, -pi^4 h^2/12 = -3.1316e-04
}
```

::: figure fig:bvp-box {fig=f5-09-box width=1}
The box @eq:bvp-box on a grid. (a) The ten eigenvalues of the matrix for $N = 10$ (dots) against the true levels $(k\pi)^2$ (open circles), for $k$ from 1 to 10. The grid values bend over and stay below the dashed line $4/h^2 = 484$. (b) The error of the lowest level against the step $h$, on logarithmic scales: the grid (accent dots), which follows $\pi^4h^2/12$ (dashed), and shooting with Runge-Kutta (squares), which falls as $h^4$.
:::

The error follows @eq:bvp-box-error to three digits at $N = 40$, and to five at $N = 160$. Halving the step divides it by 4. To get level 5 within 0.1 percent, @eq:bvp-box-error asks for $(5\pi h)^2/12 \le 10^{-3}$, so $h \le 0.0070$ and $N \ge 143$. The grid levels lie below the true ones, while shooting with Runge-Kutta gave levels above, with an error that falls as $h^4$ (@fig:bvp-box). Shooting is more accurate for one level. The grid gives all its levels at once, and its matrix leads to the methods of linear algebra.

## Counting the eigenvalues

The well of @fig:bvp-opening needs a fine grid: 3999 points. The Jacobi method of @sec:lin-eigen costs about $9N^3$ operations a sweep, some $6 \times 10^{11}$ here, minutes for each sweep. A tridiagonal matrix allows something far cheaper: to count its eigenvalues below any number $x$.

Eliminate in $\mathsf{A} - x\mathsf{I}$ without swapping rows. For a symmetric matrix the elimination gives $\mathsf{A} - x\mathsf{I} = \mathsf{L}\mathsf{D}\mathsf{L}^\mathsf{T}$, with $\mathsf{L}$ lower triangular with 1 on its diagonal and $\mathsf{D}$ the diagonal matrix of the pivots. Sylvester's law of inertia says that $\mathsf{A} - x\mathsf{I}$ and $\mathsf{D}$ have the same number of negative eigenvalues. The eigenvalues of $\mathsf{D}$ are the pivots, and those of $\mathsf{A} - x\mathsf{I}$ are $\lambda - x$. So the number of negative pivots is the number of eigenvalues below $x$. For the diagonal $d_i$ and the off-diagonal $e_i$, which joins rows $i$ and $i + 1$, the pivots are
$$ q_1 = d_1 - x , \qquad q_i = d_i - x - \frac{e_{i-1}^2}{q_{i-1}} . $$ {#eq:bvp-pivots}

Take the matrix with 2 on the diagonal and $-1$ beside it, of size 3. Its eigenvalues are $2 - \sqrt 2 = 0.59$, 2 and $2 + \sqrt 2 = 3.41$. At $x = 1.5$ the pivots are 0.5, then $0.5 - 1/0.5 = -1.5$, then $0.5 - 1/(-1.5) = 1.17$. One is negative, and one eigenvalue, 0.59, lies below 1.5.

A count costs about $4N$ operations. To find eigenvalue $k$, counted from 0, bisect: start with a bracket that holds every eigenvalue, count at its middle, and keep the half where the count passes $k$. Gershgorin's rule gives the bracket: every eigenvalue lies within the sum of the off-diagonal sizes of some row from that row's diagonal entry. Each count halves the bracket, so about 60 counts reach the last digit of a float64. If a pivot is exactly zero, `Count` replaces it by a tiny positive number, as if $x$ were a little lower. The method is due to Givens, and Barth, Martin and Wilkinson showed that rounding cannot spoil the count much [@barth1967]:

```go file=examples/F5/eigen/eigen.go region=sturm
// Count returns the number of eigenvalues below x of the symmetric
// tridiagonal matrix with the diagonal d and the off-diagonal e, where e[i]
// joins rows i and i+1. It counts the negative pivots of the elimination of
// the matrix minus x (Sylvester's law of inertia). A zero pivot is moved to a
// tiny positive number, as if x were a little lower.
func Count(d, e []float64, x float64) int {
    n := 0
    q := 1.0
    for i := range d {
        if i == 0 {
            q = d[0] - x
        } else {
            q = d[i] - x - e[i-1]*e[i-1]/q
        }
        if q == 0 {
            q = 1e-300
        }
        if q < 0 {
            n++
        }
    }
    return n
}

// Eigenvalue returns the eigenvalue k, counted upwards from 0, of the
// symmetric tridiagonal matrix (d, e), by bisection on Count between the
// Gershgorin bounds, until the bracket is as short as float64 allows.
func Eigenvalue(d, e []float64, k int) float64 {
    lo, hi := math.Inf(1), math.Inf(-1)
    for i := range d {
        r := 0.0
        if i > 0 {
            r += math.Abs(e[i-1])
        }
        if i < len(d)-1 {
            r += math.Abs(e[i])
        }
        lo, hi = math.Min(lo, d[i]-r), math.Max(hi, d[i]+r)
    }
    for {
        m := lo + (hi-lo)/2
        if m <= lo || m >= hi {
            return m
        }
        if Count(d, e, m) > k {
            hi = m
        } else {
            lo = m
        }
    }
}
```

The count has a picture. Eigenvector $k$, counted from 0, changes sign $k$ times from one point to the next, as the eigenfunction of the box has $k$ zeros inside. This is the count of zeros that Volume F4 uses to number the modes of a hanging chain, in its chapter on Sturm-Liouville problems. A grid has $N$ points, so it can hold at most $N - 1$ changes of sign, and it has exactly $N$ eigenvalues.

The eigenvector comes from inverse iteration, as in @sec:lin-eigen. The shift sits just above the eigenvalue, so $\mathsf{A} - s\mathsf{I}$ is nearly singular, and each solve multiplies the wanted part of the vector billions of times more than the others. Each step is one tridiagonal solve, and three steps are plenty:

```go file=examples/F5/eigen/eigen.go region=vector
// Vector returns the eigenvector of the symmetric tridiagonal matrix (d, e)
// for the eigenvalue lam, scaled to the length 1, by three steps of inverse
// iteration, with the sign that makes its first part positive. The start
// 1 + i/n has a part along every eigenvector, the odd ones of a symmetric
// well too. The shift is moved off lam by a part in 10^10 so that the matrix
// is not exactly singular.
func Vector(d, e []float64, lam float64) []float64 {
    n := len(d)
    s := lam + 1e-10*math.Max(1, math.Abs(lam))
    a, b, c := make([]float64, n), make([]float64, n), make([]float64, n)
    for i := range d {
        b[i] = d[i] - s
        if i > 0 {
            a[i] = e[i-1]
        }
        if i < n-1 {
            c[i] = e[i]
        }
    }
    x := make([]float64, n)
    for i := range x {
        x[i] = 1 + float64(i)/float64(n)
    }
    for it := 0; it < 3; it++ {
        y, err := Tridiag(a, b, c, x)
        if err != nil {
            return nil
        }
        norm := 0.0
        for _, v := range y {
            norm += v * v
        }
        norm = math.Sqrt(norm)
        for i := range y {
            x[i] = y[i] / norm
        }
    }
    for _, v := range x {
        if v != 0 {
            if v < 0 {
                for i := range x {
                    x[i] = -x[i]
                }
            }
            break
        }
    }
    return x
}
```

## The levels of the well

For a potential, the diagonal gains $V(x_i)$, and the whole matrix is multiplied by $c = \hbar^2/2m$, so that the eigenvalues are energies:

```go file=examples/F5/eigen/eigen.go region=schrodinger
// Hamiltonian returns the diagonal and the off-diagonal of the matrix of
// -c times the second derivative of ψ, plus V(x) ψ, on the n points
// x_i = a + i h, for i from 1 to n, with h = (b - a)/(n + 1) and ψ = 0 at a
// and b. With c = ħ²/(2m) the eigenvalues are energies.
func Hamiltonian(v func(float64) float64, c, a, b float64, n int) (d, e []float64, h float64) {
    h = (b - a) / float64(n+1)
    d, e = make([]float64, n), make([]float64, n-1)
    for i := range d {
        d[i] = 2*c/(h*h) + v(a+float64(i+1)*h)
        if i < n-1 {
            e[i] = -c / (h * h)
        }
    }
    return d, e, h
}
```

`Example_tiltedWell` puts the well of @fig:bvp-opening on 3999 points from $-10$ to 10 nm, with $h = 0.005$ nm. For the effective mass $0.18\,m_\mathrm{e}$, $c = 0.212$ eV nm$^2$. Without the field it also solves the matching condition of Chapter 3, written without its poles as in @eq:rts-well-smooth:

```go file=examples/F5/eigen/eigen_test.go region=well
// The levels of an electron in a well of In0.16Ga0.84N 3 nm wide in GaN,
// 0.5 eV deep, with the effective mass 0.18 mₑ, on 3999 points from -10 to
// 10 nm, without a field and in the field of 1.2 MV/cm.
func Example_tiltedWell() {
    c := Hbar * Hbar / (2 * 0.18 * ElectronM) / ElectronV * 1e18 // eV nm²
    v0, w := 0.5, 3.0
    // the matching conditions of the square well, without the poles, for F = 0
    a := w / 2
    z0 := a * math.Sqrt(v0/c)
    eta := func(x float64) float64 { return math.Sqrt(z0*z0 - x*x) }
    even := Levels(func(x float64) float64 { return x*math.Sin(x) - eta(x)*math.Cos(x) }, 1e-9, z0, 0.01, 1e-13)
    odd := Levels(func(x float64) float64 { return x*math.Cos(x) + eta(x)*math.Sin(x) }, 1e-9, z0, 0.01, 1e-13)
    fmt.Printf("z0 = %.4f, matching: %.4f, %.4f eV\n", z0, -v0+c*math.Pow(even[0]/a, 2), -v0+c*math.Pow(odd[0]/a, 2))
    for _, f := range []float64{0, 1.2} { // MV/cm, that is 0.1 V/nm
        v := func(z float64) float64 {
            if math.Abs(z) < w/2 {
                return -v0 + 0.1*f*z
            }
            return 0
        }
        d, e, _ := Hamiltonian(v, c, -10, 10, 3999)
        fmt.Printf("F = %.1f MV/cm: %.4f, %.4f eV; next %.4f eV\n", f, Eigenvalue(d, e, 0), Eigenvalue(d, e, 1),
            Eigenvalue(d, e, 2))
    }
    // Output:
    // z0 = 2.3054, matching: -0.3898, -0.1055 eV
    // F = 0.0 MV/cm: -0.3896, -0.1048 eV; next 0.0251 eV
    // F = 1.2 MV/cm: -0.4063, -0.0954 eV; next 0.0250 eV
}
```

Without the field the grid gives $-0.3896$ and $-0.1048$ eV, and the matching condition $-0.3898$ and $-0.1055$ eV. The grid is 0.2 and 0.7 meV high, more than @eq:bvp-box-error would suggest for $h = 0.005$ nm. The reason is the walls of the well, where $V$ jumps. At a jump the second derivative of the wave function jumps too, the error term of @eq:drv-second is no longer small, and the error falls only as $h$, as Volume Q2 finds for its wells. A later section of this chapter shows how to treat a jump. For the levels of an LED, a model good to a tenth of an electronvolt, the grid is already accurate enough.

In the field the lower level falls to $-0.4063$ eV, 16.8 meV down, and the upper rises to $-0.0954$ eV. The third eigenvalue, 0.0250 eV, lies above the top of the well. It is not a bound state of the electron. It is a standing wave between the walls of the grid at $\pm 10$ nm, which the program put there to end the line. Move those walls, and it moves too, while the two bound levels do not. The bound states die off outside the well over $\sqrt{c/\lvert E \rvert}$, 1.5 nm for the upper level in the field, so walls 8.5 nm from the well hardly touch them.

::: check chk:bvp-eigen
1. A box has a grid of 4 inner points. Use @eq:bvp-box-exact to find its lowest eigenvalue, and compare it with $\pi^2$.
2. Count the negative pivots of the $3 \times 3$ matrix of this section at $x = 2.5$. How many eigenvalues lie below 2.5?
3. Why is the third eigenvalue of the well in the field, 0.0250 eV, not a level of the electron in the LED?
:::
