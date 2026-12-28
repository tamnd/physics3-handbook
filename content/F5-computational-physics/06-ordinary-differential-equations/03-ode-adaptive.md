---
title: Adaptive steps
---

Encke moves at 69.50 km/s at perihelion and at 5.75 km/s at aphelion, 12 times more slowly. The ratio is $(1 + e)/(1 - e) = 12.08$. Near the Sun its path turns through a large angle in a few days. Far out, a month changes little. A fixed step must suit perihelion, and it is wasted for the rest of the orbit. By Kepler's second law, the comet spends little time near the Sun. It is within 30 days of perihelion for 60 of its 1207 days. A step that adapts to the motion can be short there and long elsewhere. To choose it, the program needs an estimate of the error of each step.

## Step doubling

Take one RK4 step of the length $h$, with the result $\mathbf{y}_\mathrm{one}$. From the same start, take two steps of the length $h/2$, with the result $\mathbf{y}_\mathrm{two}$. Let $\mathbf{y}$ be the exact solution at the end. The local error of RK4 is of the order $h^5$. For a short step its leading term is $\mathbf{C} h^5$, with nearly the same $\mathbf{C}$ for both results:

$$ \mathbf{y}_\mathrm{one} \approx \mathbf{y} + \mathbf{C} h^5, \qquad \mathbf{y}_\mathrm{two} \approx \mathbf{y} + 2\mathbf{C}\Bigl(\frac{h}{2}\Bigr)^5 = \mathbf{y} + \frac{1}{16}\mathbf{C} h^5. $$

The second result makes two errors, each 32 times smaller. Subtract the first equation from the second. The exact solution drops out, and $\mathbf{y}_\mathrm{two} - \mathbf{y}_\mathrm{one} \approx -\tfrac{15}{16}\mathbf{C} h^5$. The error of $\mathbf{y}_\mathrm{two}$ is $\tfrac{1}{16}\mathbf{C} h^5$, so

