---
title: Gauss rules
---

A fit of a model to data may call one integral thousands of times, each time with new parameters. The heat capacity of a solid in Debye's model is such an integral. Here the integrand is a formula, not a table, and the computer can evaluate it at any point. Then the points need not be equally spaced, and placing them well gains more than adding more of them.

## Two points, four conditions

A rule with $n$ points has the form

$$ \int_{-1}^{1} f(t)\,\mathrm{d}t \approx \sum_{k=1}^{n} w_k f(t_k), $$ {#eq:qdr-gauss-form}

with the *nodes* $t_k$ and the *weights* $w_k$. The trapezoid and Simpson rules fix the nodes at equal steps and choose only the weights. If the nodes are free too, the rule has $2n$ numbers to choose. That is enough to make it exact for the $2n$ powers $1, t, \dots, t^{2n-1}$, and so for every polynomial of degree up to $2n - 1$.

Take $n = 2$. The rule must be exact for $1$, $t$, $t^2$ and $t^3$, whose integrals over $[-1, 1]$ are 2, 0, $\tfrac23$ and 0:

$$ w_1 + w_2 = 2, \quad w_1 t_1 + w_2 t_2 = 0, \quad w_1 t_1^2 + w_2 t_2^2 = \tfrac23, \quad w_1 t_1^3 + w_2 t_2^3 = 0. $$

Try a symmetric rule, with $t_2 = -t_1$ and $w_2 = w_1$. The second and fourth conditions then hold. The first gives $w_1 = w_2 = 1$. The third gives $2t_1^2 = \tfrac23$, so $t_1 = 1/\sqrt3 = 0.57735$. The rule

$$ \int_{-1}^{1} f(t)\,\mathrm{d}t \approx f\bigl(-1/\sqrt3\bigr) + f\bigl(1/\sqrt3\bigr) $$

uses two values and is exact for every cubic. Simpson's rule needs three values for the same.

## The nodes are roots of Legendre polynomials

For larger $n$ the equations are nonlinear, and a better route exists. The *Legendre polynomials* $P_0 = 1$, $P_1 = t$, $P_2 = (3t^2 - 1)/2$, and so on, are orthogonal on $[-1, 1]$. That is, $\int_{-1}^1 P_m P_n\,\mathrm{d}t = 0$ for $m \ne n$. So $P_n$ is orthogonal to every polynomial of degree below $n$. They follow from the recurrence

$$ (k + 1) P_{k+1}(t) = (2k + 1)\, t\, P_k(t) - k\, P_{k-1}(t). $$ {#eq:qdr-legendre}

The *Gauss-Legendre rule* with $n$ points takes the $n$ roots of $P_n$ as its nodes. Its weights are those that make it exact for every polynomial of degree below $n$. Why is it then exact up to the degree $2n - 1$? Let $p$ be such a polynomial. Divide $p$ by $P_n$, with the quotient $q$ and the remainder $r$:

$$ p = q P_n + r, $$

where $q$ and $r$ both have degree below $n$. The integral of $q P_n$ is 0, by the orthogonality. The rule gives 0 for $q P_n$ too, since $P_n$ vanishes at every node. That leaves $r$, and the rule is exact for $r$ by the choice of the weights. So the rule is exact for $p$.

The weights come out as

$$ w_k = \frac{2}{(1 - t_k^2)\, P_n'(t_k)^2}, $$ {#eq:qdr-gauss-weights}

all of them positive [@davis1984]. The proof is in math3:C1. Positive weights matter: a rule with negative weights can amplify the round-off in the values.

For a smooth function the rule is not exact, but its error is small. Let $f$ have a continuous derivative of the order $2n$ on $[a, b]$. Then the error of the $n$-point rule over $[a, b]$ is

$$ G_n - I = -\frac{(b - a)^{2n+1} (n!)^4}{(2n + 1)\,\bigl((2n)!\bigr)^3}\, f^{(2n)}(\xi) $$ {#eq:qdr-gauss-error}

for some $\xi$ in $[a, b]$. The factorials in the denominator grow fast. For a function whose derivatives stay moderate, the error falls faster than any fixed power of $1/n$.

## Nodes by Newton's method

The roots of $P_n$ have no formula for large $n$, but Newton's method finds them. The recurrence @eq:qdr-legendre gives $P_n(t)$, and with it the derivative $P_n'(t) = n(t P_n - P_{n-1})/(t^2 - 1)$. The $k$-th root lies close to $\cos\bigl(\pi(k + \tfrac34)/(n + \tfrac12)\bigr)$, counted from $k = 0$, and Newton's method starts there. To integrate over $[a, b]$, the rule maps $t$ to $x = (a + b)/2 + (b - a)t/2$ and multiplies by $(b - a)/2$. In Go:

```go file=examples/F5/quad/quad.go region=legendre
// Legendre returns P_n(x) and its derivative from the recurrence
// (k+1) P_{k+1} = (2k+1) x P_k - k P_{k-1}, for |x| < 1.
func Legendre(n int, x float64) (p, dp float64) {
    p0, p1 := 1.0, x
    if n == 0 {
        return 1, 0
    }
    for k := 1; k < n; k++ {
        p0, p1 = p1, (float64(2*k+1)*x*p1-float64(k)*p0)/float64(k+1)
    }
    return p1, float64(n) * (x*p1 - p0) / (x*x - 1)
}

// GaussNodes returns the n nodes and weights of the Gauss-Legendre rule on
// [-1, 1]. The nodes are the roots of P_n, found by Newton's method from the
// guesses cos(π(k + 3/4)/(n + 1/2)); the weights are 2/((1 - x²) P_n'(x)²).
func GaussNodes(n int) (x, w []float64) {
    x, w = make([]float64, n), make([]float64, n)
    for k := range n {
        r := math.Cos(math.Pi * (float64(k) + 0.75) / (float64(n) + 0.5))
        for range 100 {
            p, dp := Legendre(n, r)
            step := p / dp
            r -= step
            if math.Abs(step) < 1e-15 {
                break
            }
        }
        _, dp := Legendre(n, r)
        x[k], w[k] = r, 2/((1-r*r)*dp*dp)
    }
    return x, w
}

// Gauss returns the n-point Gauss-Legendre rule for the integral of f over
// [a, b], with the nodes mapped from [-1, 1] by x = (a + b)/2 + (b - a) t/2.
func Gauss(f func(float64) float64, a, b float64, n int) float64 {
    t, w := GaussNodes(n)
    c, r := (a+b)/2, (b-a)/2
    s := 0.0
    for k := range n {
        s += w[k] * f(c+r*t[k])
    }
    return r * s
}
```

The test prints the nodes and weights for two, three and four points:

```go file=examples/F5/quad/quad_test.go region=nodesexample
func ExampleGaussNodes() {
    for n := 2; n <= 4; n++ {
        x, w := GaussNodes(n)
        fmt.Printf("n = %d:", n)
        for k := range n {
            fmt.Printf("  (%.6f, %.6f)", x[k], w[k])
        }
        fmt.Println()
    }
    // Output:
    // n = 2:  (0.577350, 1.000000)  (-0.577350, 1.000000)
    // n = 3:  (0.774597, 0.555556)  (0.000000, 0.888889)  (-0.774597, 0.555556)
    // n = 4:  (0.861136, 0.347855)  (0.339981, 0.652145)  (-0.339981, 0.652145)  (-0.861136, 0.347855)
}
```

The two-point rule is the one found by hand. The three-point rule has the nodes 0 and $\pm\sqrt{3/5} = \pm 0.774597$, with the weights $\tfrac89$ and $\tfrac59$. The weights add to 2 in every row, the length of $[-1, 1]$. @fig:qdr-gauss shows the nodes as roots of $P_n$, and how they crowd towards the ends as $n$ grows.

::: figure fig:qdr-gauss {fig=f5-05-gauss width=1}
(a) The Legendre polynomial $P_4$ on $[-1, 1]$. Its four roots, marked by dots, are the nodes of the four-point Gauss rule. (b) The weights against the nodes for the Gauss rules with 4, 8 and 16 points. The nodes crowd towards the ends of the interval, where the weights are small.
:::

## Four rules on the sine

The test applies the rule to $\int_0^\pi \sin x\,\mathrm{d}x$ with 2, 4, 6 and 8 points:

```go file=examples/F5/quad/quad_test.go region=gaussexample
func ExampleGauss() {
    for n := 2; n <= 8; n += 2 {
        fmt.Printf("%d points: error %10.3e\n", n, Gauss(math.Sin, 0, math.Pi, n)-2)
    }
    // Output:
    // 2 points: error -6.418e-02
    // 4 points: error -1.577e-05
    // 6 points: error -5.227e-10
    // 8 points: error -4.219e-15
}
```

Two points give the error $-0.064$. @eq:qdr-gauss-error bounds it by $\pi^5 \times 16/(5 \times 24^3) = 0.071$ in size, since $\lvert \sin \xi \rvert \le 1$, and gives the right sign. Each two more points divide the error by 4000 or more. Eight points reach $4 \times 10^{-15}$, close to round-off.

@fig:qdr-errors compares the four rules by the number of values they use. With 9 values, the trapezoid error is $2.6 \times 10^{-2}$ and the Simpson error $2.7 \times 10^{-4}$. The diagonal of Romberg's table reaches $5.6 \times 10^{-6}$. The Gauss rule with 8 values reaches $4 \times 10^{-15}$. For a smooth integrand that can be evaluated anywhere, Gauss wins.

::: figure fig:qdr-errors {fig=f5-05-errors width=0.8 interactive=qdr-rules}
The size of the error of four rules for $\int_0^\pi \sin x\,\mathrm{d}x$ against the number of values of the sine they use, on log-log axes. The trapezoid and Simpson errors fall on lines of the slopes $-2$ and $-4$. The diagonal of Romberg's table and the Gauss rule fall faster than any line, until round-off stops the Gauss rule near $10^{-15}$.
:::

The win has conditions. The nodes are not equally spaced, so a Gauss rule cannot use samples taken at equal steps, such as the readings of the phone. The rules for $n$ and $2n$ points share almost no nodes. So an error estimate from two Gauss rules costs more values than one from two trapezoid rules. Library routines therefore pair a Gauss rule with a *Kronrod* rule that reuses its nodes [@press2007]. And the fast fall needs smooth derivatives. @sec:qdr-singular meets an integrand that is infinite at one end, and there the Gauss rule loses most of its lead.

::: check chk:qdr-gauss
1. Check that the two-point Gauss rule is exact for $t^2$ but not for $t^4$ on $[-1, 1]$. What does it give for $t^4$?
2. Use the three-point rule to find $\int_{-1}^{1} t^4\,\mathrm{d}t$, and compare with $\tfrac25$.
3. Map the two-point rule to $[0, 2]$. Where are the nodes, and what are the weights?
:::
