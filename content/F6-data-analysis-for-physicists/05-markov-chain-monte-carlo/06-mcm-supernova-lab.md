---
title: "Lab: the Hubble constant and the density of matter"
---

Chapter 4 fitted the supernovae of DES-SN5YR with an expansion of the distance in powers of $z$, and with only the uncertainty of each supernova. It noted that DES also publishes a covariance of the systematic errors, 1829 rows by 1829. This lab uses that covariance and the exact distance of a flat universe with matter and a cosmological constant. It asks for three parameters at once: the density of matter $\Omega_m$, the Hubble constant $H_0$ and the absolute magnitude $M$. A grid of 100 cells per axis would need $10^6$ evaluations of the posterior. The ensemble of @sec:mcm-ensemble needs far fewer.

::: lab lab:mcm-supernovae (The Hubble constant and the density of matter from DES-SN5YR) {kind=data data=des-sn5yr}
*Goal.* Sample the posterior of $\Omega_m$, $H_0$ and $M$ from the Hubble diagram of DES-SN5YR with its systematic uncertainties. Show that the chains have converged. Report the means, the standard deviations and the correlation of $\Omega_m$ and $H_0$. Compare them with a fit that ignores the systematic errors, with the result of DES and with Planck.

*Kit.* A computer with Go. The package `examples/F6/mcmc` and three files of the extract `data/F6/des-sn5yr/extract`: the diagram `hd.csv`, its 20 nodes `nodes.csv` and their covariance `nodes-cov.csv`. The file `CITATION.md` next to them gives their source and licence.

*Steps.*

1. Read the nodes and their covariance with `ReadNodes`.
2. Write the posterior of $(\Omega_m, H_0, M)$ by @eq:mcm-lcdm and @eq:mcm-lab-post below. Take flat priors on $\Omega_m$ from 0 to 1 and on $H_0$ from 50 to 100 km/s/Mpc. Take a Gaussian prior on $M$ with the mean $-19.253$ and the standard deviation 0.027, from the Cepheids of SH0ES [@riess2022].
3. Run four ensembles of 32 walkers with the stretch move, each from its own start. The starts run from 0.2 to 0.5 in $\Omega_m$ and from 66 to 75 in $H_0$. Give each 2000 sweeps and drop the first 500.
4. Compute $\hat R$ of @eq:mcm-rhat for each parameter across the four ensembles, and check that it lies below 1.01.
5. Report the means, the standard deviations, the correlation of $\Omega_m$ and $H_0$, and the $\chi^2$ of the nodes at the mean.
6. Repeat with all 1829 supernovae and only the uncertainty of each, with `ReadHD` and `DiagPost`.
:::

