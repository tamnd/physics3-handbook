---
title: Finding faults
---

A failing test says that something is wrong, not where. This section follows one fault from the test that caught it to the line that caused it. On the way it meets three more tools of Go: the print line, the debugger and `go vet`. It ends with a test of a different kind, one that measures the time a step costs.

## A fault that passes one test

Someone tidies `Land` and moves the update of the velocity to the top of the loop. The new loop is version C of @ex:gop-tolerance:

```go file=examples/F5/faults/faults.go region=swapped
t, y, v := 0.0, h, 0.0
for {
    v -= g * dt // the new velocity moves the ball
    next := y + v*dt
    if next <= 0 {
        return t - y/v
    }
    t, y = t+dt, next
}
```

The code compiles and runs. For the drop of 20 m with $\Delta t = 0.01$ s it returns 2.0146200 s, close to $T = \qty{2.019620}{s}$. Nothing on the screen looks wrong. The command `go test ./F5/fall` disagrees. Its output is long, and the first failure of `TestBound` reads:

```text
--- FAIL: TestBound (0.00s)
    fall_test.go:131: h = 0.8 m, dt = 0.2 s: error -0.099981 s outside [0.100000, 0.112379]
```

`TestNumbers` fails too. For $\Delta t = 0.1$ s it reports the error $\qty{-0.0499038}{s}$ where it wants $\qty{+0.050096}{s}$. `TestOrder`, `TestLand` and `TestLandTable` all pass.

Read the failures before you touch the code. The error has kept its size and lost its sign, for every height and every step. A wrong constant would change the size, and a lost factor would change the order. A sign flip of half a step points at the order of the two updates. @fig:gop-swapped shows the pattern. The ratios of the convergence test lie near 2 for both versions, and the window sees two rows of points on opposite sides of zero.

::: figure fig:gop-swapped {fig=f5-01-swapped width=1}
The correct `Land` and version C, which updates the velocity first, for the drop of 20 m. Filled dots show the correct code and open dots version C. (a) The ratio of successive errors as the step halves. Both sets lie inside the band from 1.9 to 2.1, so both pass the convergence test. (b) The error divided by the step. The correct code lies just above 1/2, inside the window of @eq:gop-bound. Version C lies just above $-1/2$, outside it.
:::

## Printing the state

The quickest probe is a print line at the top of the loop, `fmt.Printf("t %.1f  y %.6f  v %.6f\n", t, y, v)`. A short case with a long step gives few lines to read. For $h = 0.8$ m and $\Delta t = 0.2$ s the correct loop prints

```text
t 0.0  y 0.800000  v 0.000000
t 0.2  y 0.800000  v -1.961330
t 0.4  y 0.407734  v -3.922660
```

and lands at 0.503943 s. Version C prints

```text
t 0.0  y 0.800000  v 0.000000
t 0.2  y 0.407734  v -1.961330
```

and lands at 0.303943 s. By @eq:gop-euler-path the height after one step is $h - g t_1 (t_1 - \Delta t)/2 = h$, since a ball at rest does not move in its first step. Version C has moved it by 0.392266 m. The fault lies in the first pass of the loop, before the ground enters at all. Remove the print line once it has done its work. It would otherwise mix with the output of `fallcsv` and spoil the file.

A *debugger* stops a running program at a chosen line and shows its variables, with no edit of the code. The usual debugger for Go is the program `dlv`. The command `dlv test ./F5/fall -- -test.run TestLateLanding` starts the tests under it. Then `break` sets a stop at a line, `continue` runs to it, `print y` shows a value and `next` steps one line. A stop can carry a condition, such as `y < 0.5`, which helps when the loop runs 20 000 times. For a loop of three passes the print line is faster. For a fault deep in a large program the debugger saves many edits.

## A test that keeps the fault out

The fault is fixed by moving the line back. It can come back the same way, in the next tidy edit. A **regression test** keeps the case that exposed a fault in the suite, so that the fault cannot return unnoticed:

```go file=examples/F5/fall/fall_test.go region=regression
// TestLateLanding keeps the case that exposed the swapped update order
// of version C, so that the fault cannot come back unnoticed.
func TestLateLanding(t *testing.T) {
    h, dt := 0.8, 0.2 // m, s
    if e := Land(h, gn, dt) - FallTime(h, gn); e < dt/2 {
        t.Errorf("Land(%g, gn, %g) lands %.6f s after T, want at least %g s",
            h, dt, e, dt/2)
    }
}
```

`TestBound` already catches version C, so the new test may look redundant. It is not. Its case is the smallest that shows the fault, and its comment names the fault. When it fails, the reader knows at once what came back. The flag `-v` lists each test as it runs. On version C, `go test -run 'TestOrder|TestLateLanding' -v ./F5/fall` prints

