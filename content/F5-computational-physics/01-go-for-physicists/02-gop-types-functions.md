---
title: Functions, loops and types
---

The first program computed one case and stopped. A model needs the same calculation for many heights, steps and fields. It also needs a way to follow a motion that has no formula. This section builds both from three parts of Go: functions, loops and types.

## Functions

A function packs a calculation under a name. Here is the time of a fall as a function of the height and the field:

```go file=examples/F5/fall/fall.go region=falltime
// FallTime returns the time of a drop from rest through the height h
// in the field g, with no air.
func FallTime(h, g float64) float64 {
    return math.Sqrt(2 * h / g)
}
```

The line `func FallTime(h, g float64) float64` says that the function takes two `float64` arguments and returns one. The comment above it starts with the name of the function, as Go asks. The tool `go doc` prints such comments, so they are the manual of the code. A name that starts with a capital letter can be used from other packages, as @sec:gop-packages-output explains.

The function holds no units. Its arguments are in metres and metres per second squared only because the comment says so, and its caller must agree. The last part of this section lets the compiler enforce such an agreement.

## The Euler loop

A drop from rest has a formula, but a drop with air, a pendulum at large angles or a planet with two suns does not. For those we step the motion in time. Write the fall as two equations of first order, $\mathrm{d}y/\mathrm{d}t = v$ and $\mathrm{d}v/\mathrm{d}t = -g$. Euler's method (@eq:fod-euler) moves each one forward by the **time step** $\Delta t$, with the rates at the start of the step:
$$ t_{n+1} = t_n + \Delta t , \qquad y_{n+1} = y_n + v_n\,\Delta t , \qquad v_{n+1} = v_n - g\,\Delta t . $$ {#eq:gop-euler}
Chapter 12 of Volume F3 called the step $h$. Here $h$ is the height, so the step is $\Delta t$. The loop of the function `Land` in `examples/F5/fall` carries out @eq:gop-euler:

```go file=examples/F5/fall/fall.go region=euler
t, y, v := 0.0, h, 0.0
for {
    next := y + v*dt // the old velocity moves the ball
    if next <= 0 {
        return t - y/v // the ground is reached inside this step
    }
    t, y, v = t+dt, next, v-g*dt
}
```

The line `for {` starts a loop with no end of its own, and the `return` inside it ends both the loop and the function. The line `t, y, v = t+dt, next, v-g*dt` assigns three variables at once. Go evaluates all three right-hand sides first, with the old values, and only then stores them. So the old velocity moves the ball, as @eq:gop-euler says. Two separate lines, `v = v - g*dt` followed by `y = y + v*dt`, would move the ball with the new velocity. That is a different method, and the second half of the chapter uses a test to tell the two apart.

Within a step the ball moves at the constant velocity $v_n$, so its path is a broken line. When the next height would be below zero, the ball meets the ground inside the step, at $t_n + y_n/\lvert v_n \rvert = t_n - y_n/v_n$. The function returns that time.

## Where the stepped ball lands

The loop is simple enough to solve by hand. The velocity loses $g\,\Delta t$ at each step, so $v_n = -g t_n$. The height loses $g\,\Delta t^2$ times $0 + 1 + \dots + (n - 1) = n(n - 1)/2$, which gives $y_n = h - g t_n (t_n - \Delta t)/2$. Completing the square,
$$ y_n = h + \frac{g\,\Delta t^2}{8} - \frac{g}{2}\left(t_n - \frac{\Delta t}{2}\right)^2 . $$ {#eq:gop-euler-path}
The exact path is $y = h - g t^2/2$. So the stepped heights lie on the exact parabola moved later by $\Delta t/2$ and higher by $g\,\Delta t^2/8$. The ball of the steps lands late, by about half a step. @fig:gop-euler-steps shows the steps against the exact fall for a long step, where the delay is plain to see.

::: figure fig:gop-euler-steps {fig=f5-01-euler-steps width=1 interactive=gop-euler-fall}
Euler's method for a ball dropped from 20 m with the step $\Delta t = 0.25$ s. (a) The height against time. The exact parabola (accent) lands at 2.020 s. The dots are the heights of the steps. Straight pieces join them, and along each the ball moves at the velocity of the start of the step. The broken line meets the ground at 2.145 s, later by 0.125 s, a little more than half a step. (b) The velocity of the steps against time. It is a staircase from 0 down to $-19.6$ m/s, which follows the exact line $v = -gt$ one step late.
:::

::: example ex:gop-euler-landing (The landing of the stepped fall)
Use @eq:gop-euler with $h = \qty{20}{m}$, $g = \const{g_n}$ and $\Delta t = \qty{0.1}{s}$. Find the time at which the steps meet the ground and compare it with the exact time.

*The last step above the ground.* @eq:gop-euler-path gives zero near $t_n = 2.07$ s, so the last grid time above the ground is $t_{20} = \qty{2.0}{s}$. There $y_{20} = 20 - 9.80665 \times 2.0 \times 1.9/2 = \qty{1.367365}{m}$ and $v_{20} = -9.80665 \times 2.0 = \qty{-19.6133}{m/s}$. The next height, $y_{20} + v_{20}\,\Delta t = \qty{-0.593965}{m}$, is below the ground.

*The landing.* $t_{20} - y_{20}/v_{20} = 2.0 + 1.367365/19.6133 = \qty{2.069716}{s}$. The function `Land` returns the same.

*Compare.* The exact time is $T = \qty{2.019620}{s}$ (@ex:gop-drop). The steps land late by $\qty{0.050096}{s}$, which is $0.500962\,\Delta t$. That is half a step, as @eq:gop-euler-path predicts.
:::

## Slices

A model often needs the whole path, not only the landing. Go keeps a sequence of values in a slice, written `[]T` for a slice of values of type `T`. The function `Path` of the same package returns the states of the steps as a slice of `State`. That type has three fields, `T`, `Y` and `V`:

```go file=examples/F5/fall/fall.go region=path
// Path returns the Euler states from the drop to the first state
// at or below the ground.
func Path(h, g, dt float64) ([]State, error) {
    if dt <= 0 {
        return nil, ErrStep
    }
    if h < 0 {
        return nil, ErrHeight
    }
    s := []State{{0, h, 0}}
    for s[len(s)-1].Y > 0 {
        p := s[len(s)-1]
        s = append(s, State{p.T + dt, p.Y + p.V*dt, p.V - g*dt})
    }
    return s, nil
}
```

The slice starts with one state, the drop at rest. The function `len` gives its length, so `s[len(s)-1]` is the last state. The function `append` adds a state at the end and returns the longer slice. The loop stops at the first state at or below the ground. For $h = 20$ m and $\Delta t = 0.1$ s the slice holds 22 states, from $t = 0$ to $t = 2.1$ s. The two `if` lines at the top refuse a step that is not positive and a negative height. @sec:gop-packages-output explains what they return.

## Types that carry units

The fault of the Mars Climate Orbiter was a number in one unit read as a number in another. Both were `float64` to the computer. Go lets us give such numbers different types, each a defined type with its own name:

```go file=examples/F5/units/units.go region=types
// NewtonSecond is an impulse in N s.
type NewtonSecond float64

// PoundForceSecond is an impulse in lbf s.
type PoundForceSecond float64

// NewtonsPerPoundForce is exact: 0.45359237 × 9.80665.
const NewtonsPerPoundForce = 4.4482216152605

// NewtonSeconds converts an impulse in lbf s to N s.
func (p PoundForceSecond) NewtonSeconds() NewtonSecond {
    return NewtonSecond(float64(p) * NewtonsPerPoundForce)
}
```

Both types hold a `float64`, but the compiler treats them as different. Take `a` of type `NewtonSecond` and `b` of type `PoundForceSecond`. Then the line `a + b` stops the build with `invalid operation: a + b (mismatched types units.NewtonSecond and units.PoundForceSecond)`. The only way to mix them is through the conversion. `NewtonSeconds` is a method: a function attached to a type, called as `b.NewtonSeconds()`. The factor is exact. The pound is defined as 0.45359237 kg, and the pound-force as the weight of a pound in the standard field $g_\mathrm{n}$.

::: example ex:gop-impulse (One firing in two units)
Suppose one small firing of the thrusters gave the impulse $J = 10$ lbf s. (The value is made up for the example. The report of the board gives the factor, not the firings [@mcomib1999].) Find $J$ in newton seconds, and the error of a program that reads the number 10 as newton seconds.

*Convert.* $J = 10 \times 4.4482216 = \qty{44.482216}{N s}$.

*The misreading.* The program takes $J = \qty{10}{N s}$, short by $\qty{34.482216}{N s}$. It sees $10/44.482216 = 0.2248$ of the true impulse, so every change of velocity it computes from the firings is too small by the factor 4.448.

*With types.* The number from the file would arrive as a `PoundForceSecond`. Passing it where a `NewtonSecond` is expected would not compile, and the only way through is `NewtonSeconds`, which multiplies by the factor.
:::

::: figure fig:gop-units {fig=f5-01-units width=1}
One impulse in two units. The upper bar is an impulse of 1 lbf s. It reaches 4.448 on the scale of newton seconds below and 1 on the scale of pound-force seconds above. The lower bar is what a program draws when it reads the number 1 as newton seconds. It is a bar of 1 N s, 0.225 of the true impulse.
:::

A defined type is a cheap guard, and it does not cover every case. The compiler knows nothing of metres, so `NewtonSecond(3.0)` is accepted whatever the 3.0 means. Types guard the borders between parts of a program, where numbers change hands. Inside a function, the comments and the tests must do the work.

::: check chk:gop-types
1. Step @eq:gop-euler by hand for $h = 20$ m and $\Delta t = 0.5$ s. Give $y_n$ and $v_n$ for $n = 0$ to 3, and check $y_3$ against @eq:gop-euler-path.
2. A loop writes `v = v - g*dt` before `y = y + v*dt`. Which velocity moves the ball?
3. An impulse is given as 3.0 lbf s. What is it in N s? Write the Go expression that converts it, given `j := units.PoundForceSecond(3.0)`.
:::
