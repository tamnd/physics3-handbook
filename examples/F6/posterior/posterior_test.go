// The tests of F6 Chapter 4. Each grid is first tested against a posterior whose form is known exactly
// (a gamma density), then on simulated supernovae whose parameters are known, and last on the numbers that
// the text prints from the Hubble diagram of DES-SN5YR.
package posterior

import (
	"math"
	"math/rand/v2"
	"testing"
)

const extract = "../../../data/F6/des-sn5yr/extract/hd.csv"

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.8g, want %.8g within %.2g", name, got, want, tol)
	}
}

// With a flat prior, 12 counts give the gamma density mu^12 e^-mu / 12!: mean 13,
// standard deviation sqrt(13), mode 12, median 12.668. The likelihood interval
// of Chapter 2, 8.86 to 15.81, holds 68 percent of this posterior.
func TestTwelve(t *testing.T) {
	g := Posterior(PoissonPost(12, FlatPrior), 0, 40, 4000)
	near(t, "mean", g.Mean(), 13, 1e-4)
	near(t, "sd", g.SD(), math.Sqrt(13), 1e-4)
	near(t, "mode", g.Mode(), 12, g.DX)
	near(t, "median", g.Quantile(0.5), 12.668, 1e-3)
	near(t, "16 percent", g.Quantile(0.16), 9.46, 0.005)
	near(t, "84 percent", g.Quantile(0.84), 16.54, 0.005)
	near(t, "P(8.86 < mu < 15.81)", g.Below(15.81)-g.Below(8.86), 0.680, 0.001)
	// The evidence does not change the shape: the same grid with a constant added to the log.
	h := Posterior(func(mu float64) float64 { return PoissonPost(12, FlatPrior)(mu) + 40 }, 0, 40, 4000)
	near(t, "shift", h.P[1300], g.P[1300], 1e-12)
}

// The three priors give gamma posteriors with the shapes k+1, k+1/2 and k: means 4, 3.5, 3 for
// 3 counts and 301, 300.5, 300 for 300 counts.
func TestPriors(t *testing.T) {
	for _, c := range []struct {
		k          int
		lo, hi     float64
		flat, j, l float64
	}{{3, 0, 30, 4, 3.5, 3}, {300, 180, 440, 301, 300.5, 300}} {
		near(t, "flat", Posterior(PoissonPost(c.k, FlatPrior), c.lo, c.hi, 8000).Mean(), c.flat, 1e-3)
		near(t, "Jeffreys", Posterior(PoissonPost(c.k, JeffreysPrior), c.lo, c.hi, 8000).Mean(), c.j, 1e-3)
		near(t, "log", Posterior(PoissonPost(c.k, LogPrior), c.lo, c.hi, 8000).Mean(), c.l, 1e-3)
	}
	// For 300 counts the three posteriors differ by less than a tenth of their width.
	g := Posterior(PoissonPost(300, FlatPrior), 180, 440, 8000)
	near(t, "sd 300", g.SD(), math.Sqrt(301), 1e-3)
}

// For 0 counts the flat prior gives e^-mu, whose 95 percent point is ln 20 = 2.996; the Jeffreys prior gives
// a gamma density of shape 1/2, whose 95 percent point is 3.8415/2 = 1.9207. The grid in mu misses the
// infinite density of the Jeffreys posterior at 0; the grid in s = sqrt(mu) does not.
func TestZero(t *testing.T) {
	near(t, "flat", Posterior(PoissonPost(0, FlatPrior), 0, 20, 1000).Quantile(0.95), math.Log(20), 1e-4)
	for _, c := range []struct {
		n    int
		want float64
	}{{100, 2.066}, {1000, 1.962}, {10000, 1.934}} {
		near(t, "Jeffreys on mu", Posterior(PoissonPost(0, JeffreysPrior), 0, 20, c.n).Quantile(0.95), c.want, 0.001)
	}
	s := Posterior(func(s float64) float64 { return PoissonPost(0, JeffreysPrior)(s*s) + math.Log(2*s) }, 0, math.Sqrt(20), 100)
	q := s.Quantile(0.95)
	near(t, "Jeffreys on sqrt(mu)", q*q, 3.841459/2, 0.001)
	// The log prior has no normalisable posterior for 0 counts: its 95 percent point follows the grid.
	a := Posterior(PoissonPost(0, LogPrior), 0, 20, 1000).Quantile(0.95)
	b := Posterior(PoissonPost(0, LogPrior), 0, 20, 100000).Quantile(0.95)
	if b > 0.7*a {
		t.Errorf("log prior: 95 percent point %.3g for 1000 cells and %.3g for 100000; it should fall with the cells", a, b)
	}
}

