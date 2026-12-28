// The tests of F6 Chapter 2. Each method is first tested on simulated data whose answer is known, then on
// the numbers that the text prints, and last on the CMS events of the extract.
package likelihood

import (
	"math"
	"math/rand/v2"
	"sort"
	"testing"

	"github.com/tamnd/physics3-handbook/examples/F6/counts"
	"github.com/tamnd/physics3-handbook/examples/F6/fourlep"
)

const extract = "../../../data/F6/cms-higgs4l/extract/events.csv"

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.8g, want %.8g within %.2g", name, got, want, tol)
	}
}

// The likelihood of a Poisson mean for 12 counts is largest at mu = 12,
// where P(12 | 12) = 0.114. Its area over mu is 1, but that of the same
// curve over tau = 1/mu is not.
func TestPoisson(t *testing.T) {
	best, bl := 0.0, math.Inf(-1)
	var area, areaTau float64
	for mu := 0.0005; mu < 60; mu += 0.001 {
		l := LogPoisson(12, mu)
		if l > bl {
			best, bl = mu, l
		}
		area += math.Exp(l) * 0.001
	}
	for tau := 0.0005; tau < 20; tau += 0.0001 {
		areaTau += math.Exp(LogPoisson(12, 1/tau)) * 0.0001
	}
	near(t, "argmax", best, 12, 0.001)
	near(t, "P(12|12)", math.Exp(LogPoisson(12, 12)), 0.114, 0.0005)
	near(t, "area over mu", area, 1, 1e-6)
	near(t, "area over tau", areaTau, 1.0/132, 1e-5) // the integral of mu^10 e^-mu / 12!
	if LogPoisson(0, 0) != 0 || !math.IsInf(LogPoisson(3, 0), -1) {
		t.Error("mu = 0")
	}
}

// region toys
// Toy experiments of 20 decay times of known mean: the estimate scatters
// about tau with the standard deviation tau/sqrt(20).
func TestLifetimeToys(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 5))
	const tau, n, toys = 2.197, 20, 10000
	var s, s2 float64
	for i := 0; i < toys; i++ {
		e := Lifetime(Times(n, tau, r))
		s += e
		s2 += e * e
	}
	mean := s / toys
	sd := math.Sqrt(s2/toys - mean*mean)
	near(t, "mean of the estimates", mean, tau, 3*tau/math.Sqrt(n*toys))
	near(t, "spread of the estimates", sd, tau/math.Sqrt(n), 0.03*tau/math.Sqrt(n))
}

// endregion

// The 20 times of the worked example, and the maximum of LogExp on a grid.
func TestMuons(t *testing.T) {
	x := Times(20, 2.197, rand.New(rand.NewPCG(1, 2197)))
	want := []float64{3.11, 3.79, 0.79, 1.96, 7.49, 2.17, 0.61, 0.61, 2.53, 1.10,
		0.46, 3.73, 1.82, 0.14, 2.82, 1.07, 2.98, 4.91, 2.91, 0.00}
	for i := range x {
		near(t, "time", x[i], want[i], 0.005)
	}
	near(t, "Lifetime", Lifetime(x), 2.251, 0.0005)
	best, bl := 0.0, math.Inf(-1)
	for tau := 1.0; tau < 5; tau += 0.0001 {
		if l := LogExp(x, tau); l > bl {
			best, bl = tau, l
		}
	}
	near(t, "argmax of LogExp", best, Lifetime(x), 0.0001)
	near(t, "LogExp at the maximum", bl, -36.23, 0.005)
	// The product of the 20 densities is 1.85e-16; a product of 1000 such
	// densities is below the smallest float64 and underflows to 0.
	p := 1.0
	for _, v := range x {
		p *= math.Exp(-v/2.251) / 2.251
	}
	near(t, "product", p/1e-16, 1.85, 0.005)
}

// Newton's method on the score of a Breit-Wigner peak: on simulated masses
// of known position it finds the maximum of the likelihood; started too far
// out, where the score rises, it runs away.
func TestPeakToys(t *testing.T) {
	r := rand.New(rand.NewPCG(9, 9))
	const M, gamma, n, toys = 91.19, 2.4955, 47, 2000
	var s float64
	for i := 0; i < toys; i++ {
		m := make([]float64, n)
		for j := range m {
			m[j] = M + gamma/2*math.Tan(math.Pi*(r.Float64()-0.5))
		}
		sc, ds := PeakScore(m, gamma)
		e, _, err := Newton(sc, ds, median(m), 1e-12)
		if err != nil || math.Abs(sc(e)) > 1e-9 || ds(e) >= 0 {
			t.Fatalf("toy %d: %v", i, err)
		}
		s += e
	}
	// The standard deviation of the estimate is about gamma/sqrt(2n) = 0.26.
	near(t, "mean of the estimates", s/toys, M, 3*gamma/math.Sqrt(2*n*toys))
}

func median(x []float64) float64 {
	y := append([]float64(nil), x...)
	sort.Float64s(y)
	n := len(y)
	return (y[(n-1)/2] + y[n/2]) / 2
}

