// The methods of the simulation bootstrap, the same as those of examples/F6/mcerr: the AR(1) chain, the
// autocorrelation of a chain and its integrated time with the window of Sokal, the error of a mean from
// blocks, and the bootstrap. The Metropolis algorithm is that of examples/F6/mcmc.
package main

import (
	"math"
	"math/rand/v2"
	"sort"
)

// Mean returns the mean of x.
func Mean(x []float64) float64 {
	s := 0.0
	for _, v := range x {
		s += v
	}
	return s / float64(len(x))
}

// SD returns the standard deviation of x, with n - 1 in the denominator.
func SD(x []float64) float64 {
	m, s := Mean(x), 0.0
	for _, v := range x {
		s += (v - m) * (v - m)
	}
	return math.Sqrt(s / float64(len(x)-1))
}

// Median returns the median of x; x is not changed.
func Median(x []float64) float64 {
	y := append([]float64(nil), x...)
	sort.Float64s(y)
	n := len(y)
	if n%2 == 1 {
		return y[n/2]
	}
	return (y[n/2-1] + y[n/2]) / 2
}

// Quantile returns the quantile p of x by linear interpolation between the sorted values; x is not changed.
func Quantile(x []float64, p float64) float64 {
	y := append([]float64(nil), x...)
	sort.Float64s(y)
	h := p * float64(len(y)-1)
	i := int(h)
	if i >= len(y)-1 {
		return y[len(y)-1]
	}
	return y[i] + (h-float64(i))*(y[i+1]-y[i])
}

// AR1 returns n steps of the chain x_t = phi x_(t-1) + sqrt(1 - phi^2) z_t, with each z_t from N(0, 1). The
// first point is drawn from N(0, 1), so every point has the mean 0 and the variance 1, and two points k steps
// apart have the correlation phi^k.
func AR1(n int, phi float64, rng *rand.Rand) []float64 {
	x := make([]float64, n)
	c := math.Sqrt(1 - phi*phi)
	v := rng.NormFloat64()
	for t := range x {
		if t > 0 {
			v = phi*v + c*rng.NormFloat64()
		}
		x[t] = v
	}
	return x
}

// TauAR1 returns the exact integrated time of the AR(1) chain, 1/2 + phi + phi^2 + ... = (1 + phi)/(2(1 - phi)).
func TauAR1(phi float64) float64 { return (1 + phi) / (2 * (1 - phi)) }

// Autocorr returns the autocorrelation rho(k) of x for k = 0, 1, ..., kmax. It sums (x_t - m)(x_(t+k) - m)
// over the n - k pairs and divides by n, as Sokal does, then by the same sum for k = 0. Dividing by n, not by
// n - k, keeps the far lags, where few pairs are left, from adding noise.
func Autocorr(x []float64, kmax int) []float64 {
	d := centre(x)
	rho := make([]float64, kmax+1)
	for k := range rho {
		rho[k] = lagged(d, k) / lagged(d, 0)
	}
	return rho
}

// centre returns x less its mean.
func centre(x []float64) []float64 {
	m, d := Mean(x), make([]float64, len(x))
	for t, v := range x {
		d[t] = v - m
	}
	return d
}

// lagged returns the sum of d_t d_(t+k) over the n - k pairs, divided by n.
func lagged(d []float64, k int) float64 {
	s := 0.0
	for t := 0; t+k < len(d); t++ {
		s += d[t] * d[t+k]
	}
	return s / float64(len(d))
}

// TauInt returns the integrated autocorrelation time tau = 1/2 + rho(1) + ... + rho(W) of x, and the window W:
// the smallest W with W >= c tau(W), the automatic window of Sokal. A window much shorter than tau misses
// correlation; a window much longer adds the noise of the far lags. Sokal finds c near 4 enough for an
// exponential rho, and advises at least 6, up to 10, for a slower tail. The chapter takes c = 5.
func TauInt(x []float64, c float64) (tau float64, w int) {
	d := centre(x)
	c0 := lagged(d, 0)
	tau = 0.5
	for w = 1; w < len(d)/4; w++ {
		tau += lagged(d, w) / c0
		if float64(w) >= c*tau {
			break
		}
	}
	return tau, w
}

// ErrMean returns the error of the mean of a chain x with the integrated time tau: sqrt(2 tau / n) times its
// standard deviation. The chain counts as n/(2 tau) independent draws, its effective sample size.
func ErrMean(x []float64, tau float64) float64 {
	return SD(x) * math.Sqrt(2*tau/float64(len(x)))
}

