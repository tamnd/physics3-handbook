---
title: Summary
---

- A program is an instrument, and its numbers need checks. The Mars Climate Orbiter was lost in 1999 because one program wrote impulses in pound-force seconds and another read them as newton seconds. The factor between them is 4.45. Go is compiled, checks the type of every variable before the program runs, and comes with tools to run, test and format code. The first program prints `time 2.020 s, speed 19.81 m/s` for a drop of 20 m, from $T = \sqrt{2h/g} = \qty{2.019620}{s}$ and $v = \sqrt{2gh} = \qty{19.805706}{m/s}$. It keeps every digit and rounds only when it prints. A compile error such as mixed `int` and `float64` is a fault found for free.
- A function packs a calculation under a name, with typed arguments and results and a comment that starts with its name. Euler's method steps the fall by the time step $\Delta t$: $y_{n+1} = y_n + v_n\,\Delta t$ and $v_{n+1} = v_n - g\,\Delta t$, with the old velocity moving the ball. Go's multiple assignment evaluates every right side before it stores. The heights of the steps lie on the exact parabola delayed by $\Delta t/2$ and raised by $g\,\Delta t^2/8$. So the stepped ball lands late by about half a step. It lands at 2.069716 s against 2.019620 s for $\Delta t = 0.1$ s. A slice holds the whole path, 22 states for that case. A defined type gives a unit its own name, and the compiler refuses to add `NewtonSecond` to `PoundForceSecond`. The factor 4.4482216152605 is exact.
- A module is a folder with `go.mod`. Each folder below it is a package, and names that start with a capital letter are exported. Go returns errors as values, checked with `if err != nil` where the call is made. The command `fallcsv` reads flags and writes the path of the fall as CSV, with the units in the header. It stops with `log.Fatal` on a bad step. Computing and drawing are kept in separate programs, so the file is a record of what the model gave.
- A unit test checks one function against an answer known from outside the code, with a tolerance and never with equality. The tolerance of a test of a numerical method comes from the error of the method. For the Euler fall from rest in a uniform field, the error of the landing lies between $\Delta t/2$ and $\Delta t/2 + \Delta t^2/(8T)$ for any height and step. A tolerance of $10^{-9}$ s fails correct code. A tolerance of $\Delta t$ passes a wrong field and a wrong order of updates. The window fails all three faults of @ex:gop-tolerance. A table-driven test runs one check over many cases. A convergence test halves the step and checks that the error falls by $2^p$. For Euler's method $p = 1$, and the six ratios for the drop of 20 m lie from 1.996 to 2.007. It needs no exact answer when it compares runs with each other, and it checks the order, not the method. A test that passes shows only that the tested cases are right.
- A failing test says that something is wrong; its message says where to look. Version C of `Land`, with the velocity updated first, fails `TestNumbers` and `TestBound` and passes `TestOrder`. Its errors have the right size and the wrong sign. A print line of the first states shows that it moves the ball in its first step, which @eq:gop-euler-path forbids. A debugger such as `dlv` stops the program at a line and shows its variables. A regression test, here `TestLateLanding`, keeps the case that exposed a fault in the suite. `go vet` finds code that compiles but is almost surely wrong, such as `%d` for a `float64`. A benchmark times code. The fastest of three runs gives 4.66 ns for one pass of the loop of `Land`. Runs on a shared machine differ by up to 1.8 times. An error of 1 µs for the drop of 20 m then costs 1 009 811 passes and 4.70 ms.
- Git keeps every version of the code. A commit is a snapshot with a message and a hash, and `git diff` shows the lines that changed. A branch holds a trial apart from the main line. `git bisect` finds the commit that broke a test by halving the commits in doubt. It needs $\lceil \log_2 N \rceil$ runs for $N$ commits in doubt: 7 for 99, against up to 98 one at a time. It works if the fault enters once and stays, the test gives the same verdict each time, and every commit builds. A run can be repeated when its output records the commit, the version of Go, the inputs and the seed of any random numbers.
- The accelerometer of a phone in free fall reads close to zero. In the lab the function `Interval`, tested on made-up readings first, finds the longest run below 3 m/s². Five simulated drops from 0.800 m at 400 Hz give intervals of whole samples of 2.5 ms, with the mean 0.405000 s and $s = \qty{1.77}{ms}$. The exact fall takes 0.403924 s with $u(T) = \qty{0.76}{ms}$ from the mark. The difference of 1.08 ms is 0.98 times its uncertainty of 1.09 ms. The rise of the reading on the cushion delays the end by 1.06 ms; air drag and rotation would add to a real drop.
- Five wrong ideas meet their evidence. A program that runs can still be wrong, and a smaller step costs time and meets a floor. A passing test covers only its cases, 0.1 is not exact in a `float64`, and units belong in programs and files.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $h$ | the height of the drop | @sec:gop-first-program |
| $g$ | the acceleration of free fall | @sec:gop-first-program |
| $T$ | the exact time of the fall | @sec:gop-first-program |
| $v$ | the speed at the ground | @sec:gop-first-program |
| $\Delta t$ | the time step | @sec:gop-types-functions |
| $t_n$ | the time after $n$ steps | @sec:gop-types-functions |
| $y_n$ | the height after $n$ steps | @sec:gop-types-functions |
| $v_n$ | the velocity after $n$ steps | @sec:gop-types-functions |
| $t_\mathrm{L}$ | the time at which the steps meet the ground | @sec:gop-tests |
| $e$ | the error of the landing, $t_\mathrm{L} - T$ | @sec:gop-tests |
| $p$ | the order of a method | @sec:gop-tests |
| $C$ | the coefficient of the leading error, $e \approx C\,\Delta t^p$ | @sec:gop-tests |
| $N$ | the number of commits in doubt | @sec:gop-version-control |
| $k$ | the number of runs of a bisection | @sec:gop-version-control |
| $\bar{t}$ | the mean of the intervals of free fall | @sec:gop-drop-lab |
| $s$ | the standard deviation of the intervals | @sec:gop-drop-lab |
