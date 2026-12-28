---
title: Gauss-Newton and Levenberg-Marquardt
---

No formula gives the best decay time of the simulated decay. But a guess can be made better, and the better guess better again. How do you take such a step, and when do you stop?

## The linearised step

Near a guess $\theta$, replace the model by its tangent. For a small change $\delta$ of the parameters,
$$ g(x_i; \theta + \delta) \approx g(x_i; \theta) + \sum_{j=1}^{m} \frac{\partial g(x_i; \theta)}{\partial \theta_j}\, \delta_j . $$
Divide by $u_i$ and collect the derivatives in a matrix of $n$ rows and $m$ columns:
$$ J_{ij} = \frac{1}{u_i} \frac{\partial g(x_i; \theta)}{\partial \theta_j} . $$ {#eq:nlf-jacobian}
This is the Jacobian $\mathsf{J}$ of the scaled model. After the step the residuals are close to $r_i - \sum_j J_{ij}\delta_j$, so
$$ \chi^2(\theta + \delta) \approx \sum_{i=1}^{n} \Big( r_i - \sum_{j=1}^{m} J_{ij}\, \delta_j \Big)^2 . $$
The right side is the chi-square of a model that is linear in $\delta$. Its minimum is a fit of F2, and its normal equations are
$$ \mathsf{J}^\mathsf{T}\mathsf{J}\, \delta = \mathsf{J}^\mathsf{T} \mathbf{r} , $$ {#eq:nlf-gn}
with $\mathbf{r}$ the column of the residuals. Solve for $\delta$, step to $\theta + \delta$, and repeat with the new $\mathsf{J}$ and $\mathbf{r}$. This is the Gauss-Newton method.

For a model that is linear in its parameters the tangent is the model itself. So one step lands on the answer of F2 from any guess. The test `TestLinearOneStep` starts the line through five points from $A = -40$, $B = 13$, and the first step lands on $A = 1.10$, $B = 1.96$, the values of @eq:lsq-ab.

For the decay the tangent is only a copy of the model near the guess. Hold $A$ at 0.9996 and step in $\tau$ alone. Then $\mathsf{J}$ is one column, and @eq:nlf-gn gives $\delta = \sum_i J_i r_i / \sum_i J_i^2$. @fig:nlf-gn-line draws this step from two starts. From $\tau = 1$ s it lands at 0.79 s, close to the minimum at 0.80 s. From 2 s it lands at 0.34 s, far past the minimum, because the tangent at 2 s is a poor copy of the curve.

::: figure fig:nlf-gn-line {fig=f6-03-gn-line width=1}
One step of Gauss-Newton in $\tau$ alone for the simulated decay, with $A$ held at 0.9996. The solid curve is the chi-square. The dashed parabola is the chi-square of the tangent model at the start (dot), and the arrow goes to its bottom. (a) From $\tau = 2$ s the step lands at 0.34 s, well past the minimum at 0.80 s. (b) From $\tau = 1$ s it lands at 0.79 s.
:::

The method is close to Newton's method for the minimum of $\chi^2$ (@eq:rts-newton-min). Newton's method divides by the curvature of $\chi^2$; Gauss-Newton keeps the part of the curvature that needs only first derivatives, $\mathsf{J}^\mathsf{T}\mathsf{J}$. @sec:nlf-covariance writes out the part that it leaves out.

## The Jacobian by differences

The package does not ask for the derivatives of the model. It takes them by central differences (@eq:drv-central), two calls of the model for each parameter at each point. The step is $6 \times 10^{-6}$ of the size of the parameter. That is about the cube root of the rounding error, the step that @eq:drv-central-best gives for a function whose derivatives have the size of the function. `TestJacobian` checks the differences against the derivatives of the decay worked by hand, to $10^{-8}$.

The step itself builds the matrix of @eq:nlf-gn and solves it. The same function takes a damping $\lambda$, which the next part needs:

```go file=examples/F6/nlfit/nlfit.go region=step
// Step returns the step delta that solves
// (J^T J + lambda diag(J^T J)) delta = J^T r. With lambda = 0 it is the
// step of Gauss-Newton: the least-squares fit of the straight-line model
// f + J delta to the residuals r.
func Step(J [][]float64, r []float64, lambda float64) ([]float64, error) {
    m := len(J[0])
    A := make([][]float64, m)
    g := make([]float64, m)
    for a := 0; a < m; a++ {
        A[a] = make([]float64, m)
        for i := range J {
            g[a] += J[i][a] * r[i]
            for b := 0; b < m; b++ {
                A[a][b] += J[i][a] * J[i][b]
            }
        }
    }
    for a := 0; a < m; a++ {
        A[a][a] *= 1 + lambda
    }
    return Solve(A, g)
}
```

`Solve` is Gaussian elimination with the largest pivot in each column.

## Gauss-Newton runs away

Now fit both parameters, from the guess $A = 0.5$, $\tau = 2$ s. The first step of Gauss-Newton goes to $A = 0.893$ and $\tau = -0.727$ s. A negative $\tau$ turns the decay into a growth, $e^{t/0.727}$, and the model rises to 55 at 3 s. From there the method never comes back, as panel (a) of @fig:nlf-gn-map shows. From the better guess $A = 0.9$, $\tau = 0.9$ s, the same method converges in 6 steps.

::: figure fig:nlf-gn-map {fig=f6-03-gn-map width=1}
Two paths over the chi-square of the simulated decay, both from the guess $A = 0.5$, $\tau = 2$ s. The curves are the levels $\chi^2 = 40$, 100, 300, 1000 and 3000; the dot is the minimum, $\chi^2 = 33.45$. (a) The first step of Gauss-Newton goes to $\tau = -0.727$ s, off the map, and the method does not return. (b) The method of Levenberg and Marquardt takes seven steps and stops at the minimum.
:::

Gauss-Newton trusts the tangent model as far as the step reaches. Far from the minimum that trust is misplaced. A safe method must shorten the step when the tangent model is poor, and lengthen it again when the model is good.

## The damping

Levenberg added a term to the diagonal of @eq:nlf-gn [@levenberg1944], and Marquardt scaled it by the diagonal itself [@marquardt1963]:
$$ \left( \mathsf{J}^\mathsf{T}\mathsf{J} + \lambda\, \mathrm{diag}\, \mathsf{J}^\mathsf{T}\mathsf{J} \right) \delta = \mathsf{J}^\mathsf{T} \mathbf{r} . $$ {#eq:nlf-lm}
At $\lambda = 0$ this is the step of Gauss-Newton. For a large $\lambda$ the diagonal wins, and each component of the step is $(\mathsf{J}^\mathsf{T}\mathbf{r})_j / [\lambda (\mathsf{J}^\mathsf{T}\mathsf{J})_{jj}]$. That is a short step downhill, since $-2\mathsf{J}^\mathsf{T}\mathbf{r}$ is the gradient of $\chi^2$. So a large enough $\lambda$ always lowers $\chi^2$, unless the guess is already at a minimum (@exr:nlf-lm-limit).

The rule for $\lambda$ is short. Start at $\lambda = 10^{-3}$ and compute the step. If it lowers $\chi^2$, take it and divide $\lambda$ by 10. If it does not, refuse it, multiply $\lambda$ by 10 and try again from the same point. This is the **Levenberg-Marquardt method**, or LM for short:

```go file=examples/F6/nlfit/nlfit.go region=lm
// LM fits by the Levenberg-Marquardt method from p0. A step that lowers
// the chi-square is taken, and lambda falls tenfold; a step that raises
// it is refused, and lambda grows tenfold. The fit has converged when a
// step, taken or refused, would move no parameter by more than 1e-8 of
// its size. It gives up after 1000 steps taken, or when lambda passes
// 1e20 without a step that lowers the chi-square.
func LM(f Model, d Data, p0 []float64) Result {
    p := append([]float64(nil), p0...)
    lambda, chi2 := 1e-3, Chi2(f, d, p)
    res := Result{Path: [][]float64{append([]float64(nil), p...)}}
    for res.Steps < 1000 && !res.Converged && lambda < 1e20 {
        J, r := Jacobian(f, d, p), Residuals(f, d, p)
        for lambda < 1e20 {
            delta, err := Step(J, r, lambda)
            if err != nil {
                lambda *= 10
                continue
            }
            if small(delta, p, 1e-8) {
                res.Converged = true
                break
            }
            q := make([]float64, len(p))
            for j := range p {
                q[j] = p[j] + delta[j]
            }
            c := Chi2(f, d, q)
            if c >= chi2 || math.IsNaN(c) {
                lambda *= 10
                res.Refused++
                continue
            }
            p, chi2 = q, c
            res.Steps++
            res.Path = append(res.Path, append([]float64(nil), p...))
            res.Lambdas = append(res.Lambdas, lambda)
            lambda /= 10
            break
        }
    }
    res.P, res.Chi2 = p, chi2
    return res
}
```

From the guess that defeated Gauss-Newton, the first three trials, at $\lambda = 0.001$, 0.01 and 0.1, raise $\chi^2$ and are refused. At $\lambda = 1$ the step lowers $\chi^2$ from 2067 to 1320 and is taken. From then on every step is taken, and $\lambda$ falls tenfold each time, down to $10^{-6}$ at the seventh step. The chi-square falls to 855, then to 34.8, and settles at 33.45 (@fig:nlf-lm-lambda). As $\lambda$ shrinks the steps become those of Gauss-Newton, which near the minimum land close to it (@fig:nlf-gn-map, panel (b)). The fit gives $A = 0.9996$ and $\tau = 0.8003$ s, with $\chi^2 = 33.45$ for $31 - 2 = 29$ degrees of freedom.

::: figure fig:nlf-lm-lambda {fig=f6-03-lm-lambda width=1}
The trials of the Levenberg-Marquardt method on the simulated decay from $A = 0.5$, $\tau = 2$ s. (a) The damping $\lambda$ of each trial on a logarithmic axis. The first three steps raise the chi-square and are refused (hollow); from the fourth on every step is taken (filled), and $\lambda$ falls tenfold each time. (b) The chi-square after each step $k$ taken, on a logarithmic axis.
:::

## When to stop

A fit must decide when it is done. The package stops when a step, taken or refused, would move no parameter by more than $10^{-8}$ of its size. Why $10^{-8}$? Near its minimum $\chi^2$ rises with the square of the distance from it. So the position of a minimum is known only to about the square root of the rounding error, as @sec:rts-minima showed for a function of one variable (@eq:rts-min-floor). For a `float64` that is $10^{-8}$. Steps smaller than that move about in the rounding noise of $\chi^2$, and a fit that waits for them may never end.

The package also gives up: after 1000 steps taken, or when $\lambda$ passes $10^{20}$ without a step that lowers $\chi^2$. Then the field `Converged` of the result is false. But the reverse does not hold. Converged means only that the steps became small. It says nothing about whether a lower minimum lies elsewhere.

## Eckerle4 from two starts

Now the readings of @fig:nlf-opening, with the model of @eq:nlf-eckerle and $u = 1$ for every reading, as NIST fits them. The test `TestEckerle4` runs both methods from both starting points of NIST:

```go file=examples/F6/nlfit/nlfit_test.go region=eckerle
// Eckerle4 of NIST: from the second start both methods find the certified
// values; from the first, neither does. The standard deviations of NIST
// are those of Covariance scaled by chi2/(n - m).
func TestEckerle4(t *testing.T) {
    d, b, sd, rss, starts := nist(t, "Eckerle4", "eckerle4.csv")
    for _, res := range []Result{LM(Eckerle4, d, starts[1]), GaussNewton(Eckerle4, d, starts[1], 100)} {
        if !res.Converged {
            t.Fatal("no convergence from start 2")
        }
        for j := range b {
            if lre := -math.Log10(math.Abs(res.P[j]-b[j]) / math.Abs(b[j])); lre < 8 {
                t.Errorf("b%d = %.12g, certified %.12g", j+1, res.P[j], b[j])
            }
        }
        near(t, "RSS", res.Chi2, rss, 1e-13)
    }
    lm := LM(Eckerle4, d, starts[1])
    V, _ := Covariance(Eckerle4, d, lm.P, true)
    for j := range sd {
        near(t, "sd", math.Sqrt(V[j][j])/sd[j], 1, 1e-6)
    }
    U, _ := Covariance(Eckerle4, d, lm.P, false)
    near(t, "unscaled u(b3), u = 1", math.Sqrt(U[2][2]), 6.92, 0.005)
    near(t, "corr(b1, b2)", Correlation(V, 0, 1), 0.577, 0.0005)
    g1, l1 := GaussNewton(Eckerle4, d, starts[0], 100), LM(Eckerle4, d, starts[0])
    if g1.Converged || l1.Converged || l1.Steps != 1000 {
        t.Errorf("start 1: GN %v, LM %v after %d steps", g1.Converged, l1.Converged, l1.Steps)
    }
    near(t, "LM RSS from start 1", l1.Chi2, 0.4982, 0.00005)
    near(t, "LM width from start 1", l1.P[1], 5265, 1)
}
```

From the second start, $(1.5, 5, 450)$, both methods find the certified values to at least 8 digits. The sum of squares agrees with the certified $1.4635887487 \times 10^{-3}$ to its last printed digit. From the first start, $(1, 10, 500)$, neither method converges. LM uses up its 1000 steps and stands at a line 5265 nm wide, with the sum of squares 0.4982. A flat line at the mean transmittance, 0.0758, gives 0.4985.

Why does the first start fail? It puts the centre at 500 nm, 48.5 nm from the peak of the readings, with a width of 10 nm. At the peak the model is then $e^{-11.8} \approx 8 \times 10^{-6}$ of its top. So a move of the centre hardly changes the model where the readings are large. A wider line, on the other hand, raises the model at every reading. LM follows the slope that it can see, and widens the line until it is flat.

How common are such failures? The test `TestEckerle4Starts` tries 48 starts, with $b_1 = 1.5$, widths from 2 to 10 nm and centres from 430 to 480 nm:

| Method | Starts that reach the certified minimum |
| --- | --- |
| Gauss-Newton | 16 of 48 |
| Levenberg-Marquardt | 47 of 48 |

## Where it fails

LM is much safer than Gauss-Newton, but it is not safe. It goes downhill from where it starts, and it stops at the first minimum it reaches, or on a plain where $\chi^2$ hardly changes. Neither has to be the lowest $\chi^2$. Good starting values come from the physics and from a look at the data. For Eckerle4 the centre is where the readings peak, and the width follows from where they fall to half (@exr:nlf-eckerle-start). Later in the chapter a map of $\chi^2$ shows such traps from above.

::: check chk:nlf-gauss-newton
1. The model $y = \theta x^2$ is fitted to the readings $y = 1.2$ at $x = 1$ and $y = 3.6$ at $x = 2$, with $u = 1$. Where does one step of Gauss-Newton from $\theta = 0$ land?
2. In LM a trial step raises $\chi^2$. What happens to the step and to $\lambda$?
3. Why does the package stop at steps of $10^{-8}$ of each parameter, and not at $10^{-12}$?
:::