```text
=== RUN   TestOrder
--- PASS: TestOrder (0.00s)
=== RUN   TestLateLanding
    fall_test.go:144: Land(0.8, gn, 0.2) lands -0.099981 s after T, want at least 0.1 s
--- FAIL: TestLateLanding (0.01s)
```

## Faults that vet finds

The command `go vet ./F5/...` reads the code for mistakes that compile but are almost always wrong. A common one is a verb of `Printf` that does not fit its value. Write `%d` for the ratio `r` in `TestOrder`, and vet replies

```text
F5/fall/fall_test.go:73:45: (*testing.common).Errorf format %d has arg r of wrong type float64
```

The numbers give the line and the column. Without vet, the mistake would show only when the test failed, at the worst moment. The message would then hold a garbled field that starts `%!d(float64=` in place of the ratio. The command `go test` runs this check of vet itself, and it stops with `[build failed]` before any test runs.

## The cost of a step

A benchmark measures how long code takes. Its function starts with `Benchmark` and takes a `*testing.B`:

```go file=examples/F5/fall/fall_test.go region=bench
func BenchmarkLand(b *testing.B) {
    for _, dt := range []float64{0.1, 0.01, 0.001, 0.0001} {
        b.Run(fmt.Sprint(dt), func(b *testing.B) {
            for b.Loop() {
                Land(20, gn, dt)
            }
        })
    }
}
```

Each `b.Run` makes a case named after its step. The loop `for b.Loop()` repeats the call until the timing is steady, and the tool reports the mean time of one call. The flag `-bench` names the benchmarks to run, and `-run '^$'` skips the tests. Three runs of each case on a shared server with 8 cores gave

```text
$ go test -run '^$' -bench Land -count 3 ./F5/fall
BenchmarkLand/0.1-8          10763901        126.5 ns/op
BenchmarkLand/0.1-8          17809684         71.60 ns/op
BenchmarkLand/0.1-8          11749918        101.1 ns/op
BenchmarkLand/0.01-8          1000000       1135 ns/op
BenchmarkLand/0.01-8          1000000       1406 ns/op
BenchmarkLand/0.01-8          1000000       1018 ns/op
BenchmarkLand/0.001-8          364732      10697 ns/op
BenchmarkLand/0.001-8          122007      10779 ns/op
BenchmarkLand/0.001-8          107722       9996 ns/op
BenchmarkLand/0.0001-8          15078      94069 ns/op
BenchmarkLand/0.0001-8          10000     117176 ns/op
BenchmarkLand/0.0001-8          11236     100881 ns/op
```

The middle column is the number of calls timed, and the last is the time per call. The loop of `Land` runs 21, 203, 2021 and 20 197 times for the four steps. The time grows in proportion, as @fig:gop-cost shows.

The three runs of one case differ by up to a factor of 1.8, because other jobs shared the machine. A run an hour earlier gave 137 to 154 µs for the shortest step. Other work can only slow a run down, so the fastest of several runs is the best estimate of the cost. Report it with the machine, the version of Go and the spread.

::: figure fig:gop-cost {fig=f5-01-cost width=1}
The time of one call of `Land` for the drop of 20 m against the number of passes of its loop, on logarithmic axes. Each of the four steps from 0.1 s to 0.0001 s was run three times (dots). The line is the cost of 4.66 ns per pass from the fastest run of the shortest step. The scatter of the dots is largest for the shortest calls.
:::

::: example ex:gop-step-cost (The cost of a step)
Use the fastest run of `BenchmarkLand` to find the cost of one pass of the loop. Then find the time `Land` needs for the drop of 20 m with an error of 1 µs.

*The cost of a pass.* The fastest call with $\Delta t = 0.0001$ s took 94 069 ns for 20 197 passes. One pass costs $94\,069/20\,197 = \qty{4.66}{ns}$.

*The step.* The error of `Land` is close to $\Delta t/2$ by @eq:gop-bound. An error of 1 µs needs $\Delta t = \qty{2}{\micro s}$.

*The time.* The loop then runs $\lfloor 2.019621/(2 \times 10^{-6}) \rfloor + 1 = 1\,009\,811$ times. At 4.65758 ns a pass the call takes $\qty{4.70}{ms}$.

The cost of Euler's method grows as the inverse of the error. Each further factor of 1000 in accuracy costs a factor of 1000 in time, so an error of 1 ns would take 4.7 s. Chapter 6 builds methods whose error falls as $\Delta t^4$, for which the same factor costs about 5.6 times more.
:::

The benchmark is a test too. A change that makes a step ten times slower passes every test of correctness. Only a benchmark run before and after the change shows the loss.

::: check chk:gop-debugging
1. A test reports an error of $-0.00500$ s where the window of @eq:gop-bound asks for $+0.00500$ to $\qty{0.00501}{s}$. Which kind of fault does the sign suggest?
2. Why does a regression test use the smallest case that shows the fault?
3. Three runs of a benchmark give 410, 395 and 520 ns per call. Which number do you report as the cost, and why?
:::
