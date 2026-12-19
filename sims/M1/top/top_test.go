package main

import (
	"bytes"
	"encoding/json"
	"math"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// wheel is the bicycle wheel of ex:bicycle-wheel-precession.
func wheel() Top {
	return Top{M: 2.0, L: 0.20, I1: 2.0 * (0.09/2 + 0.04), I3: 2.0 * 0.09, G: 9.81}
}

// TestConserved checks that RK4 keeps the energy and the two momenta, which the equations of motion do not use.
func TestConserved(t *testing.T) {
	tp := wheel()
	for _, s0 := range []State{Release(math.Pi/2, 20, 0), Release(math.Pi/2, 20, -tp.Slow(20)), Release(1.0, 8, 0.5)} {
		per, _ := tp.Quad(math.Pi/2, 20, 2000)
		tr := tp.Measure(s0, per, 5, 2000)
		if tr.MaxE > 1e-9 || tr.MaxPPhi > 1e-9 || tr.MaxPPsi > 1e-12 {
			t.Errorf("%+v: energy %.2e, p_phi %.2e, p_psi %.2e", s0, tr.MaxE, tr.MaxPPhi, tr.MaxPPsi)
		}
	}
}

// TestAgainstIntegrals checks the largest tilt, the period and the mean precession rate of the integration against
// the root of the cubic and the integrals of Quad, from slow to fast spin.
func TestAgainstIntegrals(t *testing.T) {
	tp := wheel()
	for _, w3 := range []float64{5, 12, 30, 62.8} {
		per, mean := tp.Quad(math.Pi/2, w3, 4000)
		tr := tp.Measure(Release(math.Pi/2, w3, 0), per, 6, 2000)
		_, bound := tp.Bounds(math.Pi/2, w3)
		if tr.Cusps != 6 || math.Abs(tr.ThetaMax-bound) > 1e-7 || math.Abs(tr.Period/per-1) > 1e-7 ||
			math.Abs(tr.Mean/mean-1) > 1e-7 || math.Abs(tr.ThetaMin-math.Pi/2) > 1e-9 {
			t.Errorf("omega3 %g: cusps %d, theta max %.9f against %.9f, period %.9f against %.9f, mean %.9f against "+
				"%.9f", w3, tr.Cusps, tr.ThetaMax, bound, tr.Period, per, tr.Mean, mean)
		}
	}
}

// TestFastLimit checks that the mean rate tends to M g d/(I3 omega3) and the period to 2 pi I1/(I3 omega3) as the
// spin grows, and that the dip tends to 2 M g d I1/(I3 omega3)^2 (in cos(theta), let go level).
func TestFastLimit(t *testing.T) {
	tp := wheel()
	last := math.Inf(1)
	for _, w3 := range []float64{10, 20, 40, 80, 160, 320} {
		per, mean := tp.Quad(math.Pi/2, w3, 4000)
		r := math.Abs(mean/tp.Slow(w3) - 1)
		if r >= last {
			t.Errorf("omega3 %g: |mean/slow - 1| = %.3e does not fall", w3, r)
		}
		last = r
		if w3 >= 80 {
			fast := 2 * math.Pi * tp.I1 / (tp.I3 * w3)
			_, th1 := tp.Bounds(math.Pi/2, w3)
			dip := -math.Cos(th1)
			est := 2 * tp.M * tp.G * tp.L * tp.I1 / (tp.I3 * w3 * tp.I3 * w3)
			if r > 0.01 || math.Abs(per/fast-1) > 0.01 || math.Abs(dip/est-1) > 0.01 {
				t.Errorf("omega3 %g: mean/slow %.6f, period/fast %.6f, dip/estimate %.6f", w3, mean/tp.Slow(w3),
					per/fast, dip/est)
			}
		}
	}
}

// TestOrder checks that the error of RK4 falls as h^4.
func TestOrder(t *testing.T) {
	tp := wheel()
	s0 := Release(math.Pi/2, 20, 0)
	end := func(n int) State {
		return tp.Run(s0, 0.3, 0.3/float64(n), func(State, float64) {})
	}
	ref := end(6400)
	e1, e2 := math.Abs(end(100).Ph-ref.Ph), math.Abs(end(200).Ph-ref.Ph)
	if p := math.Log2(e1 / e2); p < 3.7 || p > 4.3 {
		t.Errorf("order %.3f (errors %.3e, %.3e)", p, e1, e2)
	}
}

// TestPushLoops checks that a push back against the precession makes phi' change sign (the loops) while the mean
// rate stays forward.
func TestPushLoops(t *testing.T) {
	tp := wheel()
	s := Release(math.Pi/2, 20, -tp.Slow(20))
	lo, hi := math.Inf(1), math.Inf(-1)
	tp.Run(s, 2, 1e-4, func(s State, _ float64) {
		lo, hi = math.Min(lo, s.DPh), math.Max(hi, s.DPh)
	})
	end := tp.Run(s, 2, 1e-4, func(State, float64) {})
	if lo >= 0 || hi <= 0 || end.Ph <= 0 {
		t.Errorf("phi' from %.4f to %.4f, phi %.4f after 2 s", lo, hi, end.Ph)
	}
}

// TestRunWritesOut runs the command with few steps and checks the files and the summary.
func TestRunWritesOut(t *testing.T) {
	dir := t.TempDir()
	var w bytes.Buffer
	if err := run([]string{"-wstep", "25", "-periods", "4", "-steps", "400", "-out", dir}, &w); err != nil {
		t.Fatal(err)
	}
	for _, f := range []string{"rate.csv", "path-fast.csv", "path-slow.csv", "path-push.csv", "summary.json"} {
		if _, err := os.Stat(filepath.Join(dir, f)); err != nil {
			t.Error(err)
		}
	}
	var sum Summary
	b, err := os.ReadFile(filepath.Join(dir, "summary.json"))
	if err != nil {
		t.Fatal(err)
	}
	if err := json.Unmarshal(b, &sum); err != nil {
		t.Fatal(err)
	}
	if sum.Rows != 4 || len(sum.Paths) != 3 || math.Abs(sum.I1-0.17) > 1e-12 || math.Abs(sum.I3-0.18) > 1e-12 ||
		sum.MaxMean > 1e-4 || math.Abs(sum.Paths[0].Slow-0.347) > 5e-4 {
		t.Errorf("summary %+v", sum)
	}
	if !strings.Contains(w.String(), "path-fast.csv") {
		t.Errorf("output %q", w.String())
	}
	if err := run([]string{"-theta0", "180"}, &w); err == nil {
		t.Error("theta0 180 is accepted")
	}
}
