---
title: Orbits
---

The opening ran the Earth with 32 steps a year. The leapfrog kept the size of the orbit within 0.1 percent of 1 au for 100 000 years. But the size is not all of an orbit. An ellipse also points in a direction, from the Sun to its perihelion. Under a force of exactly $1/r^2$, that direction never changes. The real perihelia of the planets turn slowly, because the other planets pull on them, and because of relativity. For Mercury, relativity adds 43 arcseconds per century [@einstein1915]. A code that measures such a turn must not add a turn of its own.

## The precession of a computed orbit

The leapfrog keeps the shadow Hamiltonian, not $H$. The shadow differs from $H$ by terms of size $h^2$, as in @eq:ham-shadow. So the force that the leapfrog follows is no longer exactly $1/r^2$. Under such a force, an orbit does not close. Its perihelion turns a little each time round, and this turn is called *precession*.

To see the turn, follow a vector that points to the perihelion. Take a planet with the position $\mathbf{q}$ and the momentum $\mathbf{p}$ per unit mass. Let $\ell = q_x p_y - q_y p_x$ be its angular momentum. The Laplace-Runge-Lenz vector is

$$ \mathbf{A} = \Bigl(p_y \ell - \frac{GM\,q_x}{r},\ -p_x \ell - \frac{GM\,q_y}{r}\Bigr). $$ {#eq:ham-lrl}

It points from the Sun to the perihelion, and its length is $GM e$. Under a force of $1/r^2$ it stays constant (@exr:ham-lrl). So the angle of $\mathbf{A}$, read once an orbit, gives the direction of the perihelion:

```go file=examples/F5/verlet/verlet.go region=perihelion
// Perihelion returns the direction of the perihelion of the orbit through
// (q, p), in radians. It is the angle of the Laplace-Runge-Lenz vector
// (p_y l - GM q_x/r, -p_x l - GM q_y/r), with l = q_x p_y - q_y p_x.
func Perihelion(q, p []float64) float64 {
    l := q[0]*p[1] - q[1]*p[0]
    r := math.Hypot(q[0], q[1])
    return math.Atan2(-p[0]*l-GM*q[1]/r, p[1]*l-GM*q[0]/r)
}
```

The test runs the Earth for 1000 orbits at three steps. After each orbit it reads the angle, removes any jump of $2\pi$, and adds up the turns:

```go file=examples/F5/verlet/orbits_test.go region=precession
func ExamplePerihelion() {
    fmt.Println("the Earth, 1000 orbits")
    fmt.Println("steps/yr   turn/orbit (rad)   (degrees)   ratio")
    prev := 0.0
    for _, n := range []int{32, 64, 128} {
        w := turn(0.0167, n, 1000)
        fmt.Printf("%8d   %16.4e   %9.3f", n, w, w*180/math.Pi)
        if prev != 0 {
            fmt.Printf("   %.2f", prev/w)
        }
        fmt.Println()
        prev = w
    }
    // Output:
    // the Earth, 1000 orbits
    // steps/yr   turn/orbit (rad)   (degrees)   ratio
    //       32        -5.8398e-02      -3.346
    //       64        -1.5045e-02      -0.862   3.88
    //      128        -3.7432e-03      -0.214   4.02
}
```

The turn falls by a factor of about 4 each time the step is halved, the mark of an error of order $h^2$. The minus sign means that the perihelion turns backward, against the motion of the planet. With 32 steps a year, the perihelion turns 3.35 degrees each year. It goes once round in 108 years. Yet over the same years the size of the orbit stays within 0.1 percent of 1 au. The leapfrog keeps the energy, and with it the size of the orbit. It does not keep the direction of the orbit, as it does not keep the phase of the oscillator (@sec:ham-energy).

@fig:ham-orbits (a) draws a run of the same kind, with the eccentricity raised to 0.3 so that the shape can be seen. With 32 steps a year its perihelion turns by 4.45 degrees an orbit, 133 degrees in 30 orbits.

::: example ex:ham-mercury-step (The step for Mercury)
Mercury has the eccentricity 0.2056 and the period 0.2408 years. How many leapfrog steps per orbit keep the computed turn of its perihelion below 1 arcsecond per century?

*By hand.* A run with 1024 steps per orbit turns the perihelion by $-6.8014 \times 10^{-5}$ rad per orbit. The turn goes as $h^2$, so it is $C/n^2$ for $n$ steps an orbit. Here $C = 6.8014 \times 10^{-5} \times 1024^2 = 71.32$ rad. A century holds $100/0.2408 = 415.3$ orbits. One arcsecond is $4.848 \times 10^{-6}$ rad. So the allowed turn is $4.848 \times 10^{-6}/415.3 = 1.167 \times 10^{-8}$ rad per orbit. Then $n^2 \ge 71.32/(1.167 \times 10^{-8}) = 6.11 \times 10^{9}$. Rounded up, $n \ge 78\,200$.

*By computer.* `ExamplePerihelion_mercury` runs 415 orbits at four steps. With 256 steps an orbit, the perihelion turns back by 92 934 arcseconds in a century, 26 degrees. With 11 900 steps it turns back by 43.15 arcseconds, as much as relativity turns it forward. With 78 200 steps it turns back by 1.00 arcsecond.

*Check.* The constant $C$ comes out 71.10, 71.32, 71.34 and 71.34 at the four steps. It settles, so the law $C/n^2$ holds. A century at 78 200 steps an orbit takes $3.2 \times 10^{7}$ steps, a few seconds on a laptop.
:::

The example shows what a long run must watch. In the run with 11 900 steps an orbit, the energy never strays by more than $7.6 \times 10^{-8}$ of itself. Yet its perihelion turns as fast as relativity turns the real one. A test that looks only at the energy would never see this.

## A step that changes

A comet on an orbit with $e = 0.9$ moves $(1 + e)/(1 - e) = 19$ times faster at perihelion than at aphelion. A fixed step short enough for the perihelion is wasted on the rest of the orbit. Chapter 6 met the cure: let the step change along the orbit (@sec:ode-adaptive). For an orbit, the natural choice makes the step proportional to the time scale $r^{3/2}/\sqrt{GM}$. The test `Example_adaptive` takes the step $\eta\,r^{3/2}$, with $r$ at the start of each step.

| steps per orbit | step | after 1 orbit | after 10 | after 100 | after 1000 |
| --- | --- | --- | --- | --- | --- |
| 1000 | fixed | $-9.33 \times 10^{-2}$ | $-9.33 \times 10^{-2}$ | $-9.33 \times 10^{-2}$ | $-9.33 \times 10^{-2}$ |
| 1000 | from $r$ | $-7.43 \times 10^{-6}$ | $-1.07 \times 10^{-4}$ | $-7.22 \times 10^{-4}$ | $-6.52 \times 10^{-3}$ |
| 4000 | fixed | $-6.14 \times 10^{-3}$ | $-5.76 \times 10^{-3}$ | $-5.76 \times 10^{-3}$ | $-5.76 \times 10^{-3}$ |
| 4000 | from $r$ | $-1.03 \times 10^{-7}$ | $-1.05 \times 10^{-6}$ | $-1.05 \times 10^{-5}$ | $-9.99 \times 10^{-5}$ |

: The leapfrog on an orbit with $e = 0.9$ and $a = 1$ au, started at perihelion. Each entry is $E/E_0 - 1$ after the given number of orbits. The fixed step is one year over the number of steps. The step from $r$ is $\eta r^{3/2}$, with $\eta$ chosen so that one orbit takes the same number of steps. {#tbl:ham-adaptive}

Read the table one row at a time. With 1000 steps an orbit, the step from $r$ wins at first. After one orbit its error is more than 12 000 times smaller. But its error grows in proportion to the number of orbits: ten times more orbits give about ten times the error. The fixed step makes a large error at the first perihelion, and after that its error does not grow. Both rows with 4000 steps behave the same way. The error of the step from $r$ grows by $6.5 \times 10^{-6}$ an orbit with 1000 steps. So it reaches the $9.33 \times 10^{-2}$ of the fixed step after about $9.33 \times 10^{-2}/6.5 \times 10^{-6} \approx 14\,000$ orbits. @fig:ham-orbits (b) draws both errors against the number of orbits.

Why does the error grow? The step is chosen from the state at its start. Run back from the end, the leapfrog would choose its step from the state at the end, and that gives a different length. So the step with $-h$ no longer undoes the step with $h$, and the method is not reversible. Nor is it symplectic: a step whose length depends on $q$ does not keep areas. The theorem of the shadow in @sec:ham-energy asked for a fixed step, and this step is not fixed. Without a shadow Hamiltonian, nothing holds the energy back, and it drifts.

A step that changes can still do better. One way chooses the step from both ends at once, so that the rule reads the same backwards. The method is then reversible again. On orbits like these, that is enough to stop the drift of the energy. It does not give a shadow Hamiltonian in general, though. Another way stretches time, so that a fixed step in the new time is short at perihelion. In the new time the step is fixed, and a symplectic method keeps a shadow again. Hairer, Lubich and Wanner give both [@hairer2006].

::: figure fig:ham-orbits {fig=f5-07-orbits width=1}
Orbits with the leapfrog. (a) The first 30 orbits of a planet with the eccentricity 0.3 and 32 steps a year, about a Sun at the origin. Each orbit is drawn as the ellipse found from the energy and $\mathbf{A}$ at its end. The ellipses keep nearly the right size, but each turns backward a little. The dots mark the perihelion of each orbit. (b) The relative error of the energy, $|E/E_0 - 1|$, on an orbit with $e = 0.9$, against the number of orbits, on log axes. The fixed step (black) makes its error in the first orbit and keeps it. The step from $r$ (accent) starts far smaller and grows in proportion to the number of orbits. Both use 1000 steps an orbit. Each point is the error at the end of an orbit. The narrow dips of the fixed step are orbits that end close to perihelion, where its energy comes back near the starting value.
:::

::: check chk:ham-orbits
1. A run with 64 steps a year turns the perihelion of the Earth by $-0.0150$ rad an orbit. Predict the turn with 256 steps a year.
2. Why does the size of the computed orbit stay right while its direction turns?
3. Give two ways to change the step along an orbit that stop the drift of the energy. Which of them keeps a shadow Hamiltonian?
:::
