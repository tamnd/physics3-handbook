---
title: "Lab: the drift of a clock"
---

The opening of the chapter told the story of the Patriot clock. This lab rebuilds that clock in a program and checks it against the table of the GAO report. It then tries three other ways to keep the same time. Nothing here is measured, and no reading is simulated. Every number below is printed by the programs of `examples/F5/floats`, and the table it is checked against is the published one [@gao1992].

::: lab lab:flt-clock-drift (The drift of a clock) {kind=reproduction}
*Goal.* Reproduce the error of 0.3433 s after 100 hours in the GAO report. Compare it with three other clocks that count tenths of a second for the same time. Explain each error from the gaps of the floats.

*Kit.* A computer with Go. The runs take a few seconds.

*Steps.*

1. Write a function that chops 1/10 after $n$ binary digits and returns the value kept and the part dropped, as `ChoppedTenth` does. Check that for $n = 23$ the part dropped is $0.1 \times 2^{-20}$ s.
2. Multiply the part dropped by the number of tenths in 1, 8, 20, 48, 72 and 100 hours. Compare the errors with the table of the report, printed to 0.0001 s.
3. Write a loop that counts $n$ ticks and returns the time in four ways. Two clocks multiply the count, by the chopped tenth and by `float32(0.1)`. Two add 0.1 once a tick, in `float32` and in `float64`.
4. Print the four errors after the same six times, with the exact time $n/10$ s as the reference.
5. Print the error of the `float32` sum every quarter of an hour and plot it. Mark the times at which the sum passes $2^{15}$, $2^{16}$, $2^{17}$ and $2^{18}$ s.
6. For each clock, predict the error after 100 hours from the error of one tick, and compare.
:::

::: example ex:flt-patriot (The drift of the Patriot from its register)
The register kept 1/10 in binary, chopped after 23 digits behind the point. Find the error after 100 hours.

*The value kept.* $2^{23}/10 = 838860.8$, so the register held $838860/2^{23}$ and dropped $0.8/2^{23} = 0.1 \times 2^{-20} = 9.5367 \times 10^{-8}$:

```go file=examples/F5/floats/floats.go region=chop
// ChoppedTenth returns 1/10 chopped after n binary digits, v, and
// what the chopping drops, e = 1/10 - v, for n up to 60.
func ChoppedTenth(n uint) (v, e float64) {
    p := uint64(1) << n
    m, r := p/10, p%10 // 2^n/10 = m + r/10
    return float64(m) / float64(p), float64(r) / 10 / float64(p)
}
```

A chopped value is right to within one unit of the last digit of the register, $2^{-23}$, and is always too small. Rounding to the nearest would have kept $838861/2^{23}$, too large by $0.2/2^{23}$, four times less.

*The count.* After 100 hours the clock had counted $100 \times 36000 = 3.6 \times 10^6$ tenths. Each was converted with the same chopped value, so the error of one tenth was added $3.6 \times 10^6$ times in one direction. The time was short by $3.6 \times 10^6 \times 9.5367 \times 10^{-8} = 0.34332$ s. The test compares this rule with the whole table of the report:

```go file=examples/F5/floats/floats_test.go region=gao
// TestDrift compares Drift with the inaccuracy of the table of
// Appendix II of the GAO report, printed to 0.0001 s.
func TestDrift(t *testing.T) {
    table := []struct{ hours, gao float64 }{
        {1, 0.0034}, {8, 0.0275}, {20, 0.0687},
        {48, 0.1648}, {72, 0.2472}, {100, 0.3433},
    }
    for _, r := range table {
        if got := Drift(r.hours, 23); math.Abs(got-r.gao) > 0.00005 {
            t.Errorf("Drift(%g, 23) = %.6f s, GAO %.4f s", r.hours, got, r.gao)
        }
    }
}
```

It passes, so the six numbers of the report follow from the chopping and from nothing else. A rounded tenth would have put the clock ahead by 0.086 s after 100 hours.
:::

## Four clocks

`Clock` keeps the time in the four ways of step 3:

```go file=examples/F5/floats/clock.go region=clock
// Clock returns the time after n ticks of a tenth of a second, found
// in four ways: the count times 1/10 chopped after 23 binary digits,
// as in the Patriot; the count times the float32 nearest 1/10, with
// the product taken in float64; and the sum of 1/10 added once a tick
// in float32 and in float64.
func Clock(n int) (patriot, count32, sum32, sum64 float64) {
    v, _ := ChoppedTenth(23)
    var s32 float32
    var s64 float64
    for i := 0; i < n; i++ {
        s32 += 0.1
        s64 += 0.1
    }
    tenth32 := float64(float32(0.1)) // 0.100000001490116...
    return float64(n) * v, float64(n) * tenth32, float64(s32), s64
}
```

