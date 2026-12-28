---
title: Energy over long runs
---

A long run asks two things of a method: how large the error of the energy is, and whether it grows. One period of the oscillator already shows the difference between the methods of @sec:ham-leapfrog. Each takes 64 steps from $q = 1$, $p = 0$:

```go file=examples/F5/verlet/verlet_test.go region=period
func ExampleEuler() {
    h := 2 * math.Pi / 64
    fmt.Println("one period of the oscillator in 64 steps, from q = 1, p = 0")
    for _, c := range []struct {
        name string
        m    Method
    }{{"Euler", Euler}, {"symplectic Euler", SymplecticEuler}, {"leapfrog", Leapfrog}} {
        q, p := []float64{1}, []float64{0}
        for k := 0; k < 64; k++ {
            c.m(Oscillator, q, p, h)
        }
        fmt.Printf("%-16s  q %8.5f  p %8.5f  E/E0 %.5f\n", c.name, q[0], p[0], q[0]*q[0]+p[0]*p[0])
    }
    fmt.Printf("(1 + h²)^64 = %.5f\n", math.Pow(1+h*h, 64))
    // Output:
    // one period of the oscillator in 64 steps, from q = 1, p = 0
    // Euler             q  1.35900  p  0.02728  E/E0 1.84762
    // symplectic Euler  q  0.99987  p -0.00253  E/E0 0.99975
    // leapfrog          q  1.00000  p -0.00252  E/E0 1.00000
    // (1 + h²)^64 = 1.84762
}
```

Euler's method ends with 85 percent too much energy, as $(1 + h^2)^{64}$ predicts. Symplectic Euler, with the same single force a step, ends 0.025 percent low. The leapfrog ends within the printed digits. One period does not yet show what happens over a million.

## Drift and bounded error

A computed energy can go wrong in two ways. It can wander up and down within a fixed band, however long the run. Or it can move steadily one way, so that its error grows with the length of the run. A steady change of this kind is an **energy drift**.

RK4 has a drift on the oscillator. Chapter 6 found the factor by which a step of RK4 multiplies the square of the amplitude:

$$ |R(ih)|^2 = 1 - \frac{h^6}{72} + \frac{h^8}{576}. $$

The energy is half that square, so each step multiplies the energy by the same factor. With 64 steps a period, $h = 2\pi/64 = 0.0982$, and each step loses $1.24 \times 10^{-8}$ of the energy. That is $7.95 \times 10^{-7}$ a period. The loss is small, but it is the same at every step, and nothing gives it back. The test runs RK4 and the leapfrog for a million periods, 64 million steps each:

```go file=examples/F5/verlet/verlet_test.go region=million
// rk4osc is one step of rk4.Step on the oscillator, written out for a state
// of two numbers so that a million periods run without new slices.
func rk4osc(q, p, h float64) (float64, float64) {
    k1q, k1p := p, -q
    k2q, k2p := p+h/2*k1p, -(q + h/2*k1q)
    k3q, k3p := p+h/2*k2p, -(q + h/2*k2q)
    k4q, k4p := p+h*k3p, -(q + h*k3q)
    return q + h*(k1q+2*k2q+2*k3q+k4q)/6, p + h*(k1p+2*k2p+2*k3p+k4p)/6
}

func ExampleRun_oscillator() {
    h := 2 * math.Pi / 64
    f := func(t float64, y, dy []float64) { dy[0], dy[1] = y[1], -y[0] }
    y := rk4.Step(f, 0, []float64{1, 0}, h)
    a, b := rk4osc(1, 0, h)
    fmt.Printf("one step: rk4.Step %.15f %.15f, rk4osc %.15f %.15f\n", y[0], y[1], a, b)
    r2 := 1 - math.Pow(h, 6)/72 + math.Pow(h, 8)/576
    rq, rp := 1.0, 0.0
    q, p := []float64{1}, []float64{0}
    lo, hi := 1.0, 1.0
    fmt.Println("periods   RK4 E/E0   (|R|²)^n     leapfrog E/E0 so far    change of the shadow")
    for n, next := 0, 1; n < 1000000; {
        for k := 0; k < 64; k++ {
            rq, rp = rk4osc(rq, rp, h)
            Run(Oscillator, q, p, h, 1)
            e := q[0]*q[0] + p[0]*p[0]
            lo, hi = math.Min(lo, e), math.Max(hi, e)
        }
        n++
        if n == next {
            s := p[0]*p[0] + (1-h*h/4)*q[0]*q[0] - (1 - h*h/4)
            fmt.Printf("%7d   %.6f   %.6f   %.6f to %.6f   %9.1e\n", n, rq*rq+rp*rp,
                math.Pow(r2, float64(64*n)), lo, hi, s)
            next *= 10
        }
    }
    // Output:
    // one step: rk4.Step 0.995184727915543 -0.098017064346188, rk4osc 0.995184727915543 -0.098017064346188
    // periods   RK4 E/E0   (|R|²)^n     leapfrog E/E0 so far    change of the shadow
    //       1   0.999999   0.999999   0.997590 to 1.000000     3.3e-16
    //      10   0.999992   0.999992   0.997590 to 1.000000     5.4e-15
    //     100   0.999921   0.999921   0.997590 to 1.000000    -1.4e-15
    //    1000   0.999205   0.999205   0.997590 to 1.000000     7.8e-15
    //   10000   0.992082   0.992082   0.997590 to 1.000000    -1.0e-13
    //  100000   0.923585   0.923585   0.997590 to 1.000000    -1.8e-13
    // 1000000   0.451617   0.451617   0.997590 to 1.000000    -5.5e-13
}
```

