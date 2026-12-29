---
title: "Lab: the Hubble constant from supernovae"
---

The supernovae fix the offset $\Delta$, and the Cepheids fix the absolute magnitude $M$. Together they give $H_0$. Two famous values disagree. The cosmic microwave background with the standard model gives 67.4 km/s/Mpc [@planck2020]. The Cepheids and supernovae of SH0ES give 73.04 [@riess2022]. Where do the supernovae of DES-SN5YR fall, and how sure can you be?

::: lab lab:bay-hubble (The Hubble constant from the supernovae of DES-SN5YR) {kind=data data=des-sn5yr}
*Goal.* Find the posterior of $H_0$ from the distance moduli of DES-SN5YR and the absolute magnitude of SH0ES, with $q_0$ and $M$ integrated out. Report a centre and credible intervals, and compare them with Planck and SH0ES. Find out which input sets the uncertainty, and why the result differs from that of SH0ES.

*Kit.* A computer with Go. The package `examples/F6/posterior` and the extract `data/F6/des-sn5yr/extract/hd.csv` of the Hubble diagram, whose source and licence are in the file `CITATION.md` next to it.

*Steps.*

1. Read the 955 supernovae below $z = 0.5$ with `ReadSN`.
2. Compute the posterior of $\Delta$ and $q_0$ on the grid of @sec:bay-grid, 128 by 120 cells, and check that `Edge` is below $10^{-3}$.
3. Integrate out $q_0$ with `MarginalX`, as in @sec:bay-marginal.
4. Take a Gaussian prior on $M$ with the mean $-19.253$ and the standard deviation 0.027 [@riess2022], and a flat prior on $H_0$. Compute the posterior of $H_0$ by @eq:bay-h0-post below, on 1000 cells from 60 to 85.
5. Report its mean, standard deviation and median, and its intervals of highest density at 68 and 95 percent. Find the probability of $H_0$ above 73.04 and below 67.4.
6. Propagate the two uncertainties through @eq:bay-h0 instead, and compare.
7. Repeat step 4 with $q_0$ fixed at $-0.55$, and then with only the 197 supernovae below $z = 0.1$ and $q_0$ fixed at $-0.449$.
:::