// The posterior after a first run is the prior of the second: 8 counts and then 12 in a run of the same
// length give the same posterior as 20 counts in a run twice as long, a gamma density of shape 21 and
// rate 2 with mean 10.5 and standard deviation sqrt(21)/2.
func TestUpdate(t *testing.T) {
	first := Posterior(PoissonPost(8, FlatPrior), 0, 40, 4000)
	near(t, "first", first.Mean(), 9, 1e-4)
	both := Posterior(func(mu float64) float64 {
		return PoissonPost(12, FlatPrior)(mu) + PoissonPost(8, FlatPrior)(mu)
	}, 0, 40, 4000)
	near(t, "mean", both.Mean(), 10.5, 1e-4)
	near(t, "sd", both.SD(), math.Sqrt(21)/2, 1e-4)
}

// The series in z of Mu70 against the luminosity distance of a flat universe with a matter density of 0.3,
// where q0 = -0.55 and the jerk is 1: it is within 0.007 of a magnitude (0.3 percent in distance) out to z = 0.5.
func TestMu70(t *testing.T) {
	near(t, "z = 0.01", Mu70(0.01, -0.55), 5*math.Log10(C*0.01/70*(1+0.775*0.01))+25, 1e-4)
	for _, z := range []float64{0.1, 0.3, 0.5} {
		n := 10000
		s := 0.0
		for i := 0; i < n; i++ {
			x := (float64(i) + 0.5) * z / float64(n)
			s += 1 / math.Sqrt(0.3*math.Pow(1+x, 3)+0.7)
		}
		exact := 5*math.Log10((1+z)*C/70*s*z/float64(n)) + 25
		if d := math.Abs(Mu70(z, -0.55) - exact); d > 0.007 {
			t.Errorf("z = %.1f: series off by %.4f mag", z, d)
		}
	}
	near(t, "H0 for M70", H0(0, M70), 70, 1e-9)
	near(t, "H0 one magnitude", H0(-5*math.Log10(73.0/70), M70), 73, 1e-9)
}

// Simulated supernovae at the redshifts and with the uncertainties of the real 955 below z = 0.5, about
// delta = 0.03 and q0 = -0.45: the grid finds both within 3 of its standard deviations.
func TestSimulated(t *testing.T) {
	sn, err := ReadSN(extract, 0.5)
	if err != nil {
		t.Fatal(err)
	}
	r := rand.New(rand.NewPCG(2026, 4))
	for i := range sn {
		sn[i].Mu = Mu70(sn[i].Z, -0.45) + 0.03 + sn[i].U*r.NormFloat64()
	}
	g := Posterior2(LogLikeSN(sn), -0.03, 0.09, 120, -0.8, -0.1, 140)
	mx, my := g.Mean()
	sx, sy, _ := g.Cov()
	if math.Abs(mx-0.03) > 3*sx || math.Abs(my+0.45) > 3*sy {
		t.Errorf("delta %.4f ± %.4f, q0 %.3f ± %.3f", mx, sx, my, sy)
	}
	if g.Edge() > 1e-6 {
		t.Errorf("the grid cuts the posterior: edge %.2g", g.Edge())
	}
}

// The numbers of Section 4.3: 955 supernovae below z = 0.5 give delta = 0.032 ± 0.008 and q0 = -0.449 ±
// 0.027, correlated by 0.84, with chi^2 = 854 at the mode. The 197 below z = 0.1 hardly see q0.
func TestDES(t *testing.T) {
	sn, err := ReadSN(extract, 0.5)
	if err != nil {
		t.Fatal(err)
	}
	if len(sn) != 955 {
		t.Fatalf("%d supernovae below z = 0.5, want 955", len(sn))
	}
	g := Posterior2(LogLikeSN(sn), 0, 0.064, 128, -0.6, -0.3, 120)
	mx, my := g.Mean()
	sx, sy, r := g.Cov()
	near(t, "delta", mx, 0.0317, 0.0002)
	near(t, "q0", my, -0.449, 0.001)
	near(t, "sd delta", sx, 0.0082, 0.0002)
	near(t, "sd q0", sy, 0.0267, 0.0005)
	near(t, "r", r, 0.835, 0.005)
	ax, ay := g.Mode()
	near(t, "chi2", -2*LogLikeSN(sn)(ax, ay), 854.3, 0.3)
	if g.Edge() > 1e-3 {
		t.Errorf("the grid cuts the posterior: edge %.2g", g.Edge())
	}
	if l68, l95 := g.Level(0.68), g.Level(0.95); !(l68 > l95 && l95 > 0) {
		t.Errorf("levels %.4g, %.4g", l68, l95)
	}
	low, err := ReadSN(extract, 0.1)
	if err != nil {
		t.Fatal(err)
	}
	h := Posterior2(LogLikeSN(low), -0.05, 0.12, 170, -1.5, 0.5, 200)
	_, sq, _ := h.Cov()
	if len(low) != 197 || sq < 0.3 {
		t.Errorf("%d below z = 0.1, sd of q0 %.3f", len(low), sq)
	}
	if h.Edge() < 0.1 {
		t.Errorf("below z = 0.1 the posterior should be wider than q0 in [-1.5, 0.5]: edge %.2g", h.Edge())
	}
}