The column of RK4 agrees with $(|R|^2)^n$ to every printed digit. After a million periods, 45 percent of the energy is left. The leapfrog stays between 0.997590 and 1.000000 of its energy for the whole run. Its error after the first period is no smaller than after the millionth.

@fig:ham-energy (a) draws these runs, and a third one at equal cost.

::: figure fig:ham-energy {fig=f5-07-energy width=1}
The energy of the oscillator over long runs. (a) $E/E_0$ against the number of periods, on a logarithmic scale. With 64 steps a period, RK4 falls to 0.452 after a million periods, while the leapfrog stays between 0.997590 and 1. RK4 with 16 steps a period has the cost of the leapfrog, and loses half its energy within 870 periods. (b) The leapfrog with the long step $h = 1$, from $q = 1$, $p = 0$. Its six states of one period lie on the ellipse $\tfrac34 q^2 + p^2 = \tfrac34$, a level curve of the shadow. The circle is the true path.
:::

The fair test compares the two at equal cost. RK4 takes four forces a step, so at the cost of the leapfrog it may take steps four times as long, 16 a period. Each step then loses $5.0 \times 10^{-5}$ of the energy. After a million periods, $1.6 \times 10^7$ steps, the energy is $10^{-347}$ of the start. To stay within the band of the leapfrog for a million periods, RK4 needs 205 steps a period (@exr:ham-drift-cost). That is 820 forces a period, 12.8 times the 64 of the leapfrog.

## The shadow Hamiltonian

Why does the energy of the leapfrog stay in its band? Because the leapfrog keeps another energy exactly. On the oscillator that energy is

