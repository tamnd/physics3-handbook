---
title: A vibrating beam
---

Hold a ruler flat on a table with part of it over the edge, and pluck the free end. It buzzes, and the buzz drops in pitch as more of the ruler sticks out. The ruler is a beam clamped at one end and free at the other. Its modes are another eigenvalue problem, of fourth order this time, with two conditions at each end.

## The equation of the beam

A thin strip resists bending with the stiffness $EI$. Here $E$ is Young's modulus of the material, and $I$ is the second moment of the cross-section, which for a strip of thickness $t$ is its width times $t^3/12$. The small sideways motion $u(x, t)$ of the strip obeys the equation of Euler and Bernoulli,
$$ EI\,\frac{\partial^4 u}{\partial x^4} + \mu\,\frac{\partial^2 u}{\partial t^2} = 0 , $$
where $\mu$, the mass per length, is the density $\rho$ times the width times $t$. A mode moves as $u = y(x)\cos\omega t$, and then
$$ \frac{\mathrm{d}^4 y}{\mathrm{d}x^4} = \beta^4 y , \qquad \beta^4 = \frac{\mu\omega^2}{EI} . $$ {#eq:bvp-beam}
Measure $x$ in units of the free length $L$, so that the beam runs from 0 to 1, and write $b = \beta L$. At the clamp the beam neither moves nor turns, $y(0) = y'(0) = 0$. At the free end nothing bends it and nothing pushes it sideways, so the bending moment and the shear force vanish, $y''(1) = y'''(1) = 0$. A solution other than zero exists only for special values of $b$, and each gives a frequency
$$ f = \frac{\omega}{2\pi} = \frac{b^2}{2\pi}\,\frac{1}{L^2}\sqrt{\frac{EI}{\mu}} = \frac{b^2}{2\pi}\,\frac{t}{L^2}\sqrt{\frac{E}{12\rho}} . $$ {#eq:bvp-beam-f}
The width has dropped out. The frequency goes as the thickness and as $1/L^2$: twice the length, two octaves lower.

## Shooting with two unknowns

At the clamp two of the four starting values are known, $y$ and $y'$, and two are missing, $y''$ and $y'''$. At the free end two conditions wait. The equation is linear, so every shot is a sum of two: one that starts with $(y'', y''') = (1, 0)$ and one that starts with $(0, 1)$. Let the first end with the values $(p_2, p_3)$ of $y''$ and $y'''$, and the second with $(q_2, q_3)$. A shot that starts with $(\alpha, \gamma)$ ends with $y''(1) = \alpha p_2 + \gamma q_2$ and $y'''(1) = \alpha p_3 + \gamma q_3$. Both must vanish. Two linear equations with no right side have a solution other than zero only if their determinant vanishes:
$$ D(b) = p_2 q_3 - p_3 q_2 = 0 . $$ {#eq:bvp-beam-det}
So two shots at each $b$ give one number, and its zeros are the modes. This is the miss of @sec:bvp-shooting with two unknowns. `BeamEnd` writes @eq:bvp-beam as four equations of first order and steps them with Runge-Kutta:

```go file=examples/F5/eigen/beam.go region=beam
// BeamEnd integrates the equation of a beam vibrating in a mode, whose
// fourth derivative of y is b⁴ y, from the clamped end x = 0 to the free end
// x = 1, in n steps of RK4 for the vector of y and its first three
// derivatives. At the clamp y and y' are 0; the two missing starting values,
// the second and third derivatives, are taken as (1, 0) and as (0, 1). At the
// free end both must vanish, which the two starts can meet together only
// when the 2 × 2 determinant of their end values is 0. BeamEnd returns that
// determinant divided by cosh b, which keeps it between -1 and 1.
func BeamEnd(b float64, n int) float64 {
    b4 := b * b * b * b
    f := func(y, dy *[4]float64) { // y = (y, y', y'', y''')
        dy[0], dy[1], dy[2], dy[3] = y[1], y[2], y[3], b4*y[0]
    }
    end := func(u2, u3 float64) (float64, float64) {
        h := 1 / float64(n)
        y := [4]float64{0, 0, u2, u3}
        var k1, k2, k3, k4, t [4]float64
        for i := 0; i < n; i++ {
            f(&y, &k1)
            for j := range t {
                t[j] = y[j] + h/2*k1[j]
            }
            f(&t, &k2)
            for j := range t {
                t[j] = y[j] + h/2*k2[j]
            }
            f(&t, &k3)
            for j := range t {
                t[j] = y[j] + h*k3[j]
            }
            f(&t, &k4)
            for j := range y {
                y[j] += h / 6 * (k1[j] + 2*k2[j] + 2*k3[j] + k4[j])
            }
        }
        return y[2], y[3]
    }
    p2, p3 := end(1, 0)
    q2, q3 := end(0, 1)
    c := math.Cosh(b)
    return (p2*q3 - p3*q2) / c
}
```

The end values of the shots grow like $\cosh b$, about $3 \times 10^4$ at $b = 11$, and the two products in $D$ like its square. They cancel, and $D$ itself grows only like $\cosh b$, so about four of the sixteen digits are lost at $b = 11$. `BeamEnd` divides $D$ by $\cosh b$ to keep it of order 1, and `Levels` brackets its changes of sign as it did for the box. Here the shots can also be done by hand. The four solutions of @eq:bvp-beam are $\cosh bx$, $\sinh bx$, $\cos bx$ and $\sin bx$, and the two shots are $(\cosh bx - \cos bx)/2b^2$ and $(\sinh bx - \sin bx)/2b^3$. Their end values give
$$ D(b) = \tfrac12\,(1 + \cos b\cosh b) . $$ {#eq:bvp-beam-exact}
The modes are the roots of $\cos b\cosh b = -1$. `Example_beam` finds them both ways:

```go file=examples/F5/eigen/beam_test.go region=beam
// The modes of a beam clamped at one end and free at the other, by shooting
// with the determinant of BeamEnd, against the roots of the formula
// 1 + cos b cosh b = 0.
func Example_beam() {
    shoot := Levels(func(b float64) float64 { return BeamEnd(b, 200) }, 0.5, 12, 0.1, 1e-12)
    exact := Levels(func(b float64) float64 { return (1 + math.Cos(b)*math.Cosh(b)) / math.Cosh(b) }, 0.5, 12, 0.1, 1e-14)
    for k := range shoot {
        fmt.Printf("mode %d: shooting %.10f, formula %.10f, f/f1 = %.3f\n", k+1, shoot[k], exact[k],
            math.Pow(exact[k]/exact[0], 2))
    }
    coarse := Levels(func(b float64) float64 { return BeamEnd(b, 20) }, 0.5, 12, 0.1, 1e-12)
    fmt.Printf("20 steps: %.10f, %.10f\n", coarse[0], coarse[1])
    // Output:
    // mode 1: shooting 1.8751040688, formula 1.8751040687, f/f1 = 1.000
    // mode 2: shooting 4.6940911448, formula 4.6940911330, f/f1 = 6.267
    // mode 3: shooting 7.8547575939, formula 7.8547574382, f/f1 = 17.547
    // mode 4: shooting 10.9955415711, formula 10.9955407349, f/f1 = 34.386
    // 20 steps: 1.8751052740, 4.6942074349
}
```

With 200 steps the shots give the first root to $10^{-10}$ and the fourth to $8 \times 10^{-7}$. With 20 steps the errors are $10^4$ times larger, so they fall as $h^4$, as Runge-Kutta should. The frequencies go as $b^2$: the second mode lies 6.267 times above the first, and not twice, as the overtone of a string would. For large $b$, $\cosh b$ is huge, so $\cos b$ must be nearly 0, and the roots approach $(k - \tfrac12)\pi$: 7.8540 and 10.9956 against 7.8548 and 10.9955.

::: figure fig:bvp-beam {fig=f5-09-beam width=1}
The beam clamped at $x = 0$ and free at $x = 1$. (a) The determinant $D(b)/\cosh b$ of the two shots, @eq:bvp-beam-det, against $b$ from 0 to 12. Its zeros, marked by dots, are the modes, at 1.8751, 4.6941, 7.8548 and 10.9955. (b) The shapes of the first three modes, mode 1 (accent), mode 2 (black) and mode 3 (dashed), scaled to the same height at the free end. Mode $k$ crosses the axis $k - 1$ times.
:::

## The first tone of a ruler

::: example ex:bvp-ruler-tone (The first tone of a 20 cm ruler)
A steel ruler 1.0 mm thick is held flat on a table with 20 cm free. Find its first and second tones. Take Young's modulus $E = 193$ GPa and the density $\rho = 7930$ kg/m$^3$ of stainless steel.

*Estimate.* The speed of sound in steel is $\sqrt{E/\rho} \approx 4900$ m/s, and a beam is much softer to bend than to stretch. The factor $t/L^2$ is $10^{-3}/0.04 = 0.025$ per m, so $f \approx 0.025 \times 4900/\sqrt{12} \times b_1^2/2\pi \approx 20$ Hz.

*Solution.* `Example_ruler` takes $b_1$ and $b_2$ from the shots and evaluates @eq:bvp-beam-f as $f_1 = K/L^2$:

```go file=examples/F5/eigen/beam_test.go region=ruler
// The first tone of a steel ruler held flat on a table with L = 20 cm free:
// f = b1²/(2 pi) (t/L²) sqrt(E/(12 rho)) for a strip of thickness t.
func Example_ruler() {
    bs := Levels(func(b float64) float64 { return BeamEnd(b, 200) }, 0.5, 5, 0.1, 1e-12)
    b1, r := bs[0], math.Pow(bs[1]/bs[0], 2)
    const e, rho, t = 193e9, 7930.0, 1.0e-3 // Pa, kg/m³, m: stainless steel
    k := b1 * b1 / (2 * math.Pi) * t * math.Sqrt(e/(12*rho))
    fmt.Printf("K = %.4f Hz m²\n", k)
    for _, l := range []float64{0.20, 0.10, 0.05} {
        fmt.Printf("L = %2.0f cm: f1 = %5.1f Hz, f2 = %6.1f Hz\n", 100*l, k/(l*l), r*k/(l*l))
    }
    // Output:
    // K = 0.7969 Hz m²
    // L = 20 cm: f1 =  19.9 Hz, f2 =  124.9 Hz
    // L = 10 cm: f1 =  79.7 Hz, f2 =  499.4 Hz
    // L =  5 cm: f1 = 318.8 Hz, f2 = 1997.7 Hz
}
```

*Check.* $\sqrt{E/12\rho} = 1424$ m/s, and $1.8751^2/2\pi = 0.5596$, so $K = 0.5596 \times 10^{-3} \times 1424 = 0.797$ Hz m$^2$, and at 0.20 m, $f_1 = 0.797/0.04 = 19.9$ Hz. The second tone is $6.267 \times 19.9 = 125$ Hz.
:::

At 20 cm the ruler makes about 20 swings a second. You see the blur more than you hear the tone, which lies near the bottom of human hearing. Much of the sound you do hear comes from the ruler slapping the edge of the table, and from the second mode at 125 Hz. At 10 cm the first tone is 80 Hz, at 5 cm 320 Hz, well within hearing. The lab of the next section measures these tones and tests the law $f \propto 1/L^2$.

::: check chk:bvp-beam
1. A ruler with 10 cm free sounds at 80 Hz. What is its first tone with 15 cm free?
2. Why does the beam need two shots at each $b$, while the box needed one shot at each energy?
3. Use @eq:bvp-beam-exact to show that $D$ changes sign between $b = 1.8$ and $b = 1.9$.
:::
