// The tests of F6 Chapter 1, part 2. Each method is first run on simulated data whose answer is known: Gaussian
// noise, a decay of known mass seen from a moving frame, a peak of known width. Then it is run on the numbers that
// the text prints, the noise of LIGO and the CMS events.
package fourlep

import (
	"bufio"
	"math"
	"math/rand/v2"
	"os"
	"strconv"
	"strings"
	"testing"

	"github.com/tamnd/physics3-handbook/examples/F6/counts"
)

const (
	events = "../../../data/F6/cms-higgs4l/extract/events.csv"
	noise  = "../../../data/F6/gwosc-gw150914/extract/hist.csv"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.8g, want %.8g within %.2g", name, got, want, tol)
	}
}

// The tail of 12 or more on a background of 4.2, and its Gaussian
// approximations with and without the half count.
func TestGaussApprox(t *testing.T) {
	z := (12 - 4.2) / math.Sqrt(4.2)
	near(t, "z", z, 3.806, 5e-4)
	near(t, "GaussTail(z)", GaussTail(z), 7.06e-5, 5e-7)
	near(t, "GaussApprox(12, 4.2)", GaussApprox(12, 4.2), 1.84e-4, 5e-7)
	near(t, "Sigmas(0.0013739)", Sigmas(0.0013739), 2.995, 5e-4)
	near(t, "Sigmas(GaussTail(5))", Sigmas(GaussTail(5)), 5, 1e-9)
	near(t, "GaussTail(5)", GaussTail(5), 2.87e-7, 5e-10)
	near(t, "two-sided beyond 5", 2*GaussTail(5), 5.73e-7, 5e-10)
	// the count 3.8 standard deviations above the mean: the ratio falls as the mean grows
	for _, c := range []struct {
		n     int
		mu, r float64
	}{{12, 4.2, 7.47}, {138, 100, 2.08}, {1121, 1000, 1.31}} {
		near(t, "the count", float64(c.n), math.Ceil(c.mu+3.8*math.Sqrt(c.mu)), 0)
		near(t, "Poisson over Gauss", counts.Tail(c.n, c.mu)/GaussApprox(c.n, c.mu), c.r, 0.005)
	}
}

// region toys
// Simulated Gaussian noise: the robust sigma is the standard deviation,
// and the counts beyond 1 to 4 standard deviations are those of Expected.
func TestNoiseToys(t *testing.T) {
	const n = 1000000
	r := rand.New(rand.NewPCG(5, 0))
	x := make([]float64, n)
	for i := range x {
		x[i] = 2.5 * r.NormFloat64()
	}
	s := RobustSigma(x)
	near(t, "RobustSigma", s, 2.5, 0.01)
	for k := 1.0; k <= 4; k++ {
		obs := 0.0
		for _, v := range x {
			if math.Abs(v) >= k*s {
				obs++
			}
		}
		want := 2 * Expected(n, k, math.Inf(1))
		near(t, "beyond "+strconv.Itoa(int(k)), obs, want, 5*math.Sqrt(want))
	}
}

// endregion

// region ligo
// The whitened strain of LIGO Hanford: in the core the counts are those of
// a Gaussian, and beyond 6 standard deviations they are not.
func TestLIGO(t *testing.T) {
	f, err := os.Open(noise)
	if err != nil {
		t.Fatal(err)
	}
	defer f.Close()
	sc := bufio.NewScanner(f)
	sc.Scan() // the header lo,hi,count
	var lo, cnt []float64
	n := 0
	for sc.Scan() {
		p := strings.Split(sc.Text(), ",")
		a, _ := strconv.ParseFloat(p[0], 64)
		c, _ := strconv.Atoi(p[2])
		lo, cnt, n = append(lo, a), append(cnt, float64(c)), n+c
	}
	if n != 16711680 {
		t.Fatalf("%d samples, want 16711680", n)
	}
	beyond := func(k float64) float64 { // the samples with |z| >= k
		s := 0.0
		for i, a := range lo {
			if a >= k || a+0.25 <= -k {
				s += cnt[i]
			}
		}
		return s
	}
	for _, c := range []struct{ k, obs float64 }{{1, 5301151}, {2, 760227}, {3, 45409}, {4, 1145}, {5, 9},
		{6, 3}, {8, 3}} {
		if got := beyond(c.k); got != c.obs {
			t.Errorf("beyond %g: %g samples, want %g", c.k, got, c.obs)
		}
	}
	near(t, "Gaussian beyond 3", 2*Expected(n, 3, math.Inf(1)), 45118, 0.5)
	near(t, "Gaussian beyond 5", 2*Expected(n, 5, math.Inf(1)), 9.58, 0.005)
	near(t, "Gaussian beyond 6", 2*Expected(n, 6, math.Inf(1)), 0.033, 0.0005)
	near(t, "Gaussian beyond 8", 2*Expected(n, 8, math.Inf(1)), 2.1e-8, 5e-10)
}

// endregion

// region boost
// A particle of mass 91.19 GeV decays at rest to two leptons of negligible
// mass, back to back. Seen from a frame moving along z, the energies and
// momenta change, and Mass still gives 91.19.
func TestMassBoost(t *testing.T) {
	const m = 91.19
	r := rand.New(rand.NewPCG(11, 0))
	for range 1000 {
		ct := 2*r.Float64() - 1 // the direction of the first lepton, uniform on the sphere
		st, phi := math.Sqrt(1-ct*ct), 2*math.Pi*r.Float64()
		px, py, pz := m/2*st*math.Cos(phi), m/2*st*math.Sin(phi), m/2*ct
		beta := 0.99 * (2*r.Float64() - 1)
		g := 1 / math.Sqrt(1-beta*beta)
		boost := func(e, pz float64) (float64, float64) { return g * (e + beta*pz), g * (pz + beta*e) }
		e1, z1 := boost(m/2, pz)
		e2, z2 := boost(m/2, -pz)
		got := Mass(Lepton{13, e1, px, py, z1}, Lepton{-13, e2, -px, -py, z2})
		near(t, "Mass after a boost", got, m, 1e-9)
	}
}