Solve @eq:bay-offset for the Hubble constant:
$$ H_0 = 70 \times 10^{(M - M_{70} - \Delta)/5} \ \text{km/s/Mpc} . $$ {#eq:bay-h0}
A value of $H_0$ and a value of $M$ fix $\Delta$, and the supernovae give the probability of that $\Delta$. Integrate over $M$ with its prior:
$$ p(H_0 \mid D) \propto \int L\big(\Delta(H_0, M)\big)\, p(M)\, \mathrm{d}M , $$ {#eq:bay-h0-post}
where $L(\Delta)$ is the likelihood of the supernovae with $q_0$ integrated out. Under the flat prior in $\Delta$ it has the shape of the marginal posterior of $\Delta$. The program reads it between the cells of the grid. The program sums over 200 cells of $M$, across six standard deviations on each side:

```go file=examples/F6/posterior/posterior.go region=lab
// MSH0ES is the absolute magnitude of a type Ia supernova that the SH0ES team calibrated with Cepheids
// (Riess and others, 2022), and USH0ES its uncertainty.
const (
    MSH0ES = -19.253
    USH0ES = 0.027
)

// PostH0 returns the posterior of H0 on n cells from lo to hi, with a flat prior on H0. The likelihood
// of the supernovae enters through delta, the posterior of the offset with q0 integrated out. The
// absolute magnitude has a Gaussian prior of mean m and width um, and is integrated out on nm cells
// across six widths on either side.
func PostH0(delta Grid, m, um, lo, hi float64, n, nm int) Grid {
    dm := 12 * um / float64(nm)
    return Posterior(func(h float64) float64 {
        s := 0.0
        for k := 0; k < nm; k++ {
            mk := m - 6*um + (float64(k)+0.5)*dm
            z := (mk - m) / um
            s += delta.At(mk-M70-5*math.Log10(h/70)) * math.Exp(-z*z/2)
        }
        return math.Log(s)
    }, lo, hi, n)
}
```

## What you should find

The test `TestHubble` runs the steps on the real moduli:

| Quantity | Value (km/s/Mpc) |
| --- | --- |
| Mean and standard deviation | $71.27 \pm 0.93$ |
| Median | 71.26 |
| Interval of highest density, 68 percent | 70.33 to 72.17 |
| Interval of highest density, 95 percent | 69.45 to 73.10 |
| Propagation through @eq:bay-h0 | $71.25 \pm 0.93$ |
| $q_0$ fixed at $-0.55$ | 72.13 |
| Below $z = 0.1$, $q_0$ fixed at $-0.449$ | 71.01 |

The posterior is nearly Gaussian, and the propagation gives the same result. The probability of $H_0$ above 73.04 is 0.029, and below 67.4 it is less than $10^{-4}$. The value of Planck lies 4.2 standard deviations of this posterior below its mean, and that of SH0ES 1.9 above it. @fig:bay-hubble draws the posterior and the other values.

::: figure fig:bay-hubble {fig=f6-04-hubble width=1}
The Hubble constant from DES-SN5YR. (a) The posterior of $H_0$ from the 955 supernovae below $z = 0.5$, with $q_0$ and $M$ integrated out and a flat prior on $H_0$. The shaded band is the interval of highest density at 68 percent, from 70.33 to 72.17 km/s/Mpc. The two bars above the curve give Planck, $67.4 \pm 0.5$, and SH0ES, $73.04 \pm 1.04$. (b) Five values of $H_0$ with their standard deviations: Planck, the slice at $q_0 = -0.55$, the 197 supernovae below $z = 0.1$, the marginal of panel (a), and SH0ES. All three values from DES use the same $M$.
:::

Which input sets the uncertainty? Propagate each one by itself. The uncertainty of $M$, 0.027, gives 0.89 km/s/Mpc. The uncertainty of $\Delta$, 0.0082, gives 0.27. Added in quadrature they make the 0.93 of the table. So the 955 supernovae fix $H_0$ to less than 0.4 percent, and the Cepheids to 1.2 percent. More supernovae would hardly help, and only a better calibration of $M$ would.

The two slices of step 7 show that the value does not rest on the far supernovae or on the expansion of @eq:bay-dl. The 197 nearby supernovae on their own give 71.01, with 0.26 from the supernovae. Fixing $q_0$ at the value of the standard model moves the result up by 0.9, through the correlation of @sec:bay-marginal.

## Where it fails

Why 71 and not the 73.04 of SH0ES, with the same $M$? Both results use $M = -19.253$. A change of $M$ moves both up or down together, so its uncertainty cannot open a gap between them. With the $\Delta$ of DES, an $M$ of $-19.199$ would give 73.04. The gap of 0.054 magnitude is more than six times the uncertainty of $\Delta$. It is not chance.

The cause lies in the steps before the posterior. A magnitude scale is defined only together with the standardisation that made it. That standardisation is the fit of each light curve, with the corrections for its width, its colour and the selection of the survey. The $M$ of SH0ES is the zero point of the Pantheon+ compilation. The SH0ES team measured the Cepheid hosts and their nearby Hubble flow, between $z = 0.023$ and 0.15, with that same standardisation [@riess2022]. DES fits and corrects its light curves with its own analysis, on a different sample [@des2024]. An $M$ carries over only when the calibrators and the far supernovae go through the same analysis. This lab joins two analyses, and that join is its weakest step. To measure $H_0$ properly from DES, the Cepheid hosts would have to go through the analysis of DES. The 1.8 km/s/Mpc between this lab and SH0ES is a systematic difference of that kind, not a statistical one.

The table has other limits too. The uncertainties are statistical only, while DES also publishes a covariance of systematic errors, which Chapter 5 uses. The jerk is fixed at 1. The flat prior on $H_0$ hardly matters: a prior flat in $\ln H_0$ moves the mean by 0.01 (@exr:bay-hubble-prior). Chapter 13 asks what such a set of disagreeing values means, and when they can be combined.

::: check chk:bay-hubble
1. Use @eq:bay-h0 to find $H_0$ for $\Delta = 0.0317$ and $M = -19.253$.
2. The uncertainty of $M$ is halved and nothing else changes. Roughly what is the new uncertainty of $H_0$?
3. Why can the uncertainty of $M$ not explain the gap between this lab and SH0ES?
:::
