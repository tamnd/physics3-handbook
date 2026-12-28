// The tests of F6 Chapter 2, part 2. The fits are first tested on simulated events whose answer is known, then on
// simulated experiments like the CMS data, and last on the CMS events of the extract.
package higgs4l

import (
	"math"
	"math/rand/v2"
	"sort"
	"testing"

	"github.com/tamnd/physics3-handbook/examples/F6/fourlep"
	"github.com/tamnd/physics3-handbook/examples/F6/likelihood"
)

const extract = "../../../data/F6/cms-higgs4l/extract/events.csv"

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.8g, want %.8g within %.2g", name, got, want, tol)
	}
}

// simpson integrates f from a to b by Simpson's rule with n intervals.
func simpson(f func(float64) float64, a, b float64, n int) float64 {
	h, s := (b-a)/float64(n), f(a)+f(b)
	for i := 1; i < n; i++ {
		w := 2.0
		if i%2 == 1 {
			w = 4
		}
		s += w * f(a+float64(i)*h)
	}
	return s * h / 3
}

// Both densities have the area 1 over their range, wherever the peak sits,
// and a Voigt line of tiny resolution is the Breit-Wigner line.
func TestDensity(t *testing.T) {
	p := Model{110, 150, 2}
	for _, M := range []float64{111, 125, 149.5} {
		near(t, "area of the model", simpson(func(m float64) float64 { return p.Density(m, M, 0.3) }, 110, 150, 4000),
			1, 1e-9)
	}
	for _, sg := range []float64{0, 0.9, 1.5, 2.1} {
		v := Voigt{80, 100, 2.4955, sg}
		near(t, "area of the Voigt line", simpson(func(m float64) float64 { return v.Density(m, 91) }, 80, 100, 2000),
			1, 1e-6)
	}
	thin, bw := Voigt{80, 100, 2.4955, 0.001}, Voigt{80, 100, 2.4955, 0}
	near(t, "Voigt of tiny resolution", thin.Density(92, 91), bw.Density(92, 91), 1e-6)
}

// region known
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

// endregion

// The binned fit of the same spectrum agrees with the unbinned one when
// the bins are narrow.
func TestBinned(t *testing.T) {
	p := Model{110, 150, 2}
	m := p.Draw(2800, 125, 0.25, rand.New(rand.NewPCG(1, 125)))
	M, _, lo, hi := p.Fit(m)
	Mb := p.BinnedFit(fourlep.Hist(m, 110, 0.5, 80), 0.5)
	near(t, "binned peak, bins of 0.5 GeV", Mb, M, (hi-lo)/10)
}

// A simulated Z peak of 2000 events, Breit-Wigner masses smeared by 1.5
// GeV: the Voigt fit finds the mass of the Z within its scatter.
func TestKnownZ(t *testing.T) {
	r := rand.New(rand.NewPCG(2, 91))
	const mz, gz, sg = 91.1876, 2.4955, 1.5
	var m []float64
	for len(m) < 2000 {
		x := mz + gz/2*math.Tan(math.Pi*(r.Float64()-0.5)) + sg*r.NormFloat64()
		if x >= 80 && x < 100 {
			m = append(m, x)
		}
	}
	v := Voigt{80, 100, gz, sg}
	l := func(M float64) float64 { return v.LogL(m, M) }
	M, _ := Max(l, 89, 93, 0.1)
	lo, hi := likelihood.Interval(l, M, 0.01, 80, 100)
	t.Logf("M = %.4f from %.4f to %.4f", M, lo, hi)
	near(t, "mass of the simulated Z", M, mz, 3*(hi-lo)/2)
}

// region toys
// Simulated experiments like the CMS data: 28 events from 110 to 150 GeV,
// a quarter of them in a peak at 125 GeV. Each is fitted, and the pull of
// its peak position is taken from the side of the interval facing 125 GeV.
func toys(n, count int, seed uint64) (pulls []float64, covered, lost int) {
	p := Model{110, 150, 2}
	r := rand.New(rand.NewPCG(seed, seed))
	for i := 0; i < count; i++ {
		m := p.Draw(n, 125, 0.25, r)
		M, _, lo, hi := p.Fit(m)
		pull := (M - 125) / (M - lo)
		if M < 125 {
			pull = (M - 125) / (hi - M)
		}
		pulls = append(pulls, pull)
		if lo <= 125 && 125 <= hi {
			covered++
		}
		if math.Abs(M-125) > 5 {
			lost++
		}
	}
	sort.Float64s(pulls)
	return pulls, covered, lost
}

// endregion

func meanSD(x []float64) (float64, float64) {
	var s, s2 float64
	for _, v := range x {
		s += v
		s2 += v * v
	}
	m := s / float64(len(x))
	return m, math.Sqrt(s2/float64(len(x)) - m*m)
}

