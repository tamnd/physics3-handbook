---
title: Singular ends and infinite ranges
---

A pendulum that swings far takes longer than the small-swing formula $2\pi\sqrt{L/g}$ says. How much longer, at an amplitude of 170°? The answer is an integral whose integrand is infinite at one end. The rules of the earlier sections all assume a smooth integrand, and here they fail. A change of variable repairs the integrand before any rule touches it.

## The period of a pendulum

Take a pendulum of the length $L$ that swings to the angle $\theta_0$ on each side. Energy is conserved, so at the angle $\theta$

$$ \tfrac12 L^2 \dot\theta^2 - gL\cos\theta = -gL\cos\theta_0, $$

per unit mass. Solve for the angular speed: $\dot\theta = \sqrt{2g/L}\,\sqrt{\cos\theta - \cos\theta_0}$. A quarter of the period is the time from $\theta = 0$ to $\theta_0$, which is $\int \mathrm{d}\theta/\dot\theta$. Divide the period $P$ by the small-swing period $P_0 = 2\pi\sqrt{L/g}$:

$$ \frac{P}{P_0} = \frac{\sqrt2}{\pi} \int_0^{\theta_0} \frac{\mathrm{d}\theta}{\sqrt{\cos\theta - \cos\theta_0}}. $$ {#eq:qdr-pendulum}

At $\theta = \theta_0$ the pendulum stops, and the integrand is infinite. Near that end, $\cos\theta - \cos\theta_0 \approx (\theta_0 - \theta)\sin\theta_0$. So the integrand grows as $1/\sqrt{\theta_0 - \theta}$. That function has a finite integral, and so has @eq:qdr-pendulum. @fig:qdr-pendulum (a) shows the integrand for $\theta_0 = 170°$.

The trapezoid rule needs the value at $\theta_0$, which does not exist. The midpoint rule of Volume F3 avoids the ends, and the test tries it, with the Gauss rule beside it:

```go file=examples/F5/quad/quad_test.go region=singularexample
func Example_pendulumSingular() {
    // The same ratio as (√2/π) times the integral of 1/√(cos θ - cos θ0) over
    // [0, θ0]: the integrand is infinite at θ0, so the midpoint rule is used.
    th0 := 170 * math.Pi / 180
    f := func(t float64) float64 { return 1 / math.Sqrt(math.Cos(t)-math.Cos(th0)) }
    exact := 2.4393627197
    for _, n := range []int{10, 100, 1000} {
        h := th0 / float64(n)
        s := 0.0
        for i := range n {
            s += f((float64(i) + 0.5) * h)
        }
        fmt.Printf("%4d points: midpoint %10.3e, Gauss %10.3e\n", n,
            math.Sqrt2/math.Pi*h*s-exact, math.Sqrt2/math.Pi*Gauss(f, 0, th0, n)-exact)
    }
    // Output:
    // 10 points: midpoint -3.680e-01, Gauss -1.551e-01
    //  100 points: midpoint -1.130e-01, Gauss -1.612e-02
    // 1000 points: midpoint -3.561e-02, Gauss -1.619e-03
}
```

The errors are measured from the exact ratio 2.4393627197, found below. With 10 points the midpoint error is $-0.37$, and with 1000 points it is still $-0.036$. Ten times the points divide the error by only $\sqrt{10}$. The last panel misses most of the spike, and its share of the area falls only as $\sqrt{h}$. The Gauss rule does better, with an error that falls as $1/n$, but 1000 points still leave $-0.0016$. Neither rule has the order of @sec:qdr-trapezoid, because the integrand has no derivatives at $\theta_0$.

::: figure fig:qdr-pendulum {fig=f5-05-pendulum width=1}
The integrand of the period of a pendulum with the amplitude 170°. (a) In the angle $\theta$: $1/\sqrt{\cos\theta - \cos\theta_0}$ grows without bound at $\theta_0$, cut off here at 12. (b) In the new variable $\varphi$, with $\sin(\theta/2) = k\sin\varphi$: $1/\sqrt{1 - k^2\sin^2\varphi}$ is smooth and peaks at 11.5 at $\varphi = \pi/2$.
:::

## A change of variable

The cure is to change the variable so that the spike disappears. Let $k = \sin(\theta_0/2)$, and define $\varphi$ by $\sin(\theta/2) = k\sin\varphi$. As $\theta$ runs from 0 to $\theta_0$, $\varphi$ runs from 0 to $\pi/2$. Use $\cos\theta = 1 - 2\sin^2(\theta/2)$ for both angles:

$$ \cos\theta - \cos\theta_0 = 2k^2 - 2k^2\sin^2\varphi = 2k^2\cos^2\varphi. $$

Differentiate the definition: $\tfrac12\cos(\theta/2)\,\mathrm{d}\theta = k\cos\varphi\,\mathrm{d}\varphi$. Here $\cos(\theta/2) = \sqrt{1 - k^2\sin^2\varphi}$, so

$$ \mathrm{d}\theta = \frac{2k\cos\varphi\,\mathrm{d}\varphi}{\sqrt{1 - k^2\sin^2\varphi}}. $$

Divide $\mathrm{d}\theta$ by $\sqrt{2k^2\cos^2\varphi} = \sqrt2\,k\cos\varphi$. The factor $k\cos\varphi$ cancels, and with it the zero that caused the spike. @eq:qdr-pendulum becomes

$$ \frac{P}{P_0} = \frac{2}{\pi} \int_0^{\pi/2} \frac{\mathrm{d}\varphi}{\sqrt{1 - k^2\sin^2\varphi}}. $$ {#eq:qdr-pendulum-smooth}

For $k < 1$ this integrand is smooth (@fig:qdr-pendulum b). The integral is the complete elliptic integral $K(k)$. It also equals $\pi/2$ divided by the arithmetic-geometric mean of 1 and $\sqrt{1 - k^2}$. That mean converges in a few steps, and it gives the exact ratio for the tests.

::: example ex:qdr-pendulum (The pendulum at 170°)
Find $P/P_0$ for $\theta_0 = 170°$ from @eq:qdr-pendulum-smooth by the trapezoid, Simpson and Gauss rules with 4 to 32 panels or points.

*Integrand.* Here $k = \sin 85° = 0.996195$. At $\varphi = \pi/2$ the integrand is $1/\sqrt{1 - k^2} = 1/\cos 85° = 11.47$, a tall but smooth peak.

*By computer.*

```go file=examples/F5/quad/quad_test.go region=pendulumexample
func Example_pendulum() {
    // The period P over the small-swing period P0 = 2π√(L/g) at the amplitude θ0
    // is (2/π) times the integral of 1/√(1 - k² sin²φ) over [0, π/2], k = sin(θ0/2).
    th0 := 170 * math.Pi / 180
    k := math.Sin(th0 / 2)
    f := func(p float64) float64 { return 1 / math.Sqrt(1-k*k*math.Sin(p)*math.Sin(p)) }
    // the exact value is 1 over the arithmetic-geometric mean of 1 and √(1 - k²)
    a, b := 1.0, math.Sqrt(1-k*k)
    for range 10 {
        a, b = (a+b)/2, math.Sqrt(a*b)
    }
    exact := 1 / a
    fmt.Printf("k = %.6f, P/P0 = %.10f\n", k, exact)
    for _, n := range []int{4, 8, 16, 32} {
        fmt.Printf("%2d panels: trapezoid %10.3e, Simpson %10.3e, Gauss %10.3e\n", n,
            2/math.Pi*Trapezoid(f, 0, math.Pi/2, n)-exact,
            2/math.Pi*Simpson(f, 0, math.Pi/2, n)-exact,
            2/math.Pi*Gauss(f, 0, math.Pi/2, n)-exact)
    }
    // Output:
    // k = 0.996195, P/P0 = 2.4393627197
    //  4 panels: trapezoid  3.818e-01, Simpson  4.787e-02, Gauss  1.129e-02
    //  8 panels: trapezoid  5.869e-02, Simpson -4.901e-02, Gauss  1.592e-03
    // 16 panels: trapezoid  2.473e-03, Simpson -1.627e-02, Gauss  1.630e-05
    // 32 panels: trapezoid  6.565e-06, Simpson -8.155e-04, Gauss -3.720e-11
}
```

*Result.* The pendulum at 170° takes 2.4394 times as long as a small swing. With 32 points, the Gauss error is $4 \times 10^{-11}$ and the trapezoid error $7 \times 10^{-6}$.

*Check.* The Gauss rule is the best in every row. From 16 panels on, the trapezoid rule beats Simpson's rule, as for $Z$ in @sec:qdr-romberg. The integrand of @eq:qdr-pendulum-smooth is even about $\varphi = \pi/2$ and has the period $\pi$. So the trapezoid rule over $[0, \pi/2]$ is half the trapezoid rule over a full period. For a small amplitude, $k$ is small, and the ratio is close to $1 + \theta_0^2/16$ (@exr:qdr-small-swing).
:::

## An infinite interval

Planck's law gives the energy of black-body radiation in each band of frequency. The total energy per volume needs the integral over all frequencies. Let $x$ be the energy of a photon divided by $k_\mathrm{B}$ times the temperature. Then the integral is

$$ \int_0^\infty \frac{x^3}{e^x - 1}\,\mathrm{d}x = \frac{\pi^4}{15} = 6.493939. $$ {#eq:qdr-planck}

That number sets the constant in the law of Stefan and Boltzmann. The law says that a black body radiates as the fourth power of its temperature [@stefan1879]. The heat capacity of a solid in Debye's model has an integral of the same kind. At low temperature its upper limit goes to infinity, and the heat capacity grows as the cube of the temperature [@debye1912].

No rule can sample an infinite interval. There are two remedies. The first cuts the interval at some $L$ and drops the tail. For large $x$ the integrand is close to $x^3 e^{-x}$, so the tail is close to $(L^3 + 3L^2 + 6L + 6)e^{-L}$. The second maps the interval onto a finite one. With $x = u/(1 - u)$, $u$ runs from 0 to 1, and $\mathrm{d}x = \mathrm{d}u/(1 - u)^2$. The integrand also needs care at $x = 0$, where it reads $0/0$. Its limit there is 0, and the function `math.Expm1` computes $e^x - 1$ without the loss of digits of @sec:flt-cancellation. The test tries both remedies:

```go file=examples/F5/quad/quad_test.go region=planckexample
func Example_planck() {
    // the integral of x³/(eˣ - 1) over [0, ∞) is π⁴/15
    f := func(x float64) float64 {
        if x == 0 {
            return 0
        }
        return x * x * x / math.Expm1(x)
    }
    exact := math.Pow(math.Pi, 4) / 15
    fmt.Printf("pi^4/15 = %.6f\n", exact)
    for _, top := range []float64{10, 20, 30} {
        fmt.Printf("cut at %2.0f, 20 points: error %10.3e\n", top, Gauss(f, 0, top, 20)-exact)
    }
    // x = u/(1 - u) maps [0, 1) onto [0, ∞), with dx = du/(1 - u)²
    g := func(u float64) float64 { return f(u/(1-u)) / ((1 - u) * (1 - u)) }
    for _, n := range []int{8, 16, 32} {
        fmt.Printf("substitution, %2d points: error %10.3e\n", n, Gauss(g, 0, 1, n)-exact)
    }
    // Output:
    // pi^4/15 = 6.493939
    // cut at 10, 20 points: error -6.202e-02
    // cut at 20, 20 points: error -1.922e-05
    // cut at 30, 20 points: error -4.340e-09
    // substitution,  8 points: error -3.293e-01
    // substitution, 16 points: error  5.937e-03
    // substitution, 32 points: error -2.960e-06
}
```

Cut at $L = 10$, the error is the tail, $-0.062$. At $L = 20$ the tail is $1.9 \times 10^{-5}$, and at $L = 30$ the error is $4 \times 10^{-9}$. The mapped integral needs no guess of $L$. Its integrand falls steeply near $u = 1$, so it needs 32 points to reach $3 \times 10^{-6}$. Here the cut wins, because the tail is known. When it is not, the map gives an answer that does not depend on a choice of $L$.

The rule behind both cases: before you choose a rule, look at the integrand. Remove a spike or an infinite range by a change of variable, or by a known piece done exactly. Then the rules of this chapter work at their full order.

::: check chk:qdr-singular
1. Near $\theta_0$, the integrand of @eq:qdr-pendulum is about $1/\sqrt{(\theta_0 - \theta)\sin\theta_0}$. Integrate this from $\theta_0 - h$ to $\theta_0$.
2. Find $P/P_0$ for $\theta_0 = 10°$ from $1 + \theta_0^2/16$, with $\theta_0$ in radians.
3. With the substitution $x = u/(1 - u)$, what is the integrand of $\int_0^\infty e^{-x}\,\mathrm{d}x$ in $u$? Is it smooth at $u = 1$?
:::
