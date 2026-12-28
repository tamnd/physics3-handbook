---
title: Minima
---

Many questions of physics ask for the lowest point of a function, not for a zero. A molecule sits at the minimum of its energy, and a fitted line has the least sum of squares. There are two ways to find a minimum. You can follow the values of $f$ downhill. Or you can find the zero of $f'$ with the methods of the first half of the chapter. The two give different precision, and the reason is the same rounding that @sec:flt-roundoff described.

## Three points make a bracket

A root is bracketed by two points where $f$ has opposite signs. A minimum needs three points. Let $a < c < b$ with $f(c) < f(a)$ and $f(c) < f(b)$. A continuous $f$ then has its lowest value on $[a, b]$ somewhere inside, so $[a, b]$ holds a minimum.

To shrink the bracket, evaluate $f$ at a fourth point $d$, say between $c$ and $b$. If $f(d) < f(c)$, the points $c < d < b$ form a new bracket $[c, b]$ with $d$ inside. Otherwise $a < c < d$ form the bracket $[a, d]$ with $c$ inside. Either way the new bracket again has a point inside where $f$ is known.

## The golden section

Where should the new point go? Take a bracket of length 1. Put the two inner points at the same distance $r$ from the two ends, at $1 - r$ and $r$, with $r > 1/2$. Whichever part is dropped, the new bracket has length $r$. The next step should look like this one. So the old inner point must sit at one of the two places that the rule picks in the new bracket. In the bracket $[0, r]$ those places are $r(1 - r)$ and $r^2$, and the old point $1 - r$ must equal $r^2$. So $r^2 + r - 1 = 0$, and the positive root is

