// The tests of F6 Chapter 1, part 1. Each method is first tested on simulated counts whose answer is known, then on
// the numbers that the text prints, and last on the CMS events of the extract.
package counts

import (
	"math"
	"math/rand/v2"
	"testing"
)

const extract = "../../../data/F6/cms-higgs4l/extract/events.csv"

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.8g, want %.8g within %.2g", name, got, want, tol)
	}
}

// The binomial distribution sums to 1, with the mean n eps and the variance n eps (1 - eps).
func TestBinomialMoments(t *testing.T) {
	for _, eps := range []float64{0.5, 0.9, 0.002} {
		n := 20
		var s, m, v float64
		for k := 0; k <= n; k++ {
			p := Binomial(k, n, eps)
			s += p
			m += float64(k) * p
			v += float64(k*k) * p
		}
		v -= m * m
		near(t, "sum", s, 1, 1e-12)
		near(t, "mean", m, float64(n)*eps, 1e-12)
		near(t, "variance", v, float64(n)*eps*(1-eps), 1e-12)
	}
}

// region toys
// Simulated selections with a known efficiency: the estimates scatter
// about it with the standard deviation that Efficiency gives.
func TestEfficiencyToys(t *testing.T) {
	const n, eps, toys = 1000, 0.94, 2000
	r := rand.New(rand.NewPCG(7, 0))
	var s, s2 float64
	for range toys {
		e, _ := Efficiency(Simulate(n, eps, r), n)
		s += e
		s2 += e * e
	}
	mean := s / toys
	sd := math.Sqrt((s2 - toys*mean*mean) / (toys - 1))
	want := math.Sqrt(eps * (1 - eps) / n) // 0.00751
	near(t, "mean of the estimates", mean, eps, 3*want/math.Sqrt(toys))
	near(t, "their standard deviation", sd, want, 3*want/math.Sqrt(2*toys))
}

// endregion

// region tagprobe
// The simulated tag-and-probe of the text: 1000 probes with eps = 0.94.
func TestTagProbe(t *testing.T) {
	k := Simulate(1000, 0.94, rand.New(rand.NewPCG(1, 0)))
	if k != 940 {
		t.Fatalf("k = %d, want 940", k)
	}
	e, u := Efficiency(k, 1000)
	near(t, "eps", e, 0.940, 5e-4)
	near(t, "u", u, 0.0075, 5e-5)
}

// endregion

func TestAllPass(t *testing.T) {
	near(t, "AllPass(20, 0.95)", AllPass(20, 0.95), 0.1391, 5e-5)
	near(t, "AllPass(100, 0.95)", AllPass(100, 0.95), 0.0295, 5e-5)
	near(t, "0.95^20", math.Pow(0.95, 20), 0.358, 5e-4)
	for _, n := range []int{20, 100, 1000} { // the rule of three: 3/n
		near(t, "AllPass n/3", AllPass(n, 0.95)*float64(n)/3, 1, 0.08)
	}
}

func TestFourLeptons(t *testing.T) {
	near(t, "0.95^4", Binomial(4, 4, 0.95), 0.8145, 5e-5)
	near(t, "0.9^4", Binomial(4, 4, 0.9), 0.6561, 5e-5)
}

// The binomial of 1000 trials with eps = 0.002 against the Poisson of mean 2.
func TestPoissonLimit(t *testing.T) {
	bin := []float64{0.13506, 0.27067, 0.27094, 0.18063, 0.09022, 0.03602, 0.01197, 0.00341}
	poi := []float64{0.13534, 0.27067, 0.27067, 0.18045, 0.09022, 0.03609, 0.01203, 0.00344}
	for k := range bin {
		near(t, "binomial", Binomial(k, 1000, 0.002), bin[k], 5e-6)
		near(t, "Poisson", Poisson(k, 2), poi[k], 5e-6)
	}
}

