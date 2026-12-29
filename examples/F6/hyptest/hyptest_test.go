// The tests of F6 Chapter 7, part 1. The p-value and the significance are first tested against their definitions
// and against toys, then the critical counts and the powers that the text prints, and last the scan of the CMS
// events of the extract. Each run of toys has its own seed, so the numbers come out the same at each run.
package hyptest

import (
	"math"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/physics3-handbook/examples/F6/counts"
)

const extract = "../../../data/F6/cms-higgs4l/extract/events.csv"

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.8g, want %.8g within %.2g", name, got, want, tol)
	}
}

func seed(k uint64) *rand.Rand { return rand.New(rand.NewPCG(2026, k)) }

// The log of the likelihood ratio is n ln(1 + s/b) - s: it grows by ln(1 + 8/4.2) = 1.0664 per count for s = 8, and
// it changes sign between 7 and 8 counts.
func TestLogRatio(t *testing.T) {
	near(t, "step", LogRatio(13, 4.2, 8)-LogRatio(12, 4.2, 8), 1.0664, 5e-5)
	near(t, "ln L(7)", LogRatio(7, 4.2, 8), -0.5355, 5e-5)
	near(t, "ln L(8)", LogRatio(8, 4.2, 8), 0.5308, 5e-5)
	near(t, "ln L(12)", LogRatio(12, 4.2, 8), 4.7962, 5e-5)
	// the ratio from the Poisson probabilities themselves
	for n := range 30 {
		want := math.Log(counts.Poisson(n, 12.2) / counts.Poisson(n, 4.2))
		near(t, "ln L", LogRatio(n, 4.2, 8), want, 1e-9)
	}
}

// The lemma of Neyman and Pearson for a count: of all the sets of counts from 0 to 20 (2^21 of them, each with the
// counts above 20 added), none whose probability on the background only is at most that of n >= 9 has more power
// against s = 8 than n >= 9 itself.
func TestNeymanPearson(t *testing.T) {
	const b, s, top = 4.2, 8.0, 21
	var p0, p1 [top]float64
	for n := range top {
		p0[n], p1[n] = counts.Poisson(n, b), counts.Poisson(n, b+s)
	}
	size, power := PValue(9, b), Power(9, b, s)
	tail0, tail1 := PValue(top, b), Power(top, b, s)
	best, region := 0.0, 0
	for set := range 1 << top {
		a, w := tail0, tail1
		for n := range top {
			if set>>n&1 == 1 {
				a += p0[n]
				w += p1[n]
			}
		}
		if a <= size+1e-15 && w > best {
			best, region = w, set
		}
	}
	if region != (1<<top)-(1<<9) {
		t.Errorf("the best region is %b, not the counts from 9", region)
	}
	near(t, "best power", best, power, 1e-12)
}

// p(12 | 4.2) = 0.0013739 and Z = 2.9946, against (12 - 4.2)/sqrt(4.2) = 3.806 from the Gaussian. Z and P invert
// each other, and P gives the p-values of 1 to 5 sigma.
func TestPValue(t *testing.T) {
	p := PValue(12, 4.2)
	near(t, "p", p, 0.0013738596, 1e-10)
	near(t, "Z", Z(p), 2.994637, 1e-6)
	near(t, "Gaussian", (12-4.2)/math.Sqrt(4.2), 3.806, 5e-4)
	for z := 0.5; z <= 6; z += 0.5 {
		near(t, "Z(P(z))", Z(P(z)), z, 1e-6)
	}
	for _, c := range []struct{ z, p float64 }{
		{1, 0.158655}, {2, 0.0227501}, {3, 0.00134990}, {4, 3.16712e-5}, {5, 2.86652e-7}} {
		near(t, "P", P(c.z), c.p, c.p*1e-5)
	}
	near(t, "ATLAS", Z(1.7e-9), 5.9, 0.05)
}

// A million toys on 4.2 give 1341 counts of 12 or more: p = 0.001341 +- 0.000037, within one error of the sum.
func TestToys(t *testing.T) {
	p, u := Toys(12, 4.2, 1_000_000, seed(7))
	near(t, "toys", p, 0.001341, 1e-9)
	near(t, "error", u, 0.0000366, 5e-7)
	if math.Abs(p-PValue(12, 4.2)) > 3*u {
		t.Errorf("toys %.6f +- %.6f against the sum %.6f", p, u, PValue(12, 4.2))
	}
}

