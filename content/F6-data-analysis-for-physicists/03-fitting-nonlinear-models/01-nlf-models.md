---
title: Models that are not lines
---

Tap a wine glass and it rings. The sound dies away over a second or so, and its spectrum shows a narrow peak at the note of the glass. What model describes such readings, and why can F2 not fit it?

## Three models

Three models cover most signals of this kind. A quantity that dies away at a steady rate follows the decay
$$ y = A\, e^{-t/\tau} , $$ {#eq:nlf-decay}
with the starting value $A$ and the decay time $\tau$. The power of an oscillator driven near its resonance follows the resonance curve
$$ y = \frac{H}{1 + \left[ 2(f - f_0)/\Gamma \right]^2} , $$ {#eq:nlf-lorentz}
where $f$ is the frequency of the drive. The curve has the height $H$ at $f_0$ and half of it at $f_0 \pm \Gamma/2$, so $\Gamma$ is the full width at half maximum. The motion of the oscillator itself, left to swing freely, is a damped sine:
$$ y = A\, e^{-t/\tau} \cos(\omega t + \varphi) . $$ {#eq:nlf-damped}
@fig:nlf-models draws each model for a few values of one parameter.

::: figure fig:nlf-models {fig=f6-03-models width=1}
Three models that are not linear in their parameters. (a) The decay of @eq:nlf-decay with $A = 1$ for $\tau = 0.8$ s (solid), 0.4 s (dashed) and 1.6 s (dotted). (b) The resonance curve of @eq:nlf-lorentz with $H = 1$ and $f_0 = 880$ Hz for $\Gamma = 4$ Hz (solid), 2 Hz and 8 Hz. (c) The damped sine of @eq:nlf-damped with $A = 1$ and $\tau = 1$ s, at 2 Hz (solid) and at 2.25 Hz (dashed). Changing $\tau$, $\Gamma$ or the frequency changes the shape of the curve, not only its size.
:::

A model is linear in its parameters when it is a sum of parameters, each multiplied by a fixed function of $x$:
$$ g(x; \theta) = \theta_1 g_1(x) + \theta_2 g_2(x) + \dots + \theta_m g_m(x) . $$ {#eq:nlf-linear}
The line $A + Bx$ is one, with $g_1 = 1$ and $g_2 = x$. So is a parabola in $x$, although its graph is curved. The word linear refers to the parameters, not to the graph.

In the decay, $A$ enters in this way but $\tau$ does not. Doubling $\tau$ doubles no part of the curve; it stretches the curve along the time axis, as panel (a) shows. The width $\Gamma$ and the centre $f_0$ of the peak, and the frequency $\omega$ of the sine, change the shape in the same way. A least-squares fit of a model that is not linear in its parameters is a **nonlinear fit**.

## Why the normal equations fail

Take readings $y_i$ at the points $x_i$ with the standard uncertainties $u_i$, and a model $g(x; \theta)$ with $m$ parameters, as in @sec:lik-least-squares. Write the scaled residuals and the chi-square as
$$ r_i = \frac{y_i - g(x_i; \theta)}{u_i} , \qquad \chi^2(\theta) = \sum_{i=1}^{n} r_i^2 . $$ {#eq:nlf-chi2}
By @eq:lik-chi2 the smallest $\chi^2$ is the largest likelihood for Gaussian errors. At the minimum every partial derivative of $\chi^2$ is zero, which gives one equation for each of the $m$ parameters:
$$ \sum_{i=1}^{n} \frac{r_i}{u_i} \frac{\partial g(x_i; \theta)}{\partial \theta_j} = 0 , \qquad j = 1, \dots, m . $$ {#eq:nlf-normal}
For a model of the form @eq:nlf-linear, the derivative $\partial g/\partial\theta_j$ is the fixed number $g_j(x_i)$, and $r_i$ is linear in the parameters. The $m$ equations are then linear, the normal equations of @eq:lsq-normal, and a formula solves them.

For the decay, $\partial g/\partial\tau = (A t/\tau^2)\, e^{-t/\tau}$. The equation for $\tau$ holds $\tau$ inside exponentials, both there and in $r_i$, and no formula solves it.

To see what that means, take a decay with $A = 1$ and $\tau = 0.8$ s. Read it every 0.1 s from 0 to 3 s, with $u = 0.02$ on each reading. These 31 readings are simulated, so the true answer is known; the test `TestSimulated` makes them again from a fixed seed. The package holds a model as a Go function, so the same code fits any of the three models:

```go file=examples/F6/nlfit/nlfit.go region=model
// Model returns the value of a model at x for the parameters p.
type Model func(x float64, p []float64) float64

// Data are readings Y at the points X with the standard uncertainties U.
// With U nil every reading has the uncertainty 1, as in the problems of
// NIST, which give no uncertainties.
type Data struct{ X, Y, U []float64 }

// Residuals returns r_i = (y_i - f(x_i)) / u_i.
func Residuals(f Model, d Data, p []float64) []float64 {
    r := make([]float64, len(d.X))
    for i, x := range d.X {
        r[i] = d.Y[i] - f(x, p)
        if d.U != nil {
            r[i] /= d.U[i]
        }
    }
    return r
}

// Chi2 returns the sum of the squared residuals.
func Chi2(f Model, d Data, p []float64) float64 {
    s := 0.0
    for _, v := range Residuals(f, d, p) {
        s += v * v
    }
    return s
}
```

The minimum of $\chi^2$ for these readings is 33.45, at $A = 0.9996$ and $\tau = 0.8003$ s. @fig:nlf-slices cuts $\chi^2$ through that point along each parameter. Along $A$ it is an exact parabola, because the model is linear in $A$. Along $\tau$ it is a parabola only near the minimum. To the left it levels off near 8900, the $\chi^2$ of a model that has fallen to zero after the first reading. To the right it bends over and climbs slowly toward 46 800, the $\chi^2$ of a flat line at $A$.

::: figure fig:nlf-slices {fig=f6-03-slices width=1}
The chi-square of the simulated decay along each parameter, with the other held at its best value. (a) Along $A$, with $\tau = 0.8003$ s: an exact parabola (solid), and the parabola with the same curvature at the minimum (dashed) lies on it. (b) Along $\tau$, with $A = 0.9996$: the two agree near the minimum. Away from it the chi-square levels off, toward about 8900 as $\tau$ goes to 0 and toward 46 800 as $\tau$ grows, while the parabola keeps rising.
:::

A parabola has one minimum, and a formula gives it. A curve that levels off has no such formula. Far from the minimum it is nearly flat, so its slope says little about where the minimum lies. @sec:nlf-gauss-newton has to live with both facts.

## The old trick of the logarithm

Before computers, a decay was fitted by taking logarithms. The logarithm of @eq:nlf-decay is $\ln y = \ln A - t/\tau$, a straight line in $t$ with the slope $-1/\tau$. F2 fits such lines (@sec:lsq-linear-laws). The package has the trick in its plain form, with every point given the same weight:

```go file=examples/F6/nlfit/nlfit.go region=loglin
// LogDecay fits A exp(-t/tau) by the old trick: a straight line through
// the points (t, ln y), every point with the same weight. The points with
// y <= 0 have no logarithm and are left out; used counts the others.
func LogDecay(d Data) (A, tau float64, used int) {
    var n, st, sz, stt, stz float64
    for i, t := range d.X {
        if d.Y[i] <= 0 {
            continue
        }
        z := math.Log(d.Y[i])
        n++
        st += t
        sz += z
        stt += t * t
        stz += t * z
    }
    slope := (n*stz - st*sz) / (n*stt - st*st)
    return math.Exp((sz - slope*st) / n), -1 / slope, int(n)
}
```

On the simulated decay the trick gives $A = 0.868$ and $\tau = 0.916$ s. The nonlinear fit gives $A = 0.9996$ and $\tau = 0.8003$ s, and the truth is 1 and 0.8 s. @fig:nlf-log-trick shows both fits and where the trick goes wrong.

::: figure fig:nlf-log-trick {fig=f6-03-log-trick width=1}
The simulated decay fitted two ways. The 31 readings ($A = 1$, $\tau = 0.8$ s, $u = 0.02$) carry their error bars. The solid curve is the nonlinear fit, $\tau = 0.8003$ s; the dashed curve is the straight line through $(t, \ln y)$, $\tau = 0.916$ s. (a) The readings. (b) The same on a logarithmic scale, with bars from $\ln(y - u)$ to $\ln(y + u)$. The bars grow from 0.02 at the start to more than 0.5 near the end, and the last reading, $-0.026$, has no logarithm; the arrow marks where it lies.
:::

The trick has two faults. First, the last reading is $-0.026$, which has no logarithm, so the trick leaves it out. It drops only readings that fell low, never readings that rose high. Second, every point gets the same weight. By @eq:lsq-u-ln the uncertainty of $\ln y$ is $u/y$. At the start that is 0.02, but at 2.2 s, where $y = 0.039$, it is about 0.5. The noisy points at the end pull the line as hard as the precise points at the start.

One data set might be unlucky. So the test `TestDecayToys` repeats the simulated experiment 2000 times and fits each set both ways:

| Method | Mean of $\tau$ (s) | Standard deviation of $\tau$ (s) |
| --- | --- | --- |
| Nonlinear fit | 0.8001 | 0.0152 |
| Straight line through $(t, \ln y)$ | 0.776 | 0.059 |

The trick is biased low on average, and it scatters four times as much. Our data set, at 0.916 s, lies more than two of its standard deviations above its mean. A weighted line through $(t, \ln y)$ repairs the weights (@exr:nlf-weighted-log), but no weight can rescue a reading at or below zero. The direct fit of the curve needs neither repair.

## Where it fails

The trick works when every reading lies far above its uncertainty, say $y > 10u$. Then $u/y$ is small, $\ln y$ is close to Gaussian, and a weighted line gives a fair answer. That is also its use today: it gives good starting values for the nonlinear fit of @sec:nlf-gauss-newton. Other models have their own tricks, such as $1/y$ for the resonance curve. Each one bends the errors in its own way, and each needs the same care with the weights.

::: check chk:nlf-models
1. Which of these models are linear in their parameters $a$ and $b$: $y = a + bx^2$; $y = a e^{-x} + b$; $y = a e^{-bx}$?
2. Why can the trick of the logarithm not use the reading $y = -0.01$?
3. A reading is $y = 0.04$ with $u = 0.02$. By what factor is its weight in a fit of $\ln y$ smaller than that of a reading $y = 1$ with the same $u$?
:::
