---
title: Richardson extrapolation
---

The best central difference of the sine at 1 has ten and a half correct digits. No step can be relied on to do better. Round-off sets the floor, and a smaller step only raises it. To go further you need a smaller truncation error at a step that is not small. The error of @eq:drv-central-error is known up to a constant, and that is enough to cancel it.

## Cancelling the leading term

Let $f$ have continuous derivatives up to the order $2k + 3$ near $x$. Expand $f(x + h)$ and $f(x - h)$ in Taylor series, as in @sec:drv-differences, and keep more terms. The even powers of $h$ cancel in the difference, so only even powers survive in the error:

$$ D_0 f(x; h) = f'(x) + c_1 h^2 + c_2 h^4 + \dots + c_k h^{2k} + O(h^{2k+2}). $$ {#eq:drv-even}

Here $D_0 f(x; h)$ is the central difference with the step $h$, and $c_j = f^{(2j+1)}(x)/(2j + 1)!$. The constants depend on $f$ and $x$ but not on $h$. That is all the method needs.

Write @eq:drv-even for the steps $h$ and $h/2$. In the second, the term in $h^2$ is four times smaller:

$$ \begin{aligned} D_0 f(x; h) &= f'(x) + c_1 h^2 + c_2 h^4 + \dots, \\ D_0 f(x; h/2) &= f'(x) + \tfrac14 c_1 h^2 + \tfrac1{16} c_2 h^4 + \dots \end{aligned} $$

Multiply the second line by 4 and subtract the first. The terms in $c_1$ cancel, and $3f'(x)$ remains, with an error of order $h^4$. Divide by 3:

$$ D_0 f(x; h/2) + \frac{D_0 f(x; h/2) - D_0 f(x; h)}{3} = f'(x) - \frac14 c_2 h^4 + \dots $$ {#eq:drv-richardson-step}

Two central differences of order 2 give an estimate of order 4. This is *Richardson extrapolation*. The name says what it does: it extends the results at two steps to the value at the step 0. The method needs the form of @eq:drv-even, with a known power of $h$. It does not need the constants $c_j$.

## The table

The step can be repeated. Let $T_{i,0}$ be the central difference with the step $h/2^i$. Each further column removes the next even power:

$$ T_{i,j} = T_{i,j-1} + \frac{T_{i,j-1} - T_{i-1,j-1}}{4^j - 1}, \qquad 1 \le j \le i. $$ {#eq:drv-richardson-table}

The entry $T_{i,j}$ has an error of order $h^{2j+2}$, if $f$ has the derivatives that @eq:drv-even needs. For $j = 1$ the rule is @eq:drv-richardson-step. In Go:

```go file=examples/F5/diff/diff.go region=richardson
// Richardson returns the table of Richardson extrapolation of the central
// difference. Row i starts with the central difference at the step h/2^i, and
// the entry in column j removes the term in h^(2j):
// T[i][j] = T[i][j-1] + (T[i][j-1] - T[i-1][j-1])/(4^j - 1).
func Richardson(f func(float64) float64, x, h float64, n int) [][]float64 {
    t := make([][]float64, n)
    for i := range t {
        t[i] = make([]float64, i+1)
        t[i][0] = Central(f, x, h)
        for j := 1; j <= i; j++ {
            q := math.Pow(4, float64(j)) - 1
            t[i][j] = t[i][j-1] + (t[i][j-1]-t[i-1][j-1])/q
        }
        h /= 2
    }
    return t
}
```

The test builds five rows for the sine at 1, starting from $h = 0.4$. It prints the error of each entry:

```go file=examples/F5/diff/diff_test.go region=richexample
func ExampleRichardson() {
    d := math.Cos(1)
    for _, row := range Richardson(math.Sin, 1, 0.4, 5) {
        s := make([]string, len(row))
        for j, v := range row {
            s[j] = fmt.Sprintf("%+.2e", v-d)
        }
        fmt.Println(strings.Join(s, "  "))
    }
    // Output:
    // -1.43e-02
    // -3.59e-03  -2.87e-05
    // -9.00e-04  -1.80e-06  -6.84e-09
    // -2.25e-04  -1.13e-07  -1.07e-10  -2.39e-13
    // -5.63e-05  -7.03e-09  -1.67e-12  -6.66e-16  +2.22e-16
}
```

Down the first column the error falls by 4 a row, as $h^2$ does. Down the second it falls by 16, and down the third by 64. The first entry of the second column is $-2.87 \times 10^{-5}$. @eq:drv-richardson-step predicts $-c_2 h^4/4$ with $c_2 = \cos 1/120$ and $h = 0.4$, which is $-2.88 \times 10^{-5}$.

In the last row the fourth entry is wrong by $6.66 \times 10^{-16}$, six gaps between floats near 0.54, and the fifth by two gaps. The smallest step of the row is 0.025, three thousand times the best central step of @sec:drv-best-step. At such a step the round-off of each central difference is small, at most $\epsilon_\mathrm{m}\lvert f \rvert/(2h) = 3.7 \times 10^{-15}$. The table spends ten evaluations of the sine and gains about four digits over the best single difference.

The extrapolation does amplify round-off a little. Each new entry is a combination of two old ones, with the weights $4^j/(4^j - 1)$ and $-1/(4^j - 1)$. The sum of their sizes is $(4^j + 1)/(4^j - 1)$, which is $5/3$ for $j = 1$ and closer to 1 after that. Over three columns, round-off can grow by at most a factor of 1.95.

@fig:drv-richardson shows the first four columns of a longer table, eleven rows from $h = 0.8$. On logarithmic axes each column falls along a line, with the slopes 2, 4, 6 and 8. The extrapolated columns soon reach round-off, near $10^{-15}$. At the smallest steps the round-off grows again, as in @fig:drv-vee.

::: figure fig:drv-richardson {fig=f5-04-richardson width=1}
The size of the error in the first four columns of Richardson's table for the derivative of the sine at 1. The table has eleven rows, from the step $h = 0.8$. Each entry is drawn at the smallest step that it uses. The hollow black dots are the central differences, whose error falls as $h^2$. The filled black dots come from one step of extrapolation, with an error that falls as $h^4$. The filled accent dots come from two steps, $h^6$, and the hollow accent dots from three, $h^8$. Errors below $10^{-16}$ are left out.
:::

## The order from three steps

Without the exact answer, you can still measure the order of a method. Suppose its result at the step $h$ is $A + C h^p$, where $A$ is the exact value. Then the results $a$, $b$ and $c$ at the steps $h$, $h/2$ and $h/4$ satisfy

$$ a - b = C h^p (1 - 2^{-p}), \qquad b - c = C h^p 2^{-p} (1 - 2^{-p}). $$

Their ratio is $2^p$, and the unknowns $A$ and $C$ have dropped out:

$$ p = \log_2 \frac{a - b}{b - c}. $$ {#eq:drv-order}

The formula holds when the steps are small enough for the leading term to dominate, and large enough for round-off to be negligible. In Go:

```go file=examples/F5/diff/diff.go region=order
// Order estimates the order p of a method from its results a, b and c at the
// steps h, h/2 and h/4, as the base-2 logarithm of (a - b)/(b - c).
func Order(a, b, c float64) float64 {
    return math.Log2((a - b) / (b - c))
}
```

The test applies it to the forward and the central difference of the sine at 1, with $h = 0.1$:

```go file=examples/F5/diff/diff_test.go region=orderexample
func ExampleOrder() {
    for _, m := range []struct {
        name string
        d    func(func(float64) float64, float64, float64) float64
    }{{"forward", Forward}, {"central", Central}} {
        a, b, c := m.d(math.Sin, 1, 0.1), m.d(math.Sin, 1, 0.05), m.d(math.Sin, 1, 0.025)
        fmt.Printf("%s: %.6f %.6f %.6f, order %.3f\n", m.name, a, b, c, Order(a, b, c))
    }
    // Output:
    // forward: 0.497364 0.519045 0.529728, order 1.021
    // central: 0.539402 0.540077 0.540246, order 1.999
}
```

The measured orders are 1.021 and 1.999, close to the 1 and 2 of @sec:drv-differences. This is the first test to run on any new code for a derivative. A program that should have order 2 but shows 1 has a bug, even if its answers look plausible.

The same three results also estimate the error. The error of $c$ is $C h^p 4^{-p}$, and that equals $(b - c)/(2^p - 1)$. For the central difference at $h = 0.025$ this gives $-5.627 \times 10^{-5}$. The true error is $-5.628 \times 10^{-5}$. Subtracting the estimate from $c$ is one step of Richardson extrapolation again.

## Richardson on the sprint

Try one step on the splits of @sec:drv-differences at 50 m. With $h = 20$ m the central difference is $(7.10 - 3.78)/40 = 0.0830$ s/m. With $h = 10$ m it is 0.0825 s/m. @eq:drv-richardson-step gives $0.0825 + (0.0825 - 0.0830)/3 = 0.08233$ s/m, the speed 12.15 m/s. The step moves the central speed of 12.12 m/s towards the laser value of 12.22 m/s at 51.27 m.

The uncertainty tells another story. The two differences use different times, at 40 m and 60 m for one and at 30 m and 70 m for the other. So their errors are independent. Their uncertainties are $\sqrt2 \times 0.02/20 = 1.41 \times 10^{-3}$ s/m and $\sqrt2 \times 0.02/40 = 7.1 \times 10^{-4}$ s/m. The extrapolated value is $(4D_{10} - D_{20})/3$, where $D_{10}$ and $D_{20}$ are the two differences. So its uncertainty is $\sqrt{16 \times (1.41 \times 10^{-3})^2 + (7.1 \times 10^{-4})^2}/3 = 1.90 \times 10^{-3}$ s/m.

The speed is the inverse, so its uncertainty is $v^2$ times as large, 0.28 m/s. The three estimates at 50 m are now

| Estimate | Speed (m/s) | Uncertainty (m/s) |
| --- | --- | --- |
| central, $h = 20$ m | 12.05 | 0.10 |
| central, $h = 10$ m | 12.12 | 0.21 |
| Richardson from both | 12.15 | 0.28 |

Down the table the speed rises and its uncertainty grows. The step of extrapolation moved the speed by 0.025 m/s and raised the uncertainty by 0.07 m/s. The difference of the two central values also estimates the truncation error of the coarse one, as in the last section. For $h = 20$ m it is $(4/3)(0.0830 - 0.0825) = 6.7 \times 10^{-4}$ s/m, or about 0.10 m/s in the speed. This estimate is itself uncertain, by $(4/3)\sqrt{(1.41 \times 10^{-3})^2 + (7.1 \times 10^{-4})^2} = 2.1 \times 10^{-3}$ s/m, or 0.31 m/s. The split times therefore do not show a truncation error; they only limit it to a few tenths of a metre per second. If it is near 0.10 m/s, it is as large as the uncertainty for $h = 20$ m. For $h = 10$ m it is then four times smaller, well below the uncertainty, and extrapolation has little left to remove. On noisy data it mostly amplifies the noise.

::: check chk:drv-richardson
1. The central difference of the sine at 1 is 0.536707 at $h = 0.2$ and 0.539402 at $h = 0.1$. Find the extrapolated value and its error.
2. A method gives 1.2346, 1.2386 and 1.2396 at the steps $h$, $h/2$ and $h/4$. Find its order and estimate the limit.
3. For $f(x) = x\lvert x \rvert$ at 0 the central difference is $h$. What does one step of @eq:drv-richardson-step give, and why does it not reach order 4?
:::
