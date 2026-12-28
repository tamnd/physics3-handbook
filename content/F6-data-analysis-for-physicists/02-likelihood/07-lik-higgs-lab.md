---
title: "Lab: the mass of the peak"
---

The sections before built the fit piece by piece. This lab puts the pieces together on the CMS events and asks how far the answer depends on the choices made on the way. Your answer should come with its interval, and you should know which choices moved it.

::: lab lab:lik-higgs (The mass of the peak from the CMS events) {kind=data data=cms-higgs4l}
*Goal.* Fit a Gaussian peak of fixed width on a flat background to the masses of four leptons from 110 to 150 GeV, without bins. Give $\hat M$ with its likelihood interval. Find how the result moves with the width of the peak and with the range of the fit. Test the interval on toys.

*Kit.* A computer with Go. The extract `events.csv` of the data set, read with the package `fourlep` of the lab of Chapter 1 [@mccauley2019].

*Steps.*

1. Read the events and keep the masses from 110 to 150 GeV. Check that there are 28.
2. Write the density of @eq:lik-peak-bg with the factor $A(M)$. Write a test that its area from 110 to 150 GeV is 1, with $s = 0.3$ and $M$ = 111, 125 and 149.5 GeV.
3. Write the best $s$ at a given $M$, and the search over $M$. Test them on 2800 simulated events with a peak at 125 GeV.
4. Fit the 28 events with $\sigma = 2$ GeV. Find $\hat M$, $\hat s$ and the likelihood interval of $M$.
5. Fit again with $\sigma = 1.5$ GeV and with $\sigma = 2.5$ GeV.
6. Fit again from 105 to 155 GeV, and from 115 to 135 GeV, with $\sigma = 2$ GeV.
7. Draw 1000 toys at your $\hat M$ and $\hat s$, fit each, and count how often the interval holds your $\hat M$.
8. Compare your result with the mass of the boson today, $125.20 \pm 0.11$ GeV [@navas2024], and with the value of the CMS paper of the discovery, $125.3 \pm 0.4\,(\text{stat}) \pm 0.5\,(\text{syst})$ GeV [@chatrchyan2012].
:::

## One way to write the fit

The package `higgs4l` holds one answer to steps 2 to 4, and `Fit` ties the pieces together. For each $M$ it asks `Best` for the best $s$, and it searches that curve for its top and for the fall by $1/2$:

```go file=examples/F6/higgs4l/higgs4l.go region=fit
// Fit returns the peak position M and the fraction s that make ln L
// largest for the masses m, and the interval of M where ln L, taken at
// the best s for each M, has fallen by 1/2 from its top.
func (p Model) Fit(m []float64) (M, s, lo, hi float64) {
    curve := func(M float64) float64 {
        _, l := p.Best(m, M)
        return l
    }
    M, _ = Max(curve, p.Lo, p.Hi, 0.25)
    s, _ = p.Best(m, M)
    lo, hi = likelihood.Interval(curve, M, 0.05, p.Lo, p.Hi)
    return M, s, lo, hi
}
```

The test of step 2 is `TestDensity`, which integrates the density by Simpson's rule; the area comes out 1 to nine decimals. Step 3 is the known-answer test of @sec:lik-binned-unbinned. The toys of step 7 work as in @sec:lik-toys.

## What you should find

The test `TestCMS` does steps 4 to 6:

| Choice | Events | $\hat M$ (GeV) | Likelihood interval (GeV) | $\hat s$ |
| --- | --- | --- | --- | --- |
| 110 to 150 GeV, $\sigma = 2$ GeV | 28 | 124.64 | 123.31 to 126.05 | 0.253 |
| $\sigma = 1.5$ GeV | 28 | 125.41 | 124.32 to 126.35 | |
| $\sigma = 2.5$ GeV | 28 | 124.25 | 122.91 to 125.67 | |
| 105 to 155 GeV | 32 | 124.60 | 123.30 to 125.97 | 0.230 |
| 115 to 135 GeV | 15 | 124.28 | 123.24 to 125.48 | 0.656 |

The range of the fit hardly matters. A range of 50 GeV gives nearly the result of 40 GeV, and a range of 20 GeV moves it by 0.36 GeV. The width of the peak matters more. From 1.5 to 2.5 GeV, $\hat M$ moves from 125.41 to 124.25 GeV, by nearly the half width of the interval. A narrow peak follows the tight cluster of four events from 125.2 to 125.5 GeV. A wide one also takes in the three events near 122 GeV. The width is not known well, since Chapter 1 found the resolution only between 0.9 and 2.1 GeV at the Z. So the width adds an uncertainty of its own, a systematic one, which Chapter 8 carries into the result.

::: figure fig:lik-lab-fit {fig=f6-02-lab-fit width=1}
The fits of the lab over the counts of the CMS events; the bins only draw the data, and the fits use each event. (a) The 28 events from 110 to 150 GeV in bins of 2 GeV, with the fitted peak at 124.64 GeV on the flat background, whose level is dashed. (b) The 47 events of the Z peak in bins of 1 GeV, with the Breit-Wigner line smeared by a resolution of 1.5 GeV, its top at 90.63 GeV.
:::

@fig:lik-lab-fit draws the fit over the counts, with the fit of the Z peak from @sec:lik-intervals beside it. Every interval of the table holds 125.20 GeV, the mass of the boson today. Our interval is more than three times as wide as the statistical uncertainty of CMS in 2012. The paper combined two decay channels, with many more events in the channel of two photons. It also took the shapes of the signal and of the background from a detailed simulation of the detector [@chatrchyan2012].

## Where it fails

The flat background and the fixed width are guesses, and the table shows that the width moves the answer. A better fit would take the shape of the background from simulation and let the width vary within what the Z peak allows. Chapter 8 shows how.

The extract keeps only events that passed one selection. The record warns that it is not suitable for a full physics analysis [@mccauley2019]. The fit teaches the method; it does not measure the mass.

The interval is statistical only: it says how much the result would scatter if the experiment were repeated with the same model. It says nothing about a model that is wrong.

::: check chk:lik-lab
1. Why must the test of step 2 try $M = 111$ GeV and not only $M = 125$ GeV?
2. The fit from 115 to 135 GeV gives $\hat s = 0.656$ of 15 events. How many events are in its peak, and how does that compare with the main fit?
3. Does the result change more with the width of the peak or with the range of the fit?
:::
