// Package likelihood holds the likelihood functions of F6 Chapter 2: the log-likelihood of a Poisson mean, of a
// lifetime and of the position of a Gaussian peak; Newton's method on the score of a Breit-Wigner peak; three ways
// to fit a constant level to a histogram of few counts; and the interval where the log-likelihood has fallen by
// 1/2, with its coverage for one count. Times are in microseconds and masses in GeV.
package likelihood

import (
	"errors"
	"math"
	"math/rand/v2"
)

// region poisson
// LogPoisson returns ln P(k | mu), the log-likelihood of the mean mu
// when one bin holds k counts.
func LogPoisson(k int, mu float64) float64 {
	if mu <= 0 {
		if k == 0 {
			return 0
		}
		return math.Inf(-1)
	}
	lg, _ := math.Lgamma(float64(k + 1))
	return float64(k)*math.Log(mu) - mu - lg
}

// endregion

// region expo
// LogExp returns ln L(tau) for decay times t, each with the density
// exp(-t/tau)/tau. A sum of logs does not underflow as a product would.
func LogExp(t []float64, tau float64) float64 {
	s := 0.0
	for _, x := range t {
		s += -math.Log(tau) - x/tau
	}
	return s
}

// Lifetime returns the tau that makes LogExp largest: the mean time.
func Lifetime(t []float64) float64 {
	s := 0.0
	for _, x := range t {
		s += x
	}
	return s / float64(len(t))
}

// endregion

// region newton
// Newton finds a zero of the score s, whose derivative is ds, starting
// from x. It stops when a step is below tol times x, and returns the zero
// and the number of steps.
func Newton(s, ds func(float64) float64, x, tol float64) (float64, int, error) {
	for n := 1; n <= 50; n++ {
		d := ds(x)
		if d == 0 || math.IsNaN(d) {
			return x, n, errors.New("likelihood: zero or undefined derivative")
		}
		step := s(x) / d
		x -= step
		if math.Abs(step) < tol*math.Abs(x) {
			return x, n, nil
		}
	}
	return x, 50, errors.New("likelihood: no convergence in 50 steps")
}

// endregion

// region peak
// PeakScore returns the score dlnL/dM and its derivative for masses m
// under a Breit-Wigner peak at M of full width gamma, whose density is
// (gamma/2pi) / ((m-M)^2 + gamma^2/4).
func PeakScore(m []float64, gamma float64) (s, ds func(float64) float64) {
	h2 := gamma * gamma / 4
	s = func(M float64) float64 {
		v := 0.0
		for _, x := range m {
			d := x - M
			v += 2 * d / (d*d + h2)
		}
		return v
	}
	ds = func(M float64) float64 {
		v := 0.0
		for _, x := range m {
			d := x - M
			q := d*d + h2
			v += 2 * (d*d - h2) / (q * q)
		}
		return v
	}
	return s, ds
}

// endregion

// region gauss
// LogGauss returns ln L(M) for masses m, each Gaussian about the peak
// position M with the standard deviation sigma.
func LogGauss(m []float64, M, sigma float64) float64 {
	s := 0.0
	for _, x := range m {
		z := (x - M) / sigma
		s += -0.5*z*z - math.Log(sigma*math.Sqrt(2*math.Pi))
	}
	return s
}

// endregion

// region levels
// Three fits of one mean b to every bin of a histogram. Neyman's
// chi-square weights a bin by 1/k and must leave out the empty bins;
// Pearson's weights it by 1/b; the Poisson likelihood needs no weight.
func LevelNeyman(k []int) float64 { // minimum of sum (k-b)^2/k over k > 0
	n, inv := 0.0, 0.0
	for _, x := range k {
		if x > 0 {
			n++
			inv += 1 / float64(x)
		}
	}
	return n / inv
}

func LevelPearson(k []int) float64 { // minimum of sum (k-b)^2/b
	s := 0.0
	for _, x := range k {
		s += float64(x * x)
	}
	return math.Sqrt(s / float64(len(k)))
}

func LevelPoisson(k []int) float64 { // maximum of sum ln P(k | b)
	s := 0
	for _, x := range k {
		s += x
	}
	return float64(s) / float64(len(k))
}

// endregion

// region draw
// Times draws n decay times of mean tau.
func Times(n int, tau float64, r *rand.Rand) []float64 {
	t := make([]float64, n)
	for i := range t {
		t[i] = tau * r.ExpFloat64()
	}
	return t
}

// endregion

// region interval
// Interval returns the values on each side of top, the maximum of the
// log-likelihood l, where l has fallen by 1/2. It walks out from top in
// steps of step and then halves the last step 50 times. If l has not
// fallen by 1/2 at the limit lo or hi of the parameter, it returns the limit.
func Interval(l func(float64) float64, top, step, lo, hi float64) (a, b float64) {
	cut := l(top) - 0.5
	edge := func(dir, limit float64) float64 {
		in := top
		for in != limit {
			out := in + dir*step
			if (out-limit)*dir > 0 {
				out = limit
			}
			if l(out) < cut {
				for i := 0; i < 50; i++ {
					mid := (in + out) / 2
					if l(mid) >= cut {
						in = mid
					} else {
						out = mid
					}
				}
				return (in + out) / 2
			}
			in = out
		}
		return limit
	}
	return edge(-1, lo), edge(1, hi)
}

// endregion

// region coverage
// Coverage returns the probability that the interval of one Poisson count
// holds the true mean mu. The interval of the count k holds mu when
// ln L(mu) lies within 1/2 of its top, ln L(k), so it need not be found.
func Coverage(mu float64) float64 {
	c := 0.0
	for k := 0; k < int(mu+10*math.Sqrt(mu)+20); k++ {
		if LogPoisson(k, mu) >= LogPoisson(k, float64(k))-0.5 {
			c += math.Exp(LogPoisson(k, mu))
		}
	}
	return c
}

// endregion