$$ \mathbf{y}_\mathrm{two} - \mathbf{y} \approx \frac{\mathbf{y}_\mathrm{one} - \mathbf{y}_\mathrm{two}}{15}. $$ {#eq:ode-doubling}

This is the estimate from two steps of Chapter 5 (@eq:qdr-two-step), with $2^4 - 1 = 15$ for a method of order 4. It needs no exact solution. Subtracting it from $\mathbf{y}_\mathrm{two}$ removes the term in $h^5$, and the corrected result has a local error of the order $h^6$. `Double` returns the corrected state and the size of the estimate, relative to the size of the state:

```go file=examples/F5/rk4/rk4.go region=double
// Double takes one RK4 step of the length h and two of the length h/2 from
// (t, y). The error of one step goes as h^5, so the difference of the two
// results is about 15 times the error of the second. Double returns the
// second result with that error taken off, and the estimate of the error,
// as a length relative to the length of the state.
func Double(f Func, t float64, y []float64, h float64) ([]float64, float64) {
    one := Step(f, t, y, h)
    two := Step(f, t+h/2, Step(f, t, y, h/2), h/2)
    out := make([]float64, len(y))
    var e2, y2 float64
    for i := range y {
        d := (two[i] - one[i]) / 15
        out[i] = two[i] + d
        e2 += d * d
        y2 += two[i] * two[i]
    }
    return out, math.Sqrt(e2 / y2)
}
```

A doubled step costs 12 slopes, against 8 for two plain half steps. The first slope of the long step and of the first half step are the same, so a careful code needs 11. The test compares the estimate with the true error of $\mathbf{y}_\mathrm{two}$ at perihelion, where the true value comes from 1000 much shorter steps:

```go file=examples/F5/rk4/rk4_test.go region=double
func ExampleDouble() {
    mu, y0, _ := Encke()
    f := Kepler(mu)
    for _, h := range []float64{0.4, 0.2, 0.1} {
        fine := Fixed(Step, f, 0, y0, h/1000, 1000)
        two := Step(f, h/2, Step(f, 0, y0, h/2), h/2)
        _, est := Double(f, 0, y0, h)
        d := math.Sqrt((two[0]-fine[0])*(two[0]-fine[0]) + (two[1]-fine[1])*(two[1]-fine[1]) +
            (two[2]-fine[2])*(two[2]-fine[2]) + (two[3]-fine[3])*(two[3]-fine[3]))
        n := math.Sqrt(two[0]*two[0] + two[1]*two[1] + two[2]*two[2] + two[3]*two[3])
        fmt.Printf("h = %.1f days: estimate %.3e, true error %.3e\n", h, est, d/n)
    }
    // Output:
    // h = 0.4 days: estimate 8.231e-11, true error 8.222e-11
    // h = 0.2 days: estimate 2.574e-12, true error 2.573e-12
    // h = 0.1 days: estimate 8.044e-14, true error 8.053e-14
}
```

The estimate agrees with the truth to 0.1 percent. When the step halves, the error falls by $8.231/0.2574 = 32.0$, which is $2^5$, as a local error of the order $h^5$ must.

## Choosing the next step

The program asks for a *tolerance* `Tol`: the largest error of one step that it accepts, relative to the size of the state. A step of the length $h$ has the estimate `err`. The error goes as $h^5$, so the step that would have given exactly the tolerance is $h\,(\mathrm{Tol}/\mathrm{err})^{1/5}$. The program takes 0.9 of that, for safety:

$$ h_\mathrm{new} = 0.9\,h\,\Bigl(\frac{\mathrm{Tol}}{\mathrm{err}}\Bigr)^{1/5}. $$ {#eq:ode-new-step}

It also keeps $h_\mathrm{new}$ between $h/4$ and $4h$, so that one odd estimate cannot throw the step far off. If $\mathrm{err} \le \mathrm{Tol}$, the step is kept, and the next one starts with $h_\mathrm{new}$. If $\mathrm{err} > \mathrm{Tol}$, the step is thrown away and tried again with $h_\mathrm{new}$, which is now shorter. Its slopes are lost, but they count in the cost. A last step that would pass the end time is cut short to end there.

```go file=examples/F5/rk4/rk4.go region=solver
// Solver integrates y' = f(t, y) with an adaptive step. Each step is a
// doubled RK4 step. The step is kept when its error estimate is at most Tol;
// either way the next step is h times 0.9 (Tol/err)^(1/5), kept between h/4
// and 4h.
type Solver struct {
    F     Func
    T     float64
    Y     []float64
    H     float64 // the length of the next step
    Tol   float64 // the largest error of one step, relative to the length of the state
    Steps int     // the steps kept
    Lost  int     // the steps tried and thrown away
}

// Advance takes one step that is kept, cut short if it would pass t1, and
// returns its length.
func (s *Solver) Advance(t1 float64) float64 {
    for {
        h, last := s.H, false
        if s.T+h >= t1 {
            h, last = t1-s.T, true
        }
        y, err := Double(s.F, s.T, s.Y, h)
        grow := 4.0
        if err > 0 {
            grow = min(4, max(0.25, 0.9*math.Pow(s.Tol/err, 0.2)))
        }
        if err > s.Tol {
            s.Lost++
            s.H = h * grow
            continue
        }
        s.Steps++
        s.Y = y
        if last {
            s.T = t1
        } else {
            s.T += h
        }
        if !last || grow < 1 {
            s.H = h * grow
        }
        return h
    }
}

// To advances the solver to the time t1 and returns the state there.
func (s *Solver) To(t1 float64) []float64 {
    for s.T < t1 {
        s.Advance(t1)
    }
    return s.Y
}
```

The state of Encke is in au and au per day. Its length is dominated by the distance from the Sun, so the tolerance is close to the error of one step relative to that distance.

## The steps along an orbit

The test follows Encke round one orbit from perihelion with five tolerances. It counts the steps kept and lost, and gives the shortest and longest step and the error at the end:

```go file=examples/F5/rk4/rk4_test.go region=solver
func ExampleSolver() {
    mu, y0, p := Encke()
    fmt.Println("tol      steps  lost  slopes  shortest  longest  error (au)")
    for _, tol := range []float64{1e-8, 1e-9, 1e-10, 1e-11, 1e-12} {
        s := Solver{F: Kepler(mu), Y: y0, H: 1, Tol: tol}
        lo, hi := math.Inf(1), 0.0
        for s.T < p {
            h := s.Advance(p)
            if s.T < p {
                lo, hi = min(lo, h), max(hi, h)
            }
        }
        fmt.Printf("%7.0e  %5d  %4d  %6d  %8.3f  %7.2f  %10.2e\n", tol, s.Steps, s.Lost, 12*(s.Steps+s.Lost), lo, hi,
            math.Hypot(s.Y[0]-y0[0], s.Y[1]-y0[1]))
    }
    // Output:
    // tol      steps  lost  slopes  shortest  longest  error (au)
    //   1e-08    101    13    1368     0.941    55.15    1.44e-05
    //   1e-09    158     5    1956     0.593    40.04    1.60e-06
    //   1e-10    250     2    3024     0.374    28.41    1.71e-07
    //   1e-11    396     2    4776     0.236    18.68    1.80e-08
    //   1e-12    627     3    7560     0.149    12.25    1.84e-09
}
```

@fig:ode-steps shows the steps for the tolerance $10^{-10}$. The shortest step, 0.374 days, comes at perihelion, and the longest, 28.4 days, at aphelion. The longest is 76 times the shortest. Of the 250 steps, 90 fall within 30 days of perihelion, which is 5 percent of the period.

::: figure fig:ode-steps {fig=f5-06-steps width=1 interactive=ode-step}
The adaptive step of RK4 on the orbit of Encke about the Sun by itself, with the tolerance $10^{-10}$, for one period from perihelion. (a) The orbit with a dot at the end of each of the 250 steps. The dots crowd near the Sun. (b) The length of each step against the time from perihelion, on a logarithmic scale. The steps run from 0.37 days at perihelion to 28 days at aphelion. The dashed line is the fixed step of 0.085 days that reaches $10^{-8}$ of $a$ in @ex:ode-step-tolerance.
:::

The saving is large. With the tolerance $10^{-11}$, the error at the end is $1.80 \times 10^{-8}$ au, or $8.1 \times 10^{-9}$ of $a$. That takes 396 steps and 4776 slopes. The fixed step of @ex:ode-step-tolerance needed 56,800 slopes, 12 times as many, for a slightly larger error.

Each tenfold cut of the tolerance makes the number of steps grow by about 1.58, from 101 to 158, 250, 396 and 627. That is $10^{1/5}$, the root of @eq:ode-new-step. A program that needs more digits pays little for them.

## The error of a step and the error of a run

The tolerance is not the error at the end. With $\mathrm{Tol} = 10^{-10}$, the error after one orbit is $1.71 \times 10^{-7}$ au. That is $7.7 \times 10^{-8}$ of $a$, almost 800 times the tolerance. Two causes add up. First, the 250 steps each make an error, and these errors add. Second, an error in the speed changes the energy of the orbit, and with it the period. The computed comet then runs ahead or falls behind, a little more each day. Its error along the orbit grows with time even after the step that caused it.

The table shows that the error at the end scales with the tolerance: each tenfold cut divides it by 9.0 to 9.8. So a run can be checked by repeating it with a tenfold smaller tolerance. If the two results differ by $\delta$, the first is off by about $\delta$, and the second by about a tenth of that. That check costs one more run, and it is a simple and honest way to learn the error at the end.

## A pair of orders

Step doubling is easy to write, but its 12 slopes buy only one step. Most library codes use an *embedded pair* instead. Two Runge-Kutta formulas, of orders 4 and 5, share the same slopes, and the difference of their results estimates the error. John Dormand and Peter Prince found in 1980 a pair with 7 slopes [@dormand1980]. Its last slope is the first of the next step, so each step costs 6 new slopes. The higher-order result is the one kept, as `Double` keeps its corrected state. Hairer, Nørsett and Wanner give the coefficients and a code [@hairer1993].

## Close approaches

A comet that passes near a planet needs short steps there too. The pull of the planet changes over a time of about $d/u$. Here $d$ is the closest distance and $u$ the speed relative to the planet. An adaptive step finds that time from its error estimate, with no warning. A fixed step would need to know in advance when the pass comes and how close. In the decade of the data, Encke makes no close pass. Its nearest approach to a planet is 0.19 au, to Mercury on 6 November 2023, from the data set `horizons-encke`. So its perihelion sets the shortest steps.

::: check chk:ode-adaptive
1. One RK4 step gives 1.000250, and two half steps give 1.000310. Estimate the error of the second result, and correct it.
2. A step of 2 days has the estimate $3.2 \times 10^{-9}$, with $\mathrm{Tol} = 10^{-10}$. Is it kept? Which step comes next?
3. The tolerance is halved. By what factor does the number of steps grow?
:::