In a flat universe of matter and a cosmological constant, the rate of expansion at redshift $z$ is $H_0 E(z)$, and the distance modulus is
$$ \mu(z) = 5 \log_{10} \frac{d_L}{\qty{1}{Mpc}} + 25 , \qquad d_L = (1 + z) \frac{c}{H_0} \int_0^z \frac{\mathrm{d}z'}{E(z')} , \qquad E(z) = \sqrt{\Omega_m (1 + z)^3 + 1 - \Omega_m} . $$ {#eq:mcm-lcdm}
For small $z$ it agrees with the expansion of @eq:bay-dl, with $q_0 = \tfrac32 \Omega_m - 1$. At $z = 1.12$, the farthest node, the expansion fails, and the integral must be done. `MuFlat` does it by Simpson's rule, with 8 slices between each redshift and the one before:

```go file=examples/F6/mcmc/lab.go region=flat
// MuFlat returns the distance moduli at the rising redshifts z in a flat universe of matter and a
// cosmological constant, with the matter density om and H0 = 70 km/s/Mpc: mu = 5 log10(D_L/10 pc), with
// D_L = (1+z) (c/H0) int_0^z dz'/E(z') and E(z) = sqrt(om (1+z)^3 + 1 - om). The integral runs by
// Simpson's rule on 8 slices between each redshift and the one before.
func MuFlat(z []float64, om float64) []float64 {
    e := func(x float64) float64 { return 1 / math.Sqrt(om*(1+x)*(1+x)*(1+x)+1-om) }
    mu := make([]float64, len(z))
    dc, prev := 0.0, 0.0
    for k, zk := range z {
        h := (zk - prev) / 8
        s := e(prev) + e(zk)
        for i := 1; i < 8; i++ {
            s += float64(2+2*(i%2)) * e(prev+float64(i)*h)
        }
        dc += s * h / 3
        prev = zk
        mu[k] = 5*math.Log10((1+zk)*posterior.C/70*dc) + 25
    }
    return mu
}
```

## The covariance and the nodes

DES gives the moduli for one absolute magnitude, $M_{70} = -19.3232$, that makes $H_0 = 70$ (@sec:bay-hubble-lab). A supernova whose true magnitude is $M$ has the modulus $\mu_i + M_{70} - M$. The model gives the modulus for $H_0 = 70$, minus $5 \log_{10}(H_0/70)$. So the residual of supernova $i$ is
$$ r_i = \mu_i - \mu(z_i)\big|_{H_0 = 70} - \left[ M - M_{70} - 5 \log_{10} \frac{H_0}{70} \right] , \qquad \ln p = -\frac12 \sum_{i,j} r_i \left(C^{-1}\right)_{ij} r_j - \frac12 \left( \frac{M + 19.253}{0.027} \right)^2 , $$ {#eq:mcm-lab-post}
where $C$ is the covariance of the moduli. The supernovae fix only the bracket, a mixture of $M$ and $H_0$. The prior on $M$ then fixes $H_0$.

With all 1829 supernovae, each evaluation of the sum would take $1829^2 = 3.3 \times 10^6$ products. Betoule and colleagues showed how to compress a Hubble diagram with its covariance [@betoule2014]. The script that made the extract fits the 1829 moduli, with their full covariance, by a curve that is linear in $\ln z$ between 20 nodes. The nodes are evenly spaced in $\ln z$ from 0.025 to 1.121. Before the fit, the script moves each modulus by $-5 \log_{10}[(1 + z_\text{hel})/(1 + z)]$, where $z_\text{hel}$ is the redshift seen from the Sun. Then one redshift serves both factors of @eq:mcm-lcdm. The fitted moduli at the nodes and their covariance carry nearly all the information of the diagram for any smooth model. Their standard deviations run from 0.012 to 0.106. The sum over the nodes takes 400 products. The script checks the compression: flat $\Lambda$CDM gives $\Omega_m = 0.3526 \pm 0.0169$ from the full matrix and $0.3528 \pm 0.0169$ from the nodes. `LabPost` is @eq:mcm-lab-post on the nodes:

```go file=examples/F6/mcmc/lab.go region=labpost
// LabPost is the posterior of the matter density, H0 and the absolute magnitude M of a type Ia supernova:
// x = (om, H0, M). The moduli of the data were made with M = M70, which gives H0 = 70; a supernova with the
// true magnitude M has the modulus mu + M70 - M, which must equal MuFlat(z, om) - 5 log10(H0/70). The
// residuals are weighted by the inverse of the covariance. The priors are flat in om between 0 and 1 and
// in H0 between 50 and 100, and Gaussian in M, -19.253 +- 0.027, from the Cepheids of SH0ES.
func LabPost(h HubbleData) (LogPost, error) {
    ci, err := nlfit.Inverse(h.Cov)
    if err != nil {
        return nil, err
    }
    n := len(h.Z)
    r := make([]float64, n)
    return func(x []float64) float64 {
        om, h0, m := x[0], x[1], x[2]
        if om <= 0 || om >= 1 || h0 <= 50 || h0 >= 100 {
            return math.Inf(-1)
        }
        mf := MuFlat(h.Z, om)
        shift := m - posterior.M70 - 5*math.Log10(h0/70)
        for k := range r {
            r[k] = h.Mu[k] - mf[k] - shift
        }
        chi2 := 0.0
        for i := range r {
            s := 0.0
            for j := range r {
                s += ci[i][j] * r[j]
            }
            chi2 += r[i] * s
        }
        pm := (m - posterior.MSH0ES) / posterior.USH0ES
        return -(chi2 + pm*pm) / 2
    }, nil
}
```

## What you should find

The test `TestLab` runs the steps. The four ensembles take $4 \times 32 \times 2000 = 256\,000$ evaluations, and keep 192 000 points:

| Quantity | Nodes, full covariance | 1829 supernovae, own uncertainties |
|---|---|---|
| $\Omega_m$ | $0.3529 \pm 0.0168$ | $0.3635 \pm 0.0114$ |
| $H_0$ (km/s/Mpc) | $71.63 \pm 0.96$ | $71.36 \pm 0.93$ |
| $M$ | $-19.2518$ | |
| Correlation of $\Omega_m$ and $H_0$ | $-0.35$ | |
| $\chi^2$ at the mean | 24.86 for 20 nodes | 1688.2 for 1829 |
| $\hat R$, largest of the three | below 1.001 | |

All three values of $\hat R$ lie below 1.001, from starts up to nine standard deviations from the mean. The chains have forgotten their starts, as far as four ensembles can tell (@sec:mcm-convergence). The nodes fix two combinations, $\Omega_m$ and the bracket of @eq:mcm-lab-post, so 18 degrees of freedom remain. A $\chi^2$ of 24.86 or more has the probability 0.13 for 18 degrees of freedom, and the model fits.

::: figure fig:mcm-lab {fig=f6-05-lab width=1}
The density of matter and the Hubble constant from DES-SN5YR. (a) The values of $\Omega_m$ and $H_0$ from one ensemble of 32 walkers, every twentieth sweep after the burn-in: 2400 points. The covariance of the 20 nodes holds the systematic errors. The cross marks Planck, $\Omega_m = 0.315 \pm 0.007$ and $H_0 = 67.4 \pm 0.5$ km/s/Mpc. (b) Four values of $\Omega_m$ with their standard deviations: Planck, the 1829 supernovae with their own uncertainties, this lab, and the result of DES.
:::

The systematic errors widen the posterior of $\Omega_m$ by a factor of 1.47, from 0.0114 to 0.0168, and move its centre from 0.364 to 0.353. The result of DES for flat $\Lambda$CDM from its supernovae with no other data is $\Omega_m = 0.352 \pm 0.017$ [@des2024]. The lab agrees with it to 0.001. Planck gives $\Omega_m = 0.315 \pm 0.007$ from the cosmic microwave background [@planck2020]. The two values lie 2.1 combined standard deviations apart.

The uncertainty of $H_0$ comes mostly from $M$. Its 0.027 magnitude makes 0.89 km/s/Mpc, as in Chapter 4, and the supernovae add the rest in quadrature. The correlation of $-0.35$ follows from the shape of the curve. A larger $\Omega_m$ bends the curve down at large $z$, and a larger bracket lifts it everywhere. The two trade off against each other. With $M$ held by its prior, a larger bracket means a smaller $H_0$. Panel (a) of @fig:mcm-lab shows the tilt.

## Where it fails

The value of $H_0$ inherits every limit of the lab of Chapter 4. The $M$ of SH0ES belongs to another analysis of the light curves. The gap of about 1.4 km/s/Mpc to the 73.04 of SH0ES is a systematic difference of that kind (@sec:bay-hubble-lab).

The compression assumes that the moduli are linear in $\ln z$ between the nodes. The curve through the nodes has $\chi^2 = 1615.5$ on the full diagram, against 1640.1 for flat $\Lambda$CDM. The difference, 24.6, is the $\chi^2$ of the nodes to within 0.3, so the nodes keep what the model needs. A model with features narrower than the spacing of the nodes, a factor of 1.22 in $z$ or less, would need the full diagram.

The model is flat $\Lambda$CDM. Combined with other data, the supernovae of DES prefer a dark energy that changes with time [@des2024]. The 2.1 standard deviations between the lab and Planck may be a sign of that, or of a systematic error not yet in the covariance. The chains cannot tell which. They sample the posterior of the model that they were given, and say nothing about whether the model is right.

::: check chk:mcm-supernovae
1. Use $q_0 = \tfrac32 \Omega_m - 1$ to find the $q_0$ of the lab's $\Omega_m$. Compare it with the $-0.449$ of Chapter 4.
2. The uncertainty of $M$ is 0.027. Show that it gives about 0.89 km/s/Mpc in $H_0 = 71.6$.
3. Why can the nodes not tell $M$ from $H_0$?
:::
