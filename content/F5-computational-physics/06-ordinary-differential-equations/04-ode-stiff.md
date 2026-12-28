---
title: Stiff equations
---

Radon gas seeps from the ground into houses, and its decay products cling to dust. Two of them follow each other closely. Bismuth-214 decays with a half-life of 19.9 minutes into polonium-214. Polonium-214 decays with a half-life of only 163.47 μs [@kondev2021]. A program that follows the decay of radon must carry both. Their time scales differ by a factor of seven million. This section shows what such a gap does to the methods of the chapter, and how a different kind of step avoids the trouble.

## Two rates far apart

Let $N_\mathrm{Bi}$ and $N_\mathrm{Po}$ be the numbers of atoms of the two kinds, as fractions of the bismuth atoms at the start. Each kind decays at the rate $\lambda = \ln 2/t_{1/2}$. Each decay of bismuth makes one atom of polonium:

$$ N_\mathrm{Bi}' = -\lambda_\mathrm{Bi} N_\mathrm{Bi}, \qquad N_\mathrm{Po}' = \lambda_\mathrm{Bi} N_\mathrm{Bi} - \lambda_\mathrm{Po} N_\mathrm{Po}. $$ {#eq:ode-bipo}

The rates are $\lambda_\mathrm{Bi} = \ln 2/(1194\ \mathrm{s}) = 5.8053 \times 10^{-4}\ \mathrm{s^{-1}}$ and $\lambda_\mathrm{Po} = \ln 2/(163.47\ \mu\mathrm{s}) = 4240.2\ \mathrm{s^{-1}}$. Their ratio is $7.30 \times 10^6$.

Start with pure bismuth, $N_\mathrm{Bi} = 1$ and $N_\mathrm{Po} = 0$. The exact solution is

$$ N_\mathrm{Bi} = e^{-\lambda_\mathrm{Bi} t}, \qquad N_\mathrm{Po} = \frac{\lambda_\mathrm{Bi}}{\lambda_\mathrm{Po} - \lambda_\mathrm{Bi}}\bigl(e^{-\lambda_\mathrm{Bi} t} - e^{-\lambda_\mathrm{Po} t}\bigr), $$ {#eq:ode-bipo-exact}

as substitution into @eq:ode-bipo confirms. The second exponential is $e^{-4.24} = 0.014$ after 1 ms, and below $10^{-9}$ after 5 ms. From then on polonium follows bismuth with the fixed ratio

$$ \frac{N_\mathrm{Po}}{N_\mathrm{Bi}} = \frac{\lambda_\mathrm{Bi}}{\lambda_\mathrm{Po} - \lambda_\mathrm{Bi}} = 1.3691 \times 10^{-7}. $$ {#eq:ode-bipo-ratio}

Polonium then decays as fast as it is made. The whole solution changes on the time scale of bismuth, $1/\lambda_\mathrm{Bi} = 1723$ s. A step of a few seconds would follow it closely.

## Euler's method breaks down

Take Euler's method @eq:ode-euler with the step $h$. The step for polonium is

$$ N_{\mathrm{Po},n+1} = (1 - h\lambda_\mathrm{Po}) N_{\mathrm{Po},n} + h\lambda_\mathrm{Bi} N_{\mathrm{Bi},n}. $$

Over a few steps, bismuth hardly changes. Let $P$ be the value of polonium that one step leaves unchanged. It obeys $P = (1 - h\lambda_\mathrm{Po})P + h\lambda_\mathrm{Bi} N_\mathrm{Bi}$, so $P = \lambda_\mathrm{Bi} N_\mathrm{Bi}/\lambda_\mathrm{Po}$. That is the ratio @eq:ode-bipo-ratio to within $1.4 \times 10^{-7}$ of itself. Subtract the equation for $P$ from the step:

$$ N_{\mathrm{Po},n+1} - P = (1 - h\lambda_\mathrm{Po})(N_{\mathrm{Po},n} - P). $$ {#eq:ode-euler-factor}

Each step multiplies the distance from $P$ by the factor $1 - h\lambda_\mathrm{Po}$. If the factor lies between $-1$ and 1, the distance shrinks, and the computed polonium settles at $P$. If the factor is below $-1$, the distance changes sign at every step and grows. So Euler's method needs

$$ h \le \frac{2}{\lambda_\mathrm{Po}} = 4.7167 \times 10^{-4}\ \mathrm{s}. $$ {#eq:ode-euler-limit}

The test takes 200 steps of four lengths near the limit:

```go file=examples/F5/rk4/rk4_test.go region=stiffeuler
func ExampleEuler_stiff() {
    l1, l2 := math.Ln2/(19.9*60), math.Ln2/163.47e-6
    f := func(t float64, y, dy []float64) {
        dy[0] = -l1 * y[0]
        dy[1] = l1*y[0] - l2*y[1]
    }
    fmt.Printf("rates %.4e and %.4e per s, limit 2/rate = %.4e s\n", l1, l2, 2/l2)
    for _, h := range []float64{0.40e-3, 0.46e-3, 0.48e-3, 0.60e-3} {
        y := Fixed(Euler, f, 0, []float64{1, 0}, h, 200)
        fmt.Printf("h = %.2f ms: 1 - h rate = %6.3f, Po after 200 steps %10.3e\n", 1000*h, 1-h*l2, y[1])
    }
    // Output:
    // rates 5.8053e-04 and 4.2402e+03 per s, limit 2/rate = 4.7167e-04 s
    // h = 0.40 ms: 1 - h rate = -0.696, Po after 200 steps  1.369e-07
    // h = 0.46 ms: 1 - h rate = -0.950, Po after 200 steps  1.369e-07
    // h = 0.48 ms: 1 - h rate = -1.035, Po after 200 steps -1.410e-04
    // h = 0.60 ms: 1 - h rate = -1.544, Po after 200 steps -7.464e+30
}
```

With 0.46 ms the factor is $-0.950$, and polonium settles at $1.369 \times 10^{-7}$. With 0.48 ms the factor is $-1.035$. After 200 steps polonium is $-1.4 \times 10^{-4}$, a negative number of atoms a thousand times larger than the true one. With 0.60 ms it reaches $-7.5 \times 10^{30}$. @fig:ode-stiff (a) shows the first 60 steps of the two middle runs.

::: figure fig:ode-stiff {fig=f5-06-stiff width=1}
The decay of bismuth-214 into polonium-214, @eq:ode-bipo, with the half-lives 19.9 min and 163.47 μs. (a) Euler's method from pure bismuth: polonium divided by its value $P$ at rest, after each of the first 60 steps. With the step of 0.46 ms the swings die out, and with 0.48 ms they grow. (b) Bismuth over one hour: the exact curve, and the implicit Euler step with six steps of 600 s. Each step is 1.27 million times longer than the limit of Euler's method.
:::

The limit has nothing to do with accuracy. After 5 ms the fast exponential is gone from the true solution. Yet it sets the step of Euler's method for as long as the run lasts.

::: example ex:ode-stiff-limit (How many steps for one hour?)
Follow the decay of @eq:ode-bipo for one hour, by Euler's method and by RK4.

The system is linear. Its matrix is triangular, so its eigenvalues are the diagonal entries $-\lambda_\mathrm{Bi}$ and $-\lambda_\mathrm{Po}$. A Runge-Kutta step treats each of the two modes as $y' = \lambda y$ with its own $\lambda$. It multiplies each mode by its factor $R(h\lambda)$, and both factors must stay within $[-1, 1]$. The faster mode sets the limit.

For Euler's method, $R(z) = 1 + z$. @eq:ode-euler-limit allows at most $4.7167 \times 10^{-4}$ s, so one hour takes

$$ \frac{3600\ \mathrm{s}}{4.7167 \times 10^{-4}\ \mathrm{s}} = 7.63 \times 10^6\ \text{steps}. $$

For RK4, $R(z)$ is the polynomial of @eq:ode-rk4-linear. On the real line, $|R(z)| \le 1$ for $-2.785 \le z \le 0$ (@exr:ode-rk4-stability). So $h \le 2.785/\lambda_\mathrm{Po} = 6.57 \times 10^{-4}$ s. One hour takes $5.48 \times 10^6$ steps of four slopes each.

Accuracy by itself would allow far longer steps. Bismuth changes on the scale of 1723 s. For it, $z = -60 \times 5.8053 \times 10^{-4} = -0.0348$ with $h = 60$ s. Each step of RK4 then misses by about $|z|^5/120 = 4.3 \times 10^{-10}$ of the solution, and 60 steps by about $3 \times 10^{-8}$. The fast mode makes RK4 take 90,000 times as many steps.
:::

## Regions of stability

For $y' = \lambda y$ with a complex $\lambda$, a Runge-Kutta method multiplies $y_n$ by a factor $R(z)$, with $z = h\lambda$. The set of $z$ with $|R(z)| \le 1$ is the *region of stability* of the method. For Euler's method it is the disc of radius 1 about $z = -1$. For RK4 it is larger. It reaches $-2.785$ on the real axis and $\pm 2\sqrt{2}$ on the imaginary axis (@exr:ode-rk4-stability).

Every explicit Runge-Kutta method has a polynomial $R(z)$. Each slope is $\lambda$ times a polynomial in $z$ times $y_n$, as for RK4 in @sec:ode-runge-kutta. A polynomial grows without bound as $|z|$ grows. So the region of every explicit method is bounded, and a fast enough decay always limits its step.

An equation is *stiff* when stability, and not accuracy, sets the step of an explicit method. A stiff system has a fast mode that dies out, and a slow one that the program must follow. The name comes from Charles Curtiss and Joseph Hirschfelder, who met such equations in chemical kinetics in 1952 [@curtiss1952]. Networks of chemical reactions, chains of decays and the heat equation on a fine grid are all stiff.

## The implicit Euler step

Take the slope at the end of the step in place of the start:

$$ \mathbf{y}_{n+1} = \mathbf{y}_n + h\,\mathbf{f}(t_{n+1}, \mathbf{y}_{n+1}). $$ {#eq:ode-implicit}

The new state appears on both sides. The method is *implicit*: each step must solve an equation for $\mathbf{y}_{n+1}$. For $y' = \lambda y$ the equation is $y_{n+1} = y_n + z y_{n+1}$. Solve it for $y_{n+1}$:

$$ y_{n+1} = \frac{y_n}{1 - z}. $$ {#eq:ode-implicit-factor}

If the real part of $z$ is at most 0, then $|1 - z| \ge 1$, and the factor is at most 1 in size. The region of stability holds the whole left half of the plane. Every decay stays a decay, whatever the step. Germund Dahlquist called a method with this property *A-stable* in 1963 [@dahlquist1963]. By the argument above, no explicit Runge-Kutta method is A-stable.

For a fast decay, $z$ is large and negative, and the factor $1/(1 - z)$ is close to 0. The implicit step does more than keep the fast mode bounded. It removes it. With $h = 600$ s the factor for polonium is $1/(1 + 600 \times 4240.2) = 3.9 \times 10^{-7}$.

For a linear system $\mathbf{y}' = A\mathbf{y}$, @eq:ode-implicit reads $(I - hA)\mathbf{y}_{n+1} = \mathbf{y}_n$. Each step solves a linear system of equations. For two equations, Cramer's rule does it:

```go file=examples/F5/rk4/rk4.go region=implicit
// Implicit takes one implicit Euler step of the length h for the linear
// system y' = A y of two equations. The step uses the slope at its end, so it
// solves (I - h A) y_new = y, here by Cramer's rule.
func Implicit(a [2][2]float64, y [2]float64, h float64) [2]float64 {
    m00, m01 := 1-h*a[0][0], -h*a[0][1]
    m10, m11 := -h*a[1][0], 1-h*a[1][1]
    det := m00*m11 - m01*m10
    return [2]float64{(m11*y[0] - m01*y[1]) / det, (m00*y[1] - m10*y[0]) / det}
}
```

For a nonlinear $\mathbf{f}$, each step solves @eq:ode-implicit by Newton's method of Chapter 3 (@sec:rts-newton), with the matrix of the partial derivatives of $\mathbf{f}$. A large system needs the methods of Chapter 8 for the linear equations of each Newton step. That work at each step is the price of an implicit method. It pays when the stable step is far longer than the limit of the explicit methods.

The test follows the decay for one hour with steps from 1 s to 600 s, against @eq:ode-bipo-exact:

```go file=examples/F5/rk4/rk4_test.go region=stiffimplicit
func ExampleImplicit() {
    l1, l2 := math.Ln2/(19.9*60), math.Ln2/163.47e-6
    a := [2][2]float64{{-l1, 0}, {l1, -l2}}
    n1 := math.Exp(-l1 * 3600)
    n2 := l1 / (l2 - l1) * (n1 - math.Exp(-l2*3600))
    fmt.Printf("exact after 1 h: Bi %.5f, Po %.4e\n", n1, n2)
    for _, h := range []float64{1, 10, 60, 600} {
        y := [2]float64{1, 0}
        for range int(3600 / h) {
            y = Implicit(a, y, h)
        }
        fmt.Printf("h = %3.0f s: Bi %.5f (%+.2f%%), Po %.4e (%+.2f%%)\n", h, y[0], 100*(y[0]/n1-1), y[1],
            100*(y[1]/n2-1))
    }
    // Output:
    // exact after 1 h: Bi 0.12370, Po 1.6936e-08
    // h =   1 s: Bi 0.12378 (+0.06%), Po 1.6946e-08 (+0.06%)
    // h =  10 s: Bi 0.12445 (+0.61%), Po 1.7038e-08 (+0.61%)
    // h =  60 s: Bi 0.12818 (+3.62%), Po 1.7549e-08 (+3.62%)
    // h = 600 s: Bi 0.16644 (+34.55%), Po 2.2787e-08 (+34.55%)
}
```

No step is unstable. The step of 600 s is 1.27 million times the limit of Euler's method. The errors now come from the order of the method, not from instability. The implicit Euler step has order 1, as Euler's method has. From 1 s to 10 s the error grows from 0.06 to 0.61 percent, by the same factor 10 as the step. At 60 s it is 3.6 percent. Six steps of 600 s are 35 percent off, and @fig:ode-stiff (b) shows how far they lag. Yet they still decay. Euler's method with the same step would multiply the distance from $P$ by $1 - h\lambda_\mathrm{Po} = -2.5 \times 10^6$ at every step.

Polonium has the same percent error as bismuth in every row. The implicit step keeps the ratio of the two at @eq:ode-bipo-ratio for any step, as @exr:ode-implicit-ratio shows. Where accuracy matters as well, there are implicit methods of higher order. Curtiss and Hirschfelder built the backward differentiation formulas, and implicit Runge-Kutta methods reach order 5 with three stages. Hairer and Wanner treat both [@hairer1996]. Library codes for stiff systems, such as `Radau` and `BDF` of SciPy, use them.

## Is the comet stiff?

The orbit has no fast decay. Its fastest motion is the turn of the comet at perihelion, at the angular speed $v/q = 0.0401/0.3392 = 0.118$ per day. For an orbit, $z$ lies near the imaginary axis, with $|z|$ about $h$ times that speed. RK4 stays stable up to $|z| = 2\sqrt{2}$ there, so steps up to about 24 days would be stable. The adaptive steps of @sec:ode-adaptive are 0.374 days at perihelion with the tolerance $10^{-10}$. Accuracy sets them, not stability. The comet is not stiff, and an explicit method such as RK4 is the right tool for it.

::: check chk:ode-stiff
1. A decay has the rate $\lambda = 50\ \mathrm{s^{-1}}$. What is the longest stable step of Euler's method? Of RK4?
2. Take one step of $y' = -10y$ from $y(0) = 1$ with $h = 1$, by Euler's method and by the implicit Euler step. Compare both with the exact value.
3. A system has the single rate $10^6\ \mathrm{s^{-1}}$, and you need its solution for the first 5 μs only. Is it stiff?
:::