$$ r = \frac{\sqrt5 - 1}{2} = 0.618034 = \frac{1}{\varphi}, $$ {#eq:rts-golden}

where $\varphi = (1 + \sqrt5)/2$ is the golden ratio. Each step keeps the fraction 0.618034 of the bracket and costs one evaluation of $f$. Bisection keeps one half for each evaluation. To shrink a bracket by the same factor, the golden section needs $\ln 2/\ln\varphi = 1.44$ times as many evaluations.

```go file=examples/F5/roots/minima.go region=golden
// invPhi is 1/φ = (√5 - 1)/2, the fraction of the bracket that each step of Golden keeps.
const invPhi = 0.6180339887498949

// Golden finds a minimum of f in [a, b] by the golden section. It keeps two
// inner points, c = b - (b-a)/φ and d = a + (b-a)/φ, and drops the part of
// the bracket beyond the higher of the two. The point that stays is an inner
// point of the new bracket in the right place, so each step costs one
// evaluation of f. Golden stops when the bracket is no longer than tol, or
// after 200 steps, and returns the midpoint and the number of steps.
func Golden(f func(float64) float64, a, b, tol float64) (float64, int) {
    if a > b {
        a, b = b, a
    }
    c, d := b-invPhi*(b-a), a+invPhi*(b-a)
    fc, fd := f(c), f(d)
    n := 0
    for ; n < 200 && b-a > tol; n++ {
        if fc < fd { // a minimum lies in [a, d]
            b, d, fd = d, c, fc
            c = b - invPhi*(b-a)
            fc = f(c)
        } else { // a minimum lies in [c, b]
            a, c, fc = c, d, fd
            d = a + invPhi*(b-a)
            fd = f(d)
        }
    }
    return a + (b-a)/2, n
}
```

## The minimum of a pair of atoms

Two atoms of argon attract each other at a distance and repel when they are pushed together. The Lennard-Jones potential gives the energy of the pair at a distance $r$,

$$ V(r) = 4\varepsilon\left[\left(\frac{\sigma}{r}\right)^{12} - \left(\frac{\sigma}{r}\right)^{6}\right]. $$ {#eq:rts-lj}

Rahman used it for liquid argon with $\varepsilon/k = 120$ K and $\sigma = 0.34$ nm [@rahman1964]. In the reduced units of @sec:flt-units, $r$ is measured in units of $\sigma$ and $V$ in units of $\varepsilon$, so $V = 4(r^{-12} - r^{-6})$. Its slope is $V'(r) = 24(r^{-7} - 2r^{-13})$. The slope is zero where $r^6 = 2$, so the minimum lies at $r_\mathrm{m} = 2^{1/6} = 1.122462048309373$ with $V(r_\mathrm{m}) = -1$. For argon that is $0.3816$ nm. The exact answer lets us measure the error of each method.

```go file=examples/F5/roots/minima.go region=lj
// LJ is the Lennard-Jones potential V(r) = 4[(1/r)^12 - (1/r)^6] in units of
// its depth ε, with r in units of σ, and LJ1 and LJ2 are its first and second
// derivatives.
func LJ(r float64) float64 {
    s := math.Pow(r, -6)
    return 4 * (s*s - s)
}

// LJ1 is dV/dr = 24(r^-7 - 2 r^-13).
func LJ1(r float64) float64 {
    return 24 * (math.Pow(r, -7) - 2*math.Pow(r, -13))
}

// LJ2 is d²V/dr² = 24(26 r^-14 - 7 r^-8).
func LJ2(r float64) float64 {
    return 24 * (26*math.Pow(r, -14) - 7*math.Pow(r, -8))
}
```

Start the golden section on $[1, 2]$. The first inner points are $c = 1.381966$ and $d = 1.618034$, with $V(c) = -0.491785$ and $V(d) = -0.210490$. Since $V(c) < V(d)$, the part $[d, 2]$ is dropped (@fig:rts-golden (a)). The program runs to three tolerances:

```go file=examples/F5/roots/minima_test.go region=goldenexample
func ExampleGolden() {
    fmt.Printf("r_m = %.16f, V''(r_m) = %.6f\n", rmin, LJ2(rmin))
    for _, tol := range []float64{1e-4, 1e-8, 1e-12} {
        r, n := Golden(LJ, 1, 2, tol)
        fmt.Printf("tol %g: r = %.16f after %d steps, error %9.2e\n", tol, r, n, r-rmin)
    }
    // Output:
    // r_m = 1.1224620483093730, V''(r_m) = 57.146438
    // tol 0.0001: r = 1.1224454386712108 after 20 steps, error -1.66e-05
    // tol 1e-08: r = 1.1224620502261531 after 39 steps, error  1.92e-09
    // tol 1e-12: r = 1.1224620497030204 after 58 steps, error  1.39e-09
}
```

With a tolerance of $10^{-4}$ the error is $1.66 \times 10^{-5}$, inside the tolerance. With $10^{-8}$ the error is $1.92 \times 10^{-9}$. With $10^{-12}$ the program takes 19 more steps, and the error is still $1.39 \times 10^{-9}$. The extra steps buy nothing.

::: figure fig:rts-golden {fig=f5-03-golden width=1}
The golden section on the Lennard-Jones potential $V = 4(r^{-12} - r^{-6})$, in units of $\varepsilon$ and $\sigma$. (a) $V$ on $[1, 2]$. Below it, the brackets of `Golden` before each of the first four steps and after the fourth, with ticks at the inner points. (b) The size of the error against the number of evaluations of $V$ or of its derivatives. Hollow dots: the midpoint of the bracket of the golden section. Filled dots: Newton's method on $V'$ from $r = 1$, at two evaluations a step. The dotted line is the floor $1.39 \times 10^{-9}$ of @eq:rts-min-floor.
:::

## Why a minimum is known to half the digits

Near the minimum, $V$ is close to its Taylor polynomial,

$$ V(r) \approx V(r_\mathrm{m}) + \tfrac12 V''(r_\mathrm{m})(r - r_\mathrm{m})^2, $$

with no linear term, since $V'(r_\mathrm{m}) = 0$. Here $V''(r_\mathrm{m}) = 72/2^{1/3} = 57.146438$. Above $-1$ and close to it the floats are $\epsilon_\mathrm{m}/2 = 2^{-53}$ apart, so the computed $V$ rounds to $-1$ whenever $V + 1 < 2^{-54}$. That happens for $\tfrac12 V''(r_\mathrm{m})(r - r_\mathrm{m})^2 < 2^{-54}$. So every $r$ with

$$ \lvert r - r_\mathrm{m} \rvert < \sqrt{\frac{2 \times 2^{-54}}{V''(r_\mathrm{m})}} = 1.39 \times 10^{-9} $$ {#eq:rts-min-floor}

gives the same value of $V$, and comparing values cannot pick one of them. That is the error at which the golden section stopped.

The same holds for any smooth $f$ with $f''(x_\mathrm{m}) > 0$ and $f(x_\mathrm{m}) \ne 0$, computed with a relative error near $\epsilon_\mathrm{m}$. A method that only compares values finds $x_\mathrm{m}$ to about $\sqrt{\epsilon_\mathrm{m} \lvert f(x_\mathrm{m})\rvert / f''(x_\mathrm{m})}$. When $\lvert f \rvert/(x_\mathrm{m}^2 f'')$ is near 1, this is a relative error of about $\sqrt{\epsilon_\mathrm{m}} = 1.5 \times 10^{-8}$: eight digits, not sixteen. A tolerance below that wastes steps. The minimum value $f(x_\mathrm{m})$ is still known to full precision, because $f$ is flat there.

## Newton's method on the slope

At a minimum of a smooth $f$ the slope is zero, so the minimum is a root of $f'$. Newton's method on $f'$ needs $f'$ and $f''$:

$$ x_{n+1} = x_n - \frac{f'(x_n)}{f''(x_n)}. $$ {#eq:rts-newton-min}

Near the minimum, $f'$ crosses zero with the slope $f''(x_\mathrm{m}) \ne 0$. So the root of $f'$ is simple, and the sign of $f'$ is known as close to $x_\mathrm{m}$ as the floats allow. The program runs seven steps from $r = 1$ and seven from $r = 1.3$:

```go file=examples/F5/roots/minima_test.go region=ljnewton
func ExampleNewton_minimum() {
    for _, r0 := range []float64{1, 1.3} {
        r := r0
        for n := 1; n <= 7; n++ {
            r -= LJ1(r) / LJ2(r) // Newton's step on V'
            fmt.Printf("%d %.16f %9.2e\n", n, r, r-rmin)
        }
    }
    // Output:
    // 1 1.0526315789473684 -6.98e-02
    // 2 1.0934930712316753 -2.90e-02
    // 3 1.1161217779234613 -6.34e-03
    // 4 1.1221046301778574 -3.57e-04
    // 5 1.1224608568004029 -1.19e-06
    // 6 1.1224620482960928 -1.33e-11
    // 7 1.1224620483093728 -2.22e-16
    // 1 1.7718811920854813  6.49e-01
    // 2 2.0409416814190484  9.18e-01
    // 3 2.3397950754404495  1.22e+00
    // 4 2.6776245715554037  1.56e+00
    // 5 3.0619397304838962  1.94e+00
    // 6 3.5002737290340633  2.38e+00
    // 7 4.0007798721385175  2.88e+00
}
```

From $r = 1$ the errors fall as $-6.98 \times 10^{-2}$, $-6.34 \times 10^{-3}$ at step 3, then $-3.57 \times 10^{-4}$, $-1.19 \times 10^{-6}$ and $-1.33 \times 10^{-11}$. Each error is about $-9.4$ times the square of the last, as @eq:rts-newton-error predicts with $V'$ in place of $f$. After seven steps the error is $-2.22 \times 10^{-16}$, a million times smaller than the floor of the golden section, for 14 evaluations (@fig:rts-golden (b)).

From $r = 1.3$ the guesses run away: 1.771881, 2.040942, 2.339795, and on. Newton's method looks for a zero of the slope and cannot tell a minimum from a maximum or from a flat tail. For $r > (26/7)^{1/6} = 1.244455$ the curve bends downward, $V'' < 0$, and the tangent of $V'$ meets zero on the far side. Far out, $V' \approx 24 r^{-7}$ and $V'' \approx -168 r^{-8}$, so the step $-V'/V''$ is $r/7$. Each step moves $r$ out by about a seventh, and the two atoms fly apart (@fig:rts-lj).

::: figure fig:rts-lj {fig=f5-03-lj width=1}
Newton's method on the slope $V'$ of the Lennard-Jones potential $V = 4(r^{-12} - r^{-6})$. The dotted line marks the inflection of $V$ at $(26/7)^{1/6} = 1.2445$, where $V'$ is largest. Left of it $V'' > 0$, right of it $V'' < 0$. (a) The first three tangent steps of @eq:rts-newton-min from $r = 1$. They close in on the zero of $V'$ at $r_\mathrm{m} = 2^{1/6}$. (b) The first three tangent steps from $r = 1.3$, which move outward.
:::

So Newton's method on $f'$ finds a minimum only from starts where $f'' > 0$ all the way to the minimum. Check that $f'' > 0$ at the answer. When you cannot be sure of the start, keep a bracket of three points. Take Newton's step only when it falls inside, as `Safe` does for roots.

::: check chk:rts-minima
1. Three points $a < c < b$ have $f(a) = 2$, $f(c) = 1$ and $f(b) = 3$, and $f(d) = 1.5$ at a point $d$ between $c$ and $b$. What is the new bracket, and which point lies inside it?
2. A function has its minimum at $x_\mathrm{m} = 3$, with $f(x_\mathrm{m}) = 2$ and $f''(x_\mathrm{m}) = 0.5$. About how close to $x_\mathrm{m}$ can a search by values get in `float64`?
3. Why can Newton's method on $f'$ end at a maximum of $f$? What do you check at the end?
:::
