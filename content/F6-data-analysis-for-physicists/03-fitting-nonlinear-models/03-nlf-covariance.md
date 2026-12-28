---
title: The covariance from the curvature
---

A fit of the resonance gives three numbers: the height, the centre and the width of the peak. How uncertain is each of them? And when one of them is off, do the others move with it?

## The resonance of a glass

Take the resonance curve of @eq:nlf-lorentz with $H = 1$, $f_0 = 880$ Hz and $\Gamma = 4$ Hz. Read it every 1 Hz from 860 to 900 Hz, with $u = 0.02$ on each reading. As with the decay, these 41 readings are simulated, so the truth is known. LM starts from $H = 0.8$, $f_0 = 879$ Hz and $\Gamma = 6$ Hz. It converges with $\chi^2 = 39.26$ for $41 - 3 = 38$ degrees of freedom:

| Parameter | True | Fitted | Standard uncertainty |
| --- | --- | --- | --- |
| $H$ | 1 | 0.9991 | 0.0159 |
| $f_0$ (Hz) | 880 | 880.018 | 0.0320 |
| $\Gamma$ (Hz) | 4 | 3.991 | 0.0901 |

@fig:nlf-lorentz shows the readings and the fitted curve. Each fitted value lies within one standard uncertainty of the truth. Where do the uncertainties come from?

::: figure fig:nlf-lorentz {fig=f6-03-lorentz width=1}
The simulated resonance and its fit. The 41 readings ($H = 1$, $f_0 = 880$ Hz, $\Gamma = 4$ Hz, $u = 0.02$) carry their error bars. The curve is the fit of @eq:nlf-lorentz by LM: $H = 0.9991$, $f_0 = 880.018$ Hz, $\Gamma = 3.991$ Hz. The dotted line marks $f_0$, and the bar at half the height spans $\Gamma$.
:::

## From one parameter to many

For one parameter, @sec:lik-intervals found the uncertainty from the curvature of $\ln L$ at its top (@eq:lik-curvature). A sharp top means a small uncertainty. By @eq:lik-chi2, $-\ln L = \chi^2/2$ plus a constant for Gaussian errors. So the rule reads $1/\hat\sigma^2 = \tfrac{1}{2}\,\mathrm{d}^2\chi^2/\mathrm{d}\theta^2$ at the minimum.