The example prints the four errors, in seconds, after the hours of the report:

```go file=examples/F5/floats/clock_test.go region=clockexample
func ExampleClock() {
    for _, h := range []int{1, 8, 20, 48, 72, 100} {
        n := h * 36000 // tenths of a second
        p, c, s32, s64 := Clock(n)
        t := float64(n) / 10 // exact
        fmt.Printf("%3d %8.4f %8.5f %9.2f %10.2e\n", h, p-t, c-t, s32-t, s64-t)
    }
    // Output:
    //   1  -0.0034  0.00005      1.16  -2.18e-09
    //   8  -0.0275  0.00043    -74.88  -1.39e-07
    //  20  -0.0687  0.00107    520.84  -2.97e-07
    //  48  -0.1648  0.00257  -1275.22   5.57e-06
    //  72  -0.2472  0.00386  -6675.22   1.06e-05
    // 100  -0.3433  0.00536 -12975.22  -1.20e-05
}
```

The second column is the table of the report, digit for digit. The third column comes from the `float32` nearest 1/10, $0.100000001490116$, which is rounded and has 24 significant bits. Its error is $+1.49 \times 10^{-9}$ s a tick, 64 times smaller than that of the chopped register, and it reaches $+0.00536$ s after 100 hours. Both are products of the count by one fixed number, so each error grows in proportion to the time, as @fig:flt-clock (a) shows.

The `float32` sum is far worse. Every addition is rounded to the gap at the sum, and that gap grows as the sum grows. Between $2^{15}$ and $2^{16}$ s the gap is $2^{-8}$ s, and 0.1 is $25.6$ gaps, so each tick adds 26 gaps, 0.1015625 s. That is 1.5625 percent too much. Between $2^{16}$ and $2^{17}$ s, 0.1 is 12.8 gaps of $2^{-7}$ and the tick again adds 0.1015625 s. Above $2^{17}$ s, 0.1 is 6.4 gaps of $2^{-6}$, and each tick adds only 6 gaps, 0.09375 s, 6.25 percent too little. So the clock runs fast from 9.13 to 36.01 hours, reaches $+1421$ s, and then runs slow. After 100 hours it is 12975 s behind, more than three and a half hours (@fig:flt-clock (b)). The error of each tick is fixed within each power of 2, so these are straight lines, not a random walk.

The `float64` sum follows the same rule with gaps $2^{29}$ times smaller. Its error per tick is fixed within each power of 2 too, but its sign changes from one power to the next. It is $-1.46 \times 10^{-12}$ s between $2^{14}$ and $2^{16}$ s, $+5.82 \times 10^{-12}$ s up to $2^{18}$ s, and $-2.33 \times 10^{-11}$ s above. So the parts partly cancel. After 100 hours the error is $-1.20 \times 10^{-5}$ s. That lies between the random-walk estimate of @eq:flt-walk, $2.0 \times 10^{-8}$ s, and the bound of @eq:flt-sum-bound, $5.4 \times 10^{-5}$ s, much nearer the bound.

::: figure fig:flt-clock {fig=f5-02-clock width=1}
Four clocks that count tenths of a second for 100 hours, every quarter of an hour, from `Clock`. (a) The size of the error. Accent line: the count times 1/10 chopped after 23 binary digits, as in the Patriot. Ink line: the count times the `float32` nearest 1/10. Dots: the sum of 0.1 in `float64`, one addition a tick. (b) The error of the sum of 0.1 in `float32`. The dotted lines mark where the sum passes $2^{15}$, $2^{16}$, $2^{17}$ and $2^{18}$ s. Above $2^{15}$ s each tick adds 1.5625 percent too much, and above $2^{17}$ s 6.25 percent too little.
:::

## What the lab shows

The best clock of the four counts the ticks as a whole number and converts once, with the best value of 1/10 it can hold. Its error is the error of that one value times the count. The error grows with the time. So a clock that must run for days needs a value of 1/10 good to more digits than the runs of an hour suggest. A sum of the same step, rounded at each tick, is ruled by the gap at the sum. It goes wrong in one direction for hours at a time, by up to 6 percent in `float32`. The same holds for the time of any simulation: compute $t = n\,\Delta t$ from the count of steps, rather than adding $\Delta t$ at each step.
