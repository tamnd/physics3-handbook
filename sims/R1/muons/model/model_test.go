package model

import (
	"math"
	"testing"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s is %.12g, want %.12g within %g", what, got, want, tol)
	}
}

// The least loss in air is 1.815 MeV cm^2/g near beta gamma = 3.6 (the tables of the Particle Data Group).
func TestLeastLoss(t *testing.T) {
	best, at := math.Inf(1), 0.0
	for x := 50.0; x < 5000; x += 1 {
		if l := Loss(x); l < best {
			best, at = l, x
		}
	}
	near(t, "the least loss", best, 1.815, 0.01)
	near(t, "beta gamma there", Momentum(at)/M, 3.6, 0.6)
	if Loss(10) < 2*best {
		t.Errorf("a slow muon of 10 MeV loses %.3g MeV cm^2/g, want more than twice the least", Loss(10))
	}
}

// With no loss of energy the chance of survival is exp(-L/(beta gamma c tau)), or exp(-L/(beta c tau)) with no
// dilation, and the two lengths differ by gamma.
func TestOneSpeed(t *testing.T) {
	for _, x := range []float64{10, 300, 1000, 3000} {
		q := Path{X: 12, Rho: 1.2e-3, Lossless: true}
		g := (x + M) / M
		b := math.Sqrt(1 - 1/(g*g))
		for _, dil := range []bool{true, false} {
			l := b * C * Tau
			if dil {
				l *= g
			}
			e, s, ok := q.Cross(x, dil, 7)
			if !ok || e != x {
				t.Fatalf("a muon of %g MeV with no loss ends at %g MeV", x, e)
			}
			near(t, "the survival over 100 m", s/math.Exp(-100/l), 1, 1e-12)
		}
		near(t, "the ratio of the lengths", Length(x, true)/Length(x, false), g, 1e-12)
	}
}

// A muon of 1 GeV loses about 2 MeV per g/cm^2, 24 MeV in 100 m of air, and the midpoint rule has the order 2.
func TestLossAlongPath(t *testing.T) {
	q := Path{X: 12, Rho: 1.2e-3}
	e, _, ok := q.Cross(1000, true, 40)
	if !ok {
		t.Fatal("a muon of 1 GeV stops in 100 m of air")
	}
	near(t, "the loss of 1 GeV in 12 g/cm^2", 1000-e, 24, 1.5)
	fine, _, _ := Path{X: 60, Rho: 1.2e-3}.Cross(200, true, 4096)
	err := func(n int) float64 {
		x, _, _ := Path{X: 60, Rho: 1.2e-3}.Cross(200, true, n)
		return math.Abs(x - fine)
	}
	near(t, "the ratio of the errors", err(16)/err(32), 4, 0.5)
	if _, _, ok := (Path{X: 12, Rho: 1.2e-3}).Cross(10, true, 40); ok {
		t.Error("a muon of 10 MeV crosses 12 g/cm^2")
	}
	if e, ok := Slab(1000, 46, 40); !ok || math.Abs(1000-e-46*2) > 6 {
		t.Errorf("a slab of 46 g/cm^2 leaves %g MeV of 1 GeV", e)
	}
}

// The vertical intensity above 1 GeV/c is about 70 /(m^2 s sr), and a flat detector sees about one muon in each
// cm^2 each minute (the Particle Data Group).
func TestSpectrum(t *testing.T) {
	sum, n := 0.0, 20000
	lo, hi := 0.0, 3.0
	for k := 0; k < n; k++ {
		y := lo + (float64(k)+0.5)*(hi-lo)/float64(n)
		p := math.Pow(10, y)
		sum += Vertical(p) * p * math.Ln10 * (hi - lo) / float64(n)
	}
	near(t, "the vertical intensity above 1 GeV/c in /(m^2 s sr)", 1e4*sum, 70, 10)
	top := Site{H: 0, Rho: 1.2e-3, Threshold: 5}.Predict().Top
	near(t, "the counts in each cm^2 each minute", 60*top, 1, 0.25)
}

// With no air between the places every ratio is 1; with air, the decays without dilation take many more muons,
// and the loss of energy stops a few.
func TestPredict(t *testing.T) {
	p := Site{H: 0, Rho: 1.2e-3, Threshold: 5}.Predict()
	for _, x := range []float64{p.Dilated, p.Newton, p.NoLoss} {
		near(t, "a ratio with no air", x, 1, 1e-12)
	}
	near(t, "the fraction that stops with no air", p.Stops, 0, 0)
	q := Site{H: 100, Rho: 1.2e-3, Threshold: 5}.Predict()
	if !(q.Newton < 0.9 && q.Dilated > 0.97 && q.NoLoss > q.Dilated && q.Stops > 0 && q.Stops < 0.02) {
		t.Errorf("over 100 m: %+v", q)
	}
	near(t, "the lost fraction with dilation over the stopped and decayed ones", 1-q.Dilated, q.Stops+(1-q.NoLoss), 0.002)
	// one floor of concrete, 46 g/cm^2, stops a few muons more; thirty floors stop a large part
	one := Site{H: 100, Rho: 1.2e-3, Above: 46, Threshold: 5}.Predict()
	many := Site{H: 100, Rho: 1.2e-3, Above: 30 * 46, Threshold: 5}.Predict()
	if !(one.Dilated < q.Dilated-0.002 && many.Dilated < 0.8) {
		t.Errorf("one slab of 46 g/cm^2 leaves the ratio %.4f and thirty %.4f, against %.4f in the open",
			one.Dilated, many.Dilated, q.Dilated)
	}
}
