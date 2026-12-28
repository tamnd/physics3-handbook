---
title: The best step
---

The bottom rows of the table in @sec:drv-differences break the rule that a smaller step gives a smaller error. The cause is the arithmetic, not the theory. This section adds the round-off error to the truncation error and finds the step at which their sum is smallest.

## Round-off in a difference

The computer does not hold the exact values of $f$. Suppose each computed value has a relative error of at most $\epsilon_\mathrm{m}/2$, as a correctly rounded value does (@sec:flt-floats). Near $x$ its absolute error is then at most $\epsilon_\mathrm{m}\lvert f(x) \rvert/2$. The forward difference subtracts two such values. For a small $h$ they are close, and the subtraction itself is exact by the lemma of Sterbenz (@sec:flt-cancellation). But the errors that the two values brought with them remain. In the worst case they add, and the numerator is wrong by up to $\epsilon_\mathrm{m}\lvert f \rvert$. The division by $h$ then divides this error by $h$ as well.

So the forward difference carries a round-off error of up to $\epsilon_\mathrm{m}\lvert f \rvert/h$. It comes on top of the truncation error $h f''(\xi)/2$ of @eq:drv-forward-error. For a small $h$ we may take $f''$ at $x$, and the total error is then bounded by

$$ E_+(h) = \frac{h}{2}\lvert f'' \rvert + \frac{\epsilon_\mathrm{m}}{h}\lvert f \rvert. $$ {#eq:drv-forward-bound}

The first term falls as $h$ shrinks, and the second grows. On a graph with logarithmic axes each term is a straight line, with the slopes $+1$ and $-1$. Their sum has the shape of a V.

The bound is smallest where its derivative with respect to $h$ is zero, at $\lvert f'' \rvert/2 = \epsilon_\mathrm{m}\lvert f \rvert/h^2$. That gives the *best step* and the bound there,

$$ h_+ = \sqrt{\frac{2\epsilon_\mathrm{m}\lvert f \rvert}{\lvert f'' \rvert}}, \qquad E_+(h_+) = \sqrt{2\epsilon_\mathrm{m}\lvert f \rvert\,\lvert f'' \rvert}. $$ {#eq:drv-forward-best}

At the best step the two terms are equal. For the sine at 1 we have $\lvert f \rvert = \lvert f'' \rvert = \sin 1$. So $h_+ = \sqrt{2\epsilon_\mathrm{m}} = 2.11 \times 10^{-8}$, and the bound is $1.77 \times 10^{-8}$. Relative to $\cos 1 = 0.540$, that is $3.3 \times 10^{-8}$. The best forward difference has seven to eight correct digits, about half of the sixteen that a `float64` holds.

The central difference does better. Its numerator again carries a round-off error of up to $\epsilon_\mathrm{m}\lvert f \rvert$, but it is divided by $2h$. With the truncation error of @eq:drv-central-error, the bound is

$$ E_0(h) = \frac{h^2}{6}\lvert f''' \rvert + \frac{\epsilon_\mathrm{m}}{2h}\lvert f \rvert. $$ {#eq:drv-central-bound}

Its derivative with respect to $h$ is zero where $h\lvert f''' \rvert/3 = \epsilon_\mathrm{m}\lvert f \rvert/(2h^2)$. So

$$ h_0 = \left(\frac{3\epsilon_\mathrm{m}\lvert f \rvert}{2\lvert f''' \rvert}\right)^{1/3}, \qquad E_0(h_0) = \frac{h_0^2}{2}\lvert f''' \rvert. $$ {#eq:drv-central-best}

At $h_0$ the round-off term is twice the truncation term. For the sine at 1, $\lvert f''' \rvert = \cos 1$, and $h_0 = (1.5\,\epsilon_\mathrm{m}\tan 1)^{1/3} = 8.03 \times 10^{-6}$. The bound is $1.74 \times 10^{-11}$, a relative error of $3.2 \times 10^{-11}$. The best central difference has about ten and a half correct digits.

## The two V shapes

@fig:drv-vee plots the errors of both differences against the step, together with the two bounds. To the right of each best step, the dots follow the line of the truncation error, close below the bound. To the left, round-off takes over. There the dots scatter below the rising line of the bound, because the bound is a worst case. The errors of the two values of $f$ may partly cancel, and how much depends on the luck of the rounding.

::: figure fig:drv-vee {fig=f5-04-vee width=1 interactive=drv-best-step}
The size of the error of the forward difference (hollow dots) and the central difference (filled accent dots) of the sine at 1. The step $h$ runs from 1 down to $10^{-15}$ in steps of half a decade. The dashed lines are the bounds @eq:drv-forward-bound and @eq:drv-central-bound, and the dotted lines mark the best steps $2.11 \times 10^{-8}$ and $8.03 \times 10^{-6}$. The values come from another sine routine than the Go test, so in the round-off region they differ from its table. In the moving figure a slider sets the step, and the readout gives the number of correct digits that each bound allows.
:::

The luck shows when the same quotient is computed with two sine routines. The figure was drawn with a different one from the Go test. At $h = 10^{-8}$ the figure shows a forward error of $3.1 \times 10^{-10}$, where the test of @sec:drv-differences shows $-1.08 \times 10^{-8}$. Both lie inside the bound $E_+ = 1.77 \times 10^{-8}$. Below the best step the error is not predictable, only bounded.

The moving figure lets you slide the step along the axis. The readout gives the number of correct digits that each bound allows, $-\lg(E/\lvert f' \rvert)$. At $h = 10^{-2}$ the central difference already has 4.8 digits and the forward difference 2.1. At $h = 10^{-12}$ both are down to fewer than four.

## The best step in Go

The two best steps follow from @eq:drv-forward-best and @eq:drv-central-best. The Go code writes them with the constant `U`, which is $\epsilon_\mathrm{m}/2 = 2^{-53}$:

```go file=examples/F5/diff/diff.go region=beststep
// BestForward returns the step 2√(U|f|/|f2|) at which the forward difference
// has the smallest bound h|f2|/2 + 2U|f|/h on its error, and that bound. Here
// f and f2 are the function and its second derivative at x.
func BestForward(f, f2 float64) (h, e float64) {
    h = 2 * math.Sqrt(U*math.Abs(f)/math.Abs(f2))
    return h, h*math.Abs(f2)/2 + 2*U*math.Abs(f)/h
}

// BestCentral returns the step (3U|f|/|f3|)^(1/3) at which the central
// difference has the smallest bound h²|f3|/6 + U|f|/h on its error, and that
// bound. Here f and f3 are the function and its third derivative at x.
func BestCentral(f, f3 float64) (h, e float64) {
    h = math.Cbrt(3 * U * math.Abs(f) / math.Abs(f3))
    return h, h*h*math.Abs(f3)/6 + U*math.Abs(f)/h
}
```

The test takes the sine at 1 and compares each bound with the error at the best step:

```go file=examples/F5/diff/diff_test.go region=bestexample
func ExampleBestCentral() {
    d := math.Cos(1)
    h, e := BestForward(math.Sin(1), -math.Sin(1))
    fmt.Printf("forward: h = %.2e, bound %.2e, error %+.2e\n", h, e, Forward(math.Sin, 1, h)-d)
    h, e = BestCentral(math.Sin(1), -math.Cos(1))
    fmt.Printf("central: h = %.2e, bound %.2e, error %+.2e\n", h, e, Central(math.Sin, 1, h)-d)
    // Output:
    // forward: h = 2.11e-08, bound 1.77e-08, error -9.07e-09
    // central: h = 8.03e-06, bound 1.74e-11, error -8.40e-12
}
```

Both errors lie inside their bounds, at about half of each. The best central step gives an error about 1000 times smaller than the best forward step, with a step 380 times larger.

## Rules for the step

The best steps need $f''$ or $f'''$, which you do not know when you are estimating $f'$. In practice a rough size will do, since the bound is flat near its minimum. Suppose $f$ and its derivatives have about the same size, as for the sine at 1. Then the best steps are close to $\sqrt{\epsilon_\mathrm{m}} = 1.5 \times 10^{-8}$ for the forward difference and $\epsilon_\mathrm{m}^{1/3} = 6.1 \times 10^{-6}$ for the central one.

These numbers assume that $f$ changes on a scale of about 1 in $x$. If $f$ changes on a scale $L$, each derivative brings a factor of about $1/L$. The best steps then scale with $L$. A step must also be well above the gap between floats near $x$, which is about $\epsilon_\mathrm{m}\lvert x \rvert$; otherwise $x + h$ rounds to $x$. A common choice is $h = \sqrt{\epsilon_\mathrm{m}}\max(\lvert x \rvert, 1)$ for the forward difference and $\epsilon_\mathrm{m}^{1/3}\max(\lvert x \rvert, 1)$ for the central one. It assumes that $f$ changes on the scale of $\lvert x \rvert$ or of 1, whichever is larger.

## The step that the computer takes

The sum $x + h$ is itself rounded. Take $x = 1$ and $h = 10^{-10}$. The gap between 1 and the next float is $\epsilon_\mathrm{m} = 2.2 \times 10^{-16}$, so rounding can move $x + h$ by up to $1.1 \times 10^{-16}$. That changes the step by up to $1.1 \times 10^{-6}$ of itself. A quotient divided by $h$ would carry an extra relative error of that size.

So `Forward` divides by `xp - x`, the step between the two floats that it used. Let $x > 0$ and $0 < h \le x$. Then `xp` lies between $x$ and $2x$, and the lemma of Sterbenz makes `xp - x` exact. The quotient is then the exact slope between two floats, and only the values of $f$ carry round-off. The same holds for `Backward` and `Central`.

Measured data have no rounding at the sixteenth digit, but they have their own error. In the sprint of @sec:drv-differences each time is uncertain by 0.02 s. That plays the part of $\epsilon_\mathrm{m}\lvert f \rvert/2$ in @eq:drv-forward-bound. Relative to times of about 5 s it is $4 \times 10^{-3}$, more than $10^{13}$ times $\epsilon_\mathrm{m}/2$. So the best step for the splits is metres, not a hundred-millionth of the scale. The second half of the chapter returns to steps for noisy data.

::: check chk:drv-best-step
1. Show that the two terms of @eq:drv-forward-bound are equal at the step $h_+$ of @eq:drv-forward-best.
2. In single precision, `float32`, the machine epsilon is $2^{-23} = 1.19 \times 10^{-7}$. Find the best forward step for the sine at 1, and the number of correct digits it gives.
3. Someone uses $h = 10^{-12}$ for the central difference of the sine at 1. What error does @eq:drv-central-bound allow, and how does it compare with the table of @sec:drv-differences?
:::
