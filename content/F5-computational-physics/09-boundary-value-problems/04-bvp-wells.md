---
title: Wells
---

The program of @sec:bvp-eigen took any $V$. This section tries it on three wells: the square well, whose levels Chapter 3 found from the matching condition, the harmonic well, whose levels are known exactly, and a quartic well, which has no formula. Each teaches something about the error, and each check that passes is a reason to trust the program on the tilted well, where no check exists.

## A jump in the potential

At the end of @sec:bvp-eigen the levels of the square well came out 0.2 and 0.7 meV high, and the error fell only as $h$. The cause is the value of $V$ at a wall. The grid of `Example_tiltedWell` has points at $\pm 1.5$ nm, exactly on the walls, and there the program took the value outside, 0. The last point inside the well is then $1.5 - h$, and the wave function on the grid feels the well end somewhere between that point and the wall, about halfway. So the grid sees a well narrower by about $h$, and a narrower well has higher levels.

That guess can be checked. The matching condition gives the level for any width $w$, and for this well $\mathrm{d}E_0/\mathrm{d}w = -0.049$ eV/nm. A well narrower by $h = 0.0125$ nm should lift the ground level by about 0.6 meV. A better choice of $V$ on the wall point is the mean of the two sides, $-v_0/2$, the value that a jump has halfway up. `Example_jump` tries both, with the step halved three times, and also solves the matching condition for the width $w - h$:

```go file=examples/F5/eigen/wells_test.go region=jump
// The square well of the LED without the field, on grids whose points fall
// on the walls. On a wall point V takes the value outside, 0, or the mean of
// the two sides, -v0/2.
func Example_jump() {
    c := Hbar * Hbar / (2 * 0.18 * ElectronM) / ElectronV * 1e18 // eV nm²
    v0, w := 0.5, 3.0
    e0, _ := squareLevels(v0, w, c)
    wall := func(onWall float64) func(float64) float64 {
        return func(z float64) float64 {
            switch d := math.Abs(z) - w/2; {
            case math.Abs(d) < 1e-9:
                return onWall
            case d < 0:
                return -v0
            }
            return 0
        }
    }
    fmt.Printf("matching: %.6f eV\n", e0)
    for _, n := range []int{200, 400, 800, 1600} { // intervals on [-10, 10] nm
        d, e, h := Hamiltonian(wall(0), c, -10, 10, n-1)
        dm, em, _ := Hamiltonian(wall(-v0/2), c, -10, 10, n-1)
        narrow, _ := squareLevels(v0, w-h, c)
        fmt.Printf("h = %.4f nm: V = 0 %+.3e, mean %+.3e eV; width w - h %+.3e eV\n", h,
            Eigenvalue(d, e, 0)-e0, Eigenvalue(dm, em, 0)-e0, narrow-e0)
    }
    // Output:
    // matching: -0.389829 eV
    // h = 0.1000 nm: V = 0 +4.878e-03, mean +1.347e-04 eV; width w - h +5.090e-03 eV
    // h = 0.0500 nm: V = 0 +2.452e-03, mean +3.374e-05 eV; width w - h +2.503e-03 eV
    // h = 0.0250 nm: V = 0 +1.229e-03, mean +8.440e-06 eV; width w - h +1.241e-03 eV
    // h = 0.0125 nm: V = 0 +6.150e-04, mean +2.110e-06 eV; width w - h +6.182e-04 eV
}
```

With $V = 0$ on the wall the error halves with the step, and it follows the shift of a well narrower by $h$, within 5 percent at $h = 0.1$ nm and within 1 percent from $h = 0.025$ nm on. With the mean value the error falls by 4 at each halving, from $1.3 \times 10^{-4}$ to $2.1 \times 10^{-6}$ eV, and at $h = 0.0125$ nm it is 1/290 of the error with $V = 0$. The jump has not gone away. The second derivative of the wave function still jumps at the wall. But with the mean value the errors on the two sides of the wall cancel to first order, and what is left falls as $h^2$, like the error of a smooth potential.

::: figure fig:bvp-jump {fig=f5-09-jump width=1}
The ground level of the square well of the LED without the field, 3 nm wide and 0.5 eV deep, on grids with points on the walls. (a) The potential near the wall at 1.5 nm on a grid of step $h$: on the wall point $V$ takes either the value outside, 0 (open circle), or the mean, $-0.25$ eV (accent dot). The thin line shows where the grid with $V = 0$ on the wall seems to end, halfway between the last point inside and the wall. (b) The error of the level against $h$, on logarithmic scales: with $V = 0$ on the wall (open circles), with the mean (accent dots), and the shift of a well narrower by $h$ from the matching condition (dashed). The first error falls as $h$, the second as $h^2$.
:::

