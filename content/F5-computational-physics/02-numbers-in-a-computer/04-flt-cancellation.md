---
title: Cancellation
---

A rounding error is small compared with the number it belongs to. When two close numbers are subtracted, the leading digits agree and drop out. The result is small, but it keeps the full errors of the two numbers. This section measures that loss, shows it in three formulas of physics, and rewrites each of them so that the loss does not happen.

## The relative error of a difference

Let two positive numbers $x$ and $y$, with $x \ne y$, be held as $\hat x = x(1 + \delta_x)$ and $\hat y = y(1 + \delta_y)$. The errors $\delta_x$ and $\delta_y$ may come from rounding, from earlier steps or from a measurement. Subtract, and divide the error by the exact difference:
$$ \frac{(\hat x - \hat y) - (x - y)}{x - y} = \frac{x\,\delta_x - y\,\delta_y}{x - y} . $$ {#eq:flt-diff}
This is exact algebra. The triangle inequality then bounds its size:
$$ \left\lvert \frac{(\hat x - \hat y) - (x - y)}{x - y} \right\rvert \le \kappa \max(\lvert \delta_x \rvert, \lvert \delta_y \rvert) , \qquad \kappa = \frac{\lvert x \rvert + \lvert y \rvert}{\lvert x - y \rvert} . $$ {#eq:flt-kappa}
The bound holds for any signs of $x$ and $y$, as long as $x \ne y$. The factor $\kappa$ is the condition number of the subtraction. For $x$ and $y$ of opposite signs it is 1, and nothing is lost. For two numbers that agree in their first $k$ digits it is about $2 \times 10^{k}$. So $k$ of the 16 digits are gone.

How the errors combine depends on how they are related. If $\delta_x$ and $\delta_y$ are independent, each with the standard uncertainty $u$, @eq:flt-diff and @eq:prp-law give the relative uncertainty $u \sqrt{x^2 + y^2}/\lvert x - y \rvert$. For close numbers it is close to $\kappa u/\sqrt2$. If they are correlated, the covariance term of @eq:cov-sum-difference enters. In the extreme case of $\delta_x = \delta_y$, as when both numbers carry the same calibration factor, @eq:flt-diff gives the relative error $\delta_x$ itself. The shared error cancels with the digits, and there is no loss at all. Rounding errors of separate operations behave like the independent case.

The subtraction itself is innocent. If $y/2 \le x \le 2y$, the exact difference of two floats $x$ and $y$ is itself a float, and the computer returns it with no error. This is the lemma of Sterbenz [@higham2002]. The loss in @eq:flt-kappa comes entirely from the errors that $x$ and $y$ brought with them. The subtraction only moves them from the sixteenth digit to the front.

## One minus a cosine

The formula $1 - \cos x$ turns up in the energy of a pendulum, $mgL(1 - \cos\theta)$, and in the scattering of light. For small $x$ the cosine is close to 1, and the difference is about $x^2/2$. Suppose the library returns the cosine correctly rounded, within half a gap. The gap below 1 is $\epsilon_\mathrm{m}/2$. So $1 - \cos x$ carries an absolute error up to $\epsilon_\mathrm{m}/4$, and its relative error can reach
$$ \frac{\epsilon_\mathrm{m}/4}{x^2/2} = \frac{\epsilon_\mathrm{m}}{2x^2} . $$ {#eq:flt-cos-error}
That is 1 at $x = 1.05 \times 10^{-8}$. Below it, the true cosine lies within half a gap of 1, and the computer returns exactly 1. The identity $1 - \cos x = 2\sin^2(x/2)$ has no subtraction. Each of its four steps adds an error of about one rounding. None of them is amplified, so the result keeps nearly all its digits:

```go file=examples/F5/floats/cancel.go region=onecos
// OneMinusCos returns 1 - cos x as it is written. For small x the two
// terms are close, and the difference keeps few correct digits.
func OneMinusCos(x float64) float64 {
    return 1 - math.Cos(x)
}

// OneMinusCosHalf returns the same number as 2 sin^2(x/2), which has
// no subtraction.
func OneMinusCosHalf(x float64) float64 {
    s := math.Sin(x / 2)
    return 2 * s * s
}
```

The example prints both forms for three values of $x$. The exact values are $5.0000000000 \times 10^{-11}$, $5 \times 10^{-15}$ and $5 \times 10^{-17}$ to the digits shown:

```go file=examples/F5/floats/cancel_test.go region=onecosexample
func Example_oneMinusCos() {
    for _, x := range []float64{1e-5, 1e-7, 1e-8} {
        fmt.Printf("%g %.10e %.10e\n", x, OneMinusCos(x), OneMinusCosHalf(x))
    }
    // Output:
    // 1e-05 5.0000004137e-11 5.0000000000e-11
    // 1e-07 4.9960036108e-15 5.0000000000e-15
    // 1e-08 0.0000000000e+00 5.0000000000e-17
}
```

At $x = 10^{-5}$ the form as written has seven correct digits, at $10^{-7}$ three, and at $10^{-8}$ none. @fig:flt-cosine compares both forms with $1 - \cos x$ summed as a series to 45 digits, for $x$ from $10^{-9}$ to 1. The half-angle form stays within $1.18\,\epsilon_\mathrm{m}$ everywhere.

::: figure fig:flt-cosine {fig=f5-02-cosine width=1}
The relative error of $1 - \cos x$ computed in `float64`, against $x$, on logarithmic axes. Filled dots: the form as written. Hollow dots: $2\sin^2(x/2)$. The dashed line is the estimate $\epsilon_\mathrm{m}/(2x^2)$ of @eq:flt-cos-error. Below $x = 1.05 \times 10^{-8}$ the computed cosine is 1 and the form as written gives 0, an error of 100 percent. The half-angle form stays within $1.2\,\epsilon_\mathrm{m}$.
:::

::: example ex:flt-quadratic (The small root of a quadratic)
Find both roots of $x^2 - 10^8 x + 1 = 0$ in `float64`.

*The formula of school.* With $a = 1$, $b = -10^8$ and $c = 1$, the roots are $(10^8 \pm d)/2$ with $d = \sqrt{10^{16} - 4}$. The large root is $10^8$ to 16 digits. The small one is $(10^8 - d)/2$, a difference of two numbers that agree in 16 digits.

*What the computer does.* Above $2^{53}$ the gap of `float64` is 2, so $10^{16} - 4$ is stored exactly. Its root is $10^8 - 2 \times 10^{-8}$ to many digits. Between $2^{26}$ and $2^{27}$ the gap is $2^{-26} = 1.49 \times 10^{-8}$, so the nearest float is $d = 10^8 - 2^{-26}$. The rounding moved $d$ by $0.5 \times 10^{-8}$, a relative error of only $5 \times 10^{-17}$. Then $10^8 - d$ is exact, by the lemma of Sterbenz, and the small root comes out as $2^{-27} = 7.45 \times 10^{-9}$. The true root is $1.0000000000000000 \times 10^{-8}$, so the error is $-25.5$ percent:

```go file=examples/F5/floats/cancel_test.go region=rootsexample
func ExampleRoots() {
    fmt.Println(RootsSchool(1, -1e8, 1))
    fmt.Println(Roots(1, -1e8, 1))
    // Output:
    // 1e+08 7.450580596923828e-09
    // 1e+08 1e-08
}
```

*The cure.* The product of the roots is $c/a$. So take the root that needs no subtraction, the one where $-b$ and $\pm d$ have the same sign, and get the other from the product:
$$ q = -\tfrac12 \left( b + \operatorname{sign}(b) \sqrt{b^2 - 4ac} \right) , \qquad x_1 = \frac{q}{a} , \qquad x_2 = \frac{c}{q} . $$ {#eq:flt-roots}
This holds for $a \ne 0$, $c \ne 0$ and $b^2 > 4ac$, and gives the roots in no fixed order. `Roots` of `examples/F5/floats` does this. Here $q = (10^8 + d)/2$, a sum of two positive numbers with full precision, and $x_2 = 1/q = 1.0 \times 10^{-8}$ to all 16 digits:

```go file=examples/F5/floats/cancel.go region=roots
// RootsSchool returns the roots of a x^2 + b x + c by the formula of
// school, (-b ± sqrt(b^2 - 4ac)) / 2a, for b^2 > 4ac.
func RootsSchool(a, b, c float64) (x1, x2 float64) {
    d := math.Sqrt(b*b - 4*a*c)
    return (-b + d) / (2 * a), (-b - d) / (2 * a)
}

// Roots returns the same roots for b^2 > 4ac, a != 0 and c != 0. The
// larger root comes from a sum of two terms of one sign, and the
// smaller from the product of the roots, x1 x2 = c/a.
func Roots(a, b, c float64) (large, small float64) {
    q := -(b + math.Copysign(math.Sqrt(b*b-4*a*c), b)) / 2
    return q / a, c / q
}
```

*The size of the loss.* Take $x^2 - Bx + 1$ with large $B$. Then $d$ carries an error of about $\epsilon_\mathrm{m} B/2$ from its roundings, and the small root is about $1/B$. The relative error of the school formula is then of the order of $(\epsilon_\mathrm{m} B/2)/(2/B) = \epsilon_\mathrm{m} B^2/4$. @fig:flt-quadratic shows it for $B$ from 10 to $10^{10}$. At $B = 10^4$ eight or nine digits are left, and from about $B = 1.35 \times 10^8$ on the small root comes out as 0. The form of @eq:flt-roots stays within $0.73\,\epsilon_\mathrm{m}$.
:::

::: figure fig:flt-quadratic {fig=f5-02-quadratic width=1}
The relative error of the small root of $x^2 - Bx + 1 = 0$ in `float64`, against $B$, on logarithmic axes, compared with the root computed to 50 digits. Filled dots: the formula of school. Hollow dots: the root from the product, @eq:flt-roots, where its error is not zero. The dashed line is the estimate $\epsilon_\mathrm{m} B^2/4$. From about $B = 1.35 \times 10^8$ on the formula of school gives 0.
:::

## The difference of two energies

The gravitational potential energy of a kilogram at the distance $r$ from the centre of the Earth is $-GM/r$. Lift it by $h$ from the surface, at the radius $R$, and it gains
$$ \Delta U = \frac{GM}{R} - \frac{GM}{R + h} = \frac{GM\, h}{R\,(R + h)} . $$ {#eq:flt-climb}
The two forms are equal in exact arithmetic. With $GM = 3.986004418 \times 10^{14}$ m³/s² and $R = 6.371 \times 10^6$ m, each term of the first form is $6.26 \times 10^7$ J/kg. For $h = 1$ m their difference is 9.82 J/kg, and @eq:flt-kappa gives $\kappa = 2R/h = 1.27 \times 10^7$. With each term rounded once, the bound on the relative error is $\kappa \epsilon_\mathrm{m}/2 = 1.4 \times 10^{-9}$, which leaves eight or nine digits. For $h = 1$ mm the bound grows to $1.4 \times 10^{-6}$, and for $h = 1$ µm to $1.4 \times 10^{-3}$. The example prints both forms:

```go file=examples/F5/floats/cancel_test.go region=climbexample
func Example_climb() {
    gm, r := 3.986004418e14, 6.371e6 // m^3/s^2 and m, for the Earth
    for _, h := range []float64{1, 1e-3, 1e-6} {
        fmt.Printf("%g %.10g %.10g\n", h, ClimbDiff(gm, r, h), Climb(gm, r, h))
    }
    // Output:
    // 1 9.820248947 9.820248946
    // 0.001 0.009820252657 0.009820250486
    // 1e-06 9.819865227e-06 9.820250487e-06
}
```

The difference is off by $9.0 \times 10^{-11}$ of its value at 1 m, by $2.2 \times 10^{-7}$ at 1 mm and by $3.9 \times 10^{-5}$ at 1 µm. Each error lies within its bound. The second form has no subtraction of close numbers, and its value per metre tends to $GM/R^2 = 9.820250487$ m/s² as $h$ shrinks, as it should.

The lesson reaches beyond the Earth. When a model needs a small change of a large quantity, compute the change from the small quantity that causes it, as $h$ here. Do not compute two large values and subtract them. The same holds for a velocity from two close positions and for an energy of binding from two masses. It holds for a temperature rise from two readings of a thermometer too. If the inputs are measured, their errors are amplified by the same $\kappa$, unless a shared part of them cancels.

::: check chk:flt-cancellation
1. Two numbers agree in their first 10 decimal digits, and each has a relative error of $10^{-16}$. How many correct digits can their difference have?
2. For which of $x = 10^{-3}$ and $x = 10^{-7}$ does $1 - \cos x$ as written keep more than half its digits? Use @eq:flt-cos-error.
3. Give the small root of $x^2 - 10^6 x + 1 = 0$ by @eq:flt-roots, to three digits.
4. Why does a shared calibration error of two readings not grow when they are subtracted?
:::
