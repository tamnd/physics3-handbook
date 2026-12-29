// Package model is the model of the invmass simulation: the invariant mass of a pair of muons from their energies
// and momenta, histograms of many such masses, and the fit of a peak in a histogram. The command in the folder above
// applies it to the open data of CMS for R1, Chapter 9.
//
// Energies are in GeV, momenta in GeV/c and masses in GeV/c^2; with c = 1 all three are numbers in GeV.
package model

import (
	"errors"
	"math"
	"sort"
)

// Vector is the energy and the momentum of a particle, in GeV.
type Vector struct{ E, Px, Py, Pz float64 }

// Add is the sum of two four-vectors, component by component.
func (a Vector) Add(b Vector) Vector { return Vector{a.E + b.E, a.Px + b.Px, a.Py + b.Py, a.Pz + b.Pz} }

// Square is E^2 - p^2, the square of the invariant mass. Rounding in the data may make it a little negative for a
// light particle.
func (a Vector) Square() float64 { return a.E*a.E - a.Px*a.Px - a.Py*a.Py - a.Pz*a.Pz }

// Mass is the invariant mass of a group: the square root of E^2 - p^2 of its total four-vector, and zero when that
// is negative.
func Mass(v ...Vector) float64 {
	var s Vector
	for _, x := range v {
		s = s.Add(x)
	}
	return math.Sqrt(math.Max(s.Square(), 0))
}

// Median is the middle value of the numbers xs (the mean of the two middle ones for an even count).
func Median(xs []float64) float64 {
	s := append([]float64(nil), xs...)
	sort.Float64s(s)
	n := len(s)
	if n == 0 {
		return math.NaN()
	}
	if n%2 == 1 {
		return s[n/2]
	}
	return 0.5 * (s[n/2-1] + s[n/2])
}

// Hist counts the masses ms in n bins of equal width from lo to hi. It returns the centres of the bins and the
// counts; masses outside [lo, hi) are left out.
func Hist(ms []float64, lo, hi float64, n int) (x, counts []float64) {
	w := (hi - lo) / float64(n)
	x, counts = make([]float64, n), make([]float64, n)
	for i := range x {
		x[i] = lo + (float64(i)+0.5)*w
	}
	for _, m := range ms {
		if m >= lo && m < hi {
			k := int((m - lo) / w)
			if k == n { // rounding at the top edge
				k--
			}
			counts[k]++
		}
	}
	return x, counts
}

// LogHist counts the masses ms in n bins of equal width in log M from lo to hi, as in the spectrum of the chapter.
// It returns the edges (n+1 of them) and the counts.
func LogHist(ms []float64, lo, hi float64, n int) (edges, counts []float64) {
	a, b := math.Log(lo), math.Log(hi)
	edges, counts = make([]float64, n+1), make([]float64, n)
	for i := range edges {
		edges[i] = math.Exp(a + (b-a)*float64(i)/float64(n))
	}
	for _, m := range ms {
		if m >= lo && m < hi {
			k := int((math.Log(m) - a) / (b - a) * float64(n))
			if k >= n {
				k = n - 1
			}
			counts[k]++
		}
	}
	return edges, counts
}

// Window is the mean of the masses strictly between lo and hi, the uncertainty of the mean s/sqrt(N) and the count N.
func Window(ms []float64, lo, hi float64) (mean, err float64, n int) {
	var s, s2 float64
	for _, m := range ms {
		if m > lo && m < hi {
			s, s2, n = s+m, s2+m*m, n+1
		}
	}
	if n < 2 {
		return math.NaN(), math.NaN(), n
	}
	mean = s / float64(n)
	sd := math.Sqrt((s2 - float64(n)*mean*mean) / float64(n-1))
	return mean, sd / math.Sqrt(float64(n)), n
}

// Peak is a Gaussian peak on a straight background, the model of the counts in a bin at the centre x:
// A exp(-(x - Mu)^2/(2 Sigma^2)) + B0 + B1 (x - X0). X0 is fixed, near the middle of the window.
type Peak struct {
	A, Mu, Sigma, B0, B1 float64
	X0                   float64
}

// At is the expected count in the bin with the centre x.
func (p Peak) At(x float64) float64 {
	u := (x - p.Mu) / p.Sigma
	return p.A*math.Exp(-0.5*u*u) + p.B0 + p.B1*(x-p.X0)
}

// grad is the derivative of At with respect to the five parameters A, Mu, Sigma, B0, B1.
func (p Peak) grad(x float64) [5]float64 {
	u := (x - p.Mu) / p.Sigma
	g := math.Exp(-0.5 * u * u)
	return [5]float64{g, p.A * g * u / p.Sigma, p.A * g * u * u / p.Sigma, 1, x - p.X0}
}

func (p Peak) plus(d [5]float64, t float64) Peak {
	return Peak{p.A + t*d[0], p.Mu + t*d[1], p.Sigma + t*d[2], p.B0 + t*d[3], p.B1 + t*d[4], p.X0}
}

