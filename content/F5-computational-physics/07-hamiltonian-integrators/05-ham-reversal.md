---
title: Time reversal
---

Film a swinging pendulum and play the film backward. The motion you see obeys the same law as the motion that was filmed. Newton's equations do not change when $t$ becomes $-t$ and $p$ becomes $-p$. So a state whose momentum is turned around retraces its path. A method can have the same property, and a code built on it can be tested by running it back.

## Running the leapfrog back

@sec:ham-leapfrog stated that a leapfrog step with $-h$ undoes a step with $h$. Here is the check, one stage at a time. Start from $(q_{n+1}, p_{n+1})$, the end of a step, and take a step of length $-h$:

- The first half kick gives $p_{n+1} - \tfrac{h}{2}\,a(q_{n+1})$. By the last line of @eq:ham-leapfrog, this is $p_{n+1/2}$.
- The drift gives $q_{n+1} - h\,p_{n+1/2}$. By the middle line, this is $q_n$.
- The second half kick gives $p_{n+1/2} - \tfrac{h}{2}\,a(q_n)$. By the first line, this is $p_n$.

Each stage undoes one stage of the forward step, in the opposite order. This works because the step reads the same from either end. A step with $-h$ is the same as three things in turn: reverse the momentum, take a step with $h$, and reverse the momentum again. A method with this property is called *time-reversible*.

Euler's method fails the test. A step forward from $(q, p)$ uses the slopes at the start. A step back from the end uses the slopes at the end, which differ. On the oscillator, the forward step multiplies the amplitude by $\sqrt{1 + h^2}$, and so does the step back. One step forward and one back leave the state $1 + h^2$ times farther from the origin.

RK4 fails it too, by a smaller amount. On the oscillator, a step with $h$ multiplies the complex amplitude by $R(ih)$, and a step with $-h$ by $R(-ih)$. Since $R$ has real coefficients, $R(-ih)$ is the complex conjugate of $R(ih)$. Their product is $|R(ih)|^2 = 1 - h^6/72 + h^8/576$, the factor of @sec:ham-energy. A run forward and back shrinks the amplitude by this factor at each pair of steps.

::: example ex:ham-back (One step forward and back)
Take one step of the leapfrog and of RK4 on the oscillator from $(1, 0)$ with $h = 0.5$, then one step with $h = -0.5$. Where does each method end?

*By hand.* The leapfrog step forward ends at $(0.875, -0.46875)$ by @eq:ham-leapfrog-matrix. Now take the step back:

- the half kick gives $-0.46875 + 0.25 \times 0.875 = -0.25$;
- the drift gives $0.875 - 0.5 \times (-0.25) = 1$;
- the half kick gives $-0.25 + 0.25 \times 1 = 0$.

The leapfrog is back at $(1, 0)$. For RK4, $|R(0.5i)|^2 = 1 - 0.015625/72 + 0.00390625/576 = 0.999790$. RK4 ends at $(0.999790, 0)$, short of the start by $2.10 \times 10^{-4}$.

*By computer.* The test `Example_reversal` below does the same for the pendulum, over many steps.

*Check.* The leapfrog row at $h = 0.2$ and $T = 10$ ends $1.4 \times 10^{-15}$ from the start, the size of the rounding of a few numbers near 1.5.
:::

## The test of a reversible code

The test is simple to state. Run the code forward for $n$ steps. Then run it back for $n$ steps with $-h$, or with the momenta reversed. A reversible method must end where it began, to within rounding. The test runs the pendulum from 90 degrees at rest to the time $T$ and back, with both methods. It prints the end state minus the start:

