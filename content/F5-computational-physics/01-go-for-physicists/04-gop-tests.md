---
title: Tests
---

A program that runs and prints a number has shown only that it runs. To trust the number we need a case where the answer is known, and code that compares the two each time the program changes. Go has a tool for this built in, and the habit of using it is the main skill of this chapter.

## A first test

A test lives in a file whose name ends in `_test.go`, next to the code it tests. Each test is a function whose name starts with `Test` and whose argument is a `*testing.T`. Here is a test of `FallTime` against the time of @ex:gop-drop:

```go file=examples/F5/fall/fall_test.go region=exact
func TestFallTime(t *testing.T) {
    got := FallTime(20, gn)
    want := 2.019620 // s, from sqrt(2 × 20/9.80665)
    if math.Abs(got-want) > 5e-7 {
        t.Errorf("FallTime(20, gn) = %.7f s, want %.6f s", got, want)
    }
}
```

The constant `gn` is 9.80665, declared once at the top of the file. The command `go test ./F5/fall` in the folder `examples/` compiles the package with its tests and runs every `Test` function. It prints `ok` and the time taken, or the message of each `t.Errorf` that fired.

A **unit test** checks one small part of a program, such as one function, against an answer known from outside the code. Here the answer came from a calculation by hand. The tolerance $5 \times 10^{-7}$ s is half a unit in the last digit of `want`, which has six decimals. A test never compares two floating-point numbers for equality. Chapter 2 shows why: two ways of computing the same value can differ in the last of their 16 digits.

The test passes, and changes to the code later will rerun it. If someone edits the formula to `math.Sqrt(h / g)`, the test fails at once and says by how much. That is its whole value: a known case that breaks loudly.

## A tolerance from the method

The function `Land` has no exact answer to compare with, since it steps the fall. It does have an exact fall nearby, and we know how far its answer should lie from that fall. A test that asks for agreement to $10^{-12}$ s would fail for correct code. A test that allows a whole second would pass for nearly any code. The tolerance must come from the error of the method.