// With 28 events the middle of the pulls is close to a standard Gaussian,
// but the fit loses the peak in about one experiment in ten, and the
// interval holds the truth too seldom. With 112 events all is well.
func TestToys(t *testing.T) {
	pulls, covered, lost := toys(28, 10000, 28)
	mean, sd := meanSD(pulls)
	q16, q50, q84 := pulls[1600], pulls[5000], pulls[8400]
	t.Logf("28 events: pulls %.3f %.3f, quantiles %.3f %.3f %.3f, covered %d, lost %d", mean, sd, q16, q50, q84,
		covered, lost)
	near(t, "median pull", q50, 0.05, 0.03)
	near(t, "16 percent quantile", q16, -1.17, 0.03)
	near(t, "84 percent quantile", q84, 1.34, 0.03)
	near(t, "coverage", float64(covered)/10000, 0.584, 0.01)
	near(t, "lost", float64(lost)/10000, 0.100, 0.01)
	if sd < 2 {
		t.Errorf("the pulls of 28 events have the standard deviation %.2f, want the wide tails", sd)
	}
	pulls, covered, lost = toys(112, 2000, 112)
	mean, sd = meanSD(pulls)
	t.Logf("112 events: pulls %.3f %.3f, covered %d, lost %d", mean, sd, covered, lost)
	near(t, "mean pull, 112 events", mean, 0, 0.07)
	near(t, "spread of the pulls, 112 events", sd, 1, 0.07)
	near(t, "coverage, 112 events", float64(covered)/2000, 0.683, 0.03)
	if lost > 4 {
		t.Errorf("112 events: the peak was lost %d times in 2000", lost)
	}
}

// The CMS events from 110 to 150 GeV, and the Z peak with and without the
// resolution of the detector.
func TestCMS(t *testing.T) {
	evs, err := fourlep.Read(extract)
	if err != nil {
		t.Fatal(err)
	}
	var h, z []float64
	for _, e := range evs {
		switch {
		case e.M >= 110 && e.M < 150:
			h = append(h, e.M)
		case e.M >= 80 && e.M < 100:
			z = append(z, e.M)
		}
	}
	if len(h) != 28 || len(z) != 47 {
		t.Fatalf("%d events from 110 to 150 GeV, %d in the Z peak", len(h), len(z))
	}
	p := Model{110, 150, 2}
	M, s, lo, hi := p.Fit(h)
	t.Logf("M = %.3f from %.3f to %.3f, s = %.4f", M, lo, hi, s)
	near(t, "peak position", M, 124.64, 0.005)
	near(t, "fraction in the peak", s, 0.253, 0.0005)
	near(t, "lower end", lo, 123.305, 0.001)
	near(t, "upper end", hi, 126.045, 0.001)
	_, top := p.Best(h, M)
	near(t, "fall to no peak", p.LogL(h, M, 0)-top, -3.13, 0.005)
	for _, c := range []struct{ sigma, M, lo, hi float64 }{
		{1.5, 125.41, 124.324, 126.351}, {2.5, 124.25, 122.908, 125.674}} {
		M, _, lo, hi := Model{110, 150, c.sigma}.Fit(h)
		t.Logf("width %.1f: M = %.3f from %.3f to %.3f", c.sigma, M, lo, hi)
		near(t, "peak position for another width", M, c.M, 0.005)
		near(t, "lower end for another width", lo, c.lo, 0.001)
		near(t, "upper end for another width", hi, c.hi, 0.001)
	}
	for _, c := range []struct {
		lo, hi     float64
		n          int
		M, a, b, s float64
	}{
		{105, 155, 32, 124.600, 123.303, 125.974, 0.2302}, {115, 135, 15, 124.281, 123.240, 125.476, 0.6556}} {
		var w []float64
		for _, e := range evs {
			if e.M >= c.lo && e.M < c.hi {
				w = append(w, e.M)
			}
		}
		M, s, a, b := Model{c.lo, c.hi, 2}.Fit(w)
		t.Logf("window %g to %g GeV, %d events: M = %.3f from %.3f to %.3f, s = %.4f", c.lo, c.hi, len(w), M, a, b, s)
		if len(w) != c.n {
			t.Errorf("window %g to %g GeV: %d events, want %d", c.lo, c.hi, len(w), c.n)
		}
		near(t, "peak position in another window", M, c.M, 0.001)
		near(t, "lower end in another window", a, c.a, 0.001)
		near(t, "upper end in another window", b, c.b, 0.001)
		near(t, "fraction in another window", s, c.s, 0.0005)
	}
	for _, c := range []struct{ w, M float64 }{{0.5, 124.60}, {1, 124.99}, {2, 124.79}, {4, 123.13}, {5, 125.76}} {
		Mb := p.BinnedFit(fourlep.Hist(h, 110, c.w, int(40/c.w)), c.w)
		t.Logf("bins of %g GeV: M = %.3f", c.w, Mb)
		near(t, "binned peak position", Mb, c.M, 0.03)
	}
	for _, c := range []struct{ sigma, M, lo, hi, fall float64 }{
		{0, 90.483, 90.122, 90.878, -1.500}, {0.9, 90.620, 90.226, 91.013, -1.041},
		{1.5, 90.629, 90.162, 91.101, -0.699}, {2.1, 90.749, 90.235, 91.264, -0.362}} {
		v := Voigt{80, 100, 2.4955, c.sigma}
		l := func(M float64) float64 { return v.LogL(z, M) }
		Mz, top := Max(l, 86, 95, 0.02)
		lo, hi := likelihood.Interval(l, Mz, 0.02, 80, 100)
		t.Logf("Z, resolution %.1f: M = %.3f from %.3f to %.3f, fall at 91.1876: %.3f", c.sigma, Mz, lo, hi,
			l(91.1876)-top)
		near(t, "Z peak", Mz, c.M, 0.001)
		near(t, "lower end", lo, c.lo, 0.001)
		near(t, "upper end", hi, c.hi, 0.001)
		near(t, "fall at the mass of the Z", l(91.1876)-top, c.fall, 0.001)
	}
}