// endregion

// region cms
// The CMS events: the mass rebuilt from the four leptons agrees with the
// column M to 0.01 GeV, and the counts of the text come out again.
func TestCMS(t *testing.T) {
	evs, err := Read(events)
	if err != nil {
		t.Fatal(err)
	}
	if len(evs) != 278 {
		t.Fatalf("%d events, want 278", len(evs))
	}
	m := make([]float64, len(evs))
	for i, e := range evs {
		m[i] = Mass(e.Leptons[:]...)
		if math.Abs(m[i]-e.M) > 0.01 {
			t.Errorf("event %d: rebuilt %.3f, printed %.3f", e.Number, m[i], e.M)
		}
	}
	for _, c := range []struct {
		lo, hi float64
		want   int
	}{{70, 181, 102}, {121, 130, 12}, {103, 118, 3}, {133, 148, 11}, {80, 100, 47}} {
		if got := Count(m, c.lo, c.hi); got != c.want {
			t.Errorf("Count(%g, %g) = %d, want %d", c.lo, c.hi, got, c.want)
		}
	}
	h := Hist(m, 80, 2, 10)
	want := []int{0, 0, 3, 7, 8, 13, 7, 4, 5, 0}
	for i := range h {
		if h[i] != want[i] {
			t.Errorf("Hist bin %d: %d, want %d", i, h[i], want[i])
		}
	}
}

// endregion

// A file without one of the columns is an error, not a wrong number.
func TestMissingColumn(t *testing.T) {
	b, err := os.ReadFile(events)
	if err != nil {
		t.Fatal(err)
	}
	path := t.TempDir() + "/bad.csv"
	if err := os.WriteFile(path, []byte(strings.Replace(string(b), ",E3,", ",X3,", 1)), 0o644); err != nil {
		t.Fatal(err)
	}
	if _, err := Read(path); err == nil || !strings.Contains(err.Error(), "no column E3") {
		t.Errorf("Read of a file without E3: %v, want an error that names the column", err)
	}
}

// The event of the worked example: four muons of 2012 with the mass
// 125.34 GeV, and the mass of each muon by itself, which is near zero.
func TestOneEvent(t *testing.T) {
	evs, err := Read(events)
	if err != nil {
		t.Fatal(err)
	}
	for _, e := range evs {
		if e.Run != 199319 || e.Number != 1203594102 {
			continue
		}
		var se, px, py, pz float64
		for _, l := range e.Leptons {
			se, px, py, pz = se+l.E, px+l.Px, py+l.Py, pz+l.Pz
			near(t, "the mass of one muon", Mass(l), 0.1057, 0.15)
		}
		near(t, "sum E", se, 141.85, 0.005)
		near(t, "sum px", px, -12.01, 0.005)
		near(t, "sum py", py, 15.87, 0.005)
		near(t, "sum pz", pz, -63.36, 0.005)
		near(t, "E^2", se*se, 20121, 0.5)
		near(t, "p^2", px*px+py*py+pz*pz, 4410, 0.5)
		near(t, "M", Mass(e.Leptons[:]...), 125.34, 0.005)
		return
	}
	t.Fatal("the event 1203594102 of run 199319 is missing")
}

// region width
// A peak of known shape: Breit-Wigner numbers of the width 2.4955 GeV,
// drawn by inversion, plus a Gaussian smear of 1.5 GeV. The robust sigma
// of the events from 80 to 100 GeV is near 2.47 GeV, and for 47 events it
// scatters by about 0.45 GeV.
func TestPeakToys(t *testing.T) {
	const mz, gz, sdet = 91.1876, 2.4955, 1.5
	r := rand.New(rand.NewPCG(13, 0))
	draw := func(smear float64) float64 {
		for {
			x := mz + gz/2*math.Tan(math.Pi*(r.Float64()-0.5)) + smear*r.NormFloat64()
			if 80 <= x && x < 100 {
				return x
			}
		}
	}
	big := func(smear float64) float64 {
		x := make([]float64, 400000)
		for i := range x {
			x[i] = draw(smear)
		}
		return RobustSigma(x)
	}
	near(t, "the natural line by itself", big(0), 1.63, 0.01)
	near(t, "with a smear of 1.5 GeV", big(sdet), 2.47, 0.01)
	var s, s2 float64
	const toys = 4000
	for range toys {
		x := make([]float64, 47)
		for i := range x {
			x[i] = draw(sdet)
		}
		v := RobustSigma(x)
		s, s2 = s+v, s2+v*v
	}
	mean := s / toys
	near(t, "the scatter for 47 events", math.Sqrt(s2/toys-mean*mean), 0.45, 0.03)
}

// endregion

// The Z peak of the CMS events: its robust sigma and its standard deviation.
func TestZPeak(t *testing.T) {
	evs, err := Read(events)
	if err != nil {
		t.Fatal(err)
	}
	var z []float64
	for _, e := range evs {
		if 80 <= e.M && e.M < 100 {
			z = append(z, e.M)
		}
	}
	near(t, "robust sigma", RobustSigma(z), 2.494, 5e-4)
	var s, s2 float64
	for _, v := range z {
		s, s2 = s+v, s2+v*v
	}
	n := float64(len(z))
	near(t, "mean", s/n, 90.85, 0.005)
	near(t, "standard deviation", math.Sqrt((s2-s*s/n)/(n-1)), 3.35, 0.005)
}
