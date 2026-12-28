---
title: Histograms and single events
---

The 28 events of @fig:lik-opening hold a peak and a background, mixed together. No event says which of the two it belongs to. Can we still find the place of the peak and its share of the events, without first putting the events in bins?

## From bins to single events

@sec:lik-least-squares fitted a histogram with the Poisson likelihood. Each bin $j$ holds a count $k_j$, and the model predicts its mean $\nu_j(\theta)$. The log-likelihood is the sum over the bins,
$$ \ln L(\theta) = \sum_{j} \left( k_j \ln \nu_j(\theta) - \nu_j(\theta) - \ln k_j! \right) . $$ {#eq:lik-binned}
For $n$ events spread with the density $f(m \mid \theta)$, a bin of width $w$ at the mass $m_j$ expects $\nu_j \approx n f(m_j \mid \theta)\, w$.

Now make the bins narrower and narrower, until each holds either no event or one. An empty bin adds only $-\nu_j$. A bin with one event at $m_i$ adds $\ln \nu_j - \nu_j$, where $\ln \nu_j = \ln f(m_i \mid \theta) + \ln(nw)$. All the $-\nu_j$ together add up to $-n$, the expected number of events in all. The terms $\ln(nw)$ do not depend on $\theta$ either. What is left that does depend on $\theta$ is one term per event:
$$ \ln L(\theta) = \sum_{i=1}^{n} \ln f(m_i \mid \theta) + \text{const} . $$ {#eq:lik-unbinned}
This is @eq:lik-log again, the likelihood of single events. Written for events with a measured value each, and used without bins, it is called the **unbinned likelihood**. It keeps the exact value of every mass, which bins round to their centre. The lifetime of @sec:lik-maximum was already such a fit.

## A peak on a flat background

Near 125 GeV the events come from two sources. Some are decays of the new particle, with masses spread about $M$ by the detector resolution of @sec:prb-transform. The rest are background, which Chapter 1 took to be flat. Let the peak hold the fraction $s$ of the events. Then the density of one mass from $m_\mathrm{lo} = 110$ GeV to $m_\mathrm{hi} = 150$ GeV is
$$ f(m \mid M, s) = s\, \frac{e^{-(m - M)^2/2\sigma^2}}{\sigma\sqrt{2\pi}\, A(M)} + \frac{1 - s}{m_\mathrm{hi} - m_\mathrm{lo}} . $$ {#eq:lik-peak-bg}
The first term is a Gaussian of width $\sigma = 2$ GeV, the guess of Chapter 1 for one event near 125 GeV. The second is flat. The factor $A(M)$ is the area of the Gaussian between 110 and 150 GeV. For a peak near the middle it is 1. For a peak at 111 GeV nearly a third of the Gaussian falls outside the range, and $A = 0.691$. Without $A(M)$, the density of a peak near an edge would have an area below 1, and $\ln L$ would punish such a peak unfairly.

Two parameters are unknown, $M$ and $s$, so for each value of $M$ the program finds the $s$ that makes $\ln L$ largest. Write $g_i$ for the Gaussian factor of event $i$ and $u = 1/40$ GeV⁻¹ for the flat one. The slope of $\ln L$ in $s$ is then $\sum (g_i - u)/(s g_i + (1 - s) u)$. Each term falls as $s$ grows, so the slope has at most one zero between 0 and 1. If the slope is negative already at $s = 0$, the best fraction is 0, and the data prefer no peak at that $M$.

```go file=examples/F6/higgs4l/higgs4l.go region=best
// Best returns the fraction s from 0 to 1 that makes ln L largest when the
// peak sits at M, and ln L there. The slope of ln L in s falls as s grows,
// so Newton's method finds its zero. A step that would leave the range
// where the zero must lie is replaced by the middle of that range.
func (p Model) Best(m []float64, M float64) (s, l float64) {
    peak, g := p.Peak(M), make([]float64, len(m))
    for i, x := range m {
        g[i] = peak(x)
    }
    u := 1 / (p.Hi - p.Lo)
    slope := func(s float64) (d, dd float64) {
        for _, gi := range g {
            q := (gi - u) / (s*gi + (1-s)*u)
            d += q
            dd -= q * q
        }
        return d, dd
    }
    d0, _ := slope(0)
    d1, _ := slope(1)
    switch {
    case d0 <= 0:
        s = 0
    case d1 >= 0:
        s = 1
    default:
        a, b := 0.0, 1.0
        s = 0.5
        for k := 0; k < 100; k++ {
            d, dd := slope(s)
            if d > 0 {
                a = s
            } else {
                b = s
            }
            next := s - d/dd
            if next <= a || next >= b {
                next = (a + b) / 2
            }
            done := math.Abs(next-s) < 1e-12
            s = next
            if done {
                break
            }
        }
    }
    for _, gi := range g {
        l += math.Log(s*gi + (1-s)*u)
    }
    return s, l
}
```

Newton's method of @sec:lik-maximum finds the zero, and the function keeps each step inside the range where the zero must lie. A step that would leave the range is replaced by its middle, so the method cannot run away as it did on the Z peak. `Fit` then searches $M$ on a grid of 0.25 GeV and refines the top by golden sections.

Before the CMS events, the program meets data with a known answer. The test draws 2800 events, a quarter of them in a peak at 125 GeV:

```go file=examples/F6/higgs4l/higgs4l_test.go region=known
// A simulated spectrum of 2800 events, a quarter of them in a peak at
// 125 GeV: the fit finds the peak and the fraction within their scatter.
func TestKnownPeak(t *testing.T) {
    p := Model{110, 150, 2}
    r := rand.New(rand.NewPCG(1, 125))
    m := p.Draw(2800, 125, 0.25, r)
    M, s, lo, hi := p.Fit(m)
    t.Logf("M = %.3f from %.3f to %.3f, s = %.4f", M, lo, hi, s)
    near(t, "peak position", M, 125, 3*(hi-lo)/2)
    // the 700 events of the peak alone would give 2/sqrt(700) = 0.076 GeV;
    // the background under the peak widens the interval
    if w := (hi - lo) / 2; w < 2/math.Sqrt(700) || w > 2*2/math.Sqrt(700) {
        t.Errorf("half width of the interval %.4f GeV", w)
    }
    near(t, "fraction in the peak", s, 0.25, 3*math.Sqrt(0.25*0.75/2800))
}
```

The fit finds $\hat M = 124.957$ GeV and $\hat s = 0.2489$. Both lie within their scatter of the true 125 GeV and 0.25.

## The peak of the CMS events

::: example ex:lik-cms-peak (The peak near 125 GeV without bins)
Fit @eq:lik-peak-bg to the 28 events from 110 to 150 GeV, with $\sigma = 2$ GeV. Find $\hat M$, $\hat s$ and the number of events in the peak.

*Estimate.* The window of Chapter 1, from 121 to 130 GeV, held 12 events on a background of 4.2. So about 8 of the 28 events should be in the peak, a fraction near 0.3. Their mean was 125.22 GeV, and the peak should sit near there.

*Solve.* The function `Fit` gives $\hat M = 124.64$ GeV and $\hat s = 0.253$. The peak holds $0.253 \times 28 = 7.1$ events, and the background holds the other 20.9.

*Check.* The background of 20.9 events over 40 GeV is 0.52 events per GeV. The sidebands of Chapter 1 gave 14 events in 30 GeV, or 0.47 per GeV. The two agree within the scatter of so few events.
:::

The fit moved the peak 0.6 GeV below the mean of the window. The mean gave each of the 12 events in the window the same weight, background included. The fit weighs each event by how well the peak explains it against the background. Events far from $M$ count mostly as background.

Panel (a) of @fig:lik-unbinned shows $\ln L$ at the best $s$ for each $M$, with one clear top. From 130 to 140 GeV the best $s$ is 0, and the curve lies flat at $-3.13$, the level of no peak. So the peak raises $\ln L$ by 3.13. Chapter 7 asks how often a flat background by itself would give that much.

::: figure fig:lik-unbinned {fig=f6-02-unbinned width=1}
The fit of a Gaussian peak of width 2 GeV on a flat background to the 28 CMS events from 110 to 150 GeV. (a) $\ln L$ at the best fraction $s$ for each peak position $M$, minus its top. The top is at 124.64 GeV. Where the best $s$ is 0, the curve lies on the dashed level of no peak, 3.13 below the top. (b) The same fit made to the counts in bins of width $w$, by @eq:lik-binned, against the unbinned 124.64 GeV.
:::

What do bins cost? Panel (b) of @fig:lik-unbinned repeats the fit with @eq:lik-binned, for bins of several widths starting at 110 GeV:

| Width of the bins (GeV) | 0.5 | 1 | 2 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| $\hat M$ (GeV) | 124.59 | 124.98 | 124.79 | 123.13 | 125.76 |

Bins up to 2 GeV give results within 0.35 GeV of the unbinned fit. Bins of 4 and 5 GeV are wider than the peak, and the result jumps by more than 1 GeV with the choice of width. The unbinned fit has no width to choose.

## Where it fails

The density must have the area 1 over the range for every value of the parameters. Forget a factor such as $A(M)$, and the fit is pulled toward the values where the area is largest. A test that integrates the density numerically catches this, and the package has one, `TestDensity`.

An unbinned fit costs one term per event at every step. For 28 events that is nothing, but for millions of events bins are much faster, and narrow bins lose little.

The unbinned likelihood finds the best parameters of a model. It does not tell whether the model fits at all, since there is no count per bin to compare. A plot of the events over the fitted curve is the first check. Chapter 7 gives tests.

The flat background is itself a guess. The background of four leptons from pairs of Z bosons rises slowly with the mass. A wrong shape of background shifts the peak, and the lab of @sec:lik-higgs-lab tries other ranges to see by how much.

::: check chk:lik-binned-unbinned
1. A histogram has bins so narrow that each holds 0 or 1 events. Which terms of @eq:lik-binned depend on the parameter?
2. At $M = 113$ GeV the area $A(M)$ is 0.933. What fraction of the Gaussian lies below 110 GeV?
3. At some $M$ the slope of $\ln L$ in $s$ is negative at $s = 0$. What is the best $s$ there, and what does it mean?
:::
