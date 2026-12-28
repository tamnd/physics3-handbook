// Package higgs4l fits a peak to masses of four leptons event by event, without bins (F6 Chapter 2, part 2). It
// fits a Gaussian peak of fixed width on a flat background, finds the interval where ln L has fallen by 1/2, draws
// simulated experiments to test the fit, and fits the Z peak with the resolution of the detector in the model.
// Masses are in GeV.
package higgs4l

import (
	"math"
	"math/rand/v2"

	"github.com/tamnd/physics3-handbook/examples/F6/likelihood"
)

// region model
// Model is a Gaussian peak of the fixed width Sigma on a flat background,
// for masses from Lo to Hi.
type Model struct{ Lo, Hi, Sigma float64 }

// Density returns the density of a mass m when the peak sits at M and
// holds the fraction s of the events.
func (p Model) Density(m, M, s float64) float64 {
	return s*p.Peak(M)(m) + (1-s)/(p.Hi-p.Lo)
}

// Peak returns the density of the peak at M: a Gaussian cut at Lo and Hi
// and divided by its area between them, so that its area is 1.
func (p Model) Peak(M float64) func(m float64) float64 {
	r := p.Sigma * math.Sqrt2
	area := (math.Erf((p.Hi-M)/r) - math.Erf((p.Lo-M)/r)) / 2
	c := 1 / (p.Sigma * math.Sqrt(2*math.Pi) * area)
	return func(m float64) float64 {
		z := (m - M) / p.Sigma
		return c * math.Exp(-z*z/2)
	}
}

// LogL returns ln L(M, s) for the masses m.
func (p Model) LogL(m []float64, M, s float64) float64 {
	l := 0.0
	for _, x := range m {
		l += math.Log(p.Density(x, M, s))
	}
	return l
}

// endregion

// region best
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

// endregion

// region max
// Max returns the x from lo to hi where l is largest, and l there. It
// looks at a grid of the given step, then narrows the best cell of the
// grid by golden sections until it is narrower than 1e-9.
func Max(l func(float64) float64, lo, hi, step float64) (x, lx float64) {
	x, lx = lo, l(lo)
	for y := lo + step; y <= hi; y += step {
		if ly := l(y); ly > lx {
			x, lx = y, ly
		}
	}
	a, b := math.Max(lo, x-step), math.Min(hi, x+step)
	const g = 0.6180339887498949
	c, d := b-g*(b-a), a+g*(b-a)
	lc, ld := l(c), l(d)
	for b-a > 1e-9 {
		if lc > ld {
			b, d, ld = d, c, lc
			c = b - g*(b-a)
			lc = l(c)
		} else {
			a, c, lc = c, d, ld
			d = a + g*(b-a)
			ld = l(d)
		}
	}
	if y := (a + b) / 2; l(y) > lx {
		x, lx = y, l(y)
	}
	return x, lx
}

// endregion

// region fit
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

// endregion

// region binned
// Binned returns ln L(M, s) for the counts k of bins of width w from Lo.
// Each count is Poisson, and its mean is the number of events times the
// area of the density over the bin.
func (p Model) Binned(k []int, w, M, s float64) float64 {
	n := 0
	for _, kj := range k {
		n += kj
	}
	r := p.Sigma * math.Sqrt2
	cdf := func(x float64) float64 { return math.Erf((x-M)/r) / 2 }
	area := cdf(p.Hi) - cdf(p.Lo)
	l := 0.0
	for j, kj := range k {
		a := p.Lo + float64(j)*w
		b := math.Min(a+w, p.Hi)
		nu := float64(n) * (s*(cdf(b)-cdf(a))/area + (1-s)*(b-a)/(p.Hi-p.Lo))
		l += likelihood.LogPoisson(kj, nu)
	}
	return l
}

// BinnedFit returns the M that makes Binned largest for the counts k,
// taking the best s at each M.
func (p Model) BinnedFit(k []int, w float64) float64 {
	curve := func(M float64) float64 {
		_, l := Max(func(s float64) float64 { return p.Binned(k, w, M, s) }, 0, 1, 0.05)
		return l
	}
	M, _ := Max(curve, p.Lo, p.Hi, 0.25)
	return M
}

// endregion

// region draw
// Draw draws n masses from the model with the peak at M and the fraction
// s. A mass of the peak that falls outside Lo to Hi is drawn again.
func (p Model) Draw(n int, M, s float64, r *rand.Rand) []float64 {
	m := make([]float64, n)
	for i := range m {
		if r.Float64() >= s {
			m[i] = p.Lo + (p.Hi-p.Lo)*r.Float64()
			continue
		}
		x := M + p.Sigma*r.NormFloat64()
		for x < p.Lo || x >= p.Hi {
			x = M + p.Sigma*r.NormFloat64()
		}
		m[i] = x
	}
	return m
}

// endregion

// region pull
// Pull fits the masses m and returns the distance of the fitted M from the
// true value, in units of the side of the interval that faces the truth,
// and whether the interval holds the truth.
func (p Model) Pull(m []float64, truth float64) (pull float64, covered bool) {
	M, _, lo, hi := p.Fit(m)
	if M < truth {
		return (M - truth) / (hi - M), hi >= truth
	}
	return (M - truth) / (M - lo), lo <= truth
}

// endregion

// region voigt
// Voigt is a Breit-Wigner line of full width Gamma smeared by a Gaussian
// of standard deviation Sigma, for masses from Lo to Hi.
type Voigt struct{ Lo, Hi, Gamma, Sigma float64 }

// smear returns the mean of f(y) when y is Gaussian with the standard
// deviation Sigma, by Simpson's rule over 6 Sigma on each side.
func (v Voigt) smear(f func(float64) float64) float64 {
	if v.Sigma == 0 {
		return f(0)
	}
	const n = 240
	h := 12 * v.Sigma / n
	s := 0.0
	for i := 0; i <= n; i++ {
		y := -6*v.Sigma + float64(i)*h
		w := 2.0
		if i == 0 || i == n {
			w = 1
		} else if i%2 == 1 {
			w = 4
		}
		s += w * math.Exp(-y*y/(2*v.Sigma*v.Sigma)) * f(y)
	}
	return s * h / 3 / (v.Sigma * math.Sqrt(2*math.Pi))
}

// line returns the smeared line at m when it is centred at M, and area
// returns its area from Lo to Hi.
func (v Voigt) line(m, M float64) float64 {
	return v.smear(func(y float64) float64 {
		d := m - M - y
		return v.Gamma / (2 * math.Pi) / (d*d + v.Gamma*v.Gamma/4)
	})
}

func (v Voigt) area(M float64) float64 {
	cdf := func(x float64) float64 { return math.Atan(2*x/v.Gamma) / math.Pi }
	return v.smear(func(y float64) float64 { return cdf(v.Hi-M-y) - cdf(v.Lo-M-y) })
}

// Density returns the density of a mass m when the line is centred at M,
// with the area 1 from Lo to Hi.
func (v Voigt) Density(m, M float64) float64 {
	return v.line(m, M) / v.area(M)
}

// LogL returns ln L(M) for the masses m.
func (v Voigt) LogL(m []float64, M float64) float64 {
	l := -float64(len(m)) * math.Log(v.area(M))
	for _, x := range m {
		l += math.Log(v.line(x, M))
	}
	return l
}

// endregion
