---
title: Floating-point numbers
---

A physicist writes $6.674 \times 10^{-11}$ rather than a long row of zeros. The digits carry the precision, and the power of ten carries the size. A floating-point number does the same in base 2. Almost every number in this book is a `float64`, the 64-bit format of the IEEE 754 standard [@ieee2019]. Every common processor carries it out in its circuits.

## The binary64 format

A `float64` has three fields: a sign bit $s$, an exponent $e$ of 11 bits and a fraction $f$ of 52 bits. For $1 \le e \le 2046$ the number is
$$ x = (-1)^s \left(1 + \frac{f}{2^{52}}\right) 2^{e - 1023} . $$ {#eq:flt-binary64}
The factor in brackets lies from 1 up to, but not including, 2. Its leading 1 is not stored, so the format has 53 bits of precision in 52 bits of fraction. The exponent is stored with the bias 1023 added, so that it needs no sign of its own. The powers of 2 run from $2^{-1022}$ to $2^{1023}$. Go reads the fields with `math.Float64bits`, which returns the 64 bits as a `uint64`:

```go file=examples/F5/floats/floats.go region=parts
// Parts splits x into its sign bit, its biased exponent (11 bits)
// and its fraction (52 bits).
func Parts(x float64) (sign, exp, frac uint64) {
    b := math.Float64bits(x)
    return b >> 63, b >> 52 & 0x7ff, b & (1<<52 - 1)
}
```

The operator `>>` shifts the bits to the right and `&` keeps the bits that are 1 in both numbers. So `b >> 52 & 0x7ff` moves the exponent to the bottom and keeps its 11 bits. A `float32` has the same layout with 8 bits of exponent and 23 of fraction, so it keeps 24 bits of precision.

::: example ex:flt-tenth (0.1 in binary)
Find the `float64` nearest 1/10, its fields and its error.

*The exponent.* $1/10 = 1.6 \times 2^{-4}$, and $1 \le 1.6 < 2$. So $e - 1023 = -4$ and $e = 1019$.

*The fraction.* In binary, $0.6 = 0.1001\,1001\,1001\dots_2$, the four digits 1001 repeated for ever. The fraction keeps 52 of them, thirteen groups of four, which in hexadecimal is $\mathtt{9999999999999}$. The digits after the cut start 1001, more than half a unit of the last digit, so the number is rounded up to $\mathtt{999999999999a}$.

*The program.* `Parts` agrees:

```go file=examples/F5/floats/floats_test.go region=partsexample
func ExampleParts() {
    s, e, f := Parts(0.1)
    fmt.Printf("sign %d, exponent %d, fraction %#x\n", s, e, f)
    fmt.Printf("%.55f\n", 0.1)
    // Output:
    // sign 0, exponent 1019, fraction 0x999999999999a
    // 0.1000000000000000055511151231257827021181583404541015625
}
```

*The error.* Every `float64` is a fraction with a power of 2 below it, so it has an exact decimal form that ends. The second line prints all 55 decimals of it. The stored number exceeds 1/10 by $5.55 \times 10^{-18}$, a relative error of $5.55 \times 10^{-17}$. That is a quarter of $2^{-52}$.
:::

::: figure fig:flt-bits {fig=f5-02-bits width=1}
The 64 bits of the `float64` nearest 0.1, in two rows of 32. The sign bit is 0. The eleven bits of the exponent, 01111111011, spell 1019. The 52 bits of the fraction repeat 1001 and end in 1010, where the pattern was rounded up. The value is $(1 + f/2^{52}) \times 2^{1019 - 1023}$.
:::

## The spacing of floats

Between two powers of 2, say $2^k$ and $2^{k+1}$, @eq:flt-binary64 gives $2^{52}$ numbers, evenly spaced. Their gap is $2^{k - 52}$. At the next power of 2 the gap doubles. @fig:flt-number-line shows the pattern in a toy format with 3 bits of fraction, where each interval holds 8 numbers. The function `Spacing` asks the library for the next `float64` above $\lvert x \rvert$ and returns the gap:

```go file=examples/F5/floats/floats.go region=spacing
// Spacing returns the gap from |x| to the next float64 above it.
func Spacing(x float64) float64 {
    x = math.Abs(x)
    return math.Nextafter(x, math.Inf(1)) - x
}
```

```go file=examples/F5/floats/floats_test.go region=spacingexample
func ExampleSpacing() {
    for _, x := range []float64{1, 1e8, 1e16, 0} {
        fmt.Println(x, Spacing(x))
    }
    // Output:
    // 1 2.220446049250313e-16
    // 1e+08 1.4901161193847656e-08
    // 1e+16 2
    // 0 5e-324
}
```

::: figure fig:flt-number-line {fig=f5-02-number-line width=1 interactive=flt-spacing}
The numbers of a toy floating-point format with 3 bits of fraction, between 0 and 8. Each interval from a power of 2 to the next holds eight evenly spaced numbers. So the gap doubles at each power of 2. It is 1/8 from 1 to 2, 1/4 from 2 to 4 and 1/2 from 4 to 8. Nothing lies between 0 and 1/4. A `float64` has the same pattern with $2^{52}$ numbers in each interval. In the moving version a slider sets the size of a number, and the figure shows its neighbours in `float64` and the gap between them.
:::

The gap above 1 is the *machine epsilon*,
$$ \epsilon_\mathrm{m} = 2^{-52} = 2.220446 \times 10^{-16} . $$ {#eq:flt-epsilon}
At any size, the gap is $\epsilon_\mathrm{m}$ times the largest power of 2 not above the number. So for a *normal* number, one with $1 \le e \le 2046$,
$$ \tfrac12\,\epsilon_\mathrm{m} \lvert x \rvert < \operatorname{gap}(x) \le \epsilon_\mathrm{m} \lvert x \rvert . $$ {#eq:flt-gap}
Near $10^{8}$ the gap is $1.49 \times 10^{-8}$, and near $10^{16}$ it is 2. The relative gap is the same at every size, within a factor of 2, as panel (b) of @fig:flt-spacing shows. A `float64` therefore carries about 16 significant decimal digits, since $53 \log_{10} 2 = 15.95$. Every whole number up to $2^{53} = 9\,007\,199\,254\,740\,992$ is exact. Above it the gap is 2, and $2^{53} + 1$ rounds back to $2^{53}$. For a `float32` the machine epsilon is $2^{-23} = 1.19 \times 10^{-7}$, about 7 digits.

## Rounding to nearest

The result of a calculation is seldom a float. The standard then asks for the float nearest the exact result. A tie goes to the neighbour whose last bit is 0, which is why the rule is called round to nearest, ties to even. Write $\mathrm{fl}(x)$ for the float nearest the real number $x$. Since $x$ lies within half a gap of it, @eq:flt-gap gives
$$ \lvert \mathrm{fl}(x) - x \rvert \le \tfrac12\,\epsilon_\mathrm{m} \lvert x \rvert , $$ {#eq:flt-round}
provided that $\lvert x \rvert$ lies in the normal range, from $2^{-1022}$ to the largest float. The bound holds for every such number. The error of a number that is not chosen to sit on a float behaves like the error of a display that rounds a reading. It lies anywhere within half a gap, with no side favoured. @eq:ins-rectangular then gives it the standard deviation $\operatorname{gap}/\sqrt{12}$.

Which decimal numbers are exact? Those whose fraction is a sum of a few powers of 1/2, such as 0.5 and 0.375. The numbers 0.1, 0.2 and 0.3 are not, and their rounding shows in a sum:

```go file=examples/F5/floats/floats_test.go region=tenths
func Example_tenths() {
    a, b := 0.1, 0.2
    fmt.Println(a+b, a+b == 0.3)
    fmt.Println(0.1 + 0.2) // constants: exact sum, then one rounding
    // Output:
    // 0.30000000000000004 false
    // 0.3
}
```

The first line adds two floats, each already rounded, and rounds their sum. The result is the float above the float nearest 0.3. The second line is a trap of Go: `0.1 + 0.2` is a sum of two constants. The compiler adds constants exactly and rounds only once, when it needs a `float64`. So a test written with constants can pass while the same sum of variables fails. Adding 0.1 ten times to a `float64` gives 0.9999999999999999, the float below 1, short by $2^{-53}$.

## The range

The exponents 0 and 2047 have special meanings. The largest finite `float64` is $(2 - 2^{-52}) \times 2^{1023} = 1.797693 \times 10^{308}$, and the smallest normal one is $2^{-1022} = 2.225074 \times 10^{-308}$. Below it, with the exponent field 0, lie the subnormal numbers. They drop the hidden 1 and keep the gap fixed at $2^{-1074}$, about $4.9 \times 10^{-324}$. Their relative precision falls as they shrink, which is the flat part of panel (a) of @fig:flt-spacing. A result beyond the largest number becomes `+Inf` or `-Inf`. An undefined one, such as $\infty - \infty$ or $0/0$, becomes `NaN`, "not a number", which is not even equal to itself. The exponent 2047 holds both.

::: figure fig:flt-spacing {fig=f5-02-spacing width=1}
The gap between neighbouring `float64` numbers. (a) The gap above $\lvert x \rvert$ against $\lvert x \rvert$, on logarithmic axes from $10^{-320}$ to $10^{308}$. Above the smallest normal number, $2^{-1022}$, the gap grows in proportion to $\lvert x \rvert$ and is $2^{-52}$ at 1. Below it the gap stays at $2^{-1074}$. (b) The gap divided by $\epsilon_\mathrm{m} x$, for $x$ from 1 to 16 on a logarithmic axis. Across each interval between powers of 2 it falls from 1 to a little above 1/2. It jumps back at the next power of 2.
:::

The range is wide enough for nearly every quantity of physics in SI units. The mass of an electron squared, about $8.3 \times 10^{-61}$ kg², is far from the limits. Trouble comes from intermediate steps: $e^{710}$ and $171!$ already overflow, and a product of many small probabilities underflows to 0. The second half of the chapter gives the usual cure, which is to measure each quantity in units that suit the model.

::: check chk:flt-floats
1. What are the sign, the exponent field $e$ and the fraction of the `float64` that holds $-2.5$?
2. What is the gap between $10^{3}$ and the next `float64`? Use @eq:flt-gap to bound it, then find it exactly from the power of 2 below $10^{3}$.
3. Is 0.625 stored exactly? Is 0.7?
:::
