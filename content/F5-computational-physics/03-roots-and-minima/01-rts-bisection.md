---
title: Bisection
---

A *root* of a function $f$ is a number $r$ with $f(r) = 0$. Any equation in one unknown can be put in this form. Kepler's equation for Encke on 1 January 2027 becomes

$$ f(E) = E - e\sin E - M = 0, $$ {#eq:rts-kepler-f}

with $e = 0.8470858$ and $M = -0.209720$. Here $M$ is the mean anomaly $347.98°$ of the opening, taken as $347.98° - 360°$ and turned into radians. The function `kepler2027` of the tests builds this $f$ from the orbit of `kepler.go`. The safest way to find its root is also the oldest.

## The bracket

Bisection needs a *bracket*: two numbers $a < b$ at which $f$ has opposite signs. The rule that makes a bracket useful is the intermediate value theorem (math3:N1). If $f$ is continuous on $[a, b]$ and $f(a)$ and $f(b)$ have opposite signs, then $f$ has at least one root between $a$ and $b$. Both conditions matter. The function $1/x$ is negative at $-1$ and positive at 2, but it has no root; it is not continuous at 0. A bracket can also hold three roots, or five, and bisection then finds one of them.

For Kepler's equation a bracket is easy to find. At $E = -\pi$ the sine is 0, so $f(-\pi) = -\pi - M = -2.932$. At $E = 0$, $f(0) = -M = 0.2097$. The two signs differ, so a root lies in $[-\pi, 0]$. The derivative $f'(E) = 1 - e\cos E$ is positive for every $E$ when $e < 1$. So $f$ rises steadily, and the root is the only one.

## Halving

Bisection takes the midpoint $m = (a + b)/2$ and looks at the sign of $f(m)$. If it matches the sign of $f(a)$, the root lies in $[m, b]$, and $m$ becomes the new $a$. Otherwise the root lies in $[a, m]$, and $m$ becomes the new $b$. Either way the bracket is half as long. @fig:rts-bisection shows the first four steps for Kepler's equation. The first midpoint is $-1.5708$, where $f = -0.5140$, so the bracket becomes $[-1.5708, 0]$. The second midpoint is $-0.7854$, where $f = 0.0233$, so the bracket becomes $[-1.5708, -0.7854]$. Two more steps give $[-0.9817, -0.7854]$, a sixteenth of the first bracket.

::: figure fig:rts-bisection {fig=f5-03-bisection width=1}
Bisection on Kepler's equation for Encke on 1 January 2027, $f(E) = E - e\sin E - M$ with $e = 0.84709$ and $M = -0.20972$. The curve is $f$, and the dot on the axis is its root, $E = -0.8411$. The five bars below the graph are the brackets before the first step and after each of the first four, from $[-\pi, 0]$ down to $[-0.9817, -0.7854]$. The tick on each bar marks its midpoint, where $f$ is evaluated next.
:::

In Go:

```go file=examples/F5/roots/roots.go region=bisect
// Bisect halves the bracket [a, b] until it is no longer than tol, and returns
// its midpoint and the number of halvings. f(a) and f(b) must differ in sign.
func Bisect(f func(float64) float64, a, b, tol float64) (float64, int, error) {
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
    n := 0
    for b-a > tol {
        m := a + (b-a)/2
        if m <= a || m >= b {
            break // no float64 left between a and b
        }
        fm := f(m)
        n++
        if fm == 0 {
            return m, n, nil
        }
        if (fm > 0) == (fa > 0) {
            a, fa = m, fm
        } else {
            b = m
        }
    }
    return a + (b-a)/2, n, nil
}
```

Three details are worth a look. The test `(fm > 0) == (fa > 0)` compares signs without multiplying. The product `fa*fm` of two values near $10^{-200}$ would underflow to 0 and lose the sign. The function refuses an interval with no sign change and returns `ErrBracket`, because halving it would give a wrong answer with no warning. And the loop stops when no `float64` lies between $a$ and $b$, so it cannot run for ever, whatever `tol` is.

## How fast it converges

After $n$ halvings the bracket has length $(b - a)/2^n$. The root lies in it, and the midpoint is at most half the length away. So the error of the midpoint after $n$ halvings obeys

$$ \lvert x_n - r \rvert \le \frac{b - a}{2^{n+1}}. $$ {#eq:rts-bisect-bound}

This bound holds for any continuous $f$ with a sign change at the ends; no derivative appears in it. The bound halves at each step. A method whose error shrinks by a fixed factor at each step converges *linearly*, and bisection does so with the factor 1/2. It gains one binary digit a step. Since $\log_2 10 = 3.32$, it gains a decimal digit every 3.32 steps.

The bound tells you in advance how many steps you need. The loop of `Bisect` runs until $(b - a)/2^n \le \mathrm{tol}$. That means $2^n \ge (b - a)/\mathrm{tol}$, so

$$ n = \left\lceil \log_2 \frac{b - a}{\mathrm{tol}} \right\rceil. $$ {#eq:rts-bisect-steps}

For the bracket $[-\pi, 0]$ and $\mathrm{tol} = 10^{-12}$, $\log_2(\pi \times 10^{12}) = 41.51$, so $n = 42$. The test agrees:

```go file=examples/F5/roots/roots_test.go region=bisectexample
func ExampleBisect() {
    f, _, m := kepler2027()
    fmt.Printf("M = %.6f\n", m)
    for _, tol := range []float64{1e-12, 0} {
        x, n, err := Bisect(f, -math.Pi, 0, tol)
        fmt.Printf("tol %g: E = %.15f after %d halvings, %v\n", tol, x, n, err)
    }
    // Output:
    // M = -0.209720
    // tol 1e-12: E = -0.841141184491239 after 42 halvings, <nil>
    // tol 0: E = -0.841141184491346 after 51 halvings, <nil>
}
```

The last bracket has length $\pi/2^{42} = 7.1 \times 10^{-13}$. The midpoint is $1.08 \times 10^{-13}$ from the root, inside the bound of $3.6 \times 10^{-13}$. So the eccentric anomaly is $E = -0.841141184491$, or $311.81°$, with every printed digit right.

## When to stop

A tolerance must be one that the arithmetic can reach. Near $E = -0.84$ the gap between floats is $2^{-53} = 1.1 \times 10^{-16}$ (@sec:flt-floats). No bracket can be shorter than one gap. With $\mathrm{tol} = 0$, the second line of the test, the loop would halve until no float is left between $a$ and $b$. It stops sooner. At the 51st midpoint the computed $f$ is exactly 0, and the function returns that point. It agrees with the root to all 15 printed digits.

The computed $f$ is itself rounded. Near the root, the terms $E$, $e\sin E$ and $M$ each carry an error of about $10^{-16}$, and their sum is close to 0. So the computed sign of $f$ can be wrong anywhere that the true $\lvert f \rvert$ is below about $10^{-16}$. Since $f' = 0.435$ there, that band is a few times $10^{-16}$ wide in $E$. Inside it no method can tell which side of the root it is on. A sound rule is to stop when the bracket is a few gaps wide. For a root near $\lvert r \rvert$, use a tolerance no smaller than about $4\epsilon_\mathrm{m}\lvert r \rvert$.

A fixed absolute tolerance can fail for large roots. Near $10^{6}$ the gap is $1.2 \times 10^{-10}$, so a tolerance of $10^{-12}$ is out of reach. `Bisect` still stops, by its test for an empty bracket, but the tolerance has lost its meaning. For a root of unknown size, a mixed tolerance $\mathrm{tol} = t_\mathrm{a} + t_\mathrm{r}\lvert x \rvert$ works, with an absolute part $t_\mathrm{a}$ and a relative part $t_\mathrm{r}$.

## What bisection cannot do

Bisection needs a sign change. A double root, as $f(x) = (x - 1)^2$ at 1, touches the axis without crossing it, and no bracket exists. Roots in the complex plane and systems of several equations have no bracket either. To find a bracket at all, you can step along $x$ and watch for a change of sign. A step that is too large can jump over two close roots, as the sign changes twice between the samples.

Within its conditions bisection never fails, and its cost is known in advance. Forty-two halvings, each with one evaluation of $f$, are cheap when $f$ takes a microsecond. It is costly when each $f$ is a simulation that runs for an hour. The next section finds a method that needs only seven steps.

::: check chk:rts-bisection
1. Bisect $f(x) = x^2 - 2$ on $[1, 2]$ by hand for three steps. What is the bracket after each step, and how far can its midpoint be from $\sqrt2$?
2. How many halvings take a bracket of length 1 down to $10^{-6}$? Down to $10^{-9}$?
3. Bisection is started on $1/x$ over $[-1, 2]$. What does it return, and why is that not a root?
:::
