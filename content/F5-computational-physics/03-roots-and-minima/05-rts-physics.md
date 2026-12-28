---
title: Roots in physics
---

Three problems of physics end in an equation that no formula solves. In each, the physics gives what the methods need: a bracket, a good start, or a way to remove a pole. The methods of this chapter then give the answer to the last digit.

## Wien's constant

A black body at temperature $T$ radiates most strongly near one wavelength, and that wavelength moves as $1/T$ [@wien1893]. Planck's law gives the energy per unit volume and per unit of wavelength [@planck1900b],

$$ u_\lambda = \frac{8\pi hc}{\lambda^5} \, \frac{1}{e^{hc/(\lambda kT)} - 1}. $$ {#eq:rts-planck}

Write $x = hc/(\lambda kT)$. At a fixed $T$, $u_\lambda$ is a constant times $x^5/(e^x - 1)$, and $x$ falls as $\lambda$ grows. So the peak of $u_\lambda$ is the peak of $x^5/(e^x - 1)$. Its derivative is

$$ \frac{d}{dx}\, \frac{x^5}{e^x - 1} = \frac{5x^4(e^x - 1) - x^5 e^x}{(e^x - 1)^2}. $$

The derivative is zero where $5(e^x - 1) = x e^x$. Divide by $e^x$ to get

$$ x = 5\left(1 - e^{-x}\right). $$ {#eq:rts-wien}

The equation has the root $x = 0$, which is not a peak. The other root lies below 5, because the right side is less than 5. At $x = 5$ the factor $e^{-5} = 0.0067$ is small, so 5 is a good start. Newton's method on $f(x) = x - 5(1 - e^{-x})$, with $f'(x) = 1 - 5e^{-x}$, gives the root in four steps:

```go file=examples/F5/roots/physics.go region=wien
// WienX solves x = 5(1 - e^-x), the peak of the Planck spectrum per unit of
// wavelength with x = hc/(λkT), by Newton's method from x = 5.
func WienX() (float64, int) {
    f := func(x float64) float64 { return x - 5*(1-math.Exp(-x)) }
    df := func(x float64) float64 { return 1 - 5*math.Exp(-x) }
    x, n, _ := Newton(f, df, 5, 1e-15, 50)
    return x, n
}
```

```go file=examples/F5/roots/physics_test.go region=wienexample
func ExampleWienX() {
    x, n := WienX()
    c2 := PlanckH * LightC / BoltzK // hc/k, m K
    fmt.Printf("x = %.15f after %d steps\n", x, n)
    fmt.Printf("hc/k = %.10e m K, b = hc/(xk) = %.10e m K\n", c2, c2/x)
    g := 5.0
    for k := 1; k <= 4; k++ {
        g = 5 * (1 - math.Exp(-g)) // the fixed-point iteration
        fmt.Printf("%d %.15f %9.2e\n", k, g, g-x)
    }
    // Output:
    // x = 4.965114231744277 after 4 steps
    // hc/k = 1.4387768775e-02 m K, b = hc/(xk) = 2.8977719552e-03 m K
    // 1 4.966310265004573  1.20e-03
    // 2 4.965155931341398  4.17e-05
    // 3 4.965115686436428  1.45e-06
    // 4 4.965114282492292  5.07e-08
}
```

So $x = 4.965114231744277$. Since 2019 the SI fixes $h$, $c$ and $k$ exactly [@bipm2019], so $hc/k = 1.4387768775 \times 10^{-2}$ m K has no uncertainty. Then Wien's constant is

$$ b = \frac{hc}{xk} = 2.8977719552 \times 10^{-3}\ \mathrm{m\,K}, $$

and $\lambda_\mathrm{max} = b/T$. CODATA gives the same digits, with no uncertainty [@mohr2025]. A lamp filament at 3000 K peaks at 965.9 nm, in the infrared.

The equation also invites a plainer method: put a guess into the right side of @eq:rts-wien and take the result as the next guess. The program prints four such steps from 5. The errors are $1.20 \times 10^{-3}$, $4.17 \times 10^{-5}$, $1.45 \times 10^{-6}$ and $5.07 \times 10^{-8}$, each 0.0349 times the last. The reason is the slope of the right side, $g(x) = 5(1 - e^{-x})$. Near the root, $x_{n+1} - x = g(x_n) - g(x) \approx g'(x)(x_n - x)$, and at the root $g'(x) = 5e^{-x} = 5 - x = 0.034886$. Such a fixed-point iteration converges near a root $x$ when $\lvert g'(x) \rvert < 1$, and then each error is about $\lvert g'(x) \rvert$ times the last. Here that gives 16 digits in ten steps. The same iteration on $x = \ln(5/(5 - x))$, which has the same root, has $g' = 1/(5 - x) = 28.7$ and runs away.

## The point L1

A spacecraft between the Sun and the Earth can keep its place in a frame that turns with the Earth. There the pull of the Sun, the pull of the Earth and the centrifugal force balance. The place is the Lagrange point L1, where the observatory SOHO watches the Sun.

Take the distance between the Sun and the Earth as the unit of length. Let the two bodies move on circles about their centre of mass. Write $\mu = m/(M + m)$ for the mass $m$ of the Earth and the mass $M$ of the Sun. Choose the unit of time so that $G(M + m) = 1$; then the frame turns once in $2\pi$. The Sun is at $x = -\mu$ and the Earth at $x = 1 - \mu$. A body at rest in the frame at $x$, between them, feels three forces per unit mass along the line. The Sun pulls it toward $-x$ with $(1 - \mu)/(x + \mu)^2$. The Earth pulls it toward $+x$ with $\mu/(1 - \mu - x)^2$. The centrifugal force pushes it outward with $x$. Let $r$ be the distance from the Earth, so $x = 1 - \mu - r$. The balance becomes

$$ \frac{1 - \mu}{(1 - r)^2} - \frac{\mu}{r^2} - (1 - \mu - r) = 0. $$ {#eq:rts-l1}

The physics gives the bracket. For small $\mu$ the point is near the Earth, so $r$ is small. Then $(1 - r)^{-2} \approx 1 + 2r$, and with $\mu$ dropped next to 1 the balance becomes $3r = \mu/r^2$. This is Hill's estimate,

$$ r_\mathrm{H} = \left(\frac{\mu}{3}\right)^{1/3}. $$ {#eq:rts-hill}

The left side of @eq:rts-l1 is negative at $r_\mathrm{H}/2$ and positive at $2r_\mathrm{H}$, so `Safe` can start there:

```go file=examples/F5/roots/physics.go region=l1
// L1 returns the distance r of the Lagrange point L1 from the smaller body,
// in units of the distance between the two bodies, for the mass ratio
// mu = m/(M + m). It is the root in (0, 1) of the balance of the two pulls
// and the centrifugal force in the frame that turns with the bodies,
//
// (1-mu)/(1-r)² - mu/r² - (1-mu-r) = 0,
//
// found by Safe in the bracket [(mu/3)^(1/3)/2, 2(mu/3)^(1/3)] for mu < 0.01.
func L1(mu float64) (float64, int, error) {
    f := func(r float64) float64 {
        return (1-mu)/((1-r)*(1-r)) - mu/(r*r) - (1 - mu - r)
    }
    h := math.Cbrt(mu / 3) // Hill's estimate
    return Safe(f, h/2, 2*h, 1e-15)
}
```

The Sun has 328 900.56 times the mass of the Earth and the Moon together [@jplplanphys2026], so $\mu = 3.040423 \times 10^{-6}$:

```go file=examples/F5/roots/physics_test.go region=l1example
func ExampleL1() {
    mu := 1 / (SunEarth + 1)
    r, n, _ := L1(mu)
    h := math.Cbrt(mu / 3)
    fmt.Printf("mu = %.6e\n", mu)
    fmt.Printf("Hill: r = %.10f, %.0f km\n", h, h*AU/1e3)
    fmt.Printf("root: r = %.10f, %.0f km, %d evaluations\n", r, r*AU/1e3, n)
    // Output:
    // mu = 3.040423e-06
    // Hill: r = 0.0100447147, 1502668 km
    // root: r = 0.0100109772, 1497621 km, 10 evaluations
}
```

With the distance of 1 au [@iau2012], L1 lies 1 497 621 km from the Earth, about 1.5 million km. Hill's estimate puts it 1 502 668 km out, 0.34 percent too far. `Safe` needed ten evaluations of the balance.

## The levels of a finite well

An electron in a square well of depth $V_0$ and width $2a$ has a few bound levels, with energies $E$ between $-V_0$ and 0. Inside the well its wave function is $\cos kx$ for an even state or $\sin kx$ for an odd one, with $\hbar k = \sqrt{2m(E + V_0)}$. Outside it falls as $e^{-\kappa \lvert x \rvert}$, with $\hbar\kappa = \sqrt{-2mE}$. The wave function and its slope must match at $x = a$. For an even state, $\cos$ and its slope $-k\sin$ must be in the same ratio as $e^{-\kappa x}$ and $-\kappa e^{-\kappa x}$, so $k \tan ka = \kappa$. For an odd state the same argument gives $-k \cot ka = \kappa$. Write $\xi = ka$ and $\eta = \kappa a$. Then $\xi^2 + \eta^2 = z_0^2$, with the strength of the well $z_0 = a\sqrt{2mV_0}/\hbar$, and the levels are the roots of

$$ \xi \tan \xi = \sqrt{z_0^2 - \xi^2}, \qquad -\xi \cot \xi = \sqrt{z_0^2 - \xi^2}. $$ {#eq:rts-well}

The first equation gives the even states and the second the odd ones. @fig:rts-well draws the three sides of @eq:rts-well. The levels are where the circle of radius $z_0$ meets the branches of $\xi\tan\xi$ and $-\xi\cot\xi$.

::: figure fig:rts-well {fig=f5-03-well width=1}
The levels of a finite well of strength $z_0 = 3.6226$, for an electron in a well 1.00 nm wide and 2.00 eV deep. The circle is $\eta = \sqrt{z_0^2 - \xi^2}$; it looks flat because the two axes have different scales. Accent curves: $\xi\tan\xi$, for the even states. Ink dashed curve: $-\xi\cot\xi$, for the odd state. The dotted lines at $\pi/2$, $\pi$ and $3\pi/2$ mark the poles of $\tan$ and $\cot$. The dots are the three levels, at $\xi = 1.2257$, $2.4127$ and $3.4508$.
:::

The poles are a trap. At $\xi = \pi/2$ the function $\xi\tan\xi - \eta$ jumps from $+\infty$ to $-\infty$. A bracket across the pole has a change of sign, and bisection converges to the pole, as it did for $1/x$ in @sec:rts-bisection. So take the poles out first. Multiply the even condition by $\cos\xi$ and the odd one by $-\sin\xi$:

$$ \xi\sin\xi - \eta\cos\xi = 0, \qquad \xi\cos\xi + \eta\sin\xi = 0. $$ {#eq:rts-well-smooth}

These functions are smooth on $[0, z_0]$ and have no other roots. At a root of the first, $\cos\xi = 0$ would need $\xi\sin\xi = 0$ as well, which cannot happen for $\xi > 0$. At each multiple of $\pi/2$ one term of each function vanishes. The sign of the other term changes from one multiple to the next. So each quarter period holds a change of sign of one of the two functions. The even roots lie in $[0, \pi/2]$, $[\pi, 3\pi/2]$, and so on, and the odd roots in the quarters between. A quarter that starts below $z_0$ holds one level, so the well has $\lceil 2z_0/\pi \rceil$ levels.

```go file=examples/F5/roots/physics.go region=well
// WellLevels returns the roots ξ in (0, z0) of the matching conditions of a
// finite square well of strength z0 = a√(2mV0)/ħ, in order: the even states,
// ξ tan ξ = η, and the odd ones, -ξ cot ξ = η, with η = √(z0² - ξ²). The poles
// of tan and cot are taken out first: the even condition is written as
// ξ sin ξ - η cos ξ = 0 and the odd one as ξ cos ξ + η sin ξ = 0. Each root
// lies in its own quarter period, [kπ/2, (k+1)π/2] for k = 0, 1, 2, ...,
// cut at z0, and is found there by Safe.
func WellLevels(z0 float64) []float64 {
    var xs []float64
    for k := 0; float64(k)*math.Pi/2 < z0; k++ {
        f := func(x float64) float64 {
            eta := math.Sqrt(math.Max(z0*z0-x*x, 0))
            if k%2 == 0 {
                return x*math.Sin(x) - eta*math.Cos(x)
            }
            return x*math.Cos(x) + eta*math.Sin(x)
        }
        lo, hi := float64(k)*math.Pi/2, math.Min(float64(k+1)*math.Pi/2, z0)
        if x, _, err := Safe(f, lo, hi, 1e-14); err == nil && x > 0 && x < z0 {
            xs = append(xs, x)
        }
    }
    return xs
}
```

Take an electron in a well 1.00 nm wide and 2.00 eV deep, with the mass of the electron from CODATA [@mohr2025]:

```go file=examples/F5/roots/physics_test.go region=wellexample
func ExampleWellLevels() {
    const a, v0 = 0.5e-9, 2.0 // the half width (m) and the depth (eV)
    hbar := PlanckH / (2 * math.Pi)
    z0 := a * math.Sqrt(2*ElectronM*v0*ElectronV) / hbar
    inf := hbar * hbar / (2 * ElectronM * a * a) / ElectronV // eV, times ξ² for the infinite well
    fmt.Printf("z0 = %.6f, %d levels\n", z0, int(math.Ceil(2*z0/math.Pi)))
    for k, x := range WellLevels(z0) {
        xi := float64(k+1) * math.Pi / 2 // the infinite well
        fmt.Printf("xi = %.6f: %.6f eV above the bottom (infinite well %.6f eV)\n", x, v0*x*x/(z0*z0), inf*xi*xi)
    }
    // Output:
    // z0 = 3.622626, 3 levels
    // xi = 1.225652: 0.228938 eV above the bottom (infinite well 0.376030 eV)
    // xi = 2.412735: 0.887160 eV above the bottom (infinite well 1.504121 eV)
    // xi = 3.450811: 1.814786 eV above the bottom (infinite well 3.384271 eV)
}
```

The strength is $z_0 = 3.622626$, so the well holds three levels, two even and one odd. They lie 0.228938, 0.887160 and 1.814786 eV above the bottom. An infinite well of the same width has its levels at $\xi = \pi/2$, $\pi$ and $3\pi/2$, 0.376030, 1.504121 and 3.384271 eV above the bottom. The finite well's levels are lower, by 39 to 46 percent. The wave leaks into the walls, so it is longer than in the infinite well. The top level lies only 0.185 eV below the rim.