// Fit is a fitted peak with the uncertainties of its parameters, the deviance of the fit (the Poisson form of
// chi^2) and its number of degrees of freedom.
type Fit struct {
	Peak
	ErrA, ErrMu, ErrSigma, ErrB0, ErrB1 float64
	Deviance                            float64
	Ndf                                 int
	Steps                               int
}

const floor = 1e-3

// deviance is the Poisson form of chi^2 of the peak p for the counts n, or +Inf when an expected count or the width
// is not positive.
func deviance(p Peak, x, n []float64) float64 {
	if !(p.Sigma > 0) {
		return math.Inf(1)
	}
	d := 0.0
	for i := range x {
		mu := p.At(x[i])
		if !(mu > 0) {
			return math.Inf(1)
		}
		d += 2 * (mu - n[i])
		if n[i] > 0 {
			d += 2 * n[i] * math.Log(n[i]/mu)
		}
	}
	return d
}

// FitPeak fits the peak p0 to the counts n at the bin centres x by the method of maximum likelihood for counts that
// follow the Poisson law. Each step is a weighted least-squares step with the weights 1/mu, mu the expected count of
// the present parameters, halved until the deviance falls; when the steps stop, the parameters solve the equations
// of the maximum likelihood. The uncertainties are the square roots of the diagonal of the inverse of the
// information matrix.
func FitPeak(x, n []float64, p0 Peak) (Fit, error) {
	if len(x) != len(n) || len(x) < 8 {
		return Fit{}, errors.New("need at least 8 bins")
	}
	p := p0
	dev := deviance(p, x, n)
	if math.IsInf(dev, 1) {
		return Fit{}, errors.New("the first guess gives a count that is not positive")
	}
	steps := 0
	for ; steps < 500; steps++ {
		var a [5][5]float64
		var b [5]float64
		for i := range x {
			mu := math.Max(p.At(x[i]), floor)
			g := p.grad(x[i])
			for j := 0; j < 5; j++ {
				b[j] += g[j] * (n[i] - mu) / mu
				for k := 0; k < 5; k++ {
					a[j][k] += g[j] * g[k] / mu
				}
			}
		}
		d, ok := solve(a, b)
		if !ok {
			return Fit{}, errors.New("the fit has a singular matrix")
		}
		// halve the step until the deviance falls
		t, nd := 1.0, math.Inf(1)
		for ; t > 1e-9; t /= 2 {
			if nd = deviance(p.plus(d, t), x, n); nd <= dev {
				break
			}
		}
		if !(nd <= dev) {
			break // no step lowers the deviance: the minimum is reached within rounding
		}
		p = p.plus(d, t)
		small := dev-nd < 1e-12*(1+dev)
		dev = nd
		for j, v := range []float64{p.A, p.Mu, p.Sigma, p.B0, p.B1} {
			if math.Abs(t*d[j]) > 1e-9*(1+math.Abs(v)) {
				small = false
			}
		}
		if small {
			break
		}
	}
	if steps == 500 {
		return Fit{}, errors.New("the fit did not converge")
	}
	var a [5][5]float64
	for i := range x {
		mu := math.Max(p.At(x[i]), floor)
		g := p.grad(x[i])
		for j := 0; j < 5; j++ {
			for k := 0; k < 5; k++ {
				a[j][k] += g[j] * g[k] / mu
			}
		}
	}
	inv, ok := invert(a)
	if !ok {
		return Fit{}, errors.New("the fit has a singular matrix")
	}
	f := Fit{Peak: p, Deviance: dev, Ndf: len(x) - 5, Steps: steps}
	e := [5]*float64{&f.ErrA, &f.ErrMu, &f.ErrSigma, &f.ErrB0, &f.ErrB1}
	for j := range e {
		*e[j] = math.Sqrt(inv[j][j])
	}
	return f, nil
}

// solve solves a d = b by Gaussian elimination with partial pivoting.
func solve(a [5][5]float64, b [5]float64) ([5]float64, bool) {
	var d [5]float64
	for c := 0; c < 5; c++ {
		piv := c
		for r := c + 1; r < 5; r++ {
			if math.Abs(a[r][c]) > math.Abs(a[piv][c]) {
				piv = r
			}
		}
		if a[piv][c] == 0 {
			return d, false
		}
		a[c], a[piv] = a[piv], a[c]
		b[c], b[piv] = b[piv], b[c]
		for r := c + 1; r < 5; r++ {
			f := a[r][c] / a[c][c]
			for k := c; k < 5; k++ {
				a[r][k] -= f * a[c][k]
			}
			b[r] -= f * b[c]
		}
	}
	for r := 4; r >= 0; r-- {
		s := b[r]
		for k := r + 1; k < 5; k++ {
			s -= a[r][k] * d[k]
		}
		d[r] = s / a[r][r]
	}
	return d, true
}

// invert is the inverse of a, column by column.
func invert(a [5][5]float64) ([5][5]float64, bool) {
	var inv [5][5]float64
	for c := 0; c < 5; c++ {
		var e [5]float64
		e[c] = 1
		col, ok := solve(a, e)
		if !ok {
			return inv, false
		}
		for r := 0; r < 5; r++ {
			inv[r][c] = col[r]
		}
	}
	return inv, true
}
