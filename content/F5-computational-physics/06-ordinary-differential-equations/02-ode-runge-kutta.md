---
title: Runge-Kutta methods
---

Euler's error falls only in proportion to the step. On the orbit of Encke it leaves 0.45 au after 77,248 steps. An error of $2.2 \times 10^{-8}$ au would take some $1.6 \times 10^{12}$ steps, and the round-off of that many additions (Chapter 2) would spoil the result first. The cure is a better slope. Carl Runge proposed in 1895 to take the slope at the middle of the step [@runge1895]. Wilhelm Kutta carried the idea to four slopes in 1901 [@kutta1901].

## The midpoint method

Take half an Euler step to estimate the state at the middle of the step. Compute the slope there, and follow that slope for the whole step:

$$ \mathbf{k}_1 = \mathbf{f}(t_n, \mathbf{y}_n), \qquad \mathbf{k}_2 = \mathbf{f}\bigl(t_n + \tfrac{h}{2}, \mathbf{y}_n + \tfrac{h}{2}\mathbf{k}_1\bigr), \qquad \mathbf{y}_{n+1} = \mathbf{y}_n + h\,\mathbf{k}_2. $$ {#eq:ode-midpoint}

Why is this better? Take one equation; a system works the same way, one component at a time. Write $f$, $f_t$ and $f_y$ for $f$ and its partial derivatives at $(t_n, y_n)$. The steps are:

- The exact solution has the Taylor series $y(t_n + h) = y_n + h y' + \tfrac12 h^2 y'' + O(h^3)$.
- Here $y' = f$. The chain rule applied to $f(t, y(t))$ gives $y'' = f_t + f_y f$.
- So the exact solution is $y_n + h f + \tfrac12 h^2 (f_t + f_y f) + O(h^3)$.
- Expand $k_2$ to the first order in $h$. It is $f + \tfrac12 h f_t + \tfrac12 h k_1 f_y + O(h^2)$, and $k_1 = f$.
- So the step gives $y_n + h k_2 = y_n + h f + \tfrac12 h^2 (f_t + f_y f) + O(h^3)$.

The two agree up to the term in $h^2$. The local error is of the order $h^3$, and the global error of the order $h^2$. The midpoint method has *order 2*, at the cost of two slopes a step.

## The method of order 4

Kutta's method takes four slopes: one at the start, two at the middle and one at the end. Each slope is used to reach the point of the next:

$$ \begin{aligned} \mathbf{k}_1 &= \mathbf{f}(t_n, \mathbf{y}_n), & \mathbf{k}_2 &= \mathbf{f}\bigl(t_n + \tfrac{h}{2}, \mathbf{y}_n + \tfrac{h}{2}\mathbf{k}_1\bigr), \\ \mathbf{k}_3 &= \mathbf{f}\bigl(t_n + \tfrac{h}{2}, \mathbf{y}_n + \tfrac{h}{2}\mathbf{k}_2\bigr), & \mathbf{k}_4 &= \mathbf{f}(t_n + h, \mathbf{y}_n + h\,\mathbf{k}_3), \\ \mathbf{y}_{n+1} &= \mathbf{y}_n + \tfrac{h}{6}\bigl(\mathbf{k}_1 + 2\mathbf{k}_2 + 2\mathbf{k}_3 + \mathbf{k}_4\bigr). & & \end{aligned} $$ {#eq:ode-rk4}

@fig:ode-rk4 (a) draws the four slopes of one step. The weights 1, 2, 2 and 1 over 6 come from Simpson's rule. When $\mathbf{f}$ does not depend on $\mathbf{y}$, the two middle slopes are equal. @eq:ode-rk4 then becomes Simpson's rule @eq:qdr-simpson for $\int \mathbf{f}\,\mathrm{d}t$ over one pair of panels.

::: figure fig:ode-rk4 {fig=f5-06-rk4 width=1}
The classical Runge-Kutta method. (a) One step of $y' = y$ from $y(0) = 1$ with $h = 1$. The curve is the exact solution $e^t$. The short segments show the four slopes where they are taken. $k_1 = 1$ is at the start, $k_2 = 1.5$ and $k_3 = 1.75$ at the middle, and $k_4 = 2.75$ at the end. The step lands at 2.7083, against $e = 2.7183$. (b) The error at $t = 10$ of the harmonic oscillator against the step, for Euler's method, the midpoint method and RK4, on logarithmic scales. The guide lines have the slopes 1, 2 and 4.
:::

For a general $\mathbf{f}$, matching the Taylor series up to $h^4$ gives eight conditions on the numbers of the method. @eq:ode-rk4 meets them all [@hairer1993]. The result holds with conditions. Let $\mathbf{f}$ have continuous partial derivatives up to the order 4, and satisfy a Lipschitz condition with the constant $L$. Then the error at a fixed time $T$ is at most $C h^4$, where $C$ grows with $T$ like $e^{L(T - t_0)}$. RK4 has *order 4*, at the cost of four slopes a step.

One case can be checked by hand: the linear equation $y' = \lambda y$. Write $z = h\lambda$. Each slope is $\lambda$ times a multiple of $y_n$:

- $k_1 = \lambda y_n$;
- $k_2 = \lambda\bigl(1 + \tfrac12 z\bigr) y_n$;
- $k_3 = \lambda\bigl(1 + \tfrac12 z + \tfrac14 z^2\bigr) y_n$;
- $k_4 = \lambda\bigl(1 + z + \tfrac12 z^2 + \tfrac14 z^3\bigr) y_n$.

Put them in the last line of @eq:ode-rk4. The bracket $k_1 + 2k_2 + 2k_3 + k_4$ is $\lambda\bigl(6 + 3z + z^2 + \tfrac14 z^3\bigr) y_n$. Multiply by $h/6$ and add $y_n$:

$$ y_{n+1} = \Bigl(1 + z + \frac{z^2}{2} + \frac{z^3}{6} + \frac{z^4}{24}\Bigr) y_n. $$ {#eq:ode-rk4-linear}

The bracket is the Taylor series of the exact factor $e^z$, cut after $z^4$. The first term it misses is $z^5/120$, of the order $h^5$.

The Go code follows @eq:ode-midpoint and @eq:ode-rk4 line by line:

```go file=examples/F5/rk4/rk4.go region=rk
// Midpoint takes half an Euler step to find the slope at the middle,
// k2 = f(t + h/2, y + h k1/2), and follows that slope for the whole step.
func Midpoint(f Func, t float64, y []float64, h float64) []float64 {
    k1 := slope(f, t, y)
    k2 := slope(f, t+h/2, along(y, h/2, k1))
    return along(y, h, k2)
}

// Step is the classical Runge-Kutta step of order 4. It takes four slopes:
// one at the start, two at the middle and one at the end. It follows their
// mean with the weights 1, 2, 2, 1.
func Step(f Func, t float64, y []float64, h float64) []float64 {
    k1 := slope(f, t, y)
    k2 := slope(f, t+h/2, along(y, h/2, k1))
    k3 := slope(f, t+h/2, along(y, h/2, k2))
    k4 := slope(f, t+h, along(y, h, k3))
    out := make([]float64, len(y))
    for i := range y {
        out[i] = y[i] + h*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6
    }
    return out
}
```

::: example ex:ode-oscillator (RK4 on the harmonic oscillator)
Integrate $y'' = -y$ from $y = 1$ and $v = y' = 0$ to $t = 10$, by Euler's method, the midpoint method and RK4. Use steps from 0.2 down to 0.0125. The exact solution is $y = \cos t$.

*By hand, one step.* Take $h = 0.1$. The state is $(y, v)$ and the slope is $(v, -y)$. Then:

- $\mathbf{k}_1 = (0, -1)$;
- the state $(1, -0.05)$ gives $\mathbf{k}_2 = (-0.05, -1)$;
- the state $(0.9975, -0.05)$ gives $\mathbf{k}_3 = (-0.05, -0.9975)$;
- the state $(0.995, -0.09975)$ gives $\mathbf{k}_4 = (-0.09975, -0.995)$.

The step gives $y_1 = 1 + (0.1/6)(0 - 0.1 - 0.1 - 0.09975) = 0.99500417$. It gives $v_1 = (0.1/6)(-1 - 2 - 1.995 - 0.995) = -0.09983333$. The exact values are $\cos 0.1 = 0.99500417$ and $-\sin 0.1 = -0.09983342$. The error of $v_1$ is $8.3 \times 10^{-8}$, which is $h^5/120$, the first term that @eq:ode-rk4-linear misses.

*By computer.* The test prints the error of $y(10)$ for each method, and the ratio of each error to the one before:

```go file=examples/F5/rk4/rk4_test.go region=oscillator
func ExampleStep() {
    osc := func(t float64, y, dy []float64) { dy[0], dy[1] = y[1], -y[0] }
    fmt.Println("h       Euler error  ratio  midpoint error  ratio  RK4 error  ratio")
    var last [3]float64
    for _, h := range []float64{0.2, 0.1, 0.05, 0.025, 0.0125} {
        fmt.Printf("%6.4f", h)
        for i, m := range []Method{Euler, Midpoint, Step} {
            y := Fixed(m, osc, 0, []float64{1, 0}, h, int(math.Round(10/h)))
            e := y[0] - math.Cos(10)
            if h == 0.2 && i < 2 {
                fmt.Printf("  %10.3e       ", e)
            } else if h == 0.2 {
                fmt.Printf("  %10.3e", e)
            } else {
                fmt.Printf("  %10.3e  %5.2f", e, last[i]/e)
            }
            last[i] = e
        }
        fmt.Println()
    }
    // Output:
    // h       Euler error  ratio  midpoint error  ratio  RK4 error  ratio
    // 0.2000  -1.567e+00          2.957e-02         -5.294e-05
    // 0.1000  -5.698e-01   2.75   8.117e-03   3.64  -3.935e-06  13.45
    // 0.0500  -2.438e-01   2.34   2.142e-03   3.79  -2.649e-07  14.86
    // 0.0250  -1.130e-01   2.16   5.507e-04   3.89  -1.714e-08  15.46
    // 0.0125  -5.441e-02   2.08   1.396e-04   3.94  -1.089e-09  15.74
}
```

*Check.* The ratios tend to 2, 4 and 16, the orders 1, 2 and 4. With $h = 0.1$, RK4 is off by $3.9 \times 10^{-6}$ and Euler's method by 0.57. RK4 with $h = 0.2$ uses 200 slopes, and the midpoint method with $h = 0.0125$ uses 1600. The first is still nearer the truth: $5.3 \times 10^{-5}$ against $1.4 \times 10^{-4}$.
:::

The amplitude tells the same story as @eq:ode-euler-growth. The oscillator has $\lambda = \pm i$, so $z = \pm ih$. The size of the factor of @eq:ode-rk4-linear then obeys

$$ \Bigl|1 + z + \frac{z^2}{2} + \frac{z^3}{6} + \frac{z^4}{24}\Bigr|^2 = 1 - \frac{h^6}{72} + \frac{h^8}{576} \qquad (z = ih). $$

RK4 lets the amplitude shrink by about $h^6/144$ a step. With $h = 0.1$, the 100 steps to $t = 10$ lose $6.9 \times 10^{-7}$ of it. Most of the error of RK4 in the table is a lag of the phase, not a loss of amplitude. The midpoint method has the factor $1 + h^4/4$ in place of $1 + h^2$, so it gains amplitude, though far more slowly than Euler's method.

## The cost

A step of RK4 costs four slopes, and a step of the midpoint method two. The fair comparison is at equal cost. On the orbit of Encke, with a fixed step for one period:

```go file=examples/F5/rk4/rk4_test.go region=rk4orbit
func ExampleStep_orbit() {
    mu, y0, p := Encke()
    fmt.Println("steps    h (days)  midpoint error (au)  RK4 error (au)")
    for _, n := range []int{1207, 2414, 4828, 9656, 19312} {
        h := p / float64(n)
        ym := Fixed(Midpoint, Kepler(mu), 0, y0, h, n)
        yr := Fixed(Step, Kepler(mu), 0, y0, h, n)
        fmt.Printf("%6d  %10.4f  %16.3e  %15.3e\n", n, h,
            math.Hypot(ym[0]-y0[0], ym[1]-y0[1]), math.Hypot(yr[0]-y0[0], yr[1]-y0[1]))
    }
    // Output:
    // steps    h (days)  midpoint error (au)  RK4 error (au)
    //   1207      0.9998         6.319e-01        5.379e-04
    //   2414      0.4999         1.952e-01        2.940e-05
    //   4828      0.2499         5.146e-02        1.708e-06
    //   9656      0.1250         1.311e-02        1.027e-07
    //  19312      0.0625         3.304e-03        6.292e-09
}
```

RK4 with 1207 steps uses 4828 slopes and misses perihelion by $5.4 \times 10^{-4}$ au. The midpoint method with 2414 steps uses the same 4828 slopes and misses by 0.195 au, about 360 times more. Each halving of the step divides the error of RK4 by 18.3, 17.2, 16.6 and 16.3, so the ratio tends to 16. On this orbit the slope is cheap. For the comet with the Sun and the planets, each slope adds the pulls of 45 pairs of bodies. The count of slopes is then the cost.

::: example ex:ode-step-tolerance (The step for an error of $10^{-8}$)
Find the fixed step of RK4 that follows Encke round one orbit with a position error below $10^{-8}$ of $a$. With $a = 2.2182116$ au, that is $2.218 \times 10^{-8}$ au.

*Estimate.* The last row of the table has the error $6.292 \times 10^{-9}$ au with $h = 0.0625$ days. The error goes as $h^4$, so the step may grow by the factor $(2.218 \times 10^{-8}/6.292 \times 10^{-9})^{1/4} = 1.370$. That gives $h = 0.0856$ days, or $1206.71/0.0856 = 14{,}100$ steps.

*By computer.*

```go file=examples/F5/rk4/rk4_test.go region=steptol
func ExampleFixed() {
    mu, y0, p := Encke()
    a := 2.2182116
    for _, n := range []int{14100, 14200} {
        y := Fixed(Step, Kepler(mu), 0, y0, p/float64(n), n)
        e := math.Hypot(y[0]-y0[0], y[1]-y0[1])
        fmt.Printf("%d steps of %.4f days: error %.3e au, %.3e of a\n", n, p/float64(n), e, e/a)
    }
    // Output:
    // 14100 steps of 0.0856 days: error 2.231e-08 au, 1.006e-08 of a
    // 14200 steps of 0.0850 days: error 2.169e-08 au, 9.776e-09 of a
}
```

*Check.* 14,100 steps miss by a hair: $1.006 \times 10^{-8}$ of $a$. 14,200 steps of 0.0850 days reach $9.78 \times 10^{-9}$. So the fixed step needs about 14,200 steps and 56,800 slopes. Each step is as short as perihelion demands, even when the comet is far out and slow. @sec:ode-adaptive removes that waste.
:::

::: check chk:ode-runge-kutta
1. Take one midpoint step of $y' = -2y$ from $y(0) = 1$ with $h = 0.1$. Compare with Euler's step and with $e^{-0.2}$.
2. A method gives the error $3.2 \times 10^{-5}$ with the step $h$ and $2.0 \times 10^{-6}$ with $h/2$. What is its order?
3. What does the midpoint method become when $f$ depends on $t$ only?
:::