$$ \tilde H = \frac{p^2}{2} + \Bigl(1 - \frac{h^2}{4}\Bigr)\frac{q^2}{2}. $$ {#eq:ham-shadow-osc}

To show it, write $A = 1 - h^2/2$ and $c = 1 - h^2/4$. The matrix @eq:ham-leapfrog-matrix has the rows $(A, h)$ and $(-hc, A)$. Its determinant 1 reads $A^2 + h^2 c = 1$. One step gives $q' = Aq + hp$ and $p' = -hcq + Ap$. The steps are:

- Square the momentum: $p'^2 = h^2c^2q^2 - 2Ahc\,qp + A^2p^2$.
- Square the position and multiply by $c$: $c\,q'^2 = cA^2q^2 + 2Ahc\,qp + ch^2p^2$.
- Add the two. The terms in $qp$ cancel, and $p'^2 + c\,q'^2 = c\,(A^2 + h^2c)\,q^2 + (A^2 + h^2c)\,p^2$.
- Use $A^2 + h^2c = 1$. The sum is $c\,q^2 + p^2$, the value before the step.

So $2\tilde H$ is the same after the step as before. Every computed state lies on one ellipse $\tilde H = \text{const}$, close to the circle of the true motion. @fig:ham-energy (b) shows the ellipse for the long step $h = 1$, where it is far from the circle.

The true energy differs from $\tilde H$ by $H - \tilde H = h^2q^2/8$. This is never negative, and $q^2$ is at most $2\tilde H/c$ on the ellipse. For an oscillator of angular frequency $\omega$, $h^2$ becomes $\omega^2h^2$, and

$$ \tilde H \le H \le \frac{\tilde H}{1 - \omega^2h^2/4}. $$ {#eq:ham-band}

The energy of the leapfrog moves within a band of relative width about $\omega^2h^2/4$. It cannot drift, for any number of steps. With 64 steps a period, $1 - h^2/4 = 0.997590$, the low end of the column of the leapfrog. The run starts with $p = 0$, at the top of the band, so $H/H_0$ swings between 0.997590 and 1. The last column of the test prints the change of $2\tilde H$. After 64 million steps it is $-5.5 \times 10^{-13}$, the size of the rounding errors (Chapter 2).

An energy close to $H$ that a method keeps, exactly or almost exactly, is a **shadow Hamiltonian** of the method. The computed states follow its level curves, as the true states follow those of $H$.

::: example ex:ham-energy-error (The energy error $\omega^2 h^2/4$)
How many leapfrog steps a period keep the energy of an oscillator within 0.1 percent? Check the band of 64 steps a period against the test.

*By hand.* By @eq:ham-band the relative error is at most about $\omega^2h^2/4$. Set it to $10^{-3}$. Then $\omega h = \sqrt{0.004} = 0.0632$. A period is $2\pi/\omega$, so it takes $2\pi/(\omega h) = 99.3$ steps. With 100 steps, $\omega h = 0.0628$ and the band is $9.87 \times 10^{-4}$. With 99 steps it is $1.007 \times 10^{-3}$, a hair too wide. So 100 steps a period are needed.

*By computer.* With 64 steps, $\omega h = 0.0982$ and $\omega^2h^2/4 = 0.0024096$. The test of the million periods shows the low end 0.997590, which is $1 - 0.002410$.

*Check.* The band goes as the square of the step. From 64 to 100 steps it shrinks by $(64/100)^2 = 0.41$, and $0.0024096 \times 0.4096 = 9.87 \times 10^{-4}$.
:::

## Shadows of other systems

The oscillator is linear, and its shadow has a closed form. Other systems have one too, under conditions. Let $H$ be analytic, the step $h$ fixed and small, and the computed orbit stay in a bounded region. Take a symplectic method of order $r$. Then there is a shadow $\tilde H = H + h^rH_r + h^{r+1}H_{r+1} + \dots$, which the method keeps up to an error exponentially small in $1/h$. The energy error $H - H_0$ then stays of the order $h^r$ for times that grow exponentially with $1/h$ [@benettin1994; @hairer2006].

For the leapfrog $r = 2$, and the series starts

$$ \tilde H = H + h^2\Bigl(\frac{V''(q)\,p^2}{12} - \frac{V'(q)^2}{24}\Bigr) + O(h^4). $$ {#eq:ham-shadow}

For the pendulum, $V = -\cos q$, so $V' = \sin q$ and $V'' = \cos q$. The shadow is $H + h^2(p^2\cos q/12 - \sin^2 q/24)$, up to terms in $h^4$. The code adds this term to the energy:

```go file=examples/F5/verlet/verlet.go region=pendulum
// Pendulum is the acceleration -sin q of the pendulum H = p²/2 - cos q, in
// units where the small swings have the angular frequency 1.
func Pendulum(q, a []float64) {
    a[0] = -math.Sin(q[0])
}

// PendulumEnergy returns H = p²/2 - cos q.
func PendulumEnergy(q, p float64) float64 {
    return p*p/2 - math.Cos(q)
}

// PendulumShadow returns the energy of the pendulum corrected by the first
// term of the shadow Hamiltonian of the leapfrog with the step h:
// H + h² (p² cos q / 12 - sin² q / 24).
func PendulumShadow(q, p, h float64) float64 {
    s := math.Sin(q)
    return PendulumEnergy(q, p) + h*h*(p*p*math.Cos(q)/12-s*s/24)
}
```

The test starts the pendulum from 90 degrees at rest. It runs to $t = 1000$, about 135 swings of the period 7.4163, with three steps. It records the largest change of $H$ and of the corrected energy:

```go file=examples/F5/verlet/verlet_test.go region=shadow
func ExampleLeapfrog_shadow() {
    fmt.Println("pendulum from 90 degrees at rest, to t = 1000")
    fmt.Println("h      max |H - H0|   ratio   max |H~ - H~0|   ratio   RK4 H(1000) - H0")
    var last [2]float64
    for _, h := range []float64{0.2, 0.1, 0.05} {
        q, p := []float64{math.Pi / 2}, []float64{0}
        e0, s0 := PendulumEnergy(q[0], p[0]), PendulumShadow(q[0], p[0], h)
        var de, ds float64
        n := int(math.Round(1000 / h))
        for k := 0; k < n; k++ {
            Run(Pendulum, q, p, h, 1)
            de = math.Max(de, math.Abs(PendulumEnergy(q[0], p[0])-e0))
            ds = math.Max(ds, math.Abs(PendulumShadow(q[0], p[0], h)-s0))
        }
        f := func(t float64, y, dy []float64) { dy[0], dy[1] = y[1], -math.Sin(y[0]) }
        y := rk4.Fixed(rk4.Step, f, 0, []float64{math.Pi / 2, 0}, h, n)
        dr := PendulumEnergy(y[0], y[1]) - e0
        if h == 0.2 {
            fmt.Printf("%.2f   %.3e             %.3e            %10.3e\n", h, de, ds, dr)
        } else {
            fmt.Printf("%.2f   %.3e      %5.2f  %.3e       %5.2f  %10.3e\n", h, de, last[0]/de, ds, last[1]/ds, dr)
        }
        last = [2]float64{de, ds}
    }
    // Output:
    // pendulum from 90 degrees at rest, to t = 1000
    // h      max |H - H0|   ratio   max |H~ - H~0|   ratio   RK4 H(1000) - H0
    // 0.20   8.340e-03             6.249e-05            -2.510e-03
    // 0.10   2.084e-03       4.00  3.893e-06       16.05  -7.947e-05
    // 0.05   5.209e-04       4.00  2.431e-07       16.01  -2.500e-06
}
```

Each halving of the step divides the largest error of $H$ by 4.00, the mark of order 2. The corrected energy changes far less, and its largest change falls by 16 each time. The term in $h^2$ of @eq:ham-shadow is right, and what is left is of the order $h^4$.

The last column shows RK4 with the same steps, which cost four forces each. At $t = 1000$ its error is smaller than the largest error of the leapfrog in every row. But it is a drift. With $h = 0.2$ the energy of RK4 has fallen by $2.51 \times 10^{-3}$ at $t = 1000$. It has fallen by $5.01 \times 10^{-3}$ at $t = 2000$ and by $9.99 \times 10^{-3}$ at $t = 4000$, in proportion to time. By $t = 4000$ the fall is larger than the largest error of the leapfrog, $8.34 \times 10^{-3}$. At equal cost RK4 loses sooner. RK4 with $h = 0.2$ takes as many forces as the leapfrog with $h = 0.05$. Its error at $t = 1000$, $2.51 \times 10^{-3}$, is already 4.8 times the largest error of that leapfrog.

The shadow keeps the energy, not the phase. With 64 steps a period the leapfrog runs 0.040 percent fast (@sec:ham-leapfrog). After a million periods it is 402 periods ahead of the true oscillator. The computed state is on the right curve, but at the wrong place on it. The conditions of the theorem matter too. A step that changes from step to step, or a force with a kink, breaks the shadow. A later section of the chapter meets the first of these on the orbit of the Earth.

::: check chk:ham-energy
1. The leapfrog takes 32 steps a period on the oscillator. How wide is the band of its energy?
2. RK4 takes steps of $h = 0.2$ on the oscillator. What part of the energy does it lose in one period?
3. On the oscillator, which energy does the leapfrog keep exactly? What does it not keep?
:::
