---
title: The secant method and a safe mix
---

Newton's method needs the derivative. Often $f$ comes from a program, a table or a simulation, and $f'$ is not at hand. The secant method replaces the tangent by a line through two points of the curve. A safe mix then puts the speed of the secant inside the bracket of bisection.

## The secant step

Keep the last two guesses, $x_{n-1}$ and $x_n$. The line through $(x_{n-1}, f(x_{n-1}))$ and $(x_n, f(x_n))$ has the slope

$$ s_n = \frac{f(x_n) - f(x_{n-1})}{x_n - x_{n-1}}. $$

Using $s_n$ in place of $f'(x_n)$ in @eq:rts-newton gives the secant step,

$$ x_{n+1} = x_n - f(x_n)\,\frac{x_n - x_{n-1}}{f(x_n) - f(x_{n-1})}. $$ {#eq:rts-secant}

Each step needs one new value of $f$, at $x_{n+1}$; the value at $x_n$ is kept from the step before. In Go:

```go file=examples/F5/roots/roots.go region=secant
// Secant steps to the zero of the line through the last two points, until
// a step is no larger than tol, and gives up after maxSteps.
func Secant(f func(float64) float64, x0, x1, tol float64, maxSteps int) (float64, int, error) {
    f0, f1 := f(x0), f(x1)
    for n := 1; n <= maxSteps; n++ {
        if f1 == f0 {
            return x1, n - 1, ErrFlat
        }
        dx := f1 * (x1 - x0) / (f1 - f0)
        x0, f0 = x1, f1
        x1 -= dx
        f1 = f(x1)
        if math.Abs(dx) <= tol {
            return x1, n, nil
        }
    }
    return x1, maxSteps, ErrNoConvergence
}
```

Try it on Kepler's equation, from the ends $-\pi$ and 0 of the bracket. The errors of the guesses run $0.631$, $-0.477$, $0.211$, $0.0633$, $-0.0108$, $5.08 \times 10^{-4}$, $3.97 \times 10^{-6}$, $-1.46 \times 10^{-9}$, $4.3 \times 10^{-15}$ and then 0. The early guesses fall on both sides of the root. From the sixth on, the number of correct digits grows by a factor of about 1.6 a step.

## The order 1.618

The secant method obeys an error law like @eq:rts-newton-error, with the conditions of that law: $f''$ continuous near the root, $f'(r) \ne 0$ and starts close enough. It comes from the same idea with the line in place of the tangent, and @exr:rts-secant-law derives it step by step. It reads

$$ e_{n+1} \approx C\, e_n e_{n-1}, \qquad C = \frac{f''(r)}{2f'(r)}. $$ {#eq:rts-secant-error}

For Kepler's equation $C = -0.725$. The product $-0.725 \times 3.97 \times 10^{-6} \times 5.08 \times 10^{-4}$ is $-1.46 \times 10^{-9}$, the eighth error of the list.

How fast is that? Suppose the errors settle into $\lvert e_{n+1} \rvert = A\lvert e_n \rvert^p$ for some order $p$ and constant $A$. Then $\lvert e_n \rvert = A\lvert e_{n-1} \rvert^p$ too, so $\lvert e_{n-1} \rvert = (\lvert e_n \rvert/A)^{1/p}$. Put both into @eq:rts-secant-error. The left side is $A\lvert e_n \rvert^p$. The right side is $\lvert C \rvert \lvert e_n \rvert (\lvert e_n \rvert/A)^{1/p}$, a constant times $\lvert e_n \rvert^{1 + 1/p}$. The powers of $\lvert e_n \rvert$ must match for small errors, so $p = 1 + 1/p$. That is $p^2 - p - 1 = 0$, whose positive root is

$$ p = \frac{1 + \sqrt5}{2} = 1.618. $$

The secant method converges with the order of the golden ratio. It is slower per step than Newton's order 2, and much faster than the order 1 of bisection.

## The cost in evaluations

A fair race counts evaluations, not steps. A step of Newton needs $f$ and $f'$. If $f'$ costs as much as $f$, two Newton steps cost four evaluations and raise the error to the power 4. Four secant steps cost four evaluations too, and raise it to the power $1.618^4 = 6.85$. Per evaluation, Newton's order is $\sqrt2 = 1.414$ and the secant's is 1.618. @fig:rts-errors shows the race on Kepler's equation:

```go file=examples/F5/roots/roots_test.go region=secantexample
func ExampleSecant() {
    f, df, _ := kepler2027()
    const tol = 1e-12
    xb, nb, _ := Bisect(f, -math.Pi, 0, tol)
    xn, nn, _ := Newton(f, df, -math.Pi, tol, 50)
    xs, ns, _ := Secant(f, -math.Pi, 0, tol, 50)
    xf, nf, _ := Safe(f, -math.Pi, 0, tol)
    fmt.Printf("bisection %.15f %2d\n", xb, nb)
    fmt.Printf("Newton    %.15f %2d\n", xn, nn)
    fmt.Printf("secant    %.15f %2d\n", xs, ns)
    fmt.Printf("safe      %.15f %2d\n", xf, nf)
    // Output:
    // bisection -0.841141184491239 42
    // Newton    -0.841141184491346  7
    // secant    -0.841141184491346 10
    // safe      -0.841141184491842 10
}
```

To the tolerance $10^{-12}$, bisection needs 42 evaluations after the two ends. Newton needs 7 steps, 14 evaluations of $f$ and $f'$. The secant method needs 10. When the derivative is dearer than $f$, or not known at all, the secant method wins.

::: figure fig:rts-errors {fig=f5-03-errors width=1}
The error against the number of evaluations of $f$ for Kepler's equation for Encke on 1 January 2027, on a logarithmic scale. Bisection on $[-\pi, 0]$ (hollow dots) falls along a straight line, one binary digit an evaluation. Newton from $-\pi$ (filled dots) counts two evaluations a step, for $f$ and $f'$. The secant method from $-\pi$ and 0 (crosses) counts one. Both bend down steeply once they are near the root, and both reach the limit of `float64` long before bisection does.
:::

## When the secant fails

The secant method has the weaknesses of Newton's, and one more: it keeps no bracket. Take $f(x) = x^9 - 10^{-9}$, whose root is 0.1, and start from 0 and 2. The value $f(2) = 512$ dwarfs $f(0) = -10^{-9}$, so the line through the two points meets the axis at $3.9 \times 10^{-12}$. The next line, through 2 and that point, lands at $7.8 \times 10^{-12}$. Both points now give $f = -10^{-9}$ to all digits, since their ninth powers are far below one gap of $10^{-9}$. The line is flat, and `Secant` stops with `ErrFlat` after two steps. Started near 0.1 it would have converged; started on this bracket it fails.

## A safe mix

Bisection is sure and slow; the secant method is fast and unsure. Several authors of the 1960s combined them, among them Theodorus Dekker in 1969, and Richard Brent made the mix safe in 1971 [@brent1971]. The idea is to keep a bracket at all times and to try a fast step first. A fast step is accepted only if it lands inside the bracket and the bracket is shrinking fast enough. Otherwise the method bisects. The function `Safe` is a short version of that idea:

```go file=examples/F5/roots/roots.go region=safe
// Safe keeps a bracket [a, b] of the root, as Bisect does, but tries a secant
// step through the last two points first. It takes the midpoint instead when
// the secant step leaves the bracket or when the last two steps have not
// halved it. A secant step shorter than tol/2 is lengthened to tol/2, so that
// it can land on the far side of the root. Safe returns the last point when
// the bracket is no longer than tol, with the number of evaluations of f
// after the two ends.
func Safe(f func(float64) float64, a, b, tol float64) (float64, int, error) {
    if a > b {
        a, b = b, a
    }
    fa, fb := f(a), f(b)
    switch {
    case fa == 0:
        return a, 0, nil
    case fb == 0:
        return b, 0, nil
    case (fa > 0) == (fb > 0):
        return 0, 0, ErrBracket
    }
    x0, f0, x1, f1 := a, fa, b, fb     // the last two points
    w2, w1 := math.Inf(1), math.Inf(1) // the bracket two steps and one step ago
    for n := 1; n <= 200; n++ {
        w := b - a
        x := a + w/2
        if f1 != f0 {
            d := -f1 * (x1 - x0) / (f1 - f0)
            if math.Abs(d) < tol/2 {
                d = math.Copysign(tol/2, d)
            }
            if s := x1 + d; s > a && s < b && w <= w2/2 {
                x = s
            }
        }
        fx := f(x)
        if fx == 0 {
            return x, n, nil
        }
        if (fx > 0) == (fa > 0) {
            a, fa = x, fx
        } else {
            b = x
        }
        x0, f0, x1, f1 = x1, f1, x, fx
        w2, w1 = w1, w
        if b-a <= tol {
            return x, n, nil
        }
    }
    return x1, 200, ErrNoConvergence
}
```

Two rules make it safe. The first is the test of the bracket. If the last two steps have not halved the bracket, the next step is a bisection. So the bracket at least halves in every three steps. `Safe` therefore needs at most about three times as many steps as bisection, whatever $f$ does, if $f$ is continuous with a sign change. The second rule is the least step of $\mathrm{tol}/2$. Near the root the secant steps creep up from one side, and the far end of the bracket stays where it is. The lengthened step jumps a little past the root, and the bracket closes to the tolerance.

On Kepler's equation every step of `Safe` is a secant step. Its first nine new points are the guesses of the plain secant method, which here never leave the bracket. The tenth is the lengthened step. It lands $5.0 \times 10^{-13}$ past the root, on the other side, and the bracket closes. The returned point is that far from the root, within the tolerance of $10^{-12}$, as promised. On the ninth power, where the plain secant method failed:

```go file=examples/F5/roots/roots_test.go region=ninth
func ExampleSafe() {
    f := func(x float64) float64 { return math.Pow(x, 9) - 1e-9 }
    x, n, err := Secant(f, 0, 2, 1e-12, 200)
    fmt.Printf("secant:    %.15f after %2d steps, %v\n", x, n, err)
    x, n, err = Safe(f, 0, 2, 1e-12)
    fmt.Printf("safe:      %.15f after %2d steps, %v\n", x, n, err)
    x, n, err = Bisect(f, 0, 2, 1e-12)
    fmt.Printf("bisection: %.15f after %2d steps, %v\n", x, n, err)
    // Output:
    // secant:    0.000000000007812 after  2 steps, roots: zero slope
    // safe:      0.099999999999500 after 23 steps, <nil>
    // bisection: 0.099999999999909 after 41 steps, <nil>
}
```

`Safe` creeps along with two secant steps, bisects, and does so again four more times. After the fifth bisection the error is 0.022. Then the secant steps take over, and eight more evaluations, the last of them a lengthened step, bring the error below $10^{-12}$. It needs 23 evaluations, against 41 for bisection.

Brent's method, which many libraries offer, adds one more idea. Through the last three points it fits a parabola with $x$ as a function of $f$. Its next guess is the point where that parabola gives $f = 0$. That is *inverse quadratic interpolation*. Its order is about 1.84 [@brent1973]. The standard library of Go has no root finder, and the hundred lines of `Bisect`, `Newton`, `Secant` and `Safe` cover what this book needs.

Which method should you use? With a bracket and no derivative, use a safe mix such as `Safe` or Brent's method. With a good start and a cheap derivative, Newton's method is the fastest. Kepler's equation is that case. Bisection stays the method to fall back on, and the one whose cost you know before you start.

::: check chk:rts-secant
1. Take one secant step for $f(x) = x^2 - 2$ from $x_0 = 1$ and $x_1 = 2$. What is $x_2$, and how far is it from $\sqrt2$?
2. The errors of a secant run are $10^{-2}$ and $10^{-3}$, with $C = 1$. Estimate the next two errors.
3. Why does `Safe` never step outside its bracket, while `Secant` can?
:::
