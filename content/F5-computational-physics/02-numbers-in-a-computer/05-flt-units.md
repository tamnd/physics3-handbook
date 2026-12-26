---
title: Reduced units
---

Every model has its own scales: a length, a time, an energy that its equations single out. Measure each quantity in those scales and the constants drop out of the equations. The numbers the program meets are then of the order of 1. This section does it for two models, a pendulum and the atoms of argon. It then asks what such units do for round-off and what they do not.

## The pendulum

A simple pendulum of length $L$ obeys
$$ \frac{d^2\theta}{dt^2} = -\frac{g}{L} \sin\theta , $$ {#eq:flt-pendulum}
for a point mass on a rigid rod with no friction. The two constants enter only as the ratio $g/L$, whose inverse square root is a time. Measure time in that unit, $t = \tilde t \sqrt{L/g}$. Each derivative with respect to $t$ becomes $\sqrt{g/L}$ times a derivative with respect to $\tilde t$. So the second derivative gains the factor $g/L$, and it cancels the one on the right:
$$ \frac{d^2\theta}{d\tilde t^2} = -\sin\theta . $$ {#eq:flt-pendulum-reduced}
No parameter is left. The period in this unit depends only on the amplitude $\theta_0$. It has a closed form with the arithmetic-geometric mean $M(a, b)$, the common limit of $a_{n+1} = (a_n + b_n)/2$ and $b_{n+1} = \sqrt{a_n b_n}$:

```go file=examples/F5/floats/units.go region=period
// Period returns the period of a pendulum with the amplitude theta0 (in
// radians, below pi), in units of sqrt(L/g). It uses the mean of Gauss:
// T = 2 pi / M(1, cos(theta0/2)).
func Period(theta0 float64) float64 {
    a, b := 1.0, math.Cos(theta0/2)
    for math.Abs(a-b) > 1e-15*a {
        a, b = (a+b)/2, math.Sqrt(a*b)
    }
    return 2 * math.Pi / a
}
```

The mean converges so fast that five or six passes reach full precision. The example prints the period at three amplitudes:

```go file=examples/F5/floats/units_test.go region=periodexample
func ExamplePeriod() {
    for _, deg := range []float64{10, 90, 170} {
        fmt.Printf("%3.0f %.4f\n", deg, Period(deg*math.Pi/180))
    }
    // Output:
    //  10 6.2952
    //  90 7.4163
    // 170 15.3270
}
```

One run serves every pendulum. For a rod of 1 m, with $g = 9.80665$ m/s², the unit is $\sqrt{L/g} = 0.31933$ s. The small swing then takes $2\pi \times 0.31933 = 2.0064$ s, and a swing of 90° takes $7.4163 \times 0.31933 = 2.3683$ s. For a rod of 4 m the unit doubles and so does every period. @fig:flt-scales (a) shows the whole curve.

## Argon

Two atoms of argon attract each other weakly at a distance and repel strongly when their shells overlap. The potential of Lennard-Jones models this with two constants, the depth $\varepsilon$ of the well and the distance $\sigma$ at which the potential crosses zero:
$$ U(r) = 4\varepsilon \left[ \left( \frac{\sigma}{r} \right)^{12} - \left( \frac{\sigma}{r} \right)^{6} \right] . $$ {#eq:flt-lj}
For argon, Rahman used $\varepsilon/k_\mathrm{B} = 120$ K and $\sigma = 0.34$ nm in his simulation of liquid argon by molecular dynamics [@rahman1964]. With the mass $m = 39.948$ u $= 6.6335 \times 10^{-26}$ kg, the three scales of the model fix a unit of time:
$$ \tau = \sigma \sqrt{\frac{m}{\varepsilon}} = 2.151 \times 10^{-12}\ \mathrm{s} . $$ {#eq:flt-tau}
Units built from the scales of a model in this way are its **reduced units**. Lengths are measured in $\sigma$, energies in $\varepsilon$, masses in $m$, times in $\tau$ and temperatures in $\varepsilon/k_\mathrm{B}$. Newton's law for each atom, $m\,\ddot{\mathbf r} = -\nabla U$, keeps its form with every constant set to 1, and the potential becomes $U^* = 4(r^{*-12} - r^{*-6})$, with $r^* = r/\sigma$:

```go file=examples/F5/floats/units.go region=lj
// LJ returns the Lennard-Jones potential 4 (r^-12 - r^-6) at the
// distance r, in units of epsilon, with r in units of sigma.
func LJ(r float64) float64 {
    s6 := 1 / (r * r * r * r * r * r)
    return 4 * (s6*s6 - s6)
}
```

Its minimum lies at $r^* = 2^{1/6} = 1.1225$, with $U^* = -1$, as @fig:flt-scales (b) shows. Liquid argon boils at 87.3 K under one atmosphere, which is $T^* = 87.3/120 = 0.7275$. The numbers of a simulation in these units lie between about 0.1 and 10.

In SI units the same simulation would hold masses of $10^{-26}$ kg, distances of $10^{-10}$ m and forces of $10^{-11}$ N. The term $(\sigma/r)^{12}$ is harmless, but a program that forms $r^{12}$ in metres meets about $10^{-113}$. That is far inside the range of `float64`. It is outside the range of `float32`, whose smallest positive number is $1.4 \times 10^{-45}$:

```go file=examples/F5/floats/units_test.go region=argon
func Example_argon() {
    const u, kB = 1.66053906660e-27, 1.380649e-23 // kg, J/K
    m, eps, sigma := 39.948*u, 120*kB, 0.34e-9    // argon: kg, J, m
    fmt.Printf("tau = %.4g s\n", sigma*math.Sqrt(m/eps))
    r := float32(0.38e-9) // a distance in metres, in float32
    r6 := r * r * r * r * r * r
    fmt.Println(r6, 1/(r6*r6), LJ(0.38/0.34))
    // Output:
    // tau = 2.151e-12 s
    // 0 +Inf -0.9993172807181516
}
```

The sixth power of 0.38 nm, $3.0 \times 10^{-57}$ m⁶, underflows to 0 in `float32`, and its inverse square becomes `+Inf`. In reduced units the same distance is 1.1176, and the potential there is $-0.99932$.

::: figure fig:flt-scales {fig=f5-02-scales width=1}
Two models in reduced units. (a) The period $T$ of a pendulum in units of $\sqrt{L/g}$, against the amplitude $\theta_0$, from `Period`. The dashed line is the period of a small swing, $2\pi$; at 90° the period is 7.42. (b) The potential of Lennard-Jones in units of $\varepsilon$, against the distance in units of $\sigma$. Its minimum is $-1$ at $r/\sigma = 2^{1/6}$. With $\varepsilon/k_\mathrm{B} = 120$ K and $\sigma = 0.34$ nm, curve (b) is the model of argon used by Rahman [@rahman1964].
:::

## What reduced units do and do not fix

They fix three things. First, the range: the numbers lie near 1, so no product of a few of them overflows or underflows, in `float32` or `float64`. Second, the count of parameters. The pendulum of @eq:flt-pendulum-reduced has none, and a fluid of Lennard-Jones atoms has two, $T^*$ and the density $\rho^* = n\sigma^3$, in place of five. One run in reduced units serves every gas the model fits, at the matching temperature and density. Third, readability. A distance of 1.5 says that two atoms are one and a half diameters apart. A value of 1000 in a table points to a mistake at once.

They do not fix round-off. A change of units multiplies every number of the same kind by one constant. The relative gap of a float does not depend on its size, so the relative error of each operation stays what @eq:flt-model says. A difference of two close numbers keeps its $\kappa$ from @eq:flt-kappa, because $\kappa$ is a ratio of numbers of the same kind. The energy of a liquid is a sum of many terms of both signs in any units, and its round-off is the same. Converting the results back to SI costs one more rounding each. Reduced units keep the numbers in range and the program readable. Cancellation still needs the cures of @sec:flt-cancellation.

::: check chk:flt-units
1. What is the period of a pendulum 0.25 m long, swinging with a small amplitude, in seconds? Take $\sqrt{L/g}$ from the text.
2. A run in reduced units for argon lasts $t^* = 1000$. How long is that in seconds?
3. Does the program of @eq:flt-climb become more accurate if $GM/R$ is taken as the unit of energy? Why?
:::