// region draws
// Simulated counts of a known mean: their mean, their variance and the
// fraction of 12 or more agree with the formulas.
func TestTailToys(t *testing.T) {
	const mu, toys = 4.2, 400000
	r := rand.New(rand.NewPCG(3, 0))
	var s, s2, big float64
	for range toys {
		k := float64(Draw(mu, r))
		s, s2 = s+k, s2+k*k
		if k >= 12 {
			big++
		}
	}
	mean := s / toys
	p := Tail(12, mu)
	near(t, "mean", mean, mu, 3*math.Sqrt(mu/toys))
	near(t, "variance", s2/toys-mean*mean, mu, 0.03)
	near(t, "fraction of 12 or more", big/toys, p, 3*math.Sqrt(p/toys))
}

// endregion

func TestTail(t *testing.T) {
	near(t, "Tail(12, 4.2)", Tail(12, 4.2), 0.0013739, 5e-8)
	near(t, "Tail(12, 2.25)", Tail(12, 2.25), 4.466e-6, 5e-10)
	near(t, "Tail(12, 4.5)", Tail(12, 4.5), 0.0024043, 5e-8)
	near(t, "Tail(7, 1.4)", Tail(7, 1.4), 0.00062231, 5e-9)
	near(t, "Tail(0, 3)", Tail(0, 3), 1, 0)
	near(t, "Tail(1, 3)", Tail(1, 3), 1-math.Exp(-3), 1e-14) // 1 - P(0)
}

// region cms
// The counts of the CMS events that the text prints.
func TestCMS(t *testing.T) {
	ev, err := Read(extract)
	if err != nil {
		t.Fatal(err)
	}
	counts := []struct {
		lo, hi float64 // GeV
		want   int
	}{
		{0, 1000, 278}, {70, 181, 102}, {121, 130, 12},
		{124, 127, 7}, {103, 118, 3}, {133, 148, 11},
	}
	for _, c := range counts {
		if got := Count(ev, c.lo, c.hi); got != c.want {
			t.Errorf("Count(%g, %g) = %d, want %d", c.lo, c.hi, got, c.want)
		}
	}
	b, u := Sideband(3+11, 30, 9)
	near(t, "b", b, 4.2, 1e-12)
	near(t, "u(b)", u, 1.12, 5e-3)
}

// endregion

func TestChannels(t *testing.T) {
	ev, err := Read(extract)
	if err != nil {
		t.Fatal(err)
	}
	want := map[string][2]int{ // in the window 121 to 130 GeV, 2011 and 2012
		"4mu": {0, 3}, "4e": {1, 2}, "2e2mu": {0, 6},
	}
	for ch, w := range want {
		for i, year := range []int{2011, 2012} {
			n := 0
			for _, e := range ev {
				if e.Channel == ch && e.Year == year && 121 <= e.M && e.M < 130 {
					n++
				}
			}
			if n != w[i] {
				t.Errorf("%s %d: %d events, want %d", ch, year, n, w[i])
			}
		}
	}
}

// The sidebands of exr:prb-sideband-choice: narrow, 112 to 118 and 133 to 139 GeV, and wide, 100 to 118 and 133 to
// 151 GeV. Each gives b, and with it the tail of 12 or more, as the text prints them.
func TestOtherSidebands(t *testing.T) {
	ev, err := Read(extract)
	if err != nil {
		t.Fatal(err)
	}
	narrow := Count(ev, 112, 118) + Count(ev, 133, 139)
	wide := Count(ev, 100, 118) + Count(ev, 133, 151)
	if narrow != 3 || wide != 18 {
		t.Fatalf("narrow %d, wide %d events, want 3 and 18", narrow, wide)
	}
	b, _ := Sideband(narrow, 12, 9)
	near(t, "b narrow", b, 2.25, 1e-12)
	near(t, "tail narrow", Tail(12, b), 4.466e-6, 5e-10)
	b, _ = Sideband(wide, 36, 9)
	near(t, "b wide", b, 4.5, 1e-12)
	near(t, "tail wide", Tail(12, b), 0.0024043, 5e-8)
}

// One of the 37 bins of 3 GeV from 70 to 181 GeV holding 7 or more, if each held background of mean 1.4 alone.
func TestAnyBin(t *testing.T) {
	p := Tail(7, 1.4)
	near(t, "P(7 or more | 1.4)", p, 0.00062231, 5e-9)
	near(t, "P(7 | 1.4)", Poisson(7, 1.4), 0.00051577, 5e-9)
	near(t, "any of 37", 1-math.Pow(1-p, 37), 0.02277, 5e-6)
}