With $m$ parameters there are $m^2$ second derivatives. Collect them in a matrix $\mathsf{H}$, set upright to keep it apart from the height $H$:
$$ \mathsf{H}_{jk} = \frac{\partial^2 (-\ln L)}{\partial \theta_j\, \partial \theta_k} = \frac{1}{2} \frac{\partial^2 \chi^2}{\partial \theta_j\, \partial \theta_k} \quad \text{at the minimum} . $$
Near the minimum $\chi^2$ is a bowl, and $\mathsf{H}$ gives its shape. The rule for one parameter becomes a rule for the whole uncertainty matrix $\mathsf{V}$ of @sec:cov-law:
$$ \mathsf{V} \approx \mathsf{H}^{-1} . $$ {#eq:nlf-cov}
The diagonal of $\mathsf{V}$ holds the variances $u^2(\theta_j)$, and the rest the covariances. This is the **covariance from the curvature**. For a line the bowl is an exact paraboloid, and @eq:nlf-cov gives back the formulas of F2, @eq:lsq-u-ab among them (@exr:nlf-line-cov).

Differentiate $\chi^2 = \sum r_i^2$ twice, with $\partial r_i/\partial\theta_j = -J_{ij}$ from @eq:nlf-jacobian:
$$ \mathsf{H}_{jk} = \sum_{i=1}^{n} J_{ij} J_{ik} - \sum_{i=1}^{n} \frac{r_i}{u_i} \frac{\partial^2 g(x_i; \theta)}{\partial \theta_j\, \partial \theta_k} . $$ {#eq:nlf-curvature}
The first sum is $\mathsf{J}^\mathsf{T}\mathsf{J}$, the matrix that Gauss-Newton solves with. The second holds the residuals. At a good minimum they have both signs and the size of 1, so their terms mostly cancel. Gauss-Newton leaves this sum out, as @sec:nlf-gauss-newton noted. The package does the same:
$$ \mathsf{V} \approx \left( \mathsf{J}^\mathsf{T}\mathsf{J} \right)^{-1} . $$
So the fit already holds what its covariance needs. The function `Covariance` builds $\mathsf{J}^\mathsf{T}\mathsf{J}$ at the minimum and inverts it:

```go file=examples/F6/nlfit/nlfit.go region=cov
// Covariance returns the covariance matrix of the fitted parameters,
// (J^T J)^-1, the inverse of half the curvature of the chi-square. With
// scale true it is multiplied by chi2/(n - m), the residual variance, as
// for readings whose uncertainty is not known.
func Covariance(f Model, d Data, p []float64, scale bool) ([][]float64, error) {
    J := Jacobian(f, d, p)
    m := len(p)
    A := make([][]float64, m)
    for a := range A {
        A[a] = make([]float64, m)
        for i := range J {
            for b := 0; b < m; b++ {
                A[a][b] += J[i][a] * J[i][b]
            }
        }
    }
    s2 := 1.0
    if scale {
        s2 = Chi2(f, d, p) / float64(len(d.X)-m)
    }
    V, err := Inverse(A)
    if err != nil {
        return nil, err
    }
    for a := range V {
        for b := range V[a] {
            V[a][b] *= s2
        }
    }
    return V, nil
}
```

Is the dropped sum small? The function `Curvature` takes all the second derivatives of $\chi^2/2$ by differences, the dropped sum included. For the resonance, the test `TestLorentzExample` finds that the two give standard uncertainties within 2% of each other.

## Do the uncertainties hold?

A formula for an uncertainty should be tried against toys, as in @sec:lik-intervals. Repeat the simulated experiment 2000 times, fit each set, and compare the spread of the fitted values with the uncertainty from one fit:

| Quantity | From one fit | Spread of 2000 toys |
| --- | --- | --- |
| $u(\tau)$ of the decay (s) | 0.0153 | 0.0152 |
| $u(H)$ of the resonance | 0.0159 | 0.0160 |
| $u(\Gamma)$ of the resonance (Hz) | 0.0901 | 0.090 |
| $r(H, \Gamma)$ | $-0.71$ | $-0.69$ |

For the decay the test also forms the pull $(\hat\tau - 0.8)/u(\hat\tau)$ of each toy, with the $u$ of that toy's own fit. The pulls have the mean $-0.02$ and the standard deviation 0.99, as Gaussian pulls should.

## The height and the width move together

The last row of the table is a correlation coefficient, $r(H, \Gamma) = \mathsf{V}_{H\Gamma}/[u(H)\,u(\Gamma)]$, as in @eq:cov-r. It is $-0.71$. A peak drawn a little too tall fits the readings best when it is also a little too narrow. The readings fix the area under the peak better than its width, and about as well as its height. That area is $\tfrac{\pi}{2} H\Gamma$, so a larger $H$ must go with a smaller $\Gamma$.

@fig:nlf-ellipse shows this. The ellipse is the set of points where $(\theta - \hat\theta)^\mathsf{T} \mathsf{V}^{-1} (\theta - \hat\theta) = 1$, in the plane of $\Gamma$ and $H$. Its shadows on the axes are the bands of one standard uncertainty. The fits to 400 simulated sets fall along its tilt.

::: figure fig:nlf-ellipse {fig=f6-03-ellipse width=1}
The height $H$ and the width $\Gamma$ of the simulated resonance. The ellipse is $(\theta - \hat\theta)^\mathsf{T} \mathsf{V}^{-1} (\theta - \hat\theta) = 1$ with the $2 \times 2$ part of $\mathsf{V} = (\mathsf{J}^\mathsf{T}\mathsf{J})^{-1}$. Its shadows on the axes (dashed) are the bands $u(\Gamma) = 0.090$ Hz and $u(H) = 0.016$. The dots are 400 fits to simulated sets made like the first. They lie along the tilt of the ellipse, the correlation $-0.71$.
:::

The centre $f_0$ is a different case. Its correlation with $\Gamma$ is close to 0, because the peak is symmetric about $f_0$ and the readings are spread evenly on both sides. A change of the centre moves the curve to one side; a change of the width spreads it on both.

A correlation matters as soon as a result uses two parameters. Take the quality factor of the glass, $Q = f_0/\Gamma$, which says how sharp its resonance is. A glass with a large $Q$ rings for many cycles (@exr:nlf-glass-decay). By @eq:cov-law its uncertainty holds the covariance of $f_0$ and $\Gamma$. That covariance is close to zero, so
$$ Q = 880.018/3.991 = 220.5 , \qquad \frac{u(Q)}{Q} \approx \frac{u(\Gamma)}{\Gamma} = \frac{0.0901}{3.991} = 2.26\% , $$
which gives $u(Q) = 5.0$. The area $\tfrac{\pi}{2} H\Gamma$ is another matter: there the correlation of $-0.71$ makes the uncertainty much smaller (@exr:nlf-area).

## When the uncertainties are not known

Some data come without uncertainties. The problems of NIST are like that: every reading gets $u = 1$. For Eckerle4, @eq:nlf-cov then gives $u(b_3) = 6.92$ nm for the centre of the line. That is nonsense, since the line is only about 10 nm wide. The value is the uncertainty for readings good to 1, while the transmittance never rises above 0.37.

The way out is to estimate the size of the errors from the scatter about the fit. That is the residual standard deviation of F2 (@eq:lsq-s), $s^2 = \chi^2/(n - m)$, here with $u = 1$. Then $\mathsf{V}$ is scaled by $s^2$, which is what `Covariance` does when `scale` is true. For Eckerle4, $s = 0.0067629$, and the scaled uncertainty of the centre is $6.92 \times 0.0067629 = 0.0468$ nm. That is the certified value of NIST, $4.6800518816 \times 10^{-2}$ nm. `TestEckerle4` checks all three certified standard deviations this way, to $10^{-6}$.

When the uncertainties are known, do not scale. For the resonance $\chi^2/\nu = 39.26/38 = 1.03$. Scaling would change each uncertainty by 1.6%. But $\chi^2/\nu$ itself scatters by $\sqrt{2/38} = 0.23$ from one data set to the next (@sec:gof-degrees-of-freedom). A change of 1.6% is only noise.

Scaling also hides an assumption: that the model is right, so that the scatter is noise. @fig:nlf-residuals tests that for both fits. The residuals of the resonance have no pattern. Those of Eckerle4 do. The first 14, from 400 to 444 nm, are all positive, and 28 of the 35 are. They form only 7 runs of one sign, where @eq:gof-runs expects $1 + 2 \cdot 28 \cdot 7/35 = 12.2$ for random signs. So the line of Eckerle4 is not a Gaussian. The scatter that $s$ measures is mostly the misfit of the model, and the scaled uncertainties are not the uncertainties of a measurement.

::: figure fig:nlf-residuals {fig=f6-03-residuals width=1}
The residuals of two fits. (a) The simulated resonance: the scaled residuals of the fit of @fig:nlf-lorentz scatter about zero with no pattern, $\chi^2/\nu = 39.26/38$. (b) Eckerle4: the residuals $y - g$ at the certified values, in units of $10^{-3}$, with the band of one residual standard deviation, $s = 0.0068$. The first 14 residuals and 28 of the 35 are positive.
:::

## Where it fails

@eq:nlf-cov describes a bowl that is a paraboloid. It holds when $\chi^2$ stays close to its parabola over a few standard uncertainties around the minimum. For the decay and the resonance it does: the readings are many and precise, and the toys agree with the formula. With few or noisy readings the bowl can be lopsided, as panel (b) of @fig:nlf-slices is far from the minimum. Then use the interval where $\chi^2$ lies within 1 of its minimum, the rule of @eq:lik-half, or toys. The scaled covariance has a second weakness: it is only as good as the model, as the residuals of Eckerle4 show.

::: check chk:nlf-covariance
1. Near its minimum the chi-square of a fit of one parameter is $\chi^2 = 50 + 400(\theta - 2)^2$. What is $u(\theta)$?
2. Two fitted parameters have $u(a) = 0.1$, $u(b) = 0.2$ and $r(a, b) = -0.5$. What is the uncertainty of $a + b$?
3. A fit to readings with known uncertainties gives $\chi^2 = 44$ for $\nu = 40$. Should the covariance be scaled by $\chi^2/\nu$?
:::
