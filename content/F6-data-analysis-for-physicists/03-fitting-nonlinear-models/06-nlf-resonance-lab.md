---
title: "Lab: the ring of a glass"
---

Tap a wine glass and it rings at one clear pitch. A phone can show the spectrum of that sound, a peak at the frequency of the ring. The width of the peak tells how fast the ring dies, and the fit of this chapter measures that width. How sharp is the resonance of your glass, and when can a spectrum not tell?

::: lab lab:nlf-glass (The quality factor of a glass from its spectrum) {kind=home kit=phone}
*Goal.* Record the spectrum of a tapped glass with a phone. Fit the peak with LM and find its centre $f_0$, its width $\Gamma$, the quality factor $Q = f_0/\Gamma$ and the decay time of the ring, each with its uncertainty. Find where the method stops working.

*Kit.* A phone with the free app phyphox and its Audio Spectrum tool [@staacks2018]. A wine glass with a thin rim. A wooden spoon. A quiet room. A computer with Go, or a spreadsheet that can fit a curve.

*Steps.*

1. Open the Audio Spectrum tool. In its settings, choose a large number of samples, such as 16 384, if your app offers it. At 48 000 samples per second a block of 16 384 lasts 0.341 s, and the bins of the spectrum lie 2.93 Hz apart.
2. Hold the glass by its bowl in one hand, with the phone about 20 cm away and its microphone toward the glass.
3. Start the tool. Tap the rim once, gently, with the wooden spoon. Stop the tool while the peak is on the screen, and export the spectrum as a table of frequency and amplitude.
4. Find the highest bin. Keep the bins within 60 Hz of it.
5. Fit @eq:nlf-line below by LM. Start from the height and the frequency of the highest bin, with $\Gamma = 10$ Hz. The amplitudes carry no stated uncertainty, so scale the covariance as in @sec:nlf-covariance.
6. Find $Q$ and the decay time $\tau = 1/(\pi\Gamma)$, with their uncertainties from the covariance. Plot the residuals and count their runs of signs.
7. Tap and fit twice more, and compare the three results.
8. Hold the glass by its stem, so that the hand no longer damps the rim. Tap, record and fit again.

::: safety
Tap gently with wood, never with metal. A thin glass can crack. If it does, stop, and pick up the pieces with a cloth, not with bare fingers.
:::
:::

## The model of the peak