// On a count the p-value takes only some values, so p <= alpha happens at most as often as alpha: for alpha = 0.05
// the test n >= 9 has the size 0.0279.
func TestUniform(t *testing.T) {
	r := seed(8)
	const k = 200_000
	var hits [3]int
	alphas := [3]float64{0.05, 0.01, 0.00135}
	for range k {
		p := PValue(counts.Draw(4.2, r), 4.2)
		for i, a := range alphas {
			if p <= a {
				hits[i]++
			}
		}
	}
	for i, a := range alphas {
		f := float64(hits[i]) / k
		want := PValue(Critical(4.2, a), 4.2)
		if f > a || math.Abs(f-want) > 4*math.Sqrt(want/k) {
			t.Errorf("alpha %g: fraction %.5f, size %.5f", a, f, want)
		}
	}
}

// The critical counts of the text for b = 4.2, their sizes, and their powers against s = 8.
func TestCritical(t *testing.T) {
	for _, c := range []struct {
		alpha       float64
		c           int
		size, power float64
	}{
		{0.05, 9, 0.02793, 0.8576}, {P(3), 13, 0.0004306, 0.4469}, {P(5), 19, 1.08e-7, 0.0428}} {
		got := Critical(4.2, c.alpha)
		if got != c.c {
			t.Errorf("alpha %g: c = %d, want %d", c.alpha, got, c.c)
		}
		near(t, "size", PValue(got, 4.2), c.size, c.size*1e-3)
		near(t, "power", Power(got, 4.2, 8), c.power, 5e-5)
	}
	// the power curve of the text at 3 and 5 sigma
	for _, c := range []struct{ s, p3, p5 float64 }{
		{2, 0.0113, 0.0000}, {4, 0.0739, 0.0009}, {6, 0.2278, 0.0087}, {10, 0.6609, 0.1288},
		{12, 0.8198, 0.2745}, {15, 0.9444, 0.5486}, {20, 0.9951, 0.8797}} {
		near(t, "power 3", Power(13, 4.2, c.s), c.p3, 5e-5)
		near(t, "power 5", Power(19, 4.2, c.s), c.p5, 5e-5)
	}
}

// For a Gaussian measurement the power at the level of 3 sigma is 1/2 when the true mean is 3 and 0.9772 when it
// is 5; at the level 0.05 and the mean 1.645 it is 1/2.
func TestGaussPower(t *testing.T) {
	near(t, "mu 3", GaussPower(3, P(3)), 0.5, 1e-12)
	near(t, "mu 5", GaussPower(5, P(3)), 0.97725, 1e-5)
	near(t, "mu 0", GaussPower(0, P(3)), P(3), 1e-12)
	near(t, "0.05", GaussPower(1.6448536, 0.05), 0.5, 1e-7)
}

// The scan of the CMS events: the window from 121 to 130 GeV holds 12 on 4.2, and the smallest p-value of the scan
// from 110 to 160 GeV is 0.000216 (Z = 3.52), for the window centred on 123 GeV with 13 events on 3.9.
func TestScan(t *testing.T) {
	ev, err := counts.Read(extract)
	if err != nil {
		t.Fatal(err)
	}
	pts := Scan(ev, 110, 160, 0.5)
	if len(pts) != 101 {
		t.Fatalf("%d points", len(pts))
	}
	at := pts[31]
	if at.M != 125.5 || at.N != 12 || at.Nsb != 14 {
		t.Errorf("125.5 GeV: %+v", at)
	}
	near(t, "p at 125.5", at.P, 0.0013738596, 1e-10)
	low := pts[0]
	for _, q := range pts {
		if q.P < low.P {
			low = q
		}
	}
	if low.M != 123 || low.N != 13 || low.Nsb != 13 {
		t.Errorf("the smallest p: %+v", low)
	}
	near(t, "smallest p", low.P, 0.0002156, 5e-8)
	near(t, "its Z", Z(low.P), 3.52, 0.005)
}
