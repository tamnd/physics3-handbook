---
title: Newton's method
---

Bisection uses only the signs of $f$. It throws away how large $f$ is and how fast it changes. Newton's method uses both. Near a point where $f$ is small and steep, the root must be close, and the slope says how close.

## The tangent

Let $x_n$ be the current guess. Near $x_n$ the function is close to its tangent line,

$$ f(x) \approx f(x_n) + f'(x_n)(x - x_n). $$

The tangent line is zero where $f(x_n) + f'(x_n)(x - x_n) = 0$. Solving for $x$ gives the next guess,

$$ x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}. $$ {#eq:rts-newton}

This step needs $f'(x_n) \ne 0$. In a picture, you draw the tangent at the point $(x_n, f(x_n))$ of the curve and slide down it to the axis (@fig:rts-newton). If $f$ were a straight line, one step would land on the root. A curved $f$ bends away from its tangent, so the step lands near the root, and the next tangent corrects it.

Take $f(x) = x^2 - 2$, whose positive root is $\sqrt2$. Here $f'(x) = 2x$, and @eq:rts-newton becomes $x_{n+1} = x_n - (x_n^2 - 2)/(2x_n)$. That simplifies to $x_{n+1} = (x_n + 2/x_n)/2$, the mean of $x_n$ and $2/x_n$. This rule for square roots was known in Babylon. Starting from 1:

```go file=examples/F5/roots/roots_test.go region=newtonsqrt
func ExampleNewton_sqrt2() {
    x := 1.0
    for n := 1; n <= 5; n++ {
        x -= (x*x - 2) / (2 * x)
        fmt.Printf("%d %.16f %9.2e\n", n, x, x-math.Sqrt2)
    }
    // Output:
    // 1 1.5000000000000000  8.58e-02
    // 2 1.4166666666666667  2.45e-03
    // 3 1.4142156862745099  2.12e-06
    // 4 1.4142135623746899  1.59e-12
    // 5 1.4142135623730951  0.00e+00
}
```

Look at the last column. The errors run $10^{-1}$, $10^{-3}$, $10^{-6}$, $10^{-12}$ and then 0 in `float64`. The number of correct digits doubles at each step. Bisection would have needed about 50 steps for the same accuracy.

## Quadratic convergence

The doubling has a reason. Write $e_n = x_n - r$ for the error of the guess. Assume that $f''$ is continuous near the root. Taylor's theorem with the remainder, applied about $x_n$ and evaluated at $r$, gives

$$ 0 = f(r) = f(x_n) + f'(x_n)(r - x_n) + \tfrac12 f''(\xi_n)(r - x_n)^2, $$

for some $\xi_n$ between $x_n$ and $r$. Divide by $f'(x_n)$. By @eq:rts-newton, $f(x_n)/f'(x_n)$ equals $x_n - x_{n+1}$. So the first two terms become $x_n - x_{n+1} + r - x_n = -(x_{n+1} - r) = -e_{n+1}$. The last term is $\frac{f''(\xi_n)}{2f'(x_n)} e_n^2$. Moving $e_{n+1}$ to the left side gives

$$ e_{n+1} = \frac{f''(\xi_n)}{2f'(x_n)}\, e_n^2. $$ {#eq:rts-newton-error}

As $x_n$ approaches $r$, so does $\xi_n$, and the factor tends to $C = f''(r)/(2f'(r))$. Each error is then about $C$ times the square of the one before. A method with $\lvert e_{n+1} \rvert \approx C\lvert e_n \rvert^2$ converges *quadratically*. If $\lvert C e_n \rvert$ is near $10^{-k}$, then $\lvert C e_{n+1} \rvert$ is near $10^{-2k}$, so the digits double.

The rule needs its conditions. Let $f''$ be continuous on an interval $I$ around $r$, and let $f'$ have no zero in $I$. Let $K$ be the largest value of $\lvert f'' \rvert$ on $I$, divided by twice the smallest value of $\lvert f' \rvert$ there. If the start lies in $I$ with $K\lvert e_0 \rvert < 1$, and $I$ reaches at least $\lvert e_0 \rvert$ on both sides of $r$, then every guess stays in $I$. In that case

$$ \lvert e_n \rvert \le \frac{(K\lvert e_0 \rvert)^{2^n}}{K}. $$

So Newton's method converges quadratically when it starts close enough. The theorem does not say how close is close enough without $K$. For $\sqrt2$, $C = 2/(2 \times 2\sqrt2) = 0.354$. The test shows $e_4 = 1.59 \times 10^{-12}$, and indeed $0.354 \times (2.12 \times 10^{-6})^2 = 1.59 \times 10^{-12}$.

## Kepler's equation

For @eq:rts-kepler-f the derivative is $f'(E) = 1 - e\cos E$, and @eq:rts-newton becomes

$$ E_{n+1} = E_n - \frac{E_n - e\sin E_n - M}{1 - e\cos E_n}. $$

Start at $E_0 = -\pi$, the end of the bracket of @sec:rts-bisection:

```go file=examples/F5/roots/roots_test.go region=newtonkepler
func ExampleNewton_kepler() {
    f, df, _ := kepler2027()
    root, _, _ := Newton(f, df, -math.Pi, 0, 60)
    x := -math.Pi
    for n := 1; n <= 7; n++ {
        x -= f(x) / df(x)
        fmt.Printf("%d %.15f %10.3e\n", n, x, x-root)
    }
    // Output:
    // 1 -1.554296100111250 -7.132e-01
    // 2 -1.049636883766394 -2.085e-01
    // 3 -0.867555227366230 -2.641e-02
    // 4 -0.841635886720785 -4.947e-04
    // 5 -0.841141361903324 -1.774e-07
    // 6 -0.841141184491369 -2.276e-14
    // 7 -0.841141184491346  2.220e-16
}
```

The first three steps are far from the root, and the errors shrink by factors of 3 to 8. From step 4 on, the doubling sets in. At the root, $\cos E = 0.6667$ and $\sin E = -0.7454$. So $f' = 0.4353$, $f'' = e\sin E = -0.6314$, and $C = -0.7253$. The ratio $e_5/e_4^2 = -1.774 \times 10^{-7}/(4.947 \times 10^{-4})^2$ is $-0.725$, as @eq:rts-newton-error predicts. The sign is right too: the guesses approach from below. Seven steps give the root to the last bit, where bisection took 42 for twelve digits. Each step of Newton evaluates $f$ and $f'$, and here $f'$ costs one cosine, about as much as $f$.

::: figure fig:rts-newton {fig=f5-03-newton width=1 interactive=rts-newton}
Newton's method on Kepler's equation for Encke on 1 January 2027. The curve is $f(E) = E - e\sin E - M$. From the start $E_0 = -\pi$, each dashed tangent runs from the point $(E_n, f(E_n))$ of the curve down to the axis at $E_{n+1}$. The first three guesses are $-1.554$, $-1.050$ and $-0.868$. The fourth, $-0.8416$, is within $5 \times 10^{-4}$ of the root at $-0.8411$, too close to tell apart at this scale.
:::

The function `Newton` repeats @eq:rts-newton until a step is no larger than `tol`:

```go file=examples/F5/roots/roots.go region=newton
// Newton starts at x and steps to the zero of the tangent, x - f(x)/f'(x),
// until a step is no larger than tol. It returns the last x and the number
// of steps, and gives up after maxSteps.
func Newton(f, df func(float64) float64, x, tol float64, maxSteps int) (float64, int, error) {
    for n := 1; n <= maxSteps; n++ {
        d := df(x)
        if d == 0 {
            return x, n - 1, ErrFlat
        }
        dx := f(x) / d
        x -= dx
        if math.Abs(dx) <= tol {
            return x, n, nil
        }
    }
    return x, maxSteps, ErrNoConvergence
}
```

The step is a fair measure of the error. Near the root the step from $x_n$ is $x_n - x_{n+1} = e_n - e_{n+1}$, and $e_{n+1}$ is far smaller than $e_n$. So a step of size $s$ means that $x_n$ was off by about $s$, and $x_{n+1}$ by about $C s^2$. The rule fails when the convergence is not yet quadratic, which is why `Newton` also counts its steps. Unlike bisection, it has no bracket to fall back on.

## Where it fails

Newton's method fails in three ways. The first is a flat tangent. At a point with $f'(x_n) = 0$ the tangent never meets the axis. `Newton` returns `ErrFlat` there; for $x^2 - 2$ that happens at the start 0. Near such a point the tangent is almost flat, and the step throws the guess far away.

The second is a cycle. Take $f(x) = x^3 - 2x + 2$, with $f'(x) = 3x^2 - 2$. From $x_0 = 0$, the step is $-f(0)/f'(0) = -2/(-2)$, so $x_1 = 1$. From 1, the step is $-f(1)/f'(1) = -1/1$, so $x_2 = 0$. The guesses jump between 0 and 1 for ever (@fig:rts-cycle). The cycle even attracts nearby starts:

```go file=examples/F5/roots/roots_test.go region=cycle
func ExampleNewton_cycle() {
    f := func(x float64) float64 { return x*x*x - 2*x + 2 }
    df := func(x float64) float64 { return 3*x*x - 2 }
    for _, x0 := range []float64{0, 0.1, -2} {
        x, n, err := Newton(f, df, x0, 1e-12, 50)
        fmt.Printf("from %4.1f: %.6f after %d steps, %v\n", x0, x, n, err)
    }
    // Output:
    // from  0.0: 0.000000 after 50 steps, roots: no convergence
    // from  0.1: 0.000000 after 50 steps, roots: no convergence
    // from -2.0: -1.769292 after 5 steps, <nil>
}
```

From 0.1 the guesses alternate near 1 and near 0, closer to the cycle at each round. The only real root is $-1.769292$, and from $-2$ Newton finds it in five steps. The moving figure of @fig:rts-newton lets you drag the start along this cubic. It shades the starts from which the method never arrives.

::: figure fig:rts-cycle {fig=f5-03-cycle width=1}
Newton's method on $f(x) = x^3 - 2x + 2$. (a) From $x_0 = 0$ the tangent meets the axis at 1, and from 1 the tangent meets it at 0 again. The two dashed tangents form a loop that the guesses follow for ever. The real root, at $-1.769$, is never reached. (b) The guesses against the step number, from the starts 0.1 and $-2$. From 0.1 they alternate and settle on the cycle of 0 and 1. From $-2$ they reach the root in five steps.
:::

The third failure is a start too far away. Kepler's equation with $e = 0.99$ shows it. Start at $E_0 = M$, a natural guess, with $M = 0.0660$. There $f' = 1 - 0.99\cos E$ is about 0.01. So the first step goes to 5.44, the second to $-12.3$ and the third to 279. The test `TestStartAtM` tries a thousand values of $M$ between 0 and $\pi$. The start $E_0 = M$ fails for 18 of them. All 18 have $M$ below 0.44, close to perihelion.

A better start fixes it. For $e \ge 0.8$ the function `Kepler` starts at $E_0 = \pi$, with the sign of $M$. Kepler's $f$ is convex on $(0, \pi)$ and concave on $(-\pi, 0)$, and from $\pm\pi$ the guesses approach the root from the far side without overshooting it. The test `TestKepler` checks every $e$ up to 0.999 over the whole range of $M$:

```go file=examples/F5/roots/kepler.go region=kepler
// Kepler solves Kepler's equation E - e sin E = M for the eccentric anomaly E
// by Newton's method, for 0 <= e < 1. M is first brought into [-π, π], and
// the start is E = M + e sin M for e < 0.8 and E = π (with the sign of M)
// above. It returns E for the M it was given and the number of steps.
func Kepler(m, e float64) (float64, int) {
    k := math.Round(m / (2 * math.Pi))
    m -= 2 * math.Pi * k // now -π <= m <= π
    x := m + e*math.Sin(m)
    if e >= 0.8 {
        x = math.Copysign(math.Pi, m)
    }
    f := func(x float64) float64 { return x - e*math.Sin(x) - m }
    df := func(x float64) float64 { return 1 - e*math.Cos(x) }
    x, n, _ := Newton(f, df, x, 1e-14, 50)
    return x + 2*math.Pi*k, n
}
```

For Encke it needs at most 8 steps, and for $e = 0.99$ at most 11. With it the comet is placed in @fig:rts-opening. On 1 January 2027, $E = 311.81°$ and $r = a(1 - e\cos E) = 0.9656$ au from the Sun. One year earlier the comet was out near aphelion, 3.80 au away, with $E = 212.80°$.

The lesson of the three failures is the same. Newton's method is a local method: its theorem speaks only of starts close to the root. Far from the root it can cycle, run away or divide by zero. It gives no sign of the trouble until the steps stop shrinking. So use it with a good start from the physics, or inside a bracket as in @sec:rts-secant.

::: check chk:rts-newton
1. Write the Newton step for $f(x) = x^3 - a$, the cube root of $a$. Take two steps for $a = 10$ from $x_0 = 2$.
2. The error of a Newton step is $10^{-4}$, and $C = 0.5$. What is the error after the next step? After two?
3. For $f(x) = (x - 1)^2$, show that the Newton step halves the error. Why is the convergence not quadratic here?
:::
