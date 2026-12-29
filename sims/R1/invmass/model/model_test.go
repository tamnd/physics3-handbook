package model

import (
	"math"
	"math/rand/v2"
	"testing"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s is %.12g, want %.12g within %g", what, got, want, tol)
	}
}

// Two photons of 1 GeV that fly apart have the mass 2 GeV, and two that fly together have none. The mass of a pair
// is the same after a boost along z.
func TestMass(t *testing.T) {
	near(t, "the mass of two photons that fly apart", Mass(Vector{1, 0, 0, 1}, Vector{1, 0, 0, -1}), 2, 1e-15)
	near(t, "the mass of two photons that fly together", Mass(Vector{1, 0, 0, 1}, Vector{1, 0, 0, 1}), 0, 1e-15)
	const m, mz = 0.1056583755, 91.1876
	p := math.Sqrt(mz*mz/4 - m*m)
	th := 0.7
	a := Vector{mz / 2, p * math.Sin(th), 0, p * math.Cos(th)}
	b := Vector{mz / 2, -p * math.Sin(th), 0, -p * math.Cos(th)}
	near(t, "the mass in the rest frame", Mass(a, b), mz, 1e-12)
	boost := func(v Vector, g float64) Vector {
		bg := math.Sqrt(g*g - 1)
		return Vector{g*v.E + bg*v.Pz, v.Px, v.Py, bg*v.E + g*v.Pz}
	}
	for _, g := range []float64{1.5, 10, 300} {
		near(t, "the mass after a boost", Mass(boost(a, g), boost(b, g)), mz, 1e-9*g)
		near(t, "the mass of one muon after a boost", math.Sqrt(boost(a, g).Square()), m, 1e-9*g*g)
	}
}

func TestHist(t *testing.T) {
	x, n := Hist([]float64{0, 0.05, 0.1, 0.95, 1, -1, 2}, 0, 1, 10)
	near(t, "the first centre", x[0], 0.05, 1e-15)
	near(t, "the last centre", x[9], 0.95, 1e-15)
	if n[0] != 2 || n[1] != 1 || n[9] != 1 {
		t.Errorf("the counts are %v", n)
	}
	e, c := LogHist([]float64{0.3, 1, 3, 299, 300}, 0.3, 300, 300)
	near(t, "the ratio of neighbouring edges", e[1]/e[0], math.Pow(10, 0.01), 1e-12)
	near(t, "the last edge", e[300], 300, 1e-9)
	s := 0.0
	for _, v := range c {
		s += v
	}
	if s != 4 || c[0] != 1 || c[299] != 1 {
		t.Errorf("the log counts sum to %g, with %g in the first and %g in the last", s, c[0], c[299])
	}
	near(t, "the median of an odd count", Median([]float64{3, 1, 2}), 2, 0)
	near(t, "the median of an even count", Median([]float64{4, 1, 2, 3}), 2.5, 0)
	m, e2, k := Window([]float64{1, 2, 3, 10}, 0, 5)
	near(t, "the mean of a window", m, 2, 1e-15)
	near(t, "its error", e2, 1/math.Sqrt(3), 1e-15)
	if k != 3 {
		t.Errorf("the window holds %d", k)
	}
}

// poisson draws a count of the Poisson law with the mean mu, by the product of uniform numbers.
func poisson(r *rand.Rand, mu float64) float64 {
	l, k, p := math.Exp(-mu), 0.0, 1.0
	for {
		p *= r.Float64()
		if p < l {
			return k
		}
		k++
	}
}

var truth = Peak{A: 30, Mu: 3.097, Sigma: 0.03, B0: 4, B1: -2, X0: 3.1}

func bins() []float64 {
	x := make([]float64, 30)
	for i := range x {
		x[i] = 2.8 + 0.02*(float64(i)+0.5)
	}
	return x
}

// With counts that equal the expected ones the fit returns the peak it came from.
func TestFitExact(t *testing.T) {
	x := bins()
	n := make([]float64, len(x))
	for i := range x {
		n[i] = truth.At(x[i])
	}
	f, err := FitPeak(x, n, Peak{A: 20, Mu: 3.1, Sigma: 0.04, B0: 3, X0: 3.1})
	if err != nil {
		t.Fatal(err)
	}
	near(t, "the height", f.A, truth.A, 1e-6)
	near(t, "the centre", f.Mu, truth.Mu, 1e-8)
	near(t, "the width", f.Sigma, truth.Sigma, 1e-8)
	near(t, "the background", f.B0, truth.B0, 1e-6)
	near(t, "the slope", f.B1, truth.B1, 1e-5)
	near(t, "the deviance", f.Deviance, 0, 1e-9)
	if _, err := FitPeak(x[:5], n[:5], truth); err == nil {
		t.Error("a fit of 5 bins gave no error")
	}
}

// Over many histograms drawn from the Poisson law, the centre lies on average at the true one, and the spread of
// the centres is the error that the fit gives, within ten percent. The mean deviance is near the degrees of freedom.
func TestFitPulls(t *testing.T) {
	r := rand.New(rand.NewPCG(9, 1))
	x := bins()
	n := make([]float64, len(x))
	var s, s2, dev, er float64
	k := 400
	for j := 0; j < k; j++ {
		for i := range x {
			n[i] = poisson(r, truth.At(x[i]))
		}
		f, err := FitPeak(x, n, Peak{A: 20, Mu: 3.1, Sigma: 0.04, B0: 3, X0: 3.1})
		if err != nil {
			t.Fatal(err)
		}
		u := (f.Mu - truth.Mu) / f.ErrMu
		s, s2, dev, er = s+u, s2+u*u, dev+f.Deviance, er+f.ErrMu
	}
	mean := s / float64(k)
	sd := math.Sqrt(s2/float64(k) - mean*mean)
	near(t, "the mean pull of the centre", mean, 0, 3/math.Sqrt(float64(k)))
	near(t, "the spread of the pulls", sd, 1, 0.1)
	near(t, "the mean deviance over the degrees of freedom", dev/float64(k)/25, 1, 0.15)
	t.Logf("mean error of the centre %.5f GeV", er/float64(k))
}