// region levels-toys
// Toy histograms of 20 bins with the same mean b: the Poisson likelihood
// gives b on average; Pearson's chi-square gives too much, and Neyman's
// gives too much at small b and too little from b = 2 on (the table of the text).
func TestLevelToys(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 7))
	table := [][4]float64{ // b, then the mean estimate over b: Neyman, Pearson, Poisson
		{0.5, 2.30, 1.69, 1.00}, {1, 1.32, 1.39, 1.00}, {2, 0.88, 1.21, 1.00},
		{5, 0.79, 1.09, 1.00}, {10, 0.89, 1.05, 1.00}, {20, 0.95, 1.02, 1.00},
	}
	const toys = 10000
	for _, row := range table {
		b := row[0]
		var est [3]float64
		for i := 0; i < toys; i++ {
			k := make([]int, 20)
			for j := range k {
				k[j] = counts.Draw(b, r)
			}
			est[0] += LevelNeyman(k) / b / toys
			est[1] += LevelPearson(k) / b / toys
			est[2] += LevelPoisson(k) / b / toys
		}
		t.Logf("b = %g: %.3f %.3f %.3f", b, est[0], est[1], est[2])
		for m, name := range []string{"Neyman", "Pearson", "Poisson"} {
			near(t, name, est[m], row[m+1], 0.01)
		}
	}
	near(t, "Neyman of 1 and 3", LevelNeyman([]int{1, 3}), 1.5, 1e-12)
	near(t, "Pearson of 1 and 3", LevelPearson([]int{1, 3}), math.Sqrt(5), 1e-12)
	near(t, "Poisson of 1 and 3", LevelPoisson([]int{1, 3}), 2, 1e-12)
}

// endregion

// The CMS events: the 12 masses of the window from 121 to 130 GeV, the Z
// peak by Newton's method, and the sidebands in bins of 1 GeV.
func TestCMS(t *testing.T) {
	evs, err := fourlep.Read(extract)
	if err != nil {
		t.Fatal(err)
	}
	var win, z []float64
	sb := make([]int, 30)
	for _, e := range evs {
		switch {
		case e.M >= 121 && e.M < 130:
			win = append(win, e.M)
		case e.M >= 80 && e.M < 100:
			z = append(z, e.M)
		case e.M >= 103 && e.M < 118:
			sb[int(e.M-103)]++
		case e.M >= 133 && e.M < 148:
			sb[15+int(e.M-133)]++
		}
	}
	if len(win) != 12 || len(z) != 47 {
		t.Fatalf("%d events in the window, %d in the Z peak", len(win), len(z))
	}
	near(t, "mean of the window", Lifetime(win), 125.22, 0.005)
	best, bl := 0.0, math.Inf(-1)
	for M := 120.0; M < 130; M += 0.001 {
		if l := LogGauss(win, M, 2); l > bl {
			best, bl = M, l
		}
	}
	near(t, "argmax of LogGauss", best, Lifetime(win), 0.001)
	sc, ds := PeakScore(z, 2.4955)
	M, steps, err := Newton(sc, ds, median(z), 1e-10)
	if err != nil || steps > 5 {
		t.Fatalf("Newton: %v after %d steps", err, steps)
	}
	near(t, "median of the Z peak", median(z), 90.68, 0.005)
	near(t, "Z peak", M, 90.48, 0.005)
	if _, _, err := Newton(sc, ds, 85, 1e-10); err == nil {
		t.Error("Newton from 85 GeV should run away")
	}
	n := 0
	for _, k := range sb {
		n += k
	}
	if n != 14 {
		t.Fatalf("%d events in the sidebands", n)
	}
	near(t, "Neyman", LevelNeyman(sb), 1.24, 0.005)
	near(t, "Pearson", LevelPearson(sb), 1.00, 0.005)
	near(t, "Poisson", LevelPoisson(sb), 0.467, 0.0005)
}

// region interval
// The interval where ln L has fallen by 1/2: for a Gaussian peak it is the
// mean plus or minus sigma/sqrt(n), and for 12 counts and for the 20 decay
// times of the worked example it is longer above the top than below.
func TestInterval(t *testing.T) {
	m := []float64{124.1, 125.9, 123.4, 126.6}
	lg := func(M float64) float64 { return LogGauss(m, M, 2) }
	lo, hi := Interval(lg, 125, 0.1, 100, 150)
	near(t, "Gaussian, below", lo, 124, 1e-9)
	near(t, "Gaussian, above", hi, 126, 1e-9)
	lp := func(mu float64) float64 { return LogPoisson(12, mu) }
	lo, hi = Interval(lp, 12, 0.1, 0, 100)
	near(t, "12 counts, below", lo, 8.861, 0.0005)
	near(t, "12 counts, above", hi, 15.805, 0.0005)
	l0 := func(mu float64) float64 { return LogPoisson(0, mu) }
	lo, hi = Interval(l0, 0, 0.1, 0, 100)
	near(t, "0 counts, below", lo, 0, 0)
	near(t, "0 counts, above", hi, 0.5, 1e-9)
	times := Times(20, 2.197, rand.New(rand.NewPCG(1, 2197)))
	tau := Lifetime(times)
	le := func(x float64) float64 { return LogExp(times, x) }
	lo, hi = Interval(le, tau, 0.01, 0.01, 50)
	near(t, "lifetime, below", lo, 1.814, 0.0005)
	near(t, "lifetime, above", hi, 2.839, 0.0005)
}

// endregion

// The interval of one count holds the true mean with a probability that
// jumps up and down at small means and settles near 0.683 at large ones.
func TestCoverage(t *testing.T) {
	for _, c := range [][2]float64{{0.5, 0.9098}, {1, 0.5518}, {2, 0.7218}, {3, 0.6161}, {10, 0.6442}} {
		near(t, "coverage", Coverage(c[0]), c[1], 0.00005)
	}
	near(t, "coverage at a large mean", Coverage(2000), 0.683, 0.01)
}

// The lifetime from 5 decay times is right on average, but the rate 1/tau
// from the same times is too high by the factor 5/4.
func TestRateBias(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 3))
	const tau, toys = 2.197, 100000
	var st, sr float64
	for i := 0; i < toys; i++ {
		e := Lifetime(Times(5, tau, r))
		st += e / toys
		sr += 1 / e / toys
	}
	near(t, "mean lifetime", st, tau, 0.01)
	near(t, "mean rate", sr, 1.25/tau, 0.005)
}