The lesson goes beyond wells. A finite-difference formula assumes a smooth function, and its error term holds a high derivative. Where the coefficients jump, that term is large, and the order of the method can drop. Place the jump on a grid point and give it the mean value, or place it midway between two points. Either choice keeps the order $h^2$, though the second has a larger constant here: with both walls midway between points, the error of the ground level is $-3.1 \times 10^{-6}$ eV at $h = 0.0125$ nm, against $+2.1 \times 10^{-6}$ eV with the mean.

## The harmonic well

The harmonic well @eq:bvp-harmonic, $-\psi'' + x^2\psi = \varepsilon\psi$ in its own units, has the levels $\varepsilon = 2n + 1$, that is $E = (n + \tfrac12)\hbar\omega$. Its potential is smooth, so the grid error should fall as $h^2$, and its size can be found as for the box.

The second difference of @eq:drv-second is $\psi'' + (h^2/12)\,\psi'''' + O(h^4)$. So the matrix acts like the operator $-\mathrm{d}^2/\mathrm{d}x^2 - (h^2/12)\,\mathrm{d}^4/\mathrm{d}x^4 + x^2$, which differs from the true one by a small term. To first order a small change of an operator moves an eigenvalue by the average of the change over the normalized eigenfunction, as Volume Q2 shows. Two integrations by parts turn the average of $\psi\psi''''$ into that of $\psi''^2$:
$$ \varepsilon_n^{(h)} - \varepsilon_n \approx -\frac{h^2}{12}\int_{-\infty}^{\infty} \psi_n''(x)^2\,\mathrm{d}x . $$ {#eq:bvp-level-error}
For the box, with $\psi = \sqrt 2 \sin k\pi x$, the integral is $(k\pi)^4$, and @eq:bvp-level-error is @eq:bvp-box-error again. For the ground state of the harmonic well, $\psi_0 = \pi^{-1/4}e^{-x^2/2}$ and $\psi_0'' = (x^2 - 1)\psi_0$. The averages of $x^2$ and $x^4$ over $\psi_0^2$ are $\tfrac12$ and $\tfrac34$, so the integral is $\tfrac34 - 2 \cdot \tfrac12 + 1 = \tfrac34$, and the error is $-h^2/16$.

::: example ex:bvp-harmonic-six (The ground state of the harmonic well to six digits)
Find the ground level of the harmonic well on a grid to six digits, that is with an error below $5 \times 10^{-7}$.

*Estimate.* The error is $-h^2/16$. For it to stay below $5 \times 10^{-7}$, $h \le \sqrt{8 \times 10^{-6}} = 0.0028$. From $-6$ to 6 that is 4242 points, still a fast job for the count. But the error is known to be $c\,h^2 + O(h^4)$, so Richardson's step of @sec:drv-richardson should do much better from two coarse grids: four times the level on $h/2$, less the level on $h$, all over 3.

*Solution.* `Example_harmonicGrid` puts the well on grids from $-6$ to 6 with $\psi = 0$ at both ends:

```go file=examples/F5/eigen/wells_test.go region=harmonic
// The ground level of the harmonic well -ψ" + x²ψ = εψ, whose levels are
// ε = 2n + 1, on grids from -6 to 6 with the step h.
func Example_harmonicGrid() {
    v := func(x float64) float64 { return x * x }
    eps := func(h float64) float64 {
        d, e, _ := Hamiltonian(v, 1, -6, 6, int(math.Round(12/h))-1)
        return Eigenvalue(d, e, 0)
    }
    for _, h := range []float64{0.1, 0.05, 0.025} {
        fmt.Printf("h = %.3f: %.9f, error %.3e, -h^2/16 = %.3e\n", h, eps(h), eps(h)-1, -h*h/16)
    }
    r := (4*eps(0.05) - eps(0.1)) / 3
    fmt.Printf("Richardson from 0.1 and 0.05: %.9f\n", r)
    fmt.Printf("h = 0.0025: %.9f\n", eps(0.0025))
    // Output:
    // h = 0.100: 0.999374609, error -6.254e-04, -h^2/16 = -6.250e-04
    // h = 0.050: 0.999843726, error -1.563e-04, -h^2/16 = -1.563e-04
    // h = 0.025: 0.999960936, error -3.906e-05, -h^2/16 = -3.906e-05
    // Richardson from 0.1 and 0.05: 1.000000098
    // h = 0.0025: 0.999999609
}
```

*Check.* The errors agree with $-h^2/16$ to three digits at $h = 0.025$, and they fall by 4.00 at each halving. The grid of 4799 points with $h = 0.0025$ gives 0.9999996, an error of $3.9 \times 10^{-7}$, so six digits. Richardson's step from $h = 0.1$ and $0.05$, grids of 119 and 239 points, gives 1.0000001, an error of $1.0 \times 10^{-7}$, from thirteen times fewer points, both grids counted. The ends at $\pm 6$ do not matter at this level: $\psi_0^2$ there is $e^{-36} \approx 2 \times 10^{-16}$ of its peak.
:::

For the excited states the integral grows: it is $\tfrac34(2n^2 + 2n + 1)$, so level 3 has 25 times the error of the ground level. @exr:bvp-harmonic-p4 asks you to check this. This is the box again in another form: the higher the level, the faster its wave function wiggles, and the fewer points it has per wiggle.

## A quartic well

Make the walls steeper: $-\psi'' + x^4\psi = \varepsilon\psi$. No formula gives these levels, but the same matrix does, and Richardson's step gives the digits:

```go file=examples/F5/eigen/wells_test.go region=quartic
// The levels of the quartic well -ψ" + x⁴ψ = εψ, which has no formula, on
// grids from -5 to 5, with Richardson's step from h to h/2.
func Example_quartic() {
    v := func(x float64) float64 { return x * x * x * x }
    lev := func(h float64, k int) float64 {
        d, e, _ := Hamiltonian(v, 1, -5, 5, int(math.Round(10/h))-1)
        return Eigenvalue(d, e, k)
    }
    for k := 0; k < 4; k++ {
        a, b := lev(0.01, k), lev(0.005, k)
        wkb := math.Pow((float64(k)+0.5)*math.Pi/1.748038, 4.0/3)
        fmt.Printf("n = %d: h = 0.01 %.7f, 0.005 %.7f, Richardson %.9f; WKB %.4f\n", k, a, b, (4*b-a)/3, wkb)
    }
    // Output:
    // n = 0: h = 0.01 1.0603503, 0.005 1.0603591, Richardson 1.060362090; WKB 0.8671
    // n = 1: h = 0.01 3.7995882, 0.005 3.7996518, Richardson 3.799673030; WKB 3.7519
    // n = 2: h = 0.01 7.4554110, 0.005 7.4556262, Richardson 7.455697939; WKB 7.4140
    // n = 3: h = 0.01 11.6440720, 0.005 11.6445771, Richardson 11.644745514; WKB 11.6115
}
```

The first four levels are 1.0603621, 3.7996730, 7.4556979 and 11.644746. Each Richardson value agrees with a run at $h = 0.001$, extrapolated the same way, to $3 \times 10^{-9}$. Such numbers are checked against something else, and here there are two checks. First, the spacing: the levels of the box grow as $n^2$, those of the harmonic well as $n$, and those of the quartic well, whose walls are steeper than the harmonic and softer than the box, as $n^{4/3}$: $\varepsilon_3/\varepsilon_2 = 1.562$, against $(3.5/2.5)^{4/3} = 1.566$, as @exr:bvp-quartic-scale (c) works out. Second, the old rule of Bohr and Sommerfeld, which asks the area under the momentum, $\int\sqrt{\varepsilon - x^4}\,\mathrm{d}x$ between the turning points, to be $(n + \tfrac12)\pi$. With $x = \varepsilon^{1/4}u$ the area is $1.748038\,\varepsilon^{3/4}$, so
$$ \varepsilon_n \approx \left[\frac{(n + \tfrac12)\pi}{1.748038}\right]^{4/3} . $$ {#eq:bvp-quartic-wkb}
It gives 0.8671, 3.7519, 7.4140 and 11.6115, 18 percent low for the ground level and 0.3 percent for level 3. The rule holds better as the wave function wiggles more. So it checks the high levels, where the grid is weakest, and the grid checks the low ones, where the rule is weakest.

::: figure fig:bvp-wells {fig=f5-09-wells width=1}
The harmonic and the quartic well in their own units. (a) The error of the ground level of the harmonic well against the step $h$, on logarithmic scales: the grid (accent dots) on the line $h^2/16$ (dashed), and Richardson's step from $h$ and $h/2$ (squares). (b) The quartic well $x^4$ with its four lowest levels from the grid, each wave function drawn about its level, and the levels of the harmonic well $x^2$ (dashed, on the right), 1, 3, 5 and 7.
:::

The three wells show how far a check carries. The square well checks the walls of the tilted well, which have the same jumps. The harmonic well checks the program on a smooth potential, with an error that follows @eq:bvp-level-error. The quartic well has no check of its own except the shape of the spectrum and a rule that holds in a limit. The tilted well is built from a square well with a smooth tilt, so its program has passed every test that applies to it.

::: check chk:bvp-wells
1. A grid has its wall point at the value outside the well, with $h = 0.05$ nm. About how much does it lift the ground level of the LED well, with $\mathrm{d}E_0/\mathrm{d}w = -0.049$ eV/nm?
2. Use @eq:bvp-level-error to find the error of the lowest level of the box on 10 points, with $h = 1/11$. Compare it with the error that `Example_boxError` prints.
3. Richardson's step takes $(4a - b)/3$ from the level $a$ on $h/2$ and $b$ on $h$. Apply it to 0.999374609 and 0.999843726.
:::