@eq:gop-euler-path gives that error. Write $t_\mathrm{L}$ for the time at which the steps meet the ground and $e = t_\mathrm{L} - T$ for the error. The heights of the steps lie on the parabola $P(t) = h + g\,\Delta t^2/8 - (g/2)(t - \Delta t/2)^2$, which reaches zero at $\Delta t/2 + \sqrt{T^2 + \Delta t^2/4}$. Since $\sqrt{T^2 + x^2} \le T + x^2/(2T)$, that zero lies at most $\Delta t/2 + \Delta t^2/(8T)$ after $T$. The broken line joins points of $P$, which curves downward, so the line runs below $P$ and meets the ground no later. In one step it falls below $P$ by at most $g\,\Delta t^2/8$. That is the largest gap between a parabola of curvature $g$ and a chord of width $\Delta t$. At $t = T + \Delta t/2$, $P$ is exactly $g\,\Delta t^2/8$, so the broken line has not yet reached the ground. Together these give
$$ \frac{\Delta t}{2} \le e \le \frac{\Delta t}{2} + \frac{\Delta t^2}{8T} . $$ {#eq:gop-bound}
The bound holds for a drop from rest in a uniform field with no air, for any $h > 0$ and any $\Delta t > 0$. Then the error is half a step, a little more for long steps.

The test of `Land` allows the error to be as large as one step:

```go file=examples/F5/fall/fall_test.go region=tolerance
func TestLand(t *testing.T) {
    dt := 0.01 // s
    got, want := Land(20, gn, dt), FallTime(20, gn)
    if math.Abs(got-want) > dt {
        t.Errorf("Land(20, gn, %g) = %.6f s, want %.6f s within %g s",
            dt, got, want, dt)
    }
}
```

::: example ex:gop-tolerance (Choosing the tolerance)
For $h = 20$ m and $\Delta t = 0.01$ s, `Land` gives $e = \qty{0.0050000}{s}$. Judge three tolerances by whether they pass this code and whether they fail three faulty versions of it. Version A returns the time of the first step below the ground, with no interpolation. Version B uses $g = \qty{9.81}{m/s^2}$ inside the loop. Version C updates $v$ before $y$, so the new velocity moves the ball.

*The errors of the faults.* A run of each version gives $e = \qty{0.010380}{s}$ for A, $\qty{0.004655}{s}$ for B and $\qty{-0.005000}{s}$ for C.

*A tolerance of $10^{-9}$ s.* The correct code fails. Such a test is wrong, and a reader who sees it fail learns to ignore it.

*A tolerance of $\Delta t$.* The correct code passes. Version A fails, by a narrow margin. Versions B and C pass. B is off by 0.03 percent in $g$, and C lands early by the same half step by which the correct code lands late.

*The window of @eq:gop-bound.* The error must lie from 0.0050000 to $\qty{0.0050062}{s}$. The correct code passes, and all three faults fail. This window is the strongest test, and the file `fall_test.go` holds it as `TestBound` for four heights and many steps. The tolerance $\Delta t$ stays as a quick check whose failure is easy to read.
:::

The lesson is general. A test of a numerical method needs the size of the error of the method, with its sign when it has one. A test with a tolerance pulled from the air either fails good code or passes bad code.

## Many cases from one table

One case can pass by luck, as version B passed the tolerance $\Delta t$. A table-driven test runs the same check over a table of cases:

```go file=examples/F5/fall/fall_test.go region=table
func TestLandTable(t *testing.T) {
    cases := []struct {
        name  string
        h, dt float64 // m, s
    }{
        {"table", 0.8, 0.001},
        {"window", 5, 0.01},
        {"tower", 56, 0.01},
        {"long step", 20, 0.1},
    }
    for _, c := range cases {
        got, want := Land(c.h, gn, c.dt), FallTime(c.h, gn)
        if math.Abs(got-want) > c.dt {
            t.Errorf("%s: Land = %.6f s, want %.6f s within %g s",
                c.name, got, want, c.dt)
        }
    }
}
```

The type of the cases is written in place, as a `struct` with three fields, and each line of the table is one case. A new case costs one line. The name of each case appears in the message of a failure, so the reader knows which one broke. @fig:gop-table-test shows the error of each case as a fraction of its tolerance.

::: figure fig:gop-table-test {fig=f5-01-table-test width=1}
The four cases of the table-driven test of `Land`. A drop of 0.8 m from a table uses the step 1 ms. Drops of 5 m from a window and 56 m from a tower use 10 ms, and a drop of 20 m uses 0.1 s. Each bar is the error of the landing divided by the tolerance $\Delta t$. All four lie at 0.500 to 0.501, half way to the dashed line at 1 where a case would fail.
:::

## The convergence test

The tests so far compare with an exact answer. Most models have none, yet they can still be tested. A method of order $p$ has an error that shrinks as a power of the step,
$$ e(\Delta t) \approx C\,\Delta t^p , \qquad p \approx \log_2 \frac{e(\Delta t)}{e(\Delta t/2)} , $$
for steps small enough that the leading term dominates. Halving the step divides the error by $2^p$. A **convergence test** runs a model at a sequence of steps and checks that its error falls as the order of the method predicts. Euler's method has $p = 1$, so each halving should halve the error:

```go file=examples/F5/fall/fall_test.go region=convergence
func TestOrder(t *testing.T) {
    exact := FallTime(20, gn)
    dt := 0.1
    prev := Land(20, gn, dt) - exact
    for i := 0; i < 6; i++ {
        dt /= 2
        e := Land(20, gn, dt) - exact
        if r := prev / e; math.Abs(r-2) > 0.1 {
            t.Errorf("at dt = %g s the error fell by %.3f, want 2", dt, r)
        }
        prev = e
    }
}
```

The six ratios come out between 1.996 and 2.007. @fig:gop-convergence plots the errors on logarithmic axes, where a power law is a straight line of slope $p$. @fig:gop-ratio plots $e/\Delta t$, which @eq:gop-bound confines to a narrow band above 1/2.

::: figure fig:gop-convergence {fig=f5-01-convergence width=1}
The error of the landing of `Land` for a drop of 20 m against the step, on logarithmic axes, for $\Delta t$ from 0.1 s down by halves to 0.0015625 s (dots). They lie on a line of slope 1: the error falls from 0.0501 s to 0.00078 s as the step falls 64 times. The dashed line is the tolerance $\Delta t$ of `TestLand`, which lies above the errors by a factor of 2 everywhere.
:::

::: figure fig:gop-ratio {fig=f5-01-ratio width=1}
The ratio $e/\Delta t$ of the landing error to the step against the step, for the same seven runs (dots), with the band of @eq:gop-bound from 1/2 to $1/2 + \Delta t/(8T)$ shaded. The ratio is 0.5010 at 0.1 s and 0.5019 at 0.05 s, and it lies below 0.5001 for the three shortest steps. It moves up and down within the band, because the place of the landing inside its last step changes with the step.
:::

A convergence test needs no exact answer when it compares the model with itself. With three runs at $\Delta t$, $\Delta t/2$ and $\Delta t/4$, the differences of the results stand in for the errors (@exr:gop-self-convergence). This is the test that later chapters use for models whose answer nobody knows.

The convergence test checks the order, not the method. Version C of @ex:gop-tolerance is also of order 1, and it passes `TestOrder`. A suite of tests needs several kinds: a known case, a window from the error analysis, and a rate.

## Tests of types

A test can also guard the conversion of units of @sec:gop-types-functions:

```go file=examples/F5/units/units_test.go region=convert
func TestConvert(t *testing.T) {
    burn := PoundForceSecond(1)
    got := Total(NewtonSecond(1), burn.NewtonSeconds())
    if math.Abs(float64(got)-5.4482216152605) > 1e-12 {
        t.Errorf("1 N s + 1 lbf s = %.13f N s, want 5.4482216152605", got)
    }
}
```

`Total` adds impulses of type `NewtonSecond` only, so the test has to convert the burn first. The test pins the factor to all its digits. A future edit that types 4.45 instead fails it.

## What a passing test means

A test that passes shows that the code gives the right answer for the cases tested, within the tolerance. It does not show that the code is right for other cases. Choose each test to fail for a likely fault: a wrong formula, a lost factor, a step in the wrong order, a unit misread. The command `go test -cover` reports the share of the lines of code that the tests run. A line that no test runs has never been checked.

::: check chk:gop-tests
1. A test compares a computed speed of 19.805706248 m/s with `want := 19.805706`. What tolerance fits?
2. Use @eq:gop-bound to give the window for the error of `Land` with $h = 5$ m and $\Delta t = 0.01$ s.
3. A method gives errors of 0.0800, 0.0201 and 0.0050 at the steps 0.2, 0.1 and 0.05. What is its order?
:::
