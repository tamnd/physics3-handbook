---
title: A first program
---

A physicist writes a program to get a number that a pencil cannot reach. Then the program becomes an instrument, and it can be wrong in the ways an instrument can. It can have an offset, a bad scale, or a fault that shows only in some range. So the first program of the book is one whose answer we already know.

## Why Go

Go was designed at Google from 2007 and released in 2009, for large programs written by many people [@donovan2015]. Four of its traits suit a physicist. A Go program is compiled to machine code, so a loop over a million steps takes milliseconds. Every variable has a type that the compiler checks before the program runs. The grammar is small enough to learn in a week. And the tools come with it. `go run` compiles and runs, `go test` runs the tests, and `gofmt` sets the layout, so every Go file looks alike.

Python is the other common choice for physics, with its libraries for arrays and plots. It is a fine tool, and Newman's book teaches computational physics with it [@newman2013]. Its loops are slow unless they are written as operations on whole arrays, and it finds a wrong type only when the line runs. This book uses Go for the models and Python for some of its figures. Every program of the book lives in the folder `examples/` of the handbook, and each one has its tests.

## The time and speed of a fall

A ball dropped from rest through the height $h$, with no air, lands after the time $T$ at the speed $v$:
$$ T = \sqrt{\frac{2h}{g}} , \qquad v = \sqrt{2 g h} . $$ {#eq:gop-fall}
Both follow from the equations of free fall (@eq:free-fall-equations) with $v_{0y} = 0$ and $y - y_0 = -h$. Here is a program that evaluates them for a drop of 20 m:

```go file=examples/F5/drop/drop.go region=drop
package main

import (
    "fmt"
    "math"
)

func main() {
    h := 20.0    // the height of the drop, m
    g := 9.80665 // the standard acceleration of free fall, m/s²
    t := math.Sqrt(2 * h / g)
    v := math.Sqrt(2 * g * h)
    fmt.Printf("time %.3f s, speed %.2f m/s\n", t, v)
}
```

Save it as `drop.go` and type `go run drop.go`. The program prints `time 2.020 s, speed 19.81 m/s`.

Each line has a job. A program that runs starts in the package `main`, at the function `main`. The `import` line brings in two packages of the standard library: `fmt` for formatted output and `math` for the square root. The sign `:=` declares a new variable and gives it the type of the value on its right. The value `20.0` has a decimal point, so `h` is a `float64`, a number with about 16 significant digits (Chapter 2 looks inside it). The verb `%.3f` of `Printf` prints a number with three digits after the point, and `\n` ends the line.

The program keeps all the digits of `t` and `v` and rounds only when it prints them. That is the rule of unrounded intermediates, which Volume F2 states for any calculation. Here the rule costs nothing, since `float64` carries every digit we could want.

::: example ex:gop-drop (A drop of 20 m)
Find the time and speed of a ball dropped through 20 m, with $g = \const{g_n}$. Check the printed line of the program.

*Time.* $2h/g = 40/9.80665 = 4.078865\ \mathrm{s^2}$, so $T = \sqrt{4.078865}\ \mathrm{s} = \qty{2.019620}{s}$.

*Speed.* $2gh = 392.266\ \mathrm{m^2/s^2}$, so $v = \qty{19.805706}{m/s}$.

*Check.* A body that gains speed at the rate $g$ for the time $T$ has $v = gT$, and $9.80665 \times 2.019620 = 19.8057$. The program rounds $T$ to three decimals, 2.020 s, and $v$ to two, 19.81 m/s. Both agree with the hand calculation.
:::

@fig:gop-fall draws the height and the speed during the fall. The program has computed only the two end points of these curves. The rest of the chapter computes the curves themselves, step by step.

::: figure fig:gop-fall {fig=f5-01-fall width=1}
A ball dropped from 20 m with no air. (a) The height against time, a parabola from 20 m at rest to the ground at 2.020 s. (b) The speed against time, a straight line from 0 to 19.81 m/s at the landing. The dots mark the two numbers that the first program prints.
:::

## A compile error is a gift

Change the first line of `main` to `h := 20`, with no decimal point. Now `h` is an `int`, an integer. The compiler stops with the message `invalid operation: 2 * h / g (mismatched types int and float64)`. Go does not mix an integer and a floating-point number in one operation without being told. The fix is to write `20.0`, or `float64(h)` where the conversion is meant.

Such a message can feel like a nuisance. Yet a fault found by the compiler costs a minute, and the same fault found by a wrong answer costs a day. A language that converted the integer silently would run, and here it would give the right number. In other cases, such as `1 / 2` among integers, the silent result is 0. The rest of the chapter adds more checks of the same kind, from types that carry units to tests that run on every change. @fig:gop-loop shows where each check sits in the loop of work on a program.

::: figure fig:gop-loop {fig=f5-01-loop width=1}
The loop of work on a program: edit, compile, run, test, and back to edit. Under each stage is the kind of fault that it stops. The compiler stops a wrong type, a run stops a crash, and a test stops a wrong number. A dashed arrow leaves the loop for the results, the path of a fault that passes all three checks.
:::

::: check chk:gop-first
1. Change `h` in the program to 5 m. What does it print?
2. What does `%.2f` print for the number 19.805706? And `%.4f`?
3. In Go, `7 / 2` among integers gives 3. What does `7.0 / 2` give, and why?
:::
