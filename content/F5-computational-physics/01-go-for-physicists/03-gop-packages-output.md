---
title: Packages, files and plots
---

A model that lives in one file grows until no one can find anything in it. Go splits code into packages, and a group of packages that are built together into a module. This section puts the fall into a package and writes a command that uses it. The command sends the path of the fall to a file that a plotting program can read.

## Modules and packages

A module is a folder with a file `go.mod` at its top. The command `go mod init example.com/fallsim` creates one, and the file names the module and the version of Go:

```text
module example.com/fallsim

go 1.26
```

The programs of this book share the module `github.com/tamnd/physics3-handbook/examples`, in the folder `examples/` of the handbook. Each folder below the top is a package. Every file in it starts with the line `package` and a name, by custom the name of the folder. A command uses the name `main`. @fig:gop-module shows the part of the tree that this chapter uses.

::: figure fig:gop-module {fig=f5-01-module width=1}
The folders of the module of this book that Chapter 1 uses. The file `go.mod` at the top names the module. The folder `F5/fall` is a package with its code in `fall.go` and its tests in `fall_test.go`. The folder `F5/fallcsv` is a command, a package `main`, that imports `fall` by its full path. Arrows run from the command and the tests to the package that they use.
:::

A package `main` builds a program that runs. Any other package is a library for other code. The package `fall` exports the names that start with a capital letter: `FallTime`, `Land`, `Path`, `State` and the two errors. Another package imports it by its path, `github.com/tamnd/physics3-handbook/examples/F5/fall`, and calls `fall.Path`. A name in lower case, such as the function `write` below, stays inside its package.

## Errors are values

`Path` cannot step a fall with a step of zero or a negative height. Many languages would raise an exception that stops the program somewhere far from the cause. A Go function instead returns an error as a second value, and the caller decides what to do. The package declares its errors once:

```go file=examples/F5/fall/fall.go region=errors
// The errors of Path.
var (
    ErrStep   = errors.New("fall: the time step must be positive")
    ErrHeight = errors.New("fall: the height must not be negative")
)
```

`Path` returns `nil, ErrStep` for a bad step, where `nil` is the empty slice. When all goes well it returns the slice and the error `nil`, which means no error. The caller writes `if err != nil` right after the call. A fault is then reported where it happens, with a message that says what was wrong.

## A command that writes CSV

The command `fallcsv` writes the path of the fall as comma-separated values, one state per line. Its function `write` does the work:

```go file=examples/F5/fallcsv/fallcsv.go region=write
func write(w io.Writer, h, g, dt float64) error {
    path, err := fall.Path(h, g, dt)
    if err != nil {
        return err
    }
    fmt.Fprintln(w, "t_s,y_m,v_m_per_s")
    for _, s := range path {
        fmt.Fprintf(w, "%.4f,%.6f,%.6f\n", s.T, s.Y, s.V)
    }
    return nil
}
```

The first line of the file names the columns with their units, `t_s` for the time in seconds and so on. A file whose columns have no units is the fault of the Mars Climate Orbiter waiting to happen. The loop `for _, s := range path` visits each state of the slice in turn. The argument `w` is an `io.Writer`, anything that accepts bytes: the screen, a file or, in a test, a buffer in memory.

The function `main` reads the height, the step and the field from flags on the command line:

```go file=examples/F5/fallcsv/fallcsv.go region=main
func main() {
    h := flag.Float64("h", 20, "the height of the drop in m")
    dt := flag.Float64("dt", 0.1, "the time step in s")
    g := flag.Float64("g", 9.80665, "the acceleration of free fall in m/s²")
    flag.Parse()
    if err := write(os.Stdout, *h, *g, *dt); err != nil {
        log.Fatal(err)
    }
}
```

`flag.Float64` returns a pointer to the value, so the program reads it as `*h`. The function `log.Fatal` prints the error with the time and stops the program with a nonzero exit status, which a script can test. In the folder `examples/`, the line `go run ./F5/fallcsv -h 20 -dt 0.1 > fall.csv` writes 23 lines: the header and 22 states. It starts and ends as follows:

```text
t_s,y_m,v_m_per_s
0.0000,20.000000,0.000000
0.1000,20.000000,-0.980665
0.2000,19.901933,-1.961330
...
2.0000,1.367365,-19.613300
2.1000,-0.593965,-20.593965
```

The height does not change in the first step, since the ball starts at rest and the old velocity moves it. The last line lies below the ground, as `Path` promises. With `-dt -1` the command prints `fall: the time step must be positive` and exits with the status 1.

## A plot from the file

Any plotting tool reads such a file: a spreadsheet, Python with matplotlib, or gnuplot. @fig:gop-csv plots the two columns against time, with the exact curves of @eq:free-fall-equations. Keep the program that computes apart from the one that draws. A plot can then be redrawn without running the model again, and the file is a record of what the model gave.

::: figure fig:gop-csv {fig=f5-01-csv width=1}
The file written by `fallcsv` for a drop of 20 m with the step 0.1 s, plotted. (a) The height of the 22 states (dots) against time, with the exact parabola (accent). The dots lie above it, by 0.98 m at 2.0 s. (b) The velocity of the states against time (dots), with the exact line $v = -gt$ (accent). The dots lie on the line, since the velocities of the steps are exact at the grid times. The last state, at 2.1 s, lies below the ground.
:::

::: check chk:gop-packages
1. Which of these names can another package use: `Path`, `write`, `ErrStep`, `State`, `main`?
2. What does `fallcsv` print for `-h 0 -dt 0.1`? How many states does the file hold?
3. Why does the header write `y_m` and not `y`?
:::
