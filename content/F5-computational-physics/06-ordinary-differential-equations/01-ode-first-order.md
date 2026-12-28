---
title: Systems of first order
---

Newton's second law gives an acceleration, a second derivative of the position. The methods of this chapter take equations with first derivatives only. This section turns any equation of motion into that form, asks when it has a solution, and recalls the simplest method that computes one.

## The state

A pendulum of the length $l$ obeys

$$ \frac{\mathrm{d}^2\theta}{\mathrm{d}t^2} = -\frac{g}{l}\sin\theta. $$

Introduce the angular velocity $\omega = \mathrm{d}\theta/\mathrm{d}t$. The one equation of second order then becomes two equations of first order:

$$ \frac{\mathrm{d}\theta}{\mathrm{d}t} = \omega, \qquad \frac{\mathrm{d}\omega}{\mathrm{d}t} = -\frac{g}{l}\sin\theta. $$ {#eq:ode-pendulum}

The pair $(\theta, \omega)$ is the *state* of the pendulum. Given the state at one time, the two equations give its rate of change, and so the state a moment later. Collect the numbers of the state in a vector $\mathbf{y}$, and write a prime for $\mathrm{d}/\mathrm{d}t$. Every system of this kind then reads

$$ \mathbf{y}' = \mathbf{f}(t, \mathbf{y}), \qquad \mathbf{y}(t_0) = \mathbf{y}_0. $$ {#eq:ode-system}

The second equation is the *initial condition*. Together they make an *initial value problem*.

The same step works for any order. An equation of order $n$ in one unknown gives $n$ equations of first order. The unknown and its first $n - 1$ derivatives make the state. Three systems serve this chapter:

- The pendulum, @eq:ode-pendulum, has a state of 2 numbers.
- A ball in air feels gravity and a drag force against its velocity $\mathbf{v}$. For drag that grows as the square of the speed, $\mathbf{r}' = \mathbf{v}$ and $\mathbf{v}' = \mathbf{g} - (k/m)|\mathbf{v}|\mathbf{v}$. In a vertical plane the state has 4 numbers: two coordinates and two components of the velocity.
- A comet about the Sun obeys $\mathbf{r}' = \mathbf{v}$ and $\mathbf{v}' = -\mu\mathbf{r}/r^3$, where $\mu = GM$ of the Sun. In the plane of its orbit the state has 4 numbers, and in space 6.

$N$ bodies that pull each other need $6N$ numbers. The comet with the Sun and the eight planets has a state of 60 numbers.

The time $t$ appears on the right side only when something outside drives the system, as a periodic force does. None of the systems of this chapter is driven, but the code allows it. In Go, a system is a function that writes the slope $\mathbf{f}(t, \mathbf{y})$ into a slice:

```go file=examples/F5/rk4/rk4.go region=types
// Func is the right side of the system y' = f(t, y). It writes f(t, y) into
// dy, which has the length of y.
type Func func(t float64, y, dy []float64)

// Method takes one step of the length h from (t, y) and returns the new state.
type Method func(f Func, t float64, y []float64, h float64) []float64
```

The orbit of a comet about the Sun by itself, in the plane of the orbit, reads:

```go file=examples/F5/rk4/systems.go region=kepler
// Kepler returns the right side of the motion of a comet about the Sun by itself,
// in the plane of the orbit, for the state (x, y, vx, vy):
// d²r/dt² = -mu r/|r|³, with mu = GM of the Sun.
func Kepler(mu float64) Func {
    return func(t float64, y, dy []float64) {
        r2 := y[0]*y[0] + y[1]*y[1]
        s := -mu / (r2 * math.Sqrt(r2))
        dy[0], dy[1] = y[2], y[3]
        dy[2], dy[3] = s*y[0], s*y[1]
    }
}
```

## When is there a solution?

Before a program computes a solution, it is fair to ask whether one exists, and whether it is the only one. A theorem answers both (math3:N1). Let $\mathbf{f}$ be continuous near $(t_0, \mathbf{y}_0)$. Let it also satisfy a *Lipschitz condition* in $\mathbf{y}$ there:

$$ |\mathbf{f}(t, \mathbf{y}) - \mathbf{f}(t, \mathbf{z})| \le L\,|\mathbf{y} - \mathbf{z}| $$ {#eq:ode-lipschitz}

for some constant $L$. Then the initial value problem has exactly one solution on some interval around $t_0$. A function $\mathbf{f}$ with continuous partial derivatives in $\mathbf{y}$ meets the condition on every closed and bounded region. The constant $L$ is then a bound on those derivatives.

Without the condition, the solution need not be unique. The equation $y' = 3y^{2/3}$ with $y(0) = 0$ has the solution $y = 0$. It also has $y = t^3$, since $(t^3)' = 3t^2 = 3(t^3)^{2/3}$. The right side has an infinite derivative at $y = 0$, so the theorem does not apply. A program that starts at $y = 0$ finds the slope 0 there and stays at 0. It gives no sign that a second solution exists.

The interval of the theorem may also be short. The equation $y' = y^2$ with $y(0) = 1$ has the solution $y = 1/(1 - t)$, which becomes infinite at $t = 1$ (@exr:ode-blowup). Gravity has its weak point at $r = 0$, where the force is infinite. The theorem holds as long as no two bodies meet. For a comet that never passes inside the Sun, the solution exists for all time.

## Euler's method

Chapter 1 used the simplest method in the loop of a falling ball (@sec:gop-types-functions), and Volume F3 derived it (@sec:fod-euler). It follows the slope at the start of a step for the whole step:

$$ \mathbf{y}_{n+1} = \mathbf{y}_n + h\,\mathbf{f}(t_n, \mathbf{y}_n), \qquad t_{n+1} = t_n + h. $$ {#eq:ode-euler}

Here $h$ is the step and $\mathbf{y}_n$ is the computed state at the time $t_n$. In the code of this chapter a method takes one step, and `Fixed` repeats it:

```go file=examples/F5/rk4/rk4.go region=euler
// Euler follows the slope at the start for the whole step: y + h k1, with
// k1 = f(t, y).
func Euler(f Func, t float64, y []float64, h float64) []float64 {
    return along(y, h, slope(f, t, y))
}
```

```go file=examples/F5/rk4/rk4.go region=fixed
// Fixed takes n steps of the method m with the step h from (t0, y0) and
// returns the state at t0 + n h.
func Fixed(m Method, f Func, t0 float64, y0 []float64, h float64, n int) []float64 {
    y := y0
    for i := range n {
        y = m(f, t0+float64(i)*h, y, h)
    }
    return y
}
```

Where does the error come from? Expand the exact solution about $t_n$ by Taylor's theorem:

$$ \mathbf{y}(t_n + h) = \mathbf{y}(t_n) + h\,\mathbf{y}'(t_n) + \frac{h^2}{2}\mathbf{y}''(t_n) + \dots $$

The first two terms are the Euler step, since $\mathbf{y}' = \mathbf{f}$. So one step drops the term $h^2\mathbf{y}''/2$. This is the *local error*, the error of one step from an exact start. A run to a fixed time $T$ takes $(T - t_0)/h$ steps. If their local errors added up, the error at the end would be about $(T - t_0)/h$ times $h^2\mathbf{y}''/2$, of the order $h$.

The errors do more than add. An error made early moves the solution onto a neighbouring curve, and that curve may run away from the true one. The Lipschitz constant bounds how fast. Let $\mathbf{f}$ satisfy @eq:ode-lipschitz with the constant $L$, and let $|\mathbf{y}''| \le M$ on $[t_0, T]$. Then every step of Euler's method has the *global error*

$$ |\mathbf{y}_n - \mathbf{y}(t_n)| \le \frac{M h}{2L}\Bigl(e^{L(t_n - t_0)} - 1\Bigr) $$ {#eq:ode-euler-bound}

[@hairer1993]. The bound is of the order $h$, so Euler's method has *order 1*. Its factor $e^{L(t_n - t_0)}$ warns that the error may grow fast with the length of the run.

## Euler's method on a pendulum and an orbit

Take first the pendulum with a small swing, where $\sin\theta \approx \theta$. Choose units with $g/l = 1$, and write $y$ for $\theta$ and $v$ for $\omega$. The system is $y' = v$ and $v' = -y$, and one Euler step reads

$$ y_{n+1} = y_n + h v_n, \qquad v_{n+1} = v_n - h y_n. $$

Square the two equations and add them. The cross terms $2h y_n v_n$ and $-2h v_n y_n$ cancel. What remains is

$$ y_{n+1}^2 + v_{n+1}^2 = (1 + h^2)(y_n^2 + v_n^2). $$ {#eq:ode-euler-growth}

The energy $(y^2 + v^2)/2$ grows by the factor $1 + h^2$ at every step, whatever the step. With $h = 0.1$, the 100 steps to $t = 10$ multiply the amplitude by $1.01^{50} = 1.645$. A shorter step slows the growth, but never stops it.

The full pendulum, @eq:ode-pendulum, does the same. @fig:ode-euler (a) shows its state in the plane of $\theta$ and $\omega$. The exact motion goes round a closed curve, and Euler's method spirals outwards. From $\theta = 1$ rad at rest, with $g/l = 1\ \mathrm{s^{-2}}$ and $h = 0.1$ s, 100 steps raise the energy per unit of $m l^2$ from 0.460 to 0.999 $\mathrm{s^{-2}}$.

The orbit fares worse. Start Encke at perihelion on its Kepler ellipse, with $a = 2.2182116$ au and $e = 0.8470858$ [@sbdb2026encke]. It is then $q = a(1 - e) = 0.33920$ au from the Sun, and moves at 69.50 km/s. One period lasts 1206.710 days, and after it the comet should be back at perihelion. Euler's method puts it elsewhere:

```go file=examples/F5/rk4/rk4_test.go region=eulerorbit
func ExampleEuler_orbit() {
    mu, y0, p := Encke()
    fmt.Println("steps  h (days)  r after one period (au)")
    for _, n := range []int{1207, 4828, 19312, 77248} {
        y := Fixed(Euler, Kepler(mu), 0, y0, p/float64(n), n)
        fmt.Printf("%5d  %8.4f  %6.3f\n", n, p/float64(n), math.Hypot(y[0], y[1]))
    }
    // Output:
    // steps  h (days)  r after one period (au)
    //  1207    0.9998  12.089
    //  4828    0.2499   5.341
    // 19312    0.0625   2.138
    // 77248    0.0156   0.793
}
```

::: figure fig:ode-euler {fig=f5-06-euler width=1}
Euler's method on two systems. (a) The pendulum with $g/l = 1\ \mathrm{s^{-2}}$, released at rest from 1 rad, in the plane of the angle and the angular velocity. The exact motion goes round the closed curve. Euler's method with steps of 0.1 s spirals outwards over 10 s. (b) Comet Encke about the Sun by itself, from perihelion, for one period. The dashed ellipse is the exact orbit. The solid curve is Euler's method with steps of 0.25 days. It ends 5.34 au from the Sun.
:::

With steps of one day, the comet ends 12.09 au from the Sun, out beyond Saturn. At perihelion each step follows a straight tangent, which carries the comet away from the Sun. So the comet gains energy, and its orbit grows. @fig:ode-euler (b) shows the path with steps of 0.25 days. Even 77,248 steps of 22 minutes leave the comet 0.79 au from the Sun, more than twice as far as it should be.

The order shows only in the last rows. From 19,312 to 77,248 steps, the step falls by 4. The error $r - q$ falls from 1.80 au to 0.45 au, a factor of 3.96. In the first rows it falls by only 2.35 and 2.78, because the step is still too long for the leading term to rule. A method with a higher order is needed, and @sec:ode-runge-kutta builds one.

::: check chk:ode-first-order
1. Write $y''' = -y\,y''$ as a system of first order. Which numbers make up the state?
2. Does $f(y) = |y|$ satisfy a Lipschitz condition? Does $f(y) = \sqrt{|y|}$ near $y = 0$?
3. Take four Euler steps of $y' = -y$ from $y(0) = 1$ with $h = 0.5$. Compare with $e^{-2}$.
:::
