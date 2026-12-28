---
title: Posteriors on a grid
---

The posteriors so far had a formula. Most posteriors do not. A grid computes any posterior of one or two parameters. Evaluate the prior times the likelihood at many points, and scale the values so that they add up to 1.

## One parameter

Divide the range of $\theta$ into $n$ equal cells of width $h$, with the midpoints $\theta_i$. On the grid the integral of the evidence becomes a sum, and @eq:bay-theorem becomes
$$ p_i = \frac{L(\theta_i)\, p(\theta_i)}{\sum_{j=1}^{n} L(\theta_j)\, p(\theta_j)\, h} . $$ {#eq:bay-grid}
The function `Posterior` computes it. It takes the logarithm of the prior times the likelihood, up to a constant, as a Go function:

```go file=examples/F6/posterior/posterior.go region=grid1
// Grid holds a posterior density on the midpoints X of n equal cells of width DX.
type Grid struct {
    X, P []float64
    DX   float64
}

// Posterior evaluates logPost, the log of likelihood times prior up to a constant,
// at the midpoints of n cells from lo to hi, and normalises it so that the sum
// of P times DX is 1. The sum is the evidence of Bayes' theorem, on the grid.
func Posterior(logPost func(float64) float64, lo, hi float64, n int) Grid {
    g := Grid{X: make([]float64, n), P: make([]float64, n), DX: (hi - lo) / float64(n)}
    top := math.Inf(-1)
    for i := range g.X {
        g.X[i] = lo + (float64(i)+0.5)*g.DX
        g.P[i] = logPost(g.X[i])
        top = math.Max(top, g.P[i])
    }
    sum := 0.0
    for i := range g.P {
        g.P[i] = math.Exp(g.P[i] - top) // subtract the top: no overflow
        sum += g.P[i] * g.DX
    }
    for i := range g.P {
        g.P[i] /= sum
    }
    return g
}
```

The program works with logarithms because the likelihood of many readings is tiny. For all 1829 supernovae of DES-SN5YR, $\ln L$ is $-871$ at the best point found below. A double-precision number below about $e^{-745}$ is zero, so $L$ itself would be zero in every cell. Subtracting the largest logarithm first makes the top cell 1, and the shape survives. The mean, the standard deviation and the quantiles of the posterior are then sums over the cells. The method `Quantile` assumes that the probability grows linearly across each cell.

The three priors of @sec:bay-priors and the Poisson posterior take a few lines. `PoissonPost` adds the logarithm of the prior to the logarithm of the likelihood from the package of Chapter 2:

```go file=examples/F6/posterior/posterior.go region=priors
// The log of three priors of a Poisson mean, each up to a constant.
func FlatPrior(mu float64) float64     { return 0 }                   // flat in mu
func JeffreysPrior(mu float64) float64 { return -0.5 * math.Log(mu) } // flat in the square root of mu
func LogPrior(mu float64) float64      { return -math.Log(mu) }       // flat in ln mu

// PoissonPost returns the log of the posterior of a Poisson mean, up to a constant, for k counts and
// the log prior logPrior: the likelihood of Chapter 2 times the prior.
func PoissonPost(k int, logPrior func(float64) float64) func(float64) float64 {
    return func(mu float64) float64 { return likelihood.LogPoisson(k, mu) + logPrior(mu) }
}
```

The tests check the grid against the formulas. For 12 counts and a flat prior, 4000 cells from 0 to 40 give the mean 13 and the standard deviation $\sqrt{13}$ to within $10^{-4}$. For 3 and 300 counts, 8000 cells give the means of the table of @sec:bay-priors to within $10^{-3}$. A smooth posterior needs few cells: 20 cells from 0 to 40 already give the mean 13 to within $10^{-5}$ (@exr:bay-cells).

## Two parameters: the supernovae

Beyond $z = 0.1$ the law of Hubble needs a correction, and the supernovae measure it. Expand the luminosity distance in powers of $z$:
$$ d_L = \frac{cz}{H_0} \left[ 1 + \frac{1 - q_0}{2}\, z - \frac{1 - q_0 - 3q_0^2 + j_0}{6}\, z^2 \right] . $$ {#eq:bay-dl}
Here $q_0$ is the deceleration of the expansion today; a negative $q_0$ means that the expansion speeds up. The next term holds the jerk $j_0$, which the program fixes at 1, its value in the standard model of cosmology. The test `TestMu70` compares the series with the exact distance of that model. Out to $z = 0.5$ it is within 0.007 of a magnitude, or 0.3 percent in distance. So the grid uses the 955 supernovae below $z = 0.5$: 761 from DES and the 194 nearby ones.

DES prints for each supernova the distance modulus $y_i = m_i - M_{70}$, where $m_i$ is its corrected peak magnitude. The release says that these moduli assume $H_0 = 70$, and the difference of two columns of its file gives $M_{70} = -19.3232$. Write @eq:bay-modulus with @eq:bay-dl and split off $H_0$:
$$ y_i = 5 \log_{10} d_L(z_i;\, 70,\, q_0) + 25 + \Delta , \qquad \Delta = M - M_{70} - 5 \log_{10} \frac{H_0}{70} . $$ {#eq:bay-offset}
Here $d_L(z;\, 70,\, q_0)$ is @eq:bay-dl with $H_0 = 70$, in megaparsecs. The offset $\Delta$ holds $M$ and $H_0$ together, and the supernovae fix only $\Delta$, as the chapter's opening found.

Each $y_i$ has the uncertainty $u_i$ that DES prints. It holds the measurement error, the scatter of supernovae about the standard candle, and the chance that the object is not of type Ia. Take each $y_i$ as Gaussian about the model, with a flat prior in $\Delta$ and in $q_0$. Then the log of the posterior is $-\chi^2/2$, as in @eq:lik-chi2:

```go file=examples/F6/posterior/posterior.go region=model
// C is the speed of light in km/s. M70 is the absolute magnitude that DES-SN5YR subtracts
// from each corrected peak magnitude: mB_corr - MU in its metadata file, the same for every
// supernova. The release says that its moduli assume H0 = 70 km/s/Mpc.
const (
    C   = 299792.458
    M70 = -19.3232
)

// Mu70 returns the distance modulus at the redshift z for H0 = 70 km/s/Mpc, from the
// expansion of the luminosity distance to z^3 with the deceleration q0 and the jerk 1.
func Mu70(z, q0 float64) float64 {
    dl := C * z / 70 * (1 + (1-q0)*z/2 - (1-q0-3*q0*q0+1)*z*z/6) // Mpc
    return 5*math.Log10(dl) + 25
}

// LogLikeSN returns ln L(delta, q0) up to a constant: each modulus is Gaussian about
// Mu70(z, q0) + delta with its own uncertainty.
func LogLikeSN(sn []SN) func(delta, q0 float64) float64 {
    return func(delta, q0 float64) float64 {
        s := 0.0
        for _, p := range sn {
            r := (p.Mu - Mu70(p.Z, q0) - delta) / p.U
            s += r * r
        }
        return -s / 2
    }
}
```

`Posterior2` does for two parameters what `Posterior` does for one, with a cell for each pair of values:

```go file=examples/F6/posterior/posterior.go region=grid2
// Grid2 holds a posterior density on a grid of nx by ny cells: P[i][j] at X[i], Y[j].
type Grid2 struct {
    X, Y   []float64
    P      [][]float64
    DX, DY float64
}

// Posterior2 is Posterior for two parameters.
func Posterior2(logPost func(x, y float64) float64, xlo, xhi float64, nx int,
    ylo, yhi float64, ny int) Grid2 {
    g := Grid2{DX: (xhi - xlo) / float64(nx), DY: (yhi - ylo) / float64(ny)}
    for i := 0; i < nx; i++ {
        g.X = append(g.X, xlo+(float64(i)+0.5)*g.DX)
    }
    for j := 0; j < ny; j++ {
        g.Y = append(g.Y, ylo+(float64(j)+0.5)*g.DY)
    }
    top, sum := math.Inf(-1), 0.0
    g.P = make([][]float64, nx)
    for i, x := range g.X {
        g.P[i] = make([]float64, ny)
        for j, y := range g.Y {
            g.P[i][j] = logPost(x, y)
            top = math.Max(top, g.P[i][j])
        }
    }
    for i := range g.P {
        for j := range g.P[i] {
            g.P[i][j] = math.Exp(g.P[i][j] - top)
            sum += g.P[i][j] * g.DX * g.DY
        }
    }
    for i := range g.P {
        for j := range g.P[i] {
            g.P[i][j] /= sum
        }
    }
    return g
}
```

The test `TestSimulated` first replaces each modulus by a simulated one, with $\Delta = 0.03$ and $q_0 = -0.45$. Each simulated supernova keeps the redshift and the uncertainty of the real one. The grid finds both within three standard deviations. Then `TestDES` runs on the real moduli:

| Quantity | Value |
| --- | --- |
| Supernovae below $z = 0.5$ | 955 |
| Grid | 128 by 120 cells, $0 < \Delta < 0.064$, $-0.6 < q_0 < -0.3$ |
| $\Delta$, mean and standard deviation | $0.0317 \pm 0.0082$ |
| $q_0$, mean and standard deviation | $-0.449 \pm 0.027$ |
| Correlation of $\Delta$ and $q_0$ | 0.835 |
| $\chi^2$ at the mode | 854.3 for 953 degrees of freedom |

@fig:bay-grid2 shows the posterior. The deceleration lies more than 16 standard deviations below zero: the expansion speeds up. That was the discovery of 1998 from the supernovae [@riess1998; @perlmutter1999]. Here it holds with the statistical uncertainties only, and with the jerk fixed. The value of $\chi^2$ is 0.90 times its number of degrees of freedom. That is low by about two of its standard deviations, $\sqrt{2/953} = 0.046$, so the printed $u_i$ are, if anything, a little generous.

::: figure fig:bay-grid2 {fig=f6-04-grid2 width=1}
The posterior of the offset $\Delta$ of the moduli and the deceleration $q_0$, from the 955 supernovae of DES-SN5YR below $z = 0.5$, on a grid of 128 by 120 cells with flat priors. The two closed curves enclose 68 percent (inner) and 95 percent (outer) of the posterior; the dot is the mode. The curves above and to the right are the posteriors of $\Delta$ and of $q_0$ by themselves, the sums of the grid over the other parameter: $\Delta = 0.032 \pm 0.008$ and $q_0 = -0.449 \pm 0.027$.
:::

The two parameters are correlated by 0.835, and the ovals lean. A larger $\Delta$ lifts every modulus by the same amount. A larger $q_0$ lowers the distant moduli and leaves the near ones almost where they were. The distant supernovae fix the sum of the two effects, so a larger $\Delta$ goes with a larger $q_0$.

The nearby supernovae hardly see $q_0$. A change of $q_0$ by 1 moves the modulus at $z = 0.1$ by 0.11 magnitude, about the scatter of one supernova. With only the 197 supernovae below $z = 0.1$, the posterior of $q_0$ still reaches the edges of a grid from $-1.5$ to $0.5$. `TestDES` checks that. Near supernovae measure $\Delta$, and far ones measure $q_0$.

## The cost in many dimensions

The grid of @fig:bay-grid2 has $128 \times 120 = 15\,360$ cells. Each needs a sum of 955 terms, about 15 million terms in all, and the test takes less than two seconds. With 100 cells along each axis, $d$ parameters need $100^d$ cells. That is $10^4$ for two parameters, and $10^{12}$ for the six of the standard model of cosmology. For 20 parameters it is $10^{40}$, more than any computer will ever evaluate.

Most of those cells are wasted. In the grid of @fig:bay-grid2 the emptiest cell holds $10^{-62}$ times the density of the fullest. In more dimensions the share of cells that hold any probability shrinks further. Chapter 5 does not fill a grid. It walks through the parameters with a Markov chain that visits each region as often as its posterior asks.

## Where it fails

@fig:bay-grid1 shows a grid that fails on one parameter. The posterior of Jeffreys for 0 counts, $\mu^{-1/2} e^{-\mu}/\sqrt{\pi}$, is infinite at $\mu = 0$. The first of 20 cells, from 0 to 0.2, holds 0.47 of the probability under the curve. Its value at the midpoint, times the width, gives only 0.32. The normalisation spreads what is missing over all the cells, and every bar stands 19 percent too high. On a grid from 0 to 20 the 95 percent point creeps down slowly: 2.07 for 100 cells, 1.96 for 1000, 1.93 for 10 000. The exact value is 1.9207.

::: figure fig:bay-grid1 {fig=f6-04-grid1 width=1}
A grid against an infinite density: the posterior of Jeffreys for 0 counts. (a) The density $\mu^{-1/2} e^{-\mu}/\sqrt{\pi}$ (curve) and its grid of 20 cells of width 0.2 (bars), scaled to add up to 1. The first cell misses much of the area near $\mu = 0$, so every bar stands 19 percent above the curve. (b) The 95 percent point against the number of cells on $[0, 20]$. On a grid in $\mu$ (dots) it falls slowly toward the exact 1.9207 (dashed line); on a grid in $s = \sqrt{\mu}$ (crosses) it is right from 100 cells on.
:::

The cure is a change of variable. In $s = \sqrt{\mu}$, @eq:prb-density-change gives the density $2e^{-s^2}/\sqrt{\pi}$, smooth and finite everywhere. A grid of 100 cells in $s$ finds the 95 percent point to within 0.001. A grid also fails when its range cuts off part of the posterior. The method `Edge` returns the largest density on the border of the grid as a fraction of the top. For the grid of @fig:bay-grid2 it is below $10^{-3}$, and the test checks it.

::: check chk:bay-grid
1. A grid has 50 cells from 0 to 10. The values of $L(\theta)\,p(\theta)$ at the midpoints, with a normalised prior, add up to 4.0. What is the evidence on this grid?
2. A posterior of five parameters is computed on 100 cells along each axis, at one microsecond per cell. How long does it take?
3. Why does `Posterior` subtract the largest logarithm before it takes the exponential?
:::
