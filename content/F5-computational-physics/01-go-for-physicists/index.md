---
title: Go for physicists
---

::: figure fig:gop-opening {fig=f5-01-opening width=1}
The height of the closest approach to Mars that the navigators of the Mars Climate Orbiter expected. It is plotted against the date in September 1999. The last correction of the path was planned on 8 September for 226 km. In the week before the arrival on 23 September the estimates ran from 150 to 170 km. One hour before the arrival they fell to about 110 km. A dashed line marks 80 km, the lowest height at which the craft could survive. The hollow point is the height found after the loss: 57 km.
:::

On 23 September 1999 the Mars Climate Orbiter fired its engine to enter an orbit around Mars. Four minutes later it passed behind the planet, 49 seconds earlier than predicted, and was never heard from again. The cause was found six days later [@mcomib1999]. A program on the ground wrote the impulse of the small thruster firings in pound-force seconds. The navigation software read the same numbers as newton seconds. Each firing was thus taken to be 4.45 times weaker than it was. Over nine months the small errors moved the path. @fig:gop-opening shows the estimates of the closest approach as they fell toward the fatal height.

No law of physics was wrong, and no number was mistyped. Two programs that each did what their authors meant disagreed about a unit. Nothing in either program checked the other. This chapter is about the habits that catch such faults before they matter. A model in a program is a measurement of a kind, and its numbers need the care that Volume F2 gives to readings. Every number should come with a test that would fail if it were wrong.

The book writes its programs in Go, a compiled language with a small grammar and a test tool built in [@donovan2015]. We start with a program that prints the time and speed of a dropped ball. We then step the same fall by Euler's method, put the code in a package, and write its path to a file. The last part of this half is about tests. They compare with an exact answer, allow a tolerance set by the method, and halve the step. The second half of the chapter finds faults, keeps a history of the code, and times a real fall with a phone.

## Goals

After this chapter you can:

- write, run and read a Go program that computes the time and speed of a fall, with `float64` numbers, `math.Sqrt` and `fmt.Printf`, and read the message of the compiler when it refuses a line;
- write functions, loops and slices, step a fall by Euler's method with a stated order of the updates, and find where the steps meet the ground;
- give two physical units two Go types, so that the compiler refuses to add them;
- split a program into a package and a command, return errors as values, read flags and write a table in CSV;
- test a function against an exact result, choose the tolerance from the error of the method, test many cases from one table, and measure the order of a method by halving its step;
- find a fault with a print line or a debugger, keep it out with a regression test, and use `go vet` and a benchmark;
- keep code in git, read a difference, find the commit that broke a test by bisection, and record what a run needs to be repeated;
- time a fall with the accelerometer of a phone and a tested function, and compare it with $\sqrt{2h/g}$ within its uncertainty.

## Are you ready?

This chapter uses the equations of free fall (@sec:free-fall), Euler's method for a first-order equation (@sec:fod-euler) and the remainder of a Taylor series (@sec:ser-error). Try the questions.

::: check chk:gop-ready
1. A ball is dropped from rest at the height $h$, with up as positive. Write $y(t)$ and $v_y(t)$ while it falls, and the time at which it lands. (@sec:free-fall)
2. Write one step of Euler's method for $\mathrm{d}y/\mathrm{d}t = f(t, y)$ with the step $\Delta t$. (@sec:fod-euler)
3. The error of one Euler step is of order $\Delta t^2$. Why is the error at a fixed time of order $\Delta t$? (@sec:fod-euler)
4. A function has $\lvert f''(x) \rvert \le M$ near $a$. How far can $f(a + \delta)$ lie from $f(a) + f'(a)\,\delta$? (@sec:ser-error)
:::

## Predict

Before you read on, write down your answers. (1) A program compiles, runs and prints a number with eight digits. How many of those digits do you trust? (2) Euler's method steps a ball dropped from 20 m with the step $\Delta t = 0.1$ s. Does the stepped ball land early or late, and by about how much? (3) A test compares a computed time with the exact one. Should the tolerance be $10^{-12}$ s, $10^{-6}$ s or something that depends on the step? @sec:gop-first-program, @sec:gop-types-functions and @sec:gop-tests give the answers, and @exr:gop-predict-check asks you to check yours.
