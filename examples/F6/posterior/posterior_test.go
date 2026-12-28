// The tests of F6 Chapter 4. Each grid is first tested against a posterior whose form is known exactly
// (a gamma density), then on simulated supernovae whose parameters are known, and last on the numbers that
// the text prints from the Hubble diagram of DES-SN5YR.
package posterior

import (
	"math"
	"math/rand/v2"
	"sort"
	"testing"

	"github.com/tamnd/physics3-handbook/examples/F6/likelihood"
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

// Integrating q0 out of the grid of TestDES widens the posterior of the offset: the slice at the mode of
// q0 is narrower by the factor sqrt(1 - r^2) of a Gaussian with the correlation r.
func TestMarginal(t *testing.T) {
	sn, err := ReadSN(extract, 0.5)
	if err != nil {
		t.Fatal(err)
	}
	g := Posterior2(LogLikeSN(sn), 0, 0.064, 128, -0.6, -0.3, 120)
	d, q := g.MarginalX(), g.MarginalY()
	sx, sy, r := g.Cov()
	near(t, "marginal delta", d.Mean(), 0.0317, 0.0002)
	near(t, "sd delta", d.SD(), sx, 1e-9)
	near(t, "sd q0", q.SD(), sy, 1e-9)
	near(t, "median delta", d.Quantile(0.5), 0.0317, 0.0002)
	_, ay := g.Mode()
	j := 0
	for k, y := range g.Y {
		if y == ay {
			j = k
		}
	}
	slice := Grid{X: g.X, P: make([]float64, len(g.X)), DX: g.DX}
	sum := 0.0
	for i := range g.X {
		slice.P[i] = g.P[i][j]
		sum += slice.P[i] * g.DX
	}
	for i := range slice.P {
		slice.P[i] /= sum
	}
	near(t, "sd of the slice", slice.SD(), 0.0045, 0.0001)
	near(t, "slice against sqrt(1 - r^2)", slice.SD(), sx*math.Sqrt(1-r*r), 0.0002)
	fixed := Posterior(func(x float64) float64 { return LogLikeSN(sn)(x, -0.55) }, -0.1, 0.2, 3000)
	near(t, "delta with q0 fixed at -0.55", fixed.Mean(), 0.0052, 0.0001)
	near(t, "its sd", fixed.SD(), 0.0045, 0.0001)
	// Below z = 0.1 the data hardly fix q0, and the marginal of delta depends on the range of its prior.
	low, err := ReadSN(extract, 0.1)
	if err != nil {
		t.Fatal(err)
	}
	for _, c := range []struct{ lo, hi, mean, sd float64 }{{-2.5, 1.5, 0.050, 0.025}, {-1, 0, 0.040, 0.015}} {
		m := Posterior2(LogLikeSN(low), -0.1, 0.2, 150, c.lo, c.hi, 200).MarginalX()
		near(t, "nearby delta", m.Mean(), c.mean, 0.0006)
		near(t, "its sd", m.SD(), c.sd, 0.0006)
	}
}

// The mean, the median and the mode of 12 counts with a flat prior, written in tau = 1/mu: only the median
// moves with the variable. The mode of tau is 1/14 and its mean 1/12, while the median is 1/12.668.
func TestCentres(t *testing.T) {
	g := Posterior(func(tau float64) float64 { return PoissonPost(12, FlatPrior)(1/tau) - 2*math.Log(tau) },
		0.005, 1, 99500)
	near(t, "mode of tau", g.Mode(), 1.0/14, 1e-4)
	near(t, "mean of tau", g.Mean(), 1.0/12, 1e-5)
	near(t, "median of tau", 1/g.Quantile(0.5), 12.668, 1e-3)
}

// The gamma density of shape 13 and rate 1, the posterior of 12 counts with a flat prior: its mean,
// mode and median differ, its interval of highest density at 68 percent is the likelihood interval of
// Chapter 2, and its central interval at 95 percent is not the shortest. A signal on a known
// background of 4.2 with a flat prior on the signal from 0 gives the limits of the text; for 0 counts
// the limit is ln 20 = 2.996 whatever the background.
func TestIntervals(t *testing.T) {
	g := Posterior(PoissonPost(12, FlatPrior), 0, 60, 60000)
	near(t, "mean", g.Mean(), 13, 1e-4)
	near(t, "mode", g.Mode(), 12, 1e-3)
	near(t, "median", g.Quantile(0.5), 12.668, 1e-3)
	lo, hi := g.HPD(0.68)
	near(t, "hpd68 lo", lo, 8.86, 0.01)
	near(t, "hpd68 hi", hi, 15.81, 0.01)
	lo, hi = g.HPD(0.95)
	near(t, "hpd95 lo", lo, 6.40, 0.01)
	near(t, "hpd95 hi", hi, 20.19, 0.01)
	near(t, "central95 lo", g.Quantile(0.025), 6.92, 0.01)
	near(t, "central95 hi", g.Quantile(0.975), 20.96, 0.01)
	signal := func(n int) Grid {
		return Posterior(func(s float64) float64 { return float64(n)*math.Log(s+4.2) - s }, 0, 60, 60000)
	}
	for _, c := range []struct {
		n  int
		up float64
	}{{0, math.Log(20)}, {2, 4.14}, {5, 6.79}, {12, 15.24}} {
		near(t, "upper limit", signal(c.n).Quantile(0.95), c.up, 0.01)
	}
	s := signal(12)
	lo, hi = s.HPD(0.95)
	near(t, "signal hpd lo", lo, 2.20, 0.01)
	near(t, "signal hpd hi", hi, 15.98, 0.01)
	near(t, "signal mode", s.Mode(), 7.8, 0.001)
	// The tail of the posterior above s is P(k <= n | s + b) / P(k <= n | b). The classical upper limit on
	// the mean of the count solves P(k <= n | mu) = 0.05; less the background it is -1.20, 2.10, 6.31 and
	// 15.24 for the four counts.
	cum := func(n int, mu float64) float64 {
		c, term := 0.0, math.Exp(-mu)
		for k := 0; k <= n; k++ {
			c += term
			term *= mu / float64(k+1)
		}
		return c
	}
	for _, c := range []struct {
		n       int
		classic float64
	}{{0, -1.20}, {2, 2.10}, {5, 6.31}, {12, 15.24}} {
		g := signal(c.n)
		near(t, "tail formula", 1-g.Below(3), cum(c.n, 3+4.2)/cum(c.n, 4.2), 1e-6)
		near(t, "classical limit", cum(c.n, c.classic+4.2), 0.05, 5e-4)
	}
	near(t, "posterior below the classical limit of 2 counts", signal(2).Below(2.10), 0.763, 0.001)
	empty := Posterior(func(s float64) float64 { return -s }, 0, 60, 60000)
	near(t, "0 counts, no background", empty.Quantile(0.95), math.Log(20), 1e-3)
}

// The lab: the offset of TestMarginal with the absolute magnitude of SH0ES gives H0 = 71.27 +- 0.93.
// A Gaussian error propagation gives the same: 70 x 10^((M - M70 - delta)/5), with the two uncertainties
// added in quadrature and multiplied by ln 10 / 5 times H0.
func TestHubble(t *testing.T) {
	sn, err := ReadSN(extract, 0.5)
	if err != nil {
		t.Fatal(err)
	}
	d := Posterior2(LogLikeSN(sn), 0, 0.064, 128, -0.6, -0.3, 120).MarginalX()
	h := PostH0(d, MSH0ES, USH0ES, 60, 85, 1000, 200)
	near(t, "H0", h.Mean(), 71.27, 0.01)
	near(t, "sd", h.SD(), 0.93, 0.01)
	near(t, "median", h.Quantile(0.5), 71.26, 0.01)
	near(t, "propagated H0", H0(d.Mean(), MSH0ES), 71.25, 0.01)
	near(t, "propagated sd", H0(d.Mean(), MSH0ES)*math.Ln10/5*math.Hypot(d.SD(), USH0ES), 0.93, 0.01)
	lo, hi := h.HPD(0.95)
	near(t, "hpd95 lo", lo, 69.45, 0.03)
	near(t, "hpd95 hi", hi, 73.10, 0.03)
	near(t, "above SH0ES", 1-h.Below(73.04), 0.029, 0.001)
	if h.Below(67.4) > 1e-4 {
		t.Errorf("below Planck: %.2g", h.Below(67.4))
	}
	lo, hi = h.HPD(0.68)
	near(t, "hpd68 lo", lo, 70.33, 0.02)
	near(t, "hpd68 hi", hi, 72.17, 0.02)
	k := H0(d.Mean(), MSH0ES) * math.Ln10 / 5
	near(t, "sd from M alone", k*USH0ES, 0.89, 0.01)
	near(t, "sd from the supernovae alone", k*d.SD(), 0.27, 0.01)
	near(t, "the M that gives 73.04", H0(d.Mean(), -19.199), 73.04, 0.02)
	// q0 fixed at the -0.55 of the standard model, and the nearby supernovae alone with q0 fixed at its mode
	fixed := Posterior(func(x float64) float64 { return LogLikeSN(sn)(x, -0.55) }, -0.1, 0.2, 3000)
	near(t, "H0 with q0 = -0.55", H0(fixed.Mean(), MSH0ES), 72.13, 0.01)
	low, err := ReadSN(extract, 0.1)
	if err != nil {
		t.Fatal(err)
	}
	nearby := Posterior(func(x float64) float64 { return LogLikeSN(low)(x, -0.449) }, -0.1, 0.2, 3000)
	near(t, "H0 below z = 0.1", H0(nearby.Mean(), MSH0ES), 71.01, 0.01)
	near(t, "its sd from the supernovae", H0(nearby.Mean(), MSH0ES)*math.Ln10/5*nearby.SD(), 0.26, 0.01)
}

// The counts of bay-update: 20 draws of a Poisson mean of 6, each by multiplying uniform numbers until the
// product falls below e^-6. A gamma prior of mean 4 and rate 4 (shape 16) moves to the shape 138 and rate
// 24 after the 20 counts, the mean 5.75; the grid gives the same.
func TestUpdateCounts(t *testing.T) {
	r := rand.New(rand.NewPCG(2026, 4))
	for i, want := range UpdateCounts {
		k, p := 0, r.Float64()
		for p >= math.Exp(-6) {
			k++
			p *= r.Float64()
		}
		if k != want {
			t.Fatalf("count %d is %d, want %d", i, k, want)
		}
	}
	a, b := GammaUpdate(16, 4, UpdateCounts)
	near(t, "shape", a, 138, 0)
	near(t, "rate", b, 24, 0)
	g := Posterior(func(mu float64) float64 {
		s := 15*math.Log(mu) - 4*mu
		for _, k := range UpdateCounts {
			s += likelihood.LogPoisson(k, mu)
		}
		return s
	}, 0, 20, 20000)
	near(t, "grid mean", g.Mean(), a/b, 1e-4)
	near(t, "grid sd", g.SD(), math.Sqrt(a)/b, 1e-4)
}

// The numbers of the exercises of the second half of the chapter.
func TestExercises(t *testing.T) {
	sn, err := ReadSN(extract, 0.5)
	if err != nil {
		t.Fatal(err)
	}
	for _, c := range []struct{ q0, delta, h0 float64 }{{-0.40, 0.0442, 70.84}, {-0.50, 0.0185, 71.69}} {
		g := Posterior(func(x float64) float64 { return LogLikeSN(sn)(x, c.q0) }, -0.1, 0.2, 3000)
		near(t, "slice", g.Mean(), c.delta, 0.0001)
		near(t, "slice H0", H0(g.Mean(), MSH0ES), c.h0, 0.01)
	}
	g := Posterior(PoissonPost(3, FlatPrior), 0, 40, 40000)
	near(t, "3 counts central lo", g.Quantile(0.025), 1.090, 0.001)
	near(t, "3 counts central hi", g.Quantile(0.975), 8.767, 0.001)
	lo, hi := g.HPD(0.95)
	near(t, "3 counts hpd lo", lo, 0.712, 0.002)
	near(t, "3 counts hpd hi", hi, 7.948, 0.002)
	for _, c := range []struct{ b, up float64 }{{1, 2.532}, {4.2, 2.776}} {
		j := Posterior(func(s float64) float64 { return -0.5*math.Log(s+c.b) - s }, 0, 40, 400000)
		near(t, "prior 1/sqrt(s+b), 0 counts", j.Quantile(0.95), c.up, 0.001)
	}
	one := Posterior(func(s float64) float64 { return math.Log(s+4.2) - s }, 0, 60, 60000)
	near(t, "1 count, credible", one.Quantile(0.95), 3.512, 0.001)
	near(t, "1 count, classical", math.Exp(-4.744)*(1+4.744), 0.05, 1e-4)
	d := Posterior2(LogLikeSN(sn), 0, 0.064, 128, -0.6, -0.3, 120).MarginalX()
	near(t, "the M that gives 67.4", M70+d.Mean()+5*math.Log10(67.4/70), -19.374, 0.001)
	hp := PostH0(d, MSH0ES, USH0ES, 60, 85, 1000, 200)
	s := 0.0
	for i := range hp.P {
		hp.P[i] /= hp.X[i]
		s += hp.P[i] * hp.DX
	}
	for i := range hp.P {
		hp.P[i] /= s
	}
	near(t, "flat in ln H0", hp.Mean(), 71.258, 0.001)
	all, err := ReadSN(extract, 2)
	if err != nil {
		t.Fatal(err)
	}
	sort.Slice(all, func(i, j int) bool { return all[i].Z < all[j].Z })
	f := Posterior(func(x float64) float64 { return LogLikeSN(all[:50])(x, -0.449) }, -0.3, 0.4, 7000)
	h := PostH0(f, MSH0ES, USH0ES, 50, 95, 2000, 200)
	near(t, "50 nearest, z", all[49].Z, 0.0312, 0.0001)
	near(t, "50 nearest, delta", f.Mean(), 0.0281, 0.0001)
	near(t, "its sd", f.SD(), 0.0174, 0.0001)
	near(t, "50 nearest, H0", h.Mean(), 71.39, 0.01)
	near(t, "its sd", h.SD(), 1.06, 0.01)
	f55 := Posterior(func(x float64) float64 { return LogLikeSN(all[:50])(x, -0.55) }, -0.3, 0.4, 7000)
	near(t, "50 nearest, q0 = -0.55", f55.Mean(), 0.0251, 0.0001)
	near(t, "its shift of H0", H0(f55.Mean(), MSH0ES)-H0(f.Mean(), MSH0ES), 0.10, 0.005)
	a, b := GammaUpdate(16, 4, UpdateCounts[:5])
	near(t, "after 5 counts", a/b, 5, 1e-12)
	near(t, "its sd", math.Sqrt(a)/b, 0.745, 0.001)
	a, b = GammaUpdate(1, 0, UpdateCounts)
	near(t, "flat prior, 20 counts", a/b, 6.15, 1e-12)
	near(t, "its sd", math.Sqrt(a)/b, 0.555, 0.001)
}
