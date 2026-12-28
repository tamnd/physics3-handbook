---
title: The trapezoid and Simpson rules
---

The phone of the lab reports its acceleration every 0.01 s. Its velocity is the integral of those readings over time, and the samples are all there is. Between two readings the computer must guess the curve, and the simplest guess is a straight line. That guess is the trapezoid rule. This section finds its error, and the error of Simpson's rule, which guesses a parabola.

## Two rules

Cut the interval $[a, b]$ into $n$ panels of the width $h = (b - a)/n$, with the edges $x_i = a + ih$. Write $f_i$ for $f(x_i)$. The *trapezoid rule* replaces $f$ on each panel by the chord through its two ends. The area of one trapezoid is $h(f_{i-1} + f_i)/2$, and the sum over the panels is

$$ T(h) = h\Bigl( \tfrac12 f_0 + f_1 + f_2 + \dots + f_{n-1} + \tfrac12 f_n \Bigr). $$ {#eq:qdr-trapezoid}

*Simpson's rule* takes the panels in pairs, so $n$ must be even. It puts a parabola through the three values of each pair, and integrates the parabola. Over the pair from $x_0$ to $x_2$ that area is $h(f_0 + 4f_1 + f_2)/3$. The sum over the pairs is

$$ S(h) = \frac{h}{3}\Bigl( f_0 + 4f_1 + 2f_2 + 4f_3 + \dots + 2f_{n-2} + 4f_{n-1} + f_n \Bigr). $$ {#eq:qdr-simpson}

@fig:qdr-rules shows both rules for $\int_0^\pi \sin x\,\mathrm{d}x = 2$ with 4 panels. The chords lie below the curve, which bends down, so the trapezoid rule gives too little. The parabolas follow the curve so closely that the gap is hard to see.

::: figure fig:qdr-rules {fig=f5-05-rules width=1}
Two rules for $\int_0^\pi \sin x\,\mathrm{d}x = 2$ with 4 panels of the width $\pi/4$. (a) The trapezoid rule: a chord over each panel. The shaded gaps between the chords and the curve are the error, $-0.104$. (b) Simpson's rule: a parabola through the three points of each pair of panels. Its error is $+0.0046$.
:::

In Go the two rules read:

```go file=examples/F5/quad/quad.go region=rules
// Trapezoid returns the composite trapezoid rule for the integral of f over
// [a, b] with n panels of width h = (b - a)/n: h times the sum of the values,
// with the two end values counted half.
func Trapezoid(f func(float64) float64, a, b float64, n int) float64 {
    h := (b - a) / float64(n)
    s := (f(a) + f(b)) / 2
    for i := 1; i < n; i++ {
        s += f(a + float64(i)*h)
    }
    return h * s
}

// Simpson returns the composite Simpson rule with n panels, n even: the
// weights h/3 times 1, 4, 2, 4, ..., 2, 4, 1.
func Simpson(f func(float64) float64, a, b float64, n int) float64 {
    if n%2 != 0 {
        panic("quad: Simpson needs an even number of panels")
    }
    h := (b - a) / float64(n)
    s := f(a) + f(b)
    for i := 1; i < n; i++ {
        w := 2.0
        if i%2 == 1 {
            w = 4
        }
        s += w * f(a+float64(i)*h)
    }
    return h * s / 3
}
```

## The error of one panel

Where does the error come from? Take one panel of the trapezoid rule, with its middle at $m$. Let $f$ have a continuous fourth derivative on the panel. Write $s$ for the distance from the middle, and expand $f$ about $m$:

$$ f(m + s) = f(m) + s f'(m) + \frac{s^2}{2} f''(m) + \frac{s^3}{6} f'''(m) + \frac{s^4}{24} f''''(m) + \dots $$

Integrate this from $s = -h/2$ to $s = h/2$. The odd powers of $s$ integrate to 0 over the symmetric interval. The even powers give

$$ \int_{-h/2}^{h/2} f(m + s)\,\mathrm{d}s = h f(m) + \frac{h^3}{24} f''(m) + \frac{h^5}{1920} f''''(m) + \dots $$

The trapezoid uses the two ends, $s = \pm h/2$. In their sum the odd terms cancel too, and the even ones double:

$$ \frac{h}{2}\Bigl( f(m - \tfrac{h}{2}) + f(m + \tfrac{h}{2}) \Bigr) = h f(m) + \frac{h^3}{8} f''(m) + \frac{h^5}{384} f''''(m) + \dots $$

Subtract the integral from the trapezoid. The terms in $f(m)$ cancel. The first term that remains is $h^3 f''(m)/12$, since $\tfrac18 - \tfrac1{24} = \tfrac1{12}$. So one panel has the error $h^3 f''(m)/12$, up to a term in $h^5$.

## The error of the composite rules

Now add the errors of the $n$ panels. Each gives $h^3/12$ times $f''$ at its middle. The sum of $h f''(m_i)$ over the panels is close to $\int_a^b f''\,\mathrm{d}x$, which is $(b - a)$ times the mean of $f''$. So the total error is $h^2/12$ times that. With a bound in place of the approximation, the result is a theorem (math3:C1). Let $f''$ be continuous on $[a, b]$. Then

$$ T(h) - I = \frac{(b - a)\,h^2}{12} f''(\xi) $$ {#eq:qdr-trapezoid-error}

for some $\xi$ in $[a, b]$, where $I$ is the integral. The trapezoid rule has order 2. A curve that bends down has $f'' < 0$, and the rule gives too little, as in @fig:qdr-rules (a).

Simpson's rule cancels the term in $f''$ as well. A parabola through three points is exact for every cubic, so the first error comes from $f''''$. Let $f''''$ be continuous on $[a, b]$. Then

$$ S(h) - I = \frac{(b - a)\,h^4}{180} f''''(\xi) $$ {#eq:qdr-simpson-error}

for some $\xi$ in $[a, b]$. Simpson's rule has order 4. Halve $h$, and its error falls by 16, while the error of the trapezoid rule falls by 4.

The orders hold only when the derivatives exist. On $[0, 1]$, $\sqrt{x}$ has no second derivative at 0. When $h$ is halved, its trapezoid error falls by about 2.8, not by 4. The error of Simpson's rule falls by 2.8 too, not by 16 (@exr:qdr-root).

::: example ex:qdr-sine (The sine by two rules)
Find $\int_0^\pi \sin x\,\mathrm{d}x = 2$ by the trapezoid and Simpson rules with 4 to 64 panels. Compare the errors with @eq:qdr-trapezoid-error and @eq:qdr-simpson-error.

*By hand, 4 panels.* With $h = \pi/4$ the values are 0, 0.7071068, 1, 0.7071068 and 0. By @eq:qdr-trapezoid, $T = (\pi/4) \times 2.4142136 = 1.8961189$. By @eq:qdr-simpson, $S = (\pi/12) \times (4 \times 0.7071068 + 2 \times 1 + 4 \times 0.7071068) = 2.0045598$.

*Prediction.* Here $f'' = -\sin x$, with the mean $-2/\pi$ over $[0, \pi]$. Put that mean in place of $f''(\xi)$. Then @eq:qdr-trapezoid-error gives $T - I \approx -\pi \times (\pi/4)^2/12 \times 2/\pi = -0.103$. Likewise $f'''' = \sin x$ has the mean $2/\pi$, and @eq:qdr-simpson-error gives $S - I \approx +0.0042$.

*By computer.* The test prints the errors and the ratio of each error to the next:

```go file=examples/F5/quad/quad_test.go region=trapexample
func ExampleTrapezoid() {
    fmt.Println(" n   trapezoid error  ratio  Simpson error  ratio")
    var et, es float64
    for _, n := range []int{4, 8, 16, 32, 64} {
        t := Trapezoid(math.Sin, 0, math.Pi, n) - 2
        s := Simpson(math.Sin, 0, math.Pi, n) - 2
        if n == 4 {
            fmt.Printf("%2d  %10.3e             %10.3e\n", n, t, s)
        } else {
            fmt.Printf("%2d  %10.3e  %9.2f  %10.3e  %6.2f\n", n, t, et/t, s, es/s)
        }
        et, es = t, s
    }
    // Output:
    // n   trapezoid error  ratio  Simpson error  ratio
    //  4  -1.039e-01              4.560e-03
    //  8  -2.577e-02       4.03   2.692e-04   16.94
    // 16  -6.430e-03       4.01   1.659e-05   16.22
    // 32  -1.607e-03       4.00   1.033e-06   16.06
    // 64  -4.016e-04       4.00   6.453e-08   16.01
}
```

*Check.* With 4 panels, the errors are $-0.1039$ and $+0.00456$, close to the predictions. The signs agree too. The trapezoid ratios settle at 4.00 and the Simpson ratios at 16.0, as the orders 2 and 4 say. Simpson's rule with 8 panels beats the trapezoid rule with 64.
:::

## The error from two steps

The prediction used the exact $f''$, which a computer seldom has. Yet the error can be estimated from the rule itself. Compute $T(h)$ and $T(h/2)$. When $h$ is small, the error of each is close to $C h^2$ with the same $C$:

$$ T(h) \approx I + C h^2, \qquad T(h/2) \approx I + \tfrac14 C h^2. $$

Subtract the second from the first: $T(h) - T(h/2) \approx \tfrac34 C h^2$. The error of $T(h/2)$ is $\tfrac14 C h^2$, a third of that difference. So

$$ T(h/2) - I \approx \frac{T(h) - T(h/2)}{3}. $$ {#eq:qdr-two-step}

The estimate needs no exact value, only the order of the rule. For Simpson's rule the 3 becomes 15, since $2^4 - 1 = 15$. The test compares the estimate with the true error for the sine:

```go file=examples/F5/quad/quad_test.go region=twostepexample
func ExampleTrapezoid_twoSteps() {
    for _, n := range []int{4, 8, 16} {
        t1 := Trapezoid(math.Sin, 0, math.Pi, n)
        t2 := Trapezoid(math.Sin, 0, math.Pi, 2*n)
        fmt.Printf("%2d and %2d panels: estimate %.4e, true error %.4e\n", n, 2*n, (t1-t2)/3, t2-2)
    }
    // Output:
    //  4 and  8 panels: estimate -2.6038e-02, true error -2.5768e-02
    //  8 and 16 panels: estimate -6.4462e-03, true error -6.4297e-03
    // 16 and 32 panels: estimate -1.6077e-03, true error -1.6066e-03
}
```

With 4 and 8 panels the estimate is $-0.02604$, and the true error of $T$ with 8 panels is $-0.02577$. They agree to about 1 percent. With 16 and 32 panels they agree to 0.07 percent. A program can halve $h$ until the estimate falls below a tolerance. With samples taken at a fixed step, $h$ cannot be halved. Then use every second sample for $T(2h)$, and all of them for $T(h)$.

The estimate is also a correction. Subtract it from $T(h/2)$, and the result is better than either. @sec:qdr-romberg shows that this correction is Simpson's rule, and builds on it.

::: check chk:qdr-trapezoid
1. Find $\int_0^2 x^3\,\mathrm{d}x$ by the trapezoid rule with 2 panels and by Simpson's rule with 2 panels. Which one is exact, and why?
2. For $\int_0^1 e^{-x^2}\,\mathrm{d}x$, the trapezoid rule gives 0.742984 with 4 panels and 0.745866 with 8 panels. Estimate the error of the second result.
3. A rule has the error $C h^4$. By how much does the error fall when the number of panels grows from 10 to 30?
:::