// Blocks returns the error of the mean of x from blocks of b steps: the standard deviation of the means of the
// n/b blocks over the square root of n/b. Steps left over at the end are dropped. For b = 1 it is the error of
// independent draws, SD(x)/sqrt(n).
func Blocks(x []float64, b int) float64 {
	nb := len(x) / b
	means := make([]float64, nb)
	for j := range means {
		means[j] = Mean(x[j*b : (j+1)*b])
	}
	return SD(means) / math.Sqrt(float64(nb))
}

// BlockAR1 returns b times the variance of the mean of b steps of the AR(1) chain, in units of the variance of
// one step: 1 + 2 sum_(k=1)^(b-1) (1 - k/b) phi^k = 2 tau - 2 phi (1 - phi^b)/(b (1 - phi)^2). The error from
// blocks of b steps is the naive error times its square root, and it climbs to sqrt(2 tau) as b grows.
func BlockAR1(phi float64, b int) float64 {
	return 2*TauAR1(phi) - 2*phi*(1-math.Pow(phi, float64(b)))/(float64(b)*(1-phi)*(1-phi))
}

// Bootstrap returns nb bootstrap values of the statistic stat of the data x. Each value comes from a sample of
// len(x) points drawn from x with replacement, so a point can appear twice or not at all.
func Bootstrap(x []float64, stat func([]float64) float64, nb int, rng *rand.Rand) []float64 {
	vals := make([]float64, nb)
	y := make([]float64, len(x))
	for b := range vals {
		for i := range y {
			y[i] = x[rng.IntN(len(x))]
		}
		vals[b] = stat(y)
	}
	return vals
}

// BootPairs is Bootstrap for a statistic of two samples x and y that are measured apart: each bootstrap value
// resamples x and y, each from itself, and computes stat of the two.
func BootPairs(x, y []float64, stat func(x, y []float64) float64, nb int, rng *rand.Rand) []float64 {
	vals := make([]float64, nb)
	bx, by := make([]float64, len(x)), make([]float64, len(y))
	for b := range vals {
		for i := range bx {
			bx[i] = x[rng.IntN(len(x))]
		}
		for i := range by {
			by[i] = y[rng.IntN(len(y))]
		}
		vals[b] = stat(bx, by)
	}
	return vals
}

// Long and Short are 15 periods each, in seconds, of a pendulum 1.00 m long and one 0.25 m long, timed one swing
// at a time with a stopwatch. They are simulated readings: drawn once from normal densities with the means 2.006 s
// and 1.003 s of the two lengths and the width 0.04 s of a hand on a stopwatch, and rounded to 0.01 s.
var (
	Long  = []float64{2.00, 2.09, 1.92, 2.10, 2.03, 1.95, 2.06, 1.98, 2.08, 1.99, 2.03, 2.07, 2.06, 2.00, 2.00}
	Short = []float64{1.02, 1.01, 0.92, 0.94, 1.00, 0.98, 1.02, 0.98, 0.98, 1.05, 1.07, 1.01, 0.99, 1.03, 0.95}
)

// Ratio returns the ratio of the means of x and y.
func Ratio(x, y []float64) float64 { return Mean(x) / Mean(y) }

// PropRatio returns the error of Ratio(x, y) by the propagation of F2: the relative errors of the two means,
// SD/sqrt(n) over the mean, added in quadrature.
func PropRatio(x, y []float64) float64 {
	ex := SD(x) / math.Sqrt(float64(len(x))) / Mean(x)
	ey := SD(y) / math.Sqrt(float64(len(y))) / Mean(y)
	return Ratio(x, y) * math.Hypot(ex, ey)
}

// Metropolis runs n steps of the Metropolis algorithm on logPost from x0, with a Gaussian step of width step: the
// sampler of examples/F6/mcmc in one dimension, with the same use of the random numbers. It returns the chain and
// the number of proposals accepted.
func Metropolis(logPost func(float64) float64, x0, step float64, n int, rng *rand.Rand) ([]float64, int) {
	x, lp := x0, logPost(x0)
	chain := make([]float64, n)
	acc := 0
	for t := range chain {
		y := x + step*rng.NormFloat64()
		ly := logPost(y)
		if math.Log(rng.Float64()) < ly-lp {
			x, lp = y, ly
			acc++
		}
		chain[t] = x
	}
	return chain, acc
}

// LogPoisson returns the log of the Poisson probability of k counts with the mean mu, and -Inf for mu <= 0.
func LogPoisson(k int, mu float64) float64 {
	if mu <= 0 {
		return math.Inf(-1)
	}
	lg, _ := math.Lgamma(float64(k) + 1)
	return float64(k)*math.Log(mu) - mu - lg
}
