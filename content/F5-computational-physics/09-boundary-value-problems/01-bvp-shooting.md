---
title: Shooting
---

Chapter 6 solved problems that give everything at the start: the position and the velocity of a comet at one time, and the equation of motion steps it forward. Many problems give one condition at each end instead. A cable hangs between two towers, and its height is fixed at both. A wave function vanishes at both walls of a box. Such a problem is a *boundary-value problem*. The first way to solve it uses only the tools of Chapters 3 and 6: guess the missing start, step to the far end, and correct the guess.

## Aim and correct

A cable of weight $w$ per metre hangs between two towers at the same height, a distance $L$ apart. Let $y(x)$ be its height. No force pulls the cable sideways, so the horizontal part $T_\mathrm{H}$ of its tension is the same everywhere. The vertical part is $T_\mathrm{H}\,y'$, since the tension points along the cable. A short piece from $x$ to $x + \mathrm{d}x$ has the length $\mathrm{d}s = \sqrt{1 + y'^2}\,\mathrm{d}x$ and the weight $w\,\mathrm{d}s$. The vertical pulls at its two ends must carry that weight: $T_\mathrm{H}\,y'(x + \mathrm{d}x) - T_\mathrm{H}\,y'(x) = w\,\mathrm{d}s$. Divide by $\mathrm{d}x$:
$$ y'' = k\sqrt{1 + y'^2} , \qquad k = \frac{w}{T_\mathrm{H}} , \qquad y(0) = y(L) = 0 . $$ {#eq:bvp-cable}
The equation is not linear, because of the square root. Its solution is the catenary,
$$ y = \frac{\cosh k(x - L/2) - \cosh(kL/2)}{k} , $$ {#eq:bvp-catenary}
as you can check by taking two derivatives and using $\cosh^2 - \sinh^2 = 1$. We will use the formula only to check the program.

Take $L = 300$ m and $k = 1/1500$ per m, for a line of 15 N per metre pulled with 22.5 kN. The value $y(0) = 0$ is given, but the slope $s = y'(0)$ is not. Guess it, and step @eq:bvp-cable from 0 to $L$ with the Runge-Kutta method of @sec:ode-runge-kutta. The height at the far end is a function of the guess. Call it the miss, $m(s) = y(L)$. The right slope is a zero of the miss:
$$ m(s) = 0 . $$ {#eq:bvp-miss}
That is a root problem in one unknown, the problem of Chapter 3. The gunner who adjusts the aim of a cannon until the shell lands on the target does the same, and the method is called *shooting*. `Shoot` steps an equation of second order, written as the pair $y$ and $y'$:

```go file=examples/F5/eigen/eigen.go region=shoot
// Rhs gives the second derivative of y as a function of x, y and y'.
type Rhs func(x, y, yp float64) float64

// Shoot starts at x = a with y = ya and the slope y' = s, and integrates
// the equation whose second derivative f gives to x = b, in n steps of RK4.
// It returns y and y' at b.
func Shoot(f Rhs, a, b, ya, s float64, n int) (yb, ypb float64) {
    h := (b - a) / float64(n)
    x, y, p := a, ya, s
    for i := 0; i < n; i++ {
        k1y, k1p := p, f(x, y, p)
        k2y, k2p := p+h/2*k1p, f(x+h/2, y+h/2*k1y, p+h/2*k1p)
        k3y, k3p := p+h/2*k2p, f(x+h/2, y+h/2*k2y, p+h/2*k2p)
        k4y, k4p := p+h*k3p, f(x+h, y+h*k3y, p+h*k3p)
        y += h / 6 * (k1y + 2*k2y + 2*k3y + k4y)
        p += h / 6 * (k1p + 2*k2p + 2*k3p + k4p)
        x = a + float64(i+1)*h
    }
    return y, p
}
```

Each evaluation of the miss is a whole shot of $n$ Runge-Kutta steps, so a root finder that needs few evaluations pays. The secant method of @sec:rts-secant needs no derivative of the miss, which is good, since we have no formula for it. `Secant` is @eq:rts-secant with a stop on the length of the step:

```go file=examples/F5/eigen/eigen.go region=secant
// Secant finds a zero of g from the two first guesses s0 and s1. It stops
// when a step is shorter than tol, and returns the zero and the number of
// steps.
func Secant(g func(float64) float64, s0, s1, tol float64, maxit int) (float64, int, error) {
    g0, g1 := g(s0), g(s1)
    for k := 1; k <= maxit; k++ {
        if g1 == g0 {
            return s1, k, errors.New("eigen: the secant is flat")
        }
        s0, s1, g0 = s1, s1-g1*(s1-s0)/(g1-g0), g1
        g1 = g(s1)
        if math.Abs(s1-s0) < tol {
            return s1, k, nil
        }
    }
    return s1, maxit, errors.New("eigen: no convergence")
}
```

`Example_cable` shoots twice to see the miss on both sides, and then lets the secant method find the slope:

```go file=examples/F5/eigen/shoot_test.go region=cable
// The sag of a cable between two towers 300 m apart at the same height,
// with k = 1/1500 per metre. The unknown is the slope at the left tower.
func Example_cable() {
    // y'' = k √(1 + y'²), y(0) = y(L) = 0
    k, l := 1.0/1500, 300.0
    f := func(x, y, yp float64) float64 { return k * math.Sqrt(1+yp*yp) }
    miss := func(s float64) float64 {
        yb, _ := Shoot(f, 0, l, 0, s, 100)
        return yb
    }
    fmt.Printf("miss at s = 0: %.3f m, at s = -0.2: %.3f m\n", miss(0), miss(-0.2))
    s, n, _ := Secant(miss, 0, -0.2, 1e-12, 50)
    fmt.Printf("s = %.12f after %d steps, exact %.12f\n", s, n, -math.Sinh(k*l/2))
    ym, _ := Shoot(f, 0, l/2, 0, s, 50)
    fmt.Printf("sag %.4f m, exact %.4f m, parabola %.4f m\n", -ym, (math.Cosh(k*l/2)-1)/k, k*l*l/8)
    // Output:
    // miss at s = 0: 30.100 m, at s = -0.2: -29.705 m
    // s = -0.100166750020 after 5 steps, exact -0.100166750020
    // sag 7.5063 m, exact 7.5063 m, parabola 7.5000 m
}
```

::: figure fig:bvp-cable {fig=f5-09-cable width=1}
Shooting the cable of @eq:bvp-cable between towers 300 m apart, with $k = 1/1500$ per m. (a) The height against the distance for the starting slopes $s = 0$ (dotted), $s = -0.2$ (dashed) and the final slope $s = -0.100167$ (accent). The first two miss the far tower by 30.1 m above and 29.7 m below. (b) The miss $m(s)$ against $s$, with the two first shots as dots. The miss is nearly a straight line of slope 300 m, and the secant through the two dots (dashed) lies almost on it. It crosses zero at $s = -0.10066$, next to the root.
:::

Level at the start, the cable rises to 30.100 m at the far tower. Aimed down at $-0.2$, it ends 29.705 m too low. The secant method then needs five steps for twelve digits, and the slope agrees with the catenary, $-\sinh(kL/2)$, to all of them. The sag in the middle is 7.5063 m, as @eq:bvp-catenary gives.

Why so fast? @fig:bvp-cable (b) shows that the miss is nearly a straight line. A weightless cable would be straight, $y = sx$, with the miss $sL$, exactly linear in $s$, and the secant method would hit in one step. The weight bends the line only a little, so the first secant step lands within 15 cm, and the next steps only polish the digits. The same reason explains the parabola. The slope is at most $\sinh(kL/2) = 0.1002$, so $\sqrt{1 + y'^2}$ differs from 1 by at most 0.5 percent. With 1 in its place, @eq:bvp-cable gives the parabola with the sag $kL^2/8 = 7.5000$ m, only 6 mm short.

## Shooting on the energy

Now a box. In units where the box runs from 0 to 1, the Schrödinger equation @eq:bvp-schrodinger with $V = 0$ reads
$$ \psi'' = -\varepsilon\,\psi , \qquad \psi(0) = \psi(1) = 0 , $$ {#eq:bvp-box}
with $\varepsilon = 2mEL^2/\hbar^2$ for a box of width $L$. Here the unknown is not the slope. The equation is linear in $\psi$, so doubling the slope at the start only doubles the whole shot. Take $\psi'(0) = 1$, and shoot on the energy instead: the miss is $\psi(1)$ as a function of $\varepsilon$. The levels are its zeros, $\varepsilon = (k\pi)^2$.

A problem whose solution exists only for special values of a number is an *eigenvalue problem*. The energy plays the part of the eigenvalue. To find all levels in a range, `Levels` steps the energy along, watches the miss for a change of sign, and halves each bracket it finds, as bisection did in Chapter 3:

```go file=examples/F5/eigen/eigen.go region=levels
// Levels scans e from lo to hi in steps of de for changes of sign of the
// miss g(e), and halves each bracket it finds until it is shorter than tol.
// It returns the zeros in increasing order.
func Levels(g func(float64) float64, lo, hi, de, tol float64) []float64 {
    var out []float64
    e0, g0 := lo, g(lo)
    for e0 < hi {
        e1 := math.Min(e0+de, hi)
        g1 := g(e1)
        if g0*g1 < 0 {
            a, b, ga := e0, e1, g0
            for b-a > tol {
                m := a + (b-a)/2
                gm := g(m)
                if ga*gm <= 0 {
                    b = m
                } else {
                    a, ga = m, gm
                }
            }
            out = append(out, a+(b-a)/2)
        }
        e0, g0 = e1, g1
    }
    return out
}
```

`Example_boxShoot` prints two misses, the levels up to 100, and the error of the lowest level for three numbers of steps:

```go file=examples/F5/eigen/shoot_test.go region=boxshoot
// The levels of a box, shot from the left wall with the slope 1; the
// unknown is the energy ε.
func Example_boxShoot() {
    // ψ'' = -εψ on [0, 1], ψ(0) = ψ(1) = 0
    end := func(n int) func(float64) float64 {
        return func(eps float64) float64 {
            f := func(x, y, yp float64) float64 { return -eps * y }
            yb, _ := Shoot(f, 0, 1, 0, 1, n)
            return yb
        }
    }
    for _, eps := range []float64{9, 10} {
        fmt.Printf("eps = %2.0f: psi(1) = %+.6f\n", eps, end(100)(eps))
    }
    fmt.Printf("levels up to 100: %.6f\n", Levels(end(100), 1, 100, 1, 1e-12))
    for _, n := range []int{10, 20, 40} {
        e1, _, _ := Secant(end(n), 9, 10, 1e-13, 50)
        fmt.Printf("%2d steps: eps1 - pi^2 = %.2e\n", n, e1-math.Pi*math.Pi)
    }
    // Output:
    // eps =  9: psi(1) = +0.047040
    // eps = 10: psi(1) = -0.006541
    // levels up to 100: [9.869605 39.478428 88.826556]
    // 10 steps: eps1 - pi^2 = 1.55e-03
    // 20 steps: eps1 - pi^2 = 9.93e-05
    // 40 steps: eps1 - pi^2 = 6.25e-06
}
```

The shot at $\varepsilon = 9$ ends above the axis and the shot at 10 below it, so the lowest level lies between. `Levels` finds $\pi^2$, $4\pi^2$ and $9\pi^2$ to six decimals. The error of the lowest level falls from $1.55 \times 10^{-3}$ with 10 steps to $9.93 \times 10^{-5}$ with 20 and $6.25 \times 10^{-6}$ with 40. Each halving of the step divides it by about 16, the order four of Runge-Kutta. Volume F4, in its chapter on Sturm-Liouville problems, finds the modes of a hanging chain the same way, by bisection and by the count of zeros of each shot.

## Into the forbidden region

The harmonic well is harder. In units of the length $\sqrt{\hbar/m\omega}$ its Schrödinger equation is
$$ \psi'' = (x^2 - \varepsilon)\,\psi , $$ {#eq:bvp-harmonic}
with $\varepsilon = 2E/\hbar\omega$. The levels $E = (n + 1/2)\hbar\omega$ are $\varepsilon = 1, 3, 5$ and so on. Where $x^2 > \varepsilon$, the electron is in a forbidden region, and $\psi''$ has the sign of $\psi$. The curve bends away from the axis. Far out it has two kinds of solution, one that dies off like $e^{-x^2/2}$ and one that grows like $e^{x^2/2}$. A bound state must die off on both sides.

Start the shot at $x = -6$, deep in the forbidden region, with $\psi = 0$ and the tiny slope $10^{-6}$. Stepping to the right, toward the well, the solution that grows to the right is the one that dies off to the left. So the start picks the right tail by itself. Inside the well the shot oscillates. Past the turning point on the right, the growing solution returns, and any trace of it swamps everything. At $x = 6$ it is larger than the dying one by a factor of about $e^{36}$. Only the exact energy has no trace of it.

```go file=examples/F5/eigen/shoot_test.go region=harmonic
// The harmonic well in its own units, shot from x = -6 with ψ = 0 and a
// tiny slope, to x = 6 in 1200 steps.
func Example_harmonicShoot() {
    // ψ'' = (x² - ε)ψ
    end := func(eps float64) float64 {
        f := func(x, y, yp float64) float64 { return (x*x - eps) * y }
        yb, _ := Shoot(f, -6, 6, 0, 1e-6, 1200)
        return yb
    }
    for _, eps := range []float64{0.9, 1, 1.1} {
        fmt.Printf("eps = %.1f: psi(6) = %+.1e\n", eps, end(eps))
    }
    fmt.Printf("levels up to 8: %.9f\n", Levels(end, 0.1, 8, 0.05, 1e-13))
    // Output:
    // eps = 0.9: psi(6) = +6.9e+06
    // eps = 1.0: psi(6) = +5.7e-03
    // eps = 1.1: psi(6) = -4.3e+06
    // levels up to 8: [1.000000000 3.000000002 5.000000007 7.000000018]
}
```

::: figure fig:bvp-shoot {fig=f5-09-shoot width=1 interactive=bvp-shoot}
Shooting on the energy of the harmonic well @eq:bvp-harmonic, from $x = -6$ with $\psi = 0$ and the slope $10^{-6}$, in 1200 Runge-Kutta steps. (a) The shots for $\varepsilon = 0.9$ (dashed), $1.0$ (accent) and $1.1$ (dotted). At $x = 0$ they have reached 6.4, 5.6 and 4.8. Beyond $x = 2$ the first turns up and the third turns down, and both leave the plot. The shot at the level falls back to zero. (b) The size of the miss, $\log_{10}\lvert\psi(6)\rvert$, against $\varepsilon$ from 0.5 to 7.5, solid where $\psi(6) > 0$ and dashed where it is negative. Halfway between the levels the miss falls from $4 \times 10^6$ at $\varepsilon = 2$ to $3 \times 10^3$ at $\varepsilon = 6$. It dips at $\varepsilon = 1, 3, 5, 7$, where its sign changes.
:::

At $\varepsilon = 0.9$ the shot ends at $+6.9 \times 10^6$, and at 1.1 at $-4.3 \times 10^6$. That looks like a failure, but it is a strong signal. The sign of the miss flips at each level, so each level sits in a bracket, and `Levels` finds 1.000000000, 3.000000002, 5.000000007 and 7.000000018. The shot at $\varepsilon = 1$ ends at $5.7 \times 10^{-3}$, after a peak of 5.6 at $x = 0$. Shooting does not fail because the solution grows. It would fail if the miss grew so large that the two misses of a bracket could not be stored, near $10^{308}$, or if one shot started on the growing solution. @fig:bvp-shoot lets you move the energy and watch the shot swing from one side to the other.

The small errors of the levels grow with $\varepsilon$. @exr:bvp-harmonic-steps asks you to find where they come from.

::: check chk:bvp-shooting
1. The cable of @fig:bvp-cable is replaced by one twice as heavy, with the same horizontal pull. Estimate its sag from the parabola.
2. Why may the box of @eq:bvp-box start with the slope $\psi'(0) = 1$, while the cable may not start with any slope it likes?
3. A shot for the harmonic well at $\varepsilon = 4$: does $\psi(6)$ end large and positive or large and negative, and how many times does the shot cross the axis?
:::
