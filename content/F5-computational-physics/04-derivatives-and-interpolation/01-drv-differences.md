---
title: Difference quotients
---

The derivative of $f$ at $x$ is a limit,

$$ f'(x) = \lim_{h \to 0} \frac{f(x + h) - f(x)}{h}. $$ {#eq:drv-limit}

A computer cannot take a limit. It can evaluate the quotient for one small $h$, and the question is how far that value lies from the limit. This section answers the question for three quotients, with Taylor's theorem.

## Three quotients

The quotient of @eq:drv-limit with a fixed step $h > 0$ is the *forward difference*,

$$ D_+ f(x) = \frac{f(x + h) - f(x)}{h}. $$ {#eq:drv-forward}

It uses the point $x$ and a point ahead of it. The *backward difference* uses a point behind,

$$ D_- f(x) = \frac{f(x) - f(x - h)}{h}. $$ {#eq:drv-backward}

The *central difference* uses one point on each side and skips $x$ itself,

$$ D_0 f(x) = \frac{f(x + h) - f(x - h)}{2h}. $$ {#eq:drv-central}

Each quotient is the slope of a secant, a straight line through two points of the curve. @fig:drv-secants draws the three secants for $f = \sin$ at $x = 1$ with the large step $h = 0.7$. The tangent has the slope $\cos 1 = 0.540$. The forward secant has the slope 0.215, and the backward secant 0.780. The central secant has the slope 0.497, the closest of the three.

::: figure fig:drv-secants {fig=f5-04-secants width=1}
The three difference quotients of $f = \sin$ at $x = 1$ with the step $h = 0.7$, drawn as secants. The tangent at $x$ has the slope $\cos 1 = 0.540$. The forward secant through $x$ and $x + h$ has the slope 0.215, and the backward secant through $x - h$ and $x$ has 0.780. The central secant through $x - h$ and $x + h$ has 0.497. It runs nearly parallel to the tangent, although it misses the point of tangency.
:::

The curve bends down near $x = 1$. So the forward secant is less steep than the tangent, and the backward secant is steeper. Their errors have opposite signs, and they nearly cancel in the mean. The mean of the two is the central difference exactly, since $(D_+ f + D_- f)/2 = (f(x + h) - f(x - h))/(2h)$.

## The error from Taylor's theorem

Taylor's theorem with the Lagrange remainder (math3:N1) gives the error of each quotient. Let $f''$ be continuous on $[x, x + h]$. Then

$$ f(x + h) = f(x) + h f'(x) + \frac{h^2}{2} f''(\xi) $$

for some $\xi$ between $x$ and $x + h$. Subtract $f(x)$ from both sides and divide by $h$. The left side becomes $D_+ f(x)$, so

$$ D_+ f(x) - f'(x) = \frac{h}{2} f''(\xi). $$ {#eq:drv-forward-error}

The error of the forward difference is proportional to $h$ when $h$ is small. Halving $h$ halves it. As $h \to 0$, $\xi$ tends to $x$, and the error tends to $h f''(x)/2$. For the sine at 1, $f''(1) = -\sin 1 = -0.841$. So with $h = 0.1$ the error should be close to $-0.0421$. The backward difference has the same error with the opposite sign, $-h f''(\xi')/2$, for some $\xi'$ in $[x - h, x]$.

For the central difference, expand both points to third order. Let $f'''$ be continuous on $[x - h, x + h]$. Then

$$ f(x \pm h) = f(x) \pm h f'(x) + \frac{h^2}{2} f''(x) \pm \frac{h^3}{6} f'''(\xi_\pm), $$

with $\xi_+$ in $[x, x + h]$ and $\xi_-$ in $[x - h, x]$. Subtract the expansion of $f(x - h)$ from that of $f(x + h)$. The terms in $f(x)$ and in $h^2$ cancel, and

$$ f(x + h) - f(x - h) = 2h f'(x) + \frac{h^3}{6}\bigl(f'''(\xi_+) + f'''(\xi_-)\bigr). $$

The mean of $f'''(\xi_+)$ and $f'''(\xi_-)$ lies between the two values. By the intermediate value theorem, it equals $f'''(\xi)$ for some $\xi$ in $[x - h, x + h]$. Divide by $2h$:

$$ D_0 f(x) - f'(x) = \frac{h^2}{6} f'''(\xi). $$ {#eq:drv-central-error}

The terms in $h^2$ cancelled because the two points sit symmetrically about $x$. So the error of the central difference is proportional to $h^2$, and halving $h$ makes it four times smaller.

A method whose error behaves as $C h^p$ for small $h$ has the *order* $p$. The forward and backward differences have order 1, and the central difference has order 2. The order tells how fast the error falls as $h$ shrinks. It does not tell how large the error is at a given $h$, which also depends on $C$.

The order holds only when $f$ has the derivatives that the expansion uses. Take $f(x) = x\lvert x \rvert$ at $x = 0$, where $f'(0) = 0$. Its second derivative jumps from $-2$ to 2 at 0, and $f'''(0)$ does not exist. The central difference gives $(h^2 - (-h^2))/(2h) = h$. Its error is $h$, of order 1, not 2.

## The sine at 1

In Go the three quotients read:

```go file=examples/F5/diff/diff.go region=diffs
// Forward returns the forward difference (f(x+h) - f(x))/h, an estimate of f'(x)
// whose error is of order h. It divides by the step between the two floats
// that it uses, which can differ a little from h.
func Forward(f func(float64) float64, x, h float64) float64 {
    xp := x + h
    return (f(xp) - f(x)) / (xp - x)
}

// Backward returns the backward difference (f(x) - f(x-h))/h, with an error of
// order h.
func Backward(f func(float64) float64, x, h float64) float64 {
    xm := x - h
    return (f(x) - f(xm)) / (x - xm)
}

// Central returns the central difference (f(x+h) - f(x-h))/(2h), with an error
// of order h².
func Central(f func(float64) float64, x, h float64) float64 {
    xp, xm := x+h, x-h
    return (f(xp) - f(xm)) / (xp - xm)
}
```

Each function divides by the distance between the two floats it used, not by $h$. @sec:drv-best-step explains why. The test runs the forward and the central difference of the sine at 1, with $h$ from $10^{-1}$ down to $10^{-12}$. It prints the error of each, the computed value minus $\cos 1$:

```go file=examples/F5/diff/diff_test.go region=sinexample
func ExampleCentral() {
    d := math.Cos(1) // the exact derivative of sin at 1
    fmt.Println("h       forward     central")
    for k := 1; k <= 12; k++ {
        h := math.Pow(10, -float64(k))
        ef := Forward(math.Sin, 1, h) - d
        ec := Central(math.Sin, 1, h) - d
        fmt.Printf("1e-%02d  %+.2e  %+.2e\n", k, ef, ec)
    }
    // Output:
    // h       forward     central
    // 1e-01  -4.29e-02  -9.00e-04
    // 1e-02  -4.22e-03  -9.00e-06
    // 1e-03  -4.21e-04  -9.01e-08
    // 1e-04  -4.21e-05  -9.00e-10
    // 1e-05  -4.21e-06  -1.17e-11
    // 1e-06  -4.21e-07  +4.22e-11
    // 1e-07  -4.21e-08  -2.10e-10
    // 1e-08  -1.08e-08  +2.87e-09
    // 1e-09  -1.03e-07  -7.32e-08
    // 1e-10  -1.03e-07  -1.03e-07
    // 1e-11  -1.21e-06  -1.21e-06
    // 1e-12  -1.16e-04  -3.03e-05
}
```

The top rows follow the theory. At $h = 0.1$ the forward error is $-0.0429$, close to the predicted $-0.0421$. The next term of the series, $h^2 f'''(1)/6 = -0.0009$, makes up most of the gap. Down to $h = 10^{-7}$, each row divides the forward error by about 10. The central error at $h = 0.1$ is $-9.00 \times 10^{-4}$, and @eq:drv-central-error predicts $-h^2\cos 1/6 = -9.005 \times 10^{-4}$. Down to $h = 10^{-4}$, each row divides it by 100.

Then the pattern breaks. The central error at $h = 10^{-6}$ is larger than at $10^{-5}$, and its sign is wrong. The forward error falls only down to $h = 10^{-8}$. Below that, both errors tend to grow as $h$ shrinks. These rows are the subject of @sec:drv-best-step.

## The second difference

An acceleration is a second derivative. To estimate it, add the expansions of $f(x + h)$ and $f(x - h)$, now to fourth order. Let $f''''$ be continuous on $[x - h, x + h]$. The odd terms cancel, and the two remainders combine as before into one value $f''''(\xi)$:

$$ f(x + h) + f(x - h) = 2f(x) + h^2 f''(x) + \frac{h^4}{12} f''''(\xi). $$

Subtract $2f(x)$ and divide by $h^2$. The result is the *central second difference* and its error,

$$ D^2 f(x) = \frac{f(x + h) - 2f(x) + f(x - h)}{h^2} = f''(x) + \frac{h^2}{12} f''''(\xi). $$ {#eq:drv-second}

It has order 2. It is also the difference of the two first differences, $D^2 f = (D_+ f - D_- f)/h$. In Go:

```go file=examples/F5/diff/diff.go region=second
// Second returns the central second difference (f(x+h) - 2f(x) + f(x-h))/h²,
// an estimate of the second derivative with an error of order h².
func Second(f func(float64) float64, x, h float64) float64 {
    return (f(x+h) - 2*f(x) + f(x-h)) / (h * h)
}
```

For the sine at 1 the exact value is $-\sin 1$. The test prints the error for six steps:

```go file=examples/F5/diff/diff_test.go region=secondexample
func ExampleSecond() {
    for k := 1; k <= 6; k++ {
        h := math.Pow(10, -float64(k))
        fmt.Printf("1e-%d  %+.2e\n", k, Second(math.Sin, 1, h)+math.Sin(1))
    }
    // Output:
    // 1e-1  +7.01e-04
    // 1e-2  +7.01e-06
    // 1e-3  +7.01e-08
    // 1e-4  +3.03e-09
    // 1e-5  +7.58e-07
    // 1e-6  -7.81e-05
}
```

At $h = 0.1$ the error is $+7.01 \times 10^{-4}$, as $h^2\sin 1/12$ predicts. Down to $h = 10^{-3}$ it falls by 100 a row. At $10^{-4}$ it is $3.03 \times 10^{-9}$, about four times the predicted $7.0 \times 10^{-10}$. At $10^{-6}$ it has grown to $-7.81 \times 10^{-5}$. The second difference breaks down at a larger step than the first, because it divides by $h^2$.

## The sprinter at 50 m

The record of the opening gives the time $t$ at each mark $x$, so it gives $t(x)$ rather than $x(t)$. Its derivative $\mathrm{d}t/\mathrm{d}x$ is the time per metre, and the speed is $v = 1/(\mathrm{d}t/\mathrm{d}x)$. That holds wherever $v > 0$, which is true once the sprinter has left the blocks. With the step $h = 10$ m, the three quotients at 50 m give

$$ \begin{aligned} D_+ t &= \frac{6.29 - 5.47}{10}\ \mathrm{s/m} = 0.0820\ \mathrm{s/m}, \\ D_- t &= \frac{5.47 - 4.64}{10}\ \mathrm{s/m} = 0.0830\ \mathrm{s/m}, \\ D_0 t &= \frac{6.29 - 4.64}{20}\ \mathrm{s/m} = 0.0825\ \mathrm{s/m}. \end{aligned} $$

Their inverses are the speeds 12.20, 12.05 and 12.12 m/s. The function `Splits` reads the times from the data set. The test prints the mean speeds of @fig:drv-opening (b) and the three speeds at 50 m:

```go file=examples/F5/diff/diff_test.go region=splitsexample
func ExampleSplits() {
    x, t, err := Splits("../../../data/M1/berlin-2009-100m/extract/splits_10m.csv", "Bolt")
    if err != nil {
        fmt.Println(err)
        return
    }
    time := func(xx float64) float64 { return t[int(math.Round(xx/10))] } // t(x) at the marks
    for k := 0; k+1 < len(x); k++ {
        fmt.Printf("%.0f m: %.2f m/s\n", (x[k]+x[k+1])/2, (x[k+1]-x[k])/(t[k+1]-t[k]))
    }
    fmt.Printf("at 50 m: forward %.2f, backward %.2f, central %.2f m/s\n",
        1/Forward(time, 50, 10), 1/Backward(time, 50, 10), 1/Central(time, 50, 10))
    // Output:
    // 5 m: 5.77 m/s
    // 15 m: 10.00 m/s
    // 25 m: 11.11 m/s
    // 35 m: 11.63 m/s
    // 45 m: 12.05 m/s
    // 55 m: 12.20 m/s
    // 65 m: 12.35 m/s
    // 75 m: 12.20 m/s
    // 85 m: 12.20 m/s
    // 95 m: 11.90 m/s
    // at 50 m: forward 12.20, backward 12.05, central 12.12 m/s
}
```

Here the errors of the data matter more than the order. The report gives 0.02 s for each time [@graubner2011], which we take as a standard uncertainty $u(t)$. We also take the errors of different marks as independent. An error common to all the times, such as a delay of the start signal, then does no harm. It shifts every time by the same amount and cancels in every difference.

A speed $v = h/\Delta t$ has the relative uncertainty $u(v)/v = u(\Delta t)/\Delta t$. The difference of two independent times has $u(\Delta t) = \sqrt2 \times 0.02$ s $= 0.028$ s. So the forward speed is $12.20 \pm 0.42$ m/s, and the backward speed is $12.05 \pm 0.41$ m/s. The central speed is $12.12 \pm 0.21$ m/s. Its uncertainty is half as large, because the same $u(\Delta t)$ is divided by a time twice as long.

The laser record shows that Bolt reached 99 percent of his top speed, 12.22 m/s, at 51.27 m [@graubner2011]. So at 50 m he ran a little slower than 12.22 m/s. All three estimates agree with that within their uncertainties. The central one has the smallest uncertainty, and its truncation error is of order $h^2$ rather than $h$.

The mean of the forward and backward speeds is 12.12 m/s, the same as the central speed to four digits. What is its uncertainty? The two speeds share the time at 50 m. An error that makes $t(50)$ too large makes the forward speed too large and the backward speed too small. The two speeds are therefore correlated. Their covariance is $-v_+^2 v_-^2 u^2(t)/h^2 = -0.086$ (m/s)$^2$, where $v_+$ and $v_-$ are the forward and backward speeds. That is a correlation of $-1/2$.

If you ignore the covariance, the mean has the uncertainty $\sqrt{0.42^2 + 0.41^2}/2 = 0.29$ m/s. With it, the variance of the mean is $(0.42^2 + 0.41^2 - 2 \times 0.086)/4$, and the uncertainty is 0.21 m/s. That is the uncertainty of the central speed, as it should be. The error of $t(50)$ cancels in the mean to first order, and only the times at 40 m and 60 m remain.

::: check chk:drv-differences
1. Find $D_+ f$, $D_- f$ and $D_0 f$ for $f(x) = x^2$ at $x = 3$ with $h = 0.5$. Which one equals $f'(3) = 6$, and why?
2. The central error for the sine at 1 is $-9.00 \times 10^{-6}$ at $h = 0.01$. Predict it at $h = 0.001$ from the order, and compare with the table.
3. Why can the record not give Bolt's speed at the line by a central difference? Which quotient can it use there, and what speed does it give?
:::
