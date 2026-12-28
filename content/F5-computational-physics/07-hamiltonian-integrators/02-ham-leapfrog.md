---
title: The leapfrog
---

Euler's method moves $q$ and $p$ at the same time, each with its slope at the start of the step. Both moves together stretch the phase plane. Moved one at a time, they keep its areas.

## Kicks and drifts

The energy @eq:ham-energy is a sum, $H = T(p) + V(q)$, with $T = p^2/2$. Each part by itself is a Hamiltonian whose motion can be solved exactly:

- With $H = V(q)$ by itself, @eq:ham-equations gives $\dot q = 0$ and $\dot p = a(q)$. The position stays put, so the force does not change. After a time $h$ the state is $(q,\ p + h\,a(q))$. This is a *kick*.
- With $H = T(p)$ by itself, it gives $\dot p = 0$ and $\dot q = p$. After a time $h$ the state is $(q + h\,p,\ p)$. This is a *drift*.

A kick and a drift are each the exact motion of a Hamiltonian, so each keeps areas. Their matrices show it directly. A kick has the matrix $\begin{pmatrix} 1 & 0 \\ h\,a'(q) & 1 \end{pmatrix}$, and a drift $\begin{pmatrix} 1 & h \\ 0 & 1 \end{pmatrix}$. Both have the determinant 1. Each is a *shear*: it slides every point along one axis, by an amount that depends only on the other coordinate.

The determinant of a product of matrices is the product of their determinants. So any chain of kicks and drifts has the determinant 1 at every point. Every step built from kicks and drifts is a symplectic integrator.

## Symplectic Euler

The shortest chain is a kick followed by a drift:

$$ p_{n+1} = p_n + h\,a(q_n), \qquad q_{n+1} = q_n + h\,p_{n+1}. $$ {#eq:ham-symplectic-euler}

This is *symplectic Euler*. It differs from @eq:ham-euler in one place: the drift uses the new momentum. Its order is still 1. On the oscillator the kick gives $p - hq$. The drift then gives $q + h(p - hq) = (1 - h^2)q + hp$. So the matrix is $\begin{pmatrix} 1 - h^2 & h \\ -h & 1 \end{pmatrix}$, with the determinant $1 - h^2 + h^2 = 1$.

## The leapfrog

Split the kick into two halves, one before the drift and one after:

$$ p_{n+1/2} = p_n + \tfrac{h}{2}\,a(q_n), \qquad q_{n+1} = q_n + h\,p_{n+1/2}, \qquad p_{n+1} = p_{n+1/2} + \tfrac{h}{2}\,a(q_{n+1}). $$ {#eq:ham-leapfrog}

This is the *leapfrog*. Its step is symmetric: it reads the same from the end as from the start. Run it with the step $-h$ from $(q_{n+1}, p_{n+1})$, and it returns to $(q_n, p_n)$. A later section of the chapter uses that to run the leapfrog backwards.

The half step can be removed. Put $p_{n+1/2}$ into the drift, and add the two half kicks. The result is

$$ q_{n+1} = q_n + h\,p_n + \tfrac{h^2}{2}\,a(q_n), \qquad p_{n+1} = p_n + \tfrac{h}{2}\bigl(a(q_n) + a(q_{n+1})\bigr). $$ {#eq:ham-velocity-verlet}

This form is called *velocity Verlet*. The momentum can also be removed, which gives a third form:

$$ q_{n+1} - 2q_n + q_{n-1} = h^2\,a(q_n). $$ {#eq:ham-stormer}

The steps are:

- The drift of step $n$ gives $q_{n+1} - q_n = h\,p_{n+1/2}$.
- The drift of the step before gives $q_n - q_{n-1} = h\,p_{n-1/2}$.
- The half kick that ends the step before and the half kick that starts step $n$ use the same force $a(q_n)$. Together they give $p_{n+1/2} - p_{n-1/2} = h\,a(q_n)$.
- Subtract the second line from the first, and put in the third.

The left side of @eq:ham-stormer is $h^2$ times the central difference for $\ddot q$. So the third form says: the second difference of the positions is $h^2$ times the acceleration. Carl Størmer used it in 1907, with variants of higher order, to follow charged particles in the magnetic field of the Earth [@hairer2003]. Loup Verlet used it in 1967 to follow 864 atoms of argon [@verlet1967]. The name leapfrog comes from the half steps: positions sit at whole steps, momenta at half steps, and each jumps over the other.

Three facts make the leapfrog the step for long runs [@hairer2003]:

- *Order 2.* By Taylor's series, $q(t + h) - 2q(t) + q(t - h) = h^2\ddot q + \tfrac{1}{12}h^4\,q^{(4)} + O(h^6)$. So @eq:ham-stormer misses the true motion by a term of the order $h^4$ at each step. The error at a fixed time is of the order $h^2$ (@exr:ham-leapfrog-order).
- *One force a step.* The half kick that ends a step and the half kick that starts the next use the same force. A run of $n$ steps needs $n + 1$ forces.
- *Symplectic.* It is a chain of a kick, a drift and a kick.

The Go code writes @eq:ham-leapfrog as it stands. `Run` takes many steps in the velocity Verlet form, with one force a step:

```go file=examples/F5/verlet/verlet.go region=leapfrog
// Leapfrog kicks p for half a step, drifts q for a whole step with the new
// p, and kicks p for the other half with the force at the new q.
func Leapfrog(acc Accel, q, p []float64, h float64) {
    a := make([]float64, len(q))
    acc(q, a)
    for i := range p {
        p[i] += h / 2 * a[i]
    }
    for i := range q {
        q[i] += h * p[i]
    }
    acc(q, a)
    for i := range p {
        p[i] += h / 2 * a[i]
    }
}
```

```go file=examples/F5/verlet/verlet.go region=run
// Run takes n leapfrog steps in place. The half kick that ends one step and
// the half kick that starts the next use the same force, so each step costs
// one evaluation of the acceleration. This form is velocity Verlet.
func Run(acc Accel, q, p []float64, h float64, n int) {
    a := make([]float64, len(q))
    acc(q, a)
    for k := 0; k < n; k++ {
        for i := range p {
            p[i] += h / 2 * a[i]
        }
        for i := range q {
            q[i] += h * p[i]
        }
        acc(q, a)
        for i := range p {
            p[i] += h / 2 * a[i]
        }
    }
}
```

## The matrix of one step

On the oscillator $a(q) = -q$, and each step is linear. It is fixed by its matrix. Follow the three parts of @eq:ham-leapfrog from $(q, p)$:

- The half kick gives $p - \tfrac{h}{2}q$.
- The drift gives $q_{n+1} = q + h\bigl(p - \tfrac{h}{2}q\bigr) = \bigl(1 - \tfrac{h^2}{2}\bigr)q + hp$.
- The second half kick subtracts $\tfrac{h}{2}q_{n+1}$. This gives $p_{n+1} = -h\bigl(1 - \tfrac{h^2}{4}\bigr)q + \bigl(1 - \tfrac{h^2}{2}\bigr)p$.

So the matrix of one step is

$$ M = \begin{pmatrix} 1 - h^2/2 & h \\ -h\,(1 - h^2/4) & 1 - h^2/2 \end{pmatrix}. $$ {#eq:ham-leapfrog-matrix}

Its determinant is $(1 - h^2/2)^2 + h^2(1 - h^2/4)$. Multiply out: $1 - h^2 + h^4/4 + h^2 - h^4/4 = 1$, for every $h$.

::: example ex:ham-matrix (The matrix of one step)
Find the matrices of Euler's method, symplectic Euler and the leapfrog on the oscillator, for $h = 0.5$, and their determinants.

*By hand.* Put $h = 0.5$ into the three matrices:

- Euler's method: $\begin{pmatrix} 1 & 0.5 \\ -0.5 & 1 \end{pmatrix}$, with the determinant $1 + 0.25 = 1.25$;
- symplectic Euler: $\begin{pmatrix} 0.75 & 0.5 \\ -0.5 & 1 \end{pmatrix}$, with the determinant $0.75 + 0.25 = 1$;
- the leapfrog: $\begin{pmatrix} 0.875 & 0.5 \\ -0.46875 & 0.875 \end{pmatrix}$, with the determinant $0.765625 + 0.234375 = 1$.

*By computer.* `Matrix` takes one step from $(1, 0)$ and one from $(0, 1)$. The two results are the columns:

```go file=examples/F5/verlet/verlet.go region=matrix
// Oscillator is the acceleration -q of the oscillator H = (p² + q²)/2.
func Oscillator(q, a []float64) {
    for i := range q {
        a[i] = -q[i]
    }
}

// Matrix returns the matrix of one step of m on the oscillator. Its columns
// are the images of the states (q, p) = (1, 0) and (0, 1).
func Matrix(m Method, h float64) [2][2]float64 {
    var out [2][2]float64
    for j, s := range [2][2]float64{{1, 0}, {0, 1}} {
        q, p := []float64{s[0]}, []float64{s[1]}
        m(Oscillator, q, p, h)
        out[0][j], out[1][j] = q[0], p[0]
    }
    return out
}

// Det returns the determinant of a 2 by 2 matrix.
func Det(m [2][2]float64) float64 {
    return m[0][0]*m[1][1] - m[0][1]*m[1][0]
}
```

```go file=examples/F5/verlet/verlet_test.go region=matrix
func ExampleMatrix() {
    for _, c := range []struct {
        name string
        m    Method
    }{{"Euler", Euler}, {"symplectic Euler", SymplecticEuler}, {"leapfrog", Leapfrog}} {
        m := Matrix(c.m, 0.5)
        fmt.Printf("%-16s  [%8.5f %8.5f]  det %.5f\n", c.name, m[0][0], m[0][1], Det(m))
        fmt.Printf("%-16s  [%8.5f %8.5f]\n", "", m[1][0], m[1][1])
    }
    // Output:
    // Euler             [ 1.00000  0.50000]  det 1.25000
    //                   [-0.50000  1.00000]
    // symplectic Euler  [ 0.75000  0.50000]  det 1.00000
    //                   [-0.50000  1.00000]
    // leapfrog          [ 0.87500  0.50000]  det 1.00000
    //                   [-0.46875  0.87500]
}
```

*Check.* The code agrees with the hand results to every printed digit. Euler's method grows areas by 25 percent a step. With $h = 0.5$ a period takes $2\pi/0.5 = 12.6$ steps, and areas grow by $1.25^{12.6} = 16.5$ in one period. The two symplectic methods keep areas exactly, whatever the step.
:::

@fig:ham-maps follows a small square of states round the oscillator. Euler's method spreads it outwards. The two symplectic methods carry it round with its area unchanged.

::: figure fig:ham-maps {fig=f5-07-maps width=1 interactive=ham-phase-area}
A square of side 0.4 centred at $q = 1$, $p = 0$, carried round the oscillator by 21 steps with $h = 0.3$, about one period. The square is drawn every 3 steps. The circle is the exact path of its centre. (a) Euler's method: the square grows by the factor $1.09$ each step, and by 6.11 in all. (b) Symplectic Euler: the area stays 0.16, and the square follows a tilted ellipse. (c) The leapfrog: the area stays 0.16, and the square follows a path close to the circle.
:::

The matrix also gives the largest stable step. Its trace is $2 - h^2$ and its determinant 1. So its two eigenvalues $\lambda$ solve $\lambda^2 - (2 - h^2)\lambda + 1 = 0$, and their product is 1. Two cases follow:

- If $h < 2$, then $|2 - h^2| < 2$, and the eigenvalues are $e^{\pm i\theta}$ with $\cos\theta = 1 - h^2/2$. Each step turns the state by the angle $\theta$ round an ellipse. Nothing grows.
- If $h > 2$, the eigenvalues are real, and one of them is larger than 1 in size. The state grows at every step.

For an oscillator of angular frequency $\omega$, the leapfrog is stable for $h < 2/\omega$. Inside that range it still errs in the phase. The exact motion turns by $h$ in a step, and the leapfrog by $\theta$. With $h = 0.5$, $\theta = \arccos 0.875 = 0.50536$, so the computed oscillator runs 1.07 percent fast. For a short step $\theta \approx h(1 + h^2/24)$. With 64 steps a period, the leapfrog runs 0.040 percent fast.

::: check chk:ham-leapfrog
1. Take one leapfrog step of the oscillator from $(1, 0)$ with $h = 0.5$. What is $q^2 + p^2$ after it?
2. How many forces does `Run` compute for 1000 steps?
3. An oscillator has $\omega = 10\ \mathrm{s^{-1}}$. What is the longest stable step of the leapfrog?
:::
