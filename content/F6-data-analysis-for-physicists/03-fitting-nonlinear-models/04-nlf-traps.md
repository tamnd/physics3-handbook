---
title: Local minima and flat valleys
---

A fit that has converged stops at a point where every small step raises $\chi^2$. That point is a minimum, but nothing says that it is the lowest one. A program that walks downhill finds the bottom of the valley it starts in. This section looks at two kinds of trouble: a false minimum, and a valley so flat that the walk takes hundreds of steps.

## A damped sine from a wrong start

Take the damped sine of @eq:nlf-damped with $\tau = 1$ s and $\varphi = 0$, so that only two parameters are left:
$$ y = A\, e^{-t} \cos(2\pi f t) . $$ {#eq:nlf-ring}
The simulated readings are 61 values from $t = 0$ to 3 s, every 0.05 s, with $A = 1$, $f = 2$ Hz and $u = 0.05$. LM fits them from two starts, both with $A = 0.5$:

| Start $f$ (Hz) | Steps | $A$ | $f$ (Hz) | $\chi^2$ |
| --- | --- | --- | --- | --- |
| 1.5 | 10 | 1.040 | 2.007 | 64.1 |
| 3.5 | 19 | 0.128 | 3.469 | 2419.2 |

Both fits converged, and the program reports no fault for either. The first is right: $f = 2.007 \pm 0.005$ Hz, with $\chi^2 = 64.1$ for $\nu = 59$. The second has a chi-square 38 times larger. With no wave at all, $A = 0$, the chi-square is 2455.2. So the second fit explains almost nothing. It is a small wave at 3.47 Hz that happens to follow a few of the wiggles. Yet the program prints an uncertainty for it as for any fit, $f = 3.469 \pm 0.041$ Hz.

```go file=examples/F6/nlfit/nlfit_test.go region=trap
// The damped sine from two starts. LM goes downhill from where it starts:
// from f = 1.5 Hz it finds the true frequency, from f = 3.5 Hz it stops at
// a false minimum, where the chi-square is 38 times larger.
func TestRingStarts(t *testing.T) {
    d := ringData()
    good := LM(Ring, d, []float64{0.5, 1.5})
    bad := LM(Ring, d, []float64{0.5, 3.5})
    if !good.Converged || !bad.Converged {
        t.Fatal("a fit did not converge")
    }
    near(t, "A", good.P[0], 1.0398, 0.00005)
    near(t, "f", good.P[1], 2.0074, 0.00005)
    near(t, "chi2", good.Chi2, 64.12, 0.005)
    near(t, "false A", bad.P[0], 0.1277, 0.00005)
    near(t, "false f", bad.P[1], 3.4693, 0.00005)
    near(t, "false chi2", bad.Chi2, 2419.2, 0.05)
}
```

Here the readings have known uncertainties, and $\chi^2/\nu = 41$ gives the false fit away (@sec:gof-degrees-of-freedom). Without known uncertainties, that warning is lost.

## The map of the chi-square

To see the trap, look at $\chi^2$ as a function of the frequency only. The model is linear in $A$, so for each $f$ the best $A$ comes from a straight-line fit through the origin. The chi-square at that best $A$ is the profile of $\chi^2$ in $f$, a curve of one variable. Panel (b) of @fig:nlf-trap draws it from 0.5 to 4.5 Hz.

::: figure fig:nlf-trap {fig=f6-03-trap width=1}
The damped sine of @eq:nlf-ring and its false minima. (a) The 61 simulated readings, the fit from $f = 1.5$ Hz (accent) and the fit from $f = 3.5$ Hz (dashed). (b) The profile of $\chi^2$ in $f$, with $A$ at its best for each $f$. It has a sharp minimum of 64.1 at 2.007 Hz (dot). Below 1 Hz and above 3 Hz it stays between 2340 and 2440. (c) The same profile from 2.8 to 4.6 Hz, with the false minima at 3.469 and 4.183 Hz (dots). The dashed line is $\chi^2 = 2455.2$, the value with $A = 0$.
:::

The profile has three minima in this range:

| $f$ (Hz) | $A$ | $\chi^2$ |
| --- | --- | --- |
| 2.007 | 1.040 | 64.1 |
| 3.469 | 0.128 | 2419.2 |
| 4.183 | 0.153 | 2403.9 |

Humps at 3.180 Hz ($\chi^2 = 2430.7$) and 3.824 Hz (2436.0) part the three valleys. Away from 2 Hz, a wave of the wrong frequency drifts in and out of step with the readings. Over 3 s the parts in step and out of step almost cancel, and the best $A$ is small. What is left of the overlap rises and falls with $f$, and each dip of it is a false minimum.

The test `TestRingMap` starts LM from a grid of points, $A$ from 0.1 to 1.5 and $f$ from 0.5 to 4.5 Hz. Every start with $f \le 3.1$ Hz reaches the true minimum. Starts from 3.2 to 3.8 Hz reach the minimum at 3.469 Hz, and starts from 3.9 Hz up the one at 4.183 Hz. The starting amplitude does not change the outcome. The borders of the valleys lie close to the humps of the profile.

@fig:nlf-start draws the whole map of $\chi^2$ over $f$ and $A$, with the path of LM from the bad start. In the moving figure, sliders set the starting amplitude and frequency. The figure runs LM from there, draws its path, and reports where it stopped. Try $f = 3.15$ Hz and then 3.2 Hz: a step of 0.05 Hz in the start moves the answer by 1.46 Hz.

::: figure fig:nlf-start {fig=f6-03-start width=1 interactive=nlf-start}
The chi-square of the damped sine over the frequency $f$ and the amplitude $A$, drawn as level curves at $\chi^2 = 200$, 800, 1600, 2300, 2427, 2600, 3500 and 5000. The curves close round the true minimum near $f = 2$ Hz, $A = 1$. The two false minima (dots near $A = 0.13$ and 0.15) sit in shallow hollows on a nearly flat floor. The path of LM from $A = 0.5$, $f = 3.5$ Hz (accent) takes 19 steps into the hollow at 3.469 Hz.
:::

## The valley of MGH09

A second kind of trouble is a valley that is long and nearly flat. The NIST problem MGH09 comes from a set of test problems built to break fitting programs [@more1981; @nist-strd-nonlinear]. Its 11 readings, at $x$ from 4 down to 0.0625, follow a ratio of two quadratics:
$$ y = \frac{b_1 (x^2 + b_2 x)}{x^2 + b_3 x + b_4} . $$ {#eq:nlf-mgh09}
NIST rates its difficulty as higher. The certified sum of squares is $3.0750560385 \times 10^{-4}$, and the readings carry no uncertainties, so the sum of squares takes the place of $\chi^2$.

From the first start of NIST, $(25, 39, 41.5, 39)$, LM converges to the certified values. But it takes 192 steps and refuses 193 more. The sum of squares falls from 897.55 to 0.0104 in 3 steps. It needs 137 more steps to reach $7.14 \times 10^{-4}$, and 52 after that to reach the certified value. On the way, $b_2$ climbs to 167.9 and $b_3$ to 181.0, while their certified values are 0.19 and 0.12.

The cause is in the model. When $b_2$, $b_3$ and $b_4$ are all large, the curve depends mostly on their ratios. Many sets of parameters then draw nearly the same curve, and $\chi^2$ hardly changes along a long, curved valley. At the answer the valley is still there: the correlation of $b_2$ and $b_4$ is 0.989. Panel (b) of @fig:nlf-mgh09 shows the slow walk.

The second start of NIST, $(0.25, 0.39, 0.415, 0.39)$, lies close to the answer, and LM gets there in 33 steps. Gauss-Newton from the same start converges in 97 steps to
$$ \mathbf{b} = (0.2254,\ -0.4148,\ -0.0245,\ -0.1780) , $$
with a sum of squares of $4.2367 \times 10^{-4}$. That is a true local minimum. The curvature of $\chi^2$ there is positive in every direction, since the leading minors of the matrix are all positive. LM started there takes no step at all.

::: figure fig:nlf-mgh09 {fig=f6-03-mgh09 width=1}
The NIST problem MGH09. (a) The 11 readings on a logarithmic axis, the curve at the certified values (accent), and the curve at the false minimum of Gauss-Newton from the second start (dashed). The false curve has a zero at $x = 0.4148$ and a pole at 0.4343 (dotted line), between the readings at 0.25 and 0.5. (b) The sum of squares along the path of LM from the first start, on a logarithmic axis, for its 192 steps. The dashed line is the certified value.
:::

The false curve passes close to all 11 readings. Its sum of squares is only 38% above the certified one. With no uncertainties to compare against, nothing in the numbers says that the fit is wrong. The curve itself does. Between $x = 0.25$ and 0.5 it falls to zero at 0.4148 and runs off to infinity at 0.4343, as panel (a) shows. No reading lies there to forbid it.

## Rules against traps

No rule finds the lowest minimum for every model. These habits catch most traps.

1. Start from the physics. For the damped sine, count the sign changes of the readings. They change sign 8 times in the first 2 s, and a cosine at $f$ changes sign $2f$ times each second, so $f \approx 2$ Hz.
2. Fit from several starts, and keep the lowest $\chi^2$. Two starts that end at different points show that there are traps.
3. When the uncertainties are known, compare $\chi^2$ with $\nu$. A false minimum usually has $\chi^2/\nu$ far above 1.
4. Draw the fitted curve on a fine grid, not only at the readings. A pole or a wild swing between readings shows up at once.
5. Count the steps. Hundreds of steps mean a flat valley. Then look at the correlations of the parameters, and ask whether the model has more parameters than the data can fix.

## Where it fails

Several starts help only if one of them lies in the right valley. For two parameters a grid of starts covers the map, as `TestRingMap` does. For seven parameters, ten values of each make $10^7$ fits. Methods that search the whole space exist, but none of them can promise the lowest minimum.

LM declares convergence when its next step, taken or refused, would move no parameter by more than $10^{-8}$ of its size. Each refused step raises $\lambda$ tenfold and shortens the next one. So convergence means that the steps have become tiny, not that the bottom has been reached. On a flat floor the two are not the same, and @sec:nlf-nist counts what that costs in digits. The program reports convergence, not success.

::: check chk:nlf-traps
1. A fit of a damped sine with known uncertainties converges with $\chi^2 = 900$ for $\nu = 40$. What do you suspect, and what do you do next?
2. Readings of a damped sine over 4 s change sign 20 times. What starting frequency would you choose?
3. Why does a false minimum of MGH09 go unnoticed when you look only at the sum of squares?
:::
