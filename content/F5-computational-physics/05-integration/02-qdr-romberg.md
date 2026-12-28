---
title: Romberg integration
---

Sometimes each value of the integrand costs a long computation, such as a simulation run or the solution of an equation. Then the number of values matters more than anything else. The trapezoid rule with 32 panels uses 33 values and gives the sine integral of @ex:qdr-sine to three digits. The same 33 values can give twelve digits. The tool is Richardson extrapolation (@sec:drv-richardson), applied to the trapezoid rule.

## The error in even powers

@eq:qdr-two-step assumed that the error of $T(h)$ is $C h^2$. More is true. Let $f$ have continuous derivatives up to the order $2k + 2$ on $[a, b]$. Then the error of the trapezoid rule is a series in even powers of $h$:

$$ T(h) = I + c_1 h^2 + c_2 h^4 + \dots + c_k h^{2k} + O(h^{2k+2}). $$ {#eq:qdr-euler-maclaurin}

This is the *Euler-Maclaurin formula*, proved in math3:C1. The constants depend on $f$ only at the two ends of the interval:

$$ c_1 = \frac{f'(b) - f'(a)}{12}, \qquad c_2 = -\frac{f'''(b) - f'''(a)}{720}. $$

The next constants follow the same pattern, with higher odd derivatives. They do not depend on $h$, and that is all the method needs. For the sine on $[0, \pi]$, $f'(\pi) - f'(0) = -2$, so $c_1 = -1/6$. With $h = \pi/4$, $c_1 h^2 = -0.1028$, the prediction of @ex:qdr-sine.

## Simpson's rule as an extrapolation

Write @eq:qdr-euler-maclaurin for the steps $h$ and $h/2$. Multiply the second by 4 and subtract the first. The terms in $c_1$ cancel, and $3I$ remains, with an error of order $h^4$. Divide by 3:

$$ \frac{4\,T(h/2) - T(h)}{3} = I - \frac14 c_2 h^4 + O(h^6). $$ {#eq:qdr-richardson}

The left side is $T(h/2)$ minus the error estimate of @eq:qdr-two-step. It is also a rule of its own. Write $k = h/2$ for the small step. Then $T(h/2) = k(\tfrac12 f_0 + f_1 + f_2 + \dots + \tfrac12 f_n)$, and $T(h) = 2k(\tfrac12 f_0 + f_2 + f_4 + \dots + \tfrac12 f_n)$. In $4T(h/2) - T(h)$, a value with an odd index keeps the weight $4k$. A value with an even index inside the interval gets $4k - 4k/2 = 2k$, and each end value gets $k$. Divide by 3, and the result is @eq:qdr-simpson with the step $k$.

So Simpson's rule is one step of Richardson extrapolation of the trapezoid rule. That is why its error has the order 4.

## The table

The step can be repeated, as in @sec:drv-richardson. Let $T_{i,0}$ be the trapezoid rule with $2^i$ panels. Each further column removes the next even power of $h$:

$$ T_{i,j} = T_{i,j-1} + \frac{T_{i,j-1} - T_{i-1,j-1}}{4^j - 1}, \qquad 1 \le j \le i. $$ {#eq:qdr-romberg}

Column 1 is Simpson's rule. The entry $T_{i,j}$ has an error of order $h^{2j+2}$, provided $f$ has the derivatives that @eq:qdr-euler-maclaurin needs. This is *Romberg's table*, after Werner Romberg, who proposed it in 1955 [@davis1984]. Each row of the trapezoid rule reuses the values of the row above and adds only the new midpoints. In Go:

```go file=examples/F5/quad/quad.go region=romberg
// Romberg returns the first rows of Romberg's table. Row i starts with the
// trapezoid rule with 2^i panels; the entry j of the row removes the term in
// h^(2j) of the error: T[i][j] = T[i][j-1] + (T[i][j-1] - T[i-1][j-1])/(4^j - 1).
// Each row reuses the values of the row above and adds only the new midpoints.
func Romberg(f func(float64) float64, a, b float64, rows int) [][]float64 {
    t := make([][]float64, rows)
    h := b - a
    t[0] = []float64{h * (f(a) + f(b)) / 2}
    for i := 1; i < rows; i++ {
        h /= 2
        s := 0.0
        for k := 1; k < 1<<i; k += 2 {
            s += f(a + float64(k)*h)
        }
        t[i] = make([]float64, i+1)
        t[i][0] = t[i-1][0]/2 + h*s
        p := 1.0
        for j := 1; j <= i; j++ {
            p *= 4
            t[i][j] = t[i][j-1] + (t[i][j-1]-t[i-1][j-1])/(p-1)
        }
    }
    return t
}
```

The test builds six rows for the sine on $[0, \pi]$:

```go file=examples/F5/quad/quad_test.go region=rombergexample
func ExampleRomberg() {
    for i, row := range Romberg(math.Sin, 0, math.Pi, 6) {
        fmt.Printf("%2d", 1<<i)
        for _, v := range row {
            fmt.Printf("  %.10f", v)
        }
        fmt.Println()
    }
    // Output:
    //  1  0.0000000000
    //  2  1.5707963268  2.0943951024
    //  4  1.8961188979  2.0045597550  1.9985707318
    //  8  1.9742316019  2.0002691699  1.9999831309  2.0000055500
    // 16  1.9935703438  2.0000165910  1.9999997525  2.0000000163  1.9999999946
    // 32  1.9983933610  2.0000010334  1.9999999962  2.0000000001  2.0000000000  2.0000000000
}
```

The first column creeps towards 2. With 32 panels its error is $-1.6 \times 10^{-3}$. The diagonal gets there much faster: the last entry agrees with 2 to all ten printed decimals. The whole table used 33 values of the sine, the values of the last row. Simpson's rule with the same values has the error $1.0 \times 10^{-6}$.

The table needs the even powers of @eq:qdr-euler-maclaurin. For $\sqrt{x}$ on $[0, 1]$ the error contains the power $h^{3/2}$, and the extrapolation removes powers that are not there. Its columns then improve little on the first one (@exr:qdr-root).

## Periodic functions

A dipole of the moment $p$ can turn in a plane, in the electric field $E$. Let $\theta$ be its angle from the field. In thermal equilibrium the Boltzmann factor $e^{\beta pE\cos\theta}$ weights each angle, where $1/\beta$ is $k_\mathrm{B}$ times the temperature. Every average of the dipole needs the integral of that factor over a full turn. With $\beta pE = 1$ it is

$$ Z = \int_0^{2\pi} e^{\cos\theta}\,\mathrm{d}\theta = 2\pi I_0(1) = 7.954926521, $$

where $I_0$ is a modified Bessel function. The integrand has the period $2\pi$, the length of the interval.

Now look at the constants of @eq:qdr-euler-maclaurin. Each is a difference of one derivative at the two ends. For a smooth function whose period is the length of the interval, every such difference is 0. So every term of the series vanishes, and the error of the trapezoid rule falls faster than any power of $h$. For an analytic periodic function it falls geometrically: each added panel divides it by about the same factor [@trefethen2014]. The test compares the two rules on $Z$:

```go file=examples/F5/quad/quad_test.go region=periodicexample
func ExampleTrapezoid_periodic() {
    f := func(x float64) float64 { return math.Exp(math.Cos(x)) }
    exact := 7.954926521012845 // 2π I_0(1)
    for _, n := range []int{4, 8, 12, 16} {
        fmt.Printf("%2d panels: trapezoid %10.3e, Simpson %10.3e\n", n,
            Trapezoid(f, 0, 2*math.Pi, n)-exact, Simpson(f, 0, 2*math.Pi, n)-exact)
    }
    // Output:
    //  4 panels: trapezoid  3.440e-02, Simpson -5.343e-01
    //  8 panels: trapezoid  1.252e-06, Simpson -1.146e-02
    // 12 panels: trapezoid  6.529e-12, Simpson -9.420e-05
    // 16 panels: trapezoid -8.882e-16, Simpson -4.172e-07
}
```

With 4 panels the trapezoid error is $3.4 \times 10^{-2}$. With 8 it is $1.3 \times 10^{-6}$, and with 16 it is round-off. Simpson's rule is worse in every row. By @eq:qdr-richardson it is $(4T(h/2) - T(h))/3$, and $T(h)$ is far worse than $T(h/2)$. The extrapolation assumes an error in $h^2$ that is not there, and it mixes in the larger error of $T(h)$. With 8 panels, $(4 \times 1.25 \times 10^{-6} - 3.44 \times 10^{-2})/3 = -0.0115$, the Simpson error in the table.

So for a smooth periodic integrand over a full period, use the trapezoid rule and nothing else. Averages over an orbit, over a cycle of an oscillation, or over all directions in a plane are of this kind. @sec:qdr-singular finds one more in the pendulum.

::: check chk:qdr-romberg
1. The trapezoid rule gives 1.896119 with 4 panels and 1.974232 with 8 panels for $\int_0^\pi \sin x\,\mathrm{d}x$. Compute $T_{3,1}$ by @eq:qdr-romberg, and compare with the table.
2. Why is the entry $T_{1,1}$ of Romberg's table exact for every cubic?
3. The trapezoid rule for $\int_0^{2\pi} \cos^2\theta\,\mathrm{d}\theta$ with 4 panels uses the values at 0, $\pi/2$, $\pi$ and $3\pi/2$, and $2\pi$. Compute it, and compare with the exact value $\pi$.
:::
