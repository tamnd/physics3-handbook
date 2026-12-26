---
title: Round-off in a calculation
---

One rounding costs at most half a gap, about one part in $10^{16}$. A model makes billions of them. This section bounds the error of one operation and then follows it through a sum, the simplest long calculation. There it can grow or average away.

## A model of one operation

The IEEE standard asks that $+$, $-$, $\times$, $/$ and the square root give the float nearest the exact result. So for two floats $a$ and $b$, @eq:flt-round gives
$$ \mathrm{fl}(a \circ b) = (a \circ b)(1 + \delta) , \qquad \lvert \delta \rvert \le \tfrac12\,\epsilon_\mathrm{m} , $$ {#eq:flt-model}
where $\circ$ is any of the four operations. The model holds as long as the exact result lies in the normal range, with no overflow and no underflow. It describes the rounding of this one operation only. The errors already in $a$ and $b$ are carried on and are not part of $\delta$.

Take the sum of @sec:flt-floats. The floats 0.1 and 0.2 add exactly to $0.30000000000000001665\dots$, which lies halfway between two neighbours, so the tie goes to the even one, $0.30000000000000004441\dots$. That makes $\delta = 9.25 \times 10^{-17} = 0.417\,\epsilon_\mathrm{m}$, within the bound. The result differs from 3/10 by $1.48 \times 10^{-16}$ of its value. Of this, $0.925 \times 10^{-16}$ came from the addition and $0.555 \times 10^{-16}$ from the roundings of 0.1 and 0.2, all in the same direction.

Go follows the model on the machines of this book, with one exception. The spec allows the compiler to fuse a product and a sum, `x*y + z`, into one operation rounded once. It does so on some processors. Such a fused result is more accurate, but it can differ in the last bit from the same line on another machine. The numbers of this chapter come from an `amd64` machine, where Go does not fuse unless it is told to.

## The error of a sum

The plain sum adds the terms in order:

```go file=examples/F5/sums/sums.go region=plain
// Plain adds the numbers in order.
func Plain(xs []float64) float64 {
    s := 0.0
    for _, x := range xs {
        s += x
    }
    return s
}
```

Call $\hat S_k$ the partial sum that the loop holds after $k$ terms, and $S$ the exact sum. Step $k$ adds $x_k$ to $\hat S_{k-1}$ and rounds, with the error $e_k = \hat S_k - (\hat S_{k-1} + x_k)$. The first step adds to 0 and is exact. Adding up the steps gives $\hat S_n - S = e_2 + e_3 + \dots + e_n$ exactly, and each $\lvert e_k \rvert$ is at most half the gap at $\hat S_k$. So
$$ \lvert \hat S_n - S \rvert \le \sum_{k=2}^{n} \tfrac12 \operatorname{gap}(\hat S_k) \le \tfrac12\,\epsilon_\mathrm{m} \sum_{k=2}^{n} \lvert \hat S_k \rvert , $$ {#eq:flt-sum-bound}
under the conditions of @eq:flt-model. The error of a step is set by the size of the partial sum, not by the size of the term. If $n$ terms of one sign have the size $\bar x$, then $\hat S_k \approx k \bar x$, and the bound grows like $\epsilon_\mathrm{m} n^2 \bar x/4$. A small term added to a large sum keeps only the digits that reach the last digit of the sum. The rest is lost.

::: example ex:flt-basel (The sum of $1/k^2$ forward and backward)
The sum $\sum_{k=1}^{N} 1/k^2$ tends to $\pi^2/6$. Add it for $N = 10^6$ in `float32`, from $k = 1$ up and from $k = N$ down, and compare with the exact partial sum, 1.644933067.

*The program.* `Basel32` of `examples/F5/sums` adds `1 / float32(k*k)` in either order. It returns 1.6447253 forward and 1.6449330 backward:

```go file=examples/F5/sums/sums_test.go region=baselexample
func ExampleBasel32() {
    fmt.Printf("%.7f %.7f\n", Basel32(1000000, true), Basel32(1000000, false))
    // Output:
    // 1.6447253 1.6449330
}
```

*Forward.* The sum passes 1 at once, so the gap of `float32` at the sum is $2^{-23} = 1.19 \times 10^{-7}$ for the rest of the loop. A term below half of it, $2^{-24}$, is rounded away. That happens from $k = 4097$ on, and the sum stops changing there. The terms from 2897 to 4095 lie between half a gap and a whole gap, so each of them adds a whole gap. With the smaller roundings before them, they put the sum ahead by $3.5 \times 10^{-5}$ at $k = 4096$. After that it loses the whole tail, $1/4096 - 1/N$ to first order. The error at $N = 10^6$ is $-2.077 \times 10^{-4}$, and only the first four digits are right.

*Backward.* The small terms meet a small sum, so the early additions lose almost nothing. The error is $-8.15 \times 10^{-8}$, less than one gap.

*The rule.* Add terms of one sign from the smallest up. @fig:flt-basel shows the error for $N$ from 10 to $10^6$.
:::

::: figure fig:flt-basel {fig=f5-02-basel width=1}
The error of $\sum_{k=1}^{N} 1/k^2$ added in `float32`, against $N$, on logarithmic axes. Filled dots: forward, from $k = 1$ up. Hollow dots: backward, from $k = N$ down. From $k = 4097$ on, each term is less than half the gap $2^{-23}$ of `float32` near 1.64. So the forward sum stops changing (dashed vertical line), and its error grows to $2.1 \times 10^{-4}$. The backward errors stay below one gap, $2^{-23}$ (dashed horizontal line), at every $N$.
:::

## Kahan summation

Sometimes the order cannot help, as for terms of both signs or numbers that arrive one at a time. Then a second variable can keep what each addition loses. This is the compensated sum of William Kahan [@kahan1965]:

```go file=examples/F5/sums/sums.go region=kahan
// Kahan adds the numbers in order and carries in c the part of each
// term that the addition to s lost.
func Kahan(xs []float64) float64 {
    s, c := 0.0, 0.0
    for _, x := range xs {
        y := x - c      // the term with the last loss put back
        t := s + y      // the low digits of y are lost here
        c = (t - s) - y // the part of y that did not reach t, negated
        s = t
    }
    return s
}
```

In exact arithmetic $c$ would always be 0. In floats, $t - s$ is the part of $y$ that reached the sum, and it is computed exactly. Taking $y$ away from it leaves the part that was lost, with its sign changed (@fig:flt-kahan). The next term gets that part back before it is added. A compiler that simplified $(t - s) - y$ to 0 by algebra would undo the method. Go keeps the order of floating-point operations as written, so the code works as it stands. The cost is four operations for each term instead of one. In return, the error bound becomes $(\epsilon_\mathrm{m} + O(n \epsilon_\mathrm{m}^2)) \sum \lvert x_k \rvert$ [@higham2002]. For $n \epsilon_\mathrm{m} \ll 1$ that does not grow with $n$. The test `TestPlainKahan` adds four terms of $10^{-16}$ to 1. `Plain` returns 1, since each term is less than half the gap above 1, and `Kahan` returns $1 + 4 \times 10^{-16}$ rounded to the nearest float.

::: figure fig:flt-kahan {fig=f5-02-kahan width=1}
One step of the sum of Kahan. Each float is drawn as its 53 binary digits, placed by the power of 2 of the digits. The term $y$ is $2^{20}$ times smaller than the sum $s$. The sum $t = s + y$ keeps 53 digits, so the low 20 digits of $y$ are lost (shaded). The variable $c = (t - s) - y$ holds exactly those digits with the sign changed. The next step subtracts $c$ from its term.
:::

## The random walk of round-off

How large is the error of a long sum in practice? Take a million numbers between 0 and 1. A generator called SplitMix64 gives the same numbers on every machine, so the runs can be repeated. Each number is a whole number $m$ times $2^{-53}$. So the exact sum can be found with whole numbers. The helper `run` of the tests in `examples/F5/sums` adds them both ways and compares with it. For $N = 10^6$ the plain sum is off by $-1.148 \times 10^{-8}$ and the sum of Kahan by $-1.743 \times 10^{-11}$. The bound of @eq:flt-sum-bound, with the actual gaps, is $1.894 \times 10^{-5}$. The plain sum does about 1650 times better than its bound.

The reason is that the errors $e_k$ have both signs. Suppose each is independent of the others and spread evenly over its interval of half a gap on either side. Then each has the standard deviation $\operatorname{gap}(\hat S_k)/\sqrt{12}$, from @eq:ins-rectangular. Their variances add by @eq:prp-law, and the total behaves like a random walk:
$$ \sigma(\hat S_n - S) \approx \left( \sum_{k=2}^{n} \frac{\operatorname{gap}(\hat S_k)^2}{12} \right)^{1/2} . $$ {#eq:flt-walk}
For the million numbers this gives $1.247 \times 10^{-8}$, close to the error found. @fig:flt-sum-error shows the same agreement at every $N$ from 10 to $10^6$. Since $\hat S_k$ grows like $k$, @eq:flt-walk grows like $N^{3/2}$ while the bound grows like $N^2$. The error of Kahan stays below half a gap of the final sum.

::: figure fig:flt-sum-error {fig=f5-02-sum-error width=1}
The error $E$ of the sum of $N$ numbers between 0 and 1, against $N$, on logarithmic axes. The numbers are the same for every run, and the exact sum is found with whole numbers. Filled dots: the plain sum. Hollow dots: the sum of Kahan. The solid line is the random-walk estimate of @eq:flt-walk, and the dashed line the bound of @eq:flt-sum-bound. At $N = 10^6$ the plain sum is off by $1.15 \times 10^{-8}$ and the estimate is $1.25 \times 10^{-8}$. The bound is $1.89 \times 10^{-5}$, and the sum of Kahan is off by $1.7 \times 10^{-11}$.
:::

@eq:flt-walk is a model with conditions, and they can fail. The roundings must be independent, with no side favoured. The forward sum of @ex:flt-basel breaks both. Every term after 4096 is rounded down by its whole size, so the errors all have one sign and add up in full. The clock of the Patriot broke them too. It multiplied the count by the same chopped tenth, so the error of one tenth was counted 3.6 million times, always in one direction. A repeated operation on the same numbers, or terms smaller than half a gap, makes round-off systematic. Then the bound, not the random walk, is the honest estimate.

::: check chk:flt-roundoff
1. Bound $\delta$ for the product of two floats near 3 and 7. Is the bound on the error of the product, in absolute terms, larger or smaller than $10^{-15}$?
2. A sum of $10^4$ positive terms near 1 is done in `float64`. Give the bound of @eq:flt-sum-bound to one figure, and the random-walk estimate if each gap is taken as $\epsilon_\mathrm{m} \hat S_k$.
3. Why does the backward sum of @ex:flt-basel not stop changing?
:::