A ring that dies as $e^{-t/\tau}$ has a power spectrum that is the resonance curve of @eq:nlf-lorentz, with the full width $\Gamma = 1/(\pi\tau)$. The phone shows the amplitude spectrum, the square root of the power. So near the peak the amplitude follows
$$ a(f) = \frac{a_0}{\sqrt{1 + \left[ 2(f - f_0)/\Gamma \right]^2}} , $$ {#eq:nlf-line}
which is @eq:nlf-lorentz with $H = a_0^2$. At $f_0 \pm \Gamma/2$ the amplitude has fallen to $a_0/\sqrt 2$. The quality factor is
$$ Q = \frac{f_0}{\Gamma} = \pi f_0 \tau , $$ {#eq:nlf-q}
the number of radians of the ring while its energy falls by the factor $e$. The model is not linear in $f_0$ or $\Gamma$, so the fit is a task for LM.

*Simulated readings.* The spectra of this section are simulated, not measured; they are the data set `phone-resonance`. They were made for a glass held by its bowl, with $f_0 = 784.0$ Hz and $\Gamma = 12.0$ Hz. Its decay time is then $\tau = 26.5$ ms, and $Q = 65.3$. The same glass on its stem has $f_0 = 790.0$ Hz and $\Gamma = 0.80$ Hz. The simulation follows the phone: 48 000 samples per second, one block of 16 384 samples, and noise from the room. The amplitude of each bin is in units of the app. Your own spectra should take their place.

## One way to write the fit

The model is a function of the package `nlfit`:

```go file=examples/F6/nlfit/nlfit.go region=line
// Line is the amplitude spectrum of a ring near its peak,
// a0 / sqrt(1 + (2(f - f0)/Gamma)^2) with p = (a0, f0, Gamma): the square
// root of the resonance curve Lorentz with the height H = a0^2.
func Line(f float64, p []float64) float64 {
    z := 2 * (f - p[1]) / p[2]
    return p[0] / math.Sqrt(1+z*z)
}
```

The test `TestGlass` does steps 4 to 6 on the simulated spectrum of the held glass. Its 41 bins run from 726.6 to 843.8 Hz, and the highest is 22.66 at 785.16 Hz:

```go file=examples/F6/nlfit/nlfit_test.go region=glass
// The lab: the simulated spectrum of the held glass, 41 bins within 60 Hz
// of its highest one, fitted by Line. The readings have no stated
// uncertainty, so the covariance is scaled.
func TestGlass(t *testing.T) {
    d, err := ReadCSV(glass+"held.csv", 725, 845)
    if err != nil {
        t.Fatal(err)
    }
    res := LM(Line, d, []float64{22.66, 785.16, 10})
    V, err := Covariance(Line, d, res.P, true)
    if err != nil || !res.Converged || len(d.X) != 41 {
        t.Fatal("the fit failed")
    }
    f0, G := res.P[1], res.P[2]
    Q := f0 / G
    uQ := Q * math.Sqrt(V[1][1]/(f0*f0)+V[2][2]/(G*G)-2*V[1][2]/(f0*G))
    tau := 1 / (math.Pi * G)
    near(t, "a0", res.P[0], 23.14, 0.005)
    near(t, "f0", f0, 783.85, 0.005)
    near(t, "Gamma", G, 12.20, 0.005)
    near(t, "u(a0)", math.Sqrt(V[0][0]), 0.115, 0.0005)
    near(t, "u(f0)", math.Sqrt(V[1][1]), 0.049, 0.0005)
    near(t, "u(Gamma)", math.Sqrt(V[2][2]), 0.105, 0.0005)
    near(t, "s", math.Sqrt(res.Chi2/38), 0.167, 0.0005)
    near(t, "Q", Q, 64.25, 0.005)
    near(t, "u(Q)", uQ, 0.55, 0.005)
    near(t, "tau (ms)", 1000*tau, 26.09, 0.005)
    near(t, "u(tau) (ms)", 1000*tau*math.Sqrt(V[2][2])/G, 0.22, 0.005)
}
```

The uncertainty of $Q$ follows from @eq:cov-law with the covariance of $f_0$ and $\Gamma$, as in @sec:nlf-covariance.

## What you should find

On the simulated spectrum LM converges, and the scaled covariance gives:

| Quantity | Fit | Value of the simulation |
| --- | --- | --- |
| $a_0$ | $23.14 \pm 0.12$ | |
| $f_0$ | $783.85 \pm 0.05$ Hz | 784.0 Hz |
| $\Gamma$ | $12.20 \pm 0.11$ Hz | 12.0 Hz |
| $Q$ | $64.3 \pm 0.6$ | 65.3 |
| $\tau$ | $26.1 \pm 0.2$ ms | 26.5 ms |

The residual standard deviation is $s = 0.167$, in the units of the app, for $41 - 3 = 38$ degrees of freedom. Of the 41 residuals, 24 are positive, in 25 runs; @eq:gof-runs expects $1 + 2 \cdot 24 \cdot 17/41 = 20.9$ for random signs. So the residuals show no pattern, as panel (b) of @fig:nlf-lab-spectrum shows.

::: figure fig:nlf-lab-spectrum {fig=f6-03-lab-spectrum width=1}
The simulated spectra of the glass lab, not a measurement. (a) The amplitude spectrum of the glass held by its bowl, in bins 2.93 Hz apart. The accent curve is the fit of @eq:nlf-line to the 41 bins from 725 to 845 Hz: $a_0 = 23.14$, $f_0 = 783.85$ Hz, $\Gamma = 12.20$ Hz. (b) The residuals of that fit divided by $s = 0.167$; 24 of the 41 are positive, in 25 runs. (c) The spectrum of the glass held by its stem. Its peak is one or two bins wide, and a fit of @eq:nlf-line does not converge.
:::

The fit is precise: $f_0$ to 0.05 Hz, a sixtieth of the width of a bin. But it is not exactly right. The fitted $\Gamma$ lies 1.9 standard uncertainties above the simulated 12.0 Hz, which can happen by chance. The fitted $f_0$ lies 3 standard uncertainties below 784.0 Hz, which rarely does. The next part finds the cause.

## Where it fails

@eq:nlf-line holds only near the peak. The spectrum of the whole ring has the exact form
$$ a(f) = \frac{a_0 \Gamma f_0}{\sqrt{\left( f_0^2 + \Gamma^2/4 - f^2 \right)^2 + \Gamma^2 f^2}} , $$
which is a little lopsided. The test `TestGlassExact` makes the spectrum again without the noise of the room. There @eq:nlf-line puts the centre at 783.92 Hz, while the exact form finds 784.000 Hz. On the noisy spectrum the exact form gives $783.94 \pm 0.05$ Hz. So the model costs 0.08 Hz, and the noise the rest. The bias is small, but it is larger than the uncertainty, and the residuals do not reveal it. A fit can be precise and wrong at once.

The glass on its stem breaks the method outright. Its ring lasts $\tau = 0.398$ s, longer than the block of 0.341 s. Its width of 0.80 Hz is less than a third of a bin. The peak in panel (c) of @fig:nlf-lab-spectrum is one or two bins wide, and its shape is set by the block, not by the glass. `TestGlassFree` fits it from the highest bin. LM uses up its 1000 steps: the width falls below 0.01 Hz and the height climbs past 38 000. When $\Gamma$ is much smaller than the gap to the nearest bins, @eq:nlf-line there is close to $a_0\Gamma/(2|f - f_0|)$. That depends only on the product $a_0\Gamma$, so the fit can shrink $\Gamma$ and grow $a_0$ for ever.

So a spectrum measures a width only when the width spans several bins, which needs a block several times longer than the ring. For a free glass that means many seconds of sound. The other way is to fit the ring in time, as the lab of F2 did with the sound level (@lab:gof-ringing-glass).

::: check chk:nlf-glass
1. A glass rings at 880 Hz with $\Gamma = 8$ Hz. What are its $Q$ and its decay time $\tau$?
2. The phone takes blocks of 8192 samples at 48 000 samples per second. How far apart are its bins, and could it measure the width of the glass of question 1?
3. Why does the fit of the held glass need the covariance scaled by $s^2$, while the resonance of @sec:nlf-covariance did not?
:::