```go file=examples/F5/verlet/reversal_test.go region=reversal
func Example_reversal() {
    pend := func(t float64, y, dy []float64) {
        dy[0], dy[1] = y[1], -math.Sin(y[0])
    }
    fmt.Println("the pendulum from 90 degrees at rest, run to T and back")
    fmt.Println("   h       T   leapfrog: q - pi/2        p     RK4: q - pi/2        p")
    for _, h := range []float64{0.2, 0.1} {
        for _, T := range []float64{10, 100, 1000} {
            n := int(math.Round(T / h))
            q, p := []float64{math.Pi / 2}, []float64{0}
            y := []float64{math.Pi / 2, 0}
            for k := 0; k < n; k++ {
                Leapfrog(Pendulum, q, p, h)
                y = rk4.Step(pend, 0, y, h)
            }
            for k := 0; k < n; k++ {
                Leapfrog(Pendulum, q, p, -h)
                y = rk4.Step(pend, 0, y, -h)
            }
            fmt.Printf("%4.1f  %6.0f   %15.1e  %9.1e   %15.3e  %9.3e\n",
                h, T, q[0]-math.Pi/2, p[0], y[0]-math.Pi/2, y[1])
        }
    }
    // Output:
    // the pendulum from 90 degrees at rest, run to T and back
    //    h       T   leapfrog: q - pi/2        p     RK4: q - pi/2        p
    //  0.2      10           1.1e-15   -8.7e-16        -5.422e-05  6.850e-05
    //  0.2     100           5.6e-15   -8.4e-14        -5.179e-04  5.734e-03
    //  0.2    1000           8.9e-16   -5.9e-13        -1.676e-01  5.689e-01
    //  0.1      10          -1.1e-15    1.1e-15        -1.712e-06  2.162e-06
    //  0.1     100          -7.3e-15    6.2e-14        -1.585e-05  1.811e-04
    //  0.1    1000           2.6e-14   -6.2e-12        -3.220e-04  1.810e-02
}
```

The leapfrog comes back to within $6.2 \times 10^{-12}$ in every row. What is left is rounding, which no step can undo, because each rounding loses a little of the number. RK4 comes back short. At $T = 10$ its error shrinks by a factor of 32 when $h$ is halved. Each pair of steps, one forward and one back, leaves an error of order $h^6$, like the factor $1 - h^6/72$ above. There are $T/h$ pairs, so the error goes as $Th^5$, and $2^5 = 32$. Its error in $p$ grows about 100 times from $T = 100$ to $T = 1000$. The energy of RK4 drifts in proportion to $T$, and the period of the pendulum depends on its energy. So the phase falls behind faster and faster. @fig:ham-reversal shows the whole trend.

::: figure fig:ham-reversal {fig=f5-07-reversal width=0.7}
The pendulum from 90 degrees at rest, run to the time $T$ and back again. The distance $d$ of the end from the start in the plane of $q$ and $p$ is drawn against $T$ on log axes. The leapfrog is black and RK4 accent, each with the steps $h = 0.2$ (solid) and $h = 0.1$ (dashed). The leapfrog stays below $10^{-11}$, at the level of rounding. RK4 misses the start by an amount that grows with $T$ and falls by about 32 when $h$ is halved.
:::

The test catches mistakes that the energy misses. A force computed at the wrong time breaks the symmetry of the step. So does a step length chosen from the state at the start of the step, the subject of @sec:ham-orbits. The energy of such a run can still look good for a while. The return to the start cannot.

The return is only as good as the rounding allows, and the pendulum is kind to rounding. Two pendulums that start a little apart drift apart slowly. In a gas of many atoms, two nearby states separate exponentially fast. A rounding error of $10^{-16}$ then grows by a large factor before the run comes back, and the gas does not return to its start. Levesque and Verlet made the leapfrog exactly reversible by doing its arithmetic on integers [@levesque1993]. Their gas of atoms came back to its starting state bit for bit.

::: check chk:ham-reversal
1. A leapfrog step on the oscillator with $h = 1$ from $(1, 0)$ ends at $(0.5, -0.75)$. Take the step back by hand.
2. A run of RK4 forward and back on the oscillator takes 1000 pairs of steps with $h = 0.5$. By what factor does the amplitude shrink?
3. Why does the leapfrog not come back exactly, even with steps of $-h$?
:::
