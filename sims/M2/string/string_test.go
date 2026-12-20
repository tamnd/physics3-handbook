package main

import (
	"bytes"
	"encoding/json"
	"math"
	"os"
	"path/filepath"
	"testing"
)

// TestDAlembert checks that the scheme at r = 1 gives d'Alembert's solution to round-off, and that at r = 0.5 the
// error falls as h^2.
func TestDAlembert(t *testing.T) {
	f := Gauss(0.5, 0.04)
	s := String{N: 200, L: 1, C: 1, R: 1}
	if _, e := dalembert(s, f, 60); e > 1e-13 {
		t.Errorf("r = 1: error %.3e", e)
	}
	e1 := func(n int) float64 {
		s := String{N: n, L: 1, C: 1, R: 0.5}
		_, e := dalembert(s, f, int(math.Round(0.3/s.K())))
		return e
	}
	if p := math.Log2(e1(400) / e1(800)); math.Abs(p-2) > 0.1 {
		t.Errorf("order at r = 0.5: %g", p)
	}
}

// TestEnergy checks that the energy of the scheme stays constant to round-off for r <= 1, with fixed and with free
// ends, from a start with a velocity.
func TestEnergy(t *testing.T) {
	for _, r := range []float64{0.3, 0.9, 1} {
		for _, ends := range [][2]End{{Fixed, Fixed}, {Free, Free}, {Fixed, Free}} {
			s := String{N: 80, L: 1, C: 1, R: r, Left: ends[0], Right: ends[1]}
			y0 := s.Sample(func(x float64) float64 { return math.Sin(3*x) + x*x })
			v0 := s.Sample(func(x float64) float64 { return math.Cos(7 * x) })
			s.clamp(y0)
			s.clamp(v0)
			prev, cur := y0, s.Start(y0, v0)
			k0, p0 := s.Energy(prev, cur)
			for st := 0; st < 2000; st++ {
				prev, cur = cur, s.Step(prev, cur)
			}
			k1, p1 := s.Energy(prev, cur)
			if math.Abs((k1+p1)/(k0+p0)-1) > 1e-12 {
				t.Errorf("r = %g, ends %v: energy %g to %g", r, ends, k0+p0, k1+p1)
			}
		}
	}
}

// TestModes checks that a sine mode with fixed ends moves as cos(omega t) with the omega of the scheme, and that
// omega is n pi c/L at r = 1.
func TestModes(t *testing.T) {
	for _, r := range []float64{1, 0.7} {
		s := String{N: 30, L: 1, C: 1, R: r}
		for _, n := range []int{1, 5, 29} {
			w := s.ModeOmega(n)
			mode := s.Sample(func(x float64) float64 { return math.Sin(float64(n) * math.Pi * x) })
			prev := mode
			cur := make([]float64, len(mode))
			for j := range cur {
				cur[j] = math.Cos(w*s.K()) * mode[j]
			}
			for st := 2; st <= 500; st++ {
				prev, cur = cur, s.Step(prev, cur)
			}
			for j := range cur {
				if math.Abs(cur[j]-math.Cos(500*w*s.K())*mode[j]) > 1e-10 {
					t.Fatalf("r = %g, mode %d: %g against %g", r, n, cur[j], math.Cos(500*w*s.K())*mode[j])
				}
			}
			if r == 1 && math.Abs(w-float64(n)*math.Pi) > 1e-12 {
				t.Errorf("mode %d at r = 1: omega %g", n, w)
			}
		}
	}
}

// TestGrowth checks that the highest mode grows by the factor Growth in each step when r > 1, and that no mode
// grows when r <= 1.
func TestGrowth(t *testing.T) {
	s := String{N: 30, L: 1, C: 1, R: 1.05}
	n := 29
	mode := s.Sample(func(x float64) float64 { return math.Sin(float64(n) * math.Pi * x) })
	y1 := s.Start(mode, make([]float64, len(mode)))
	prev, cur := mode, y1
	var a []float64
	for st := 0; st < 60; st++ {
		prev, cur = cur, s.Step(prev, cur)
		a = append(a, maxAbs(cur))
	}
	if g := math.Pow(a[59]/a[39], 1.0/20); math.Abs(g/s.Growth(n)-1) > 1e-6 {
		t.Errorf("growth %g against %g", g, s.Growth(n))
	}
	if (String{N: 30, L: 1, C: 1, R: 1}).Growth(29) != 1 {
		t.Error("a mode grows at r = 1")
	}
}

// TestEnds checks the reflections against the exact motion: a pulse comes back from a free end upright, with the
// height 2 at the end, and from a fixed end upside down.
func TestEnds(t *testing.T) {
	s := String{N: 200, L: 1, C: 1, R: 1, Left: Fixed, Right: Free}
	f := Gauss(0.3, 0.04)
	exact := Travel(f, 1, 1, Fixed, Free)
	prev := s.Sample(func(x float64) float64 { return exact(x, 0) })
	cur := s.Sample(func(x float64) float64 { return exact(x, s.K()) })
	peak, maxErr := 0.0, 0.0
	for st := 1; st < 400; st++ {
		for j := range cur {
			maxErr = math.Max(maxErr, math.Abs(cur[j]-exact(s.X(j), float64(st)*s.K())))
		}
		prev, cur = cur, s.Step(prev, cur)
		peak = math.Max(peak, cur[200])
	}
	if maxErr > 1e-10 || math.Abs(peak-2) > 1e-6 {
		t.Errorf("error %g, free end peak %g", maxErr, peak)
	}
	if math.Abs(cur[60]+1) > 1e-6 || math.Abs(exact(0.65, 0.35)-f(0.3)) > 1e-12 {
		t.Errorf("the pulse comes back with height %g", cur[60])
	}
}

// TestPluck checks the coefficients of the pluck against a numerical integral, and the mode energies of a pluck at
// the middle: 8/pi^2 in mode 1, nothing in the even modes.
func TestPluck(t *testing.T) {
	f := Pluck(1, 0.3, 1)
	for _, n := range []int{1, 2, 7} {
		v := 0.0
		m := 20000
		for i := 0; i < m; i++ {
			x := (float64(i) + 0.5) / float64(m)
			v += 2 * f(x) * math.Sin(float64(n)*math.Pi*x) / float64(m)
		}
		if math.Abs(v-PluckCoef(n, 1, 0.3, 1)) > 1e-8 {
			t.Errorf("b_%d = %g against %g", n, v, PluckCoef(n, 1, 0.3, 1))
		}
	}
	s := String{N: 200, L: 1, C: 1, R: 1}
	y0 := s.Sample(Pluck(1, 0.5, 1))
	e := s.StaticEnergy(y0)
	if math.Abs(e-2) > 1e-12 {
		t.Errorf("energy of the pluck %g, want 2", e)
	}
	if f1 := s.ModeEnergy(y0, 1) / e; math.Abs(f1-8/(math.Pi*math.Pi)) > 1e-4 {
		t.Errorf("mode 1 has %g of the energy", f1)
	}
	if f2 := s.ModeEnergy(y0, 2) / e; f2 > 1e-20 {
		t.Errorf("mode 2 has %g of the energy", f2)
	}
}

// TestRunWritesOut runs the command with a coarse grid and checks the files and the summary.
func TestRunWritesOut(t *testing.T) {
	dir := t.TempDir()
	var w bytes.Buffer
	if err := run([]string{"-n", "120", "-out", dir}, &w); err != nil {
		t.Fatal(err)
	}
	for _, f := range []string{"pulse.csv", "converge.csv", "courant.csv", "ends.csv", "pluck.csv", "pluck_modes.csv",
		"modes.csv", "summary.json"} {
		if _, err := os.Stat(filepath.Join(dir, f)); err != nil {
			t.Error(err)
		}
	}
	b, err := os.ReadFile(filepath.Join(dir, "summary.json"))
	if err != nil {
		t.Fatal(err)
	}
	var sum Summary
	if err := json.Unmarshal(b, &sum); err != nil {
		t.Fatal(err)
	}
	if sum.PulseErr[0] > 1e-13 || sum.PluckErr > 1e-13 || sum.EndsErr > 1e-12 || math.Abs(sum.FixedReturn+1) > 1e-6 ||
		sum.EnergyDrift[0] > 1e-12 || sum.EnergyDrift[2] < 1 {
		t.Errorf("summary %+v", sum)
	}
	for _, bad := range [][]string{{"-n", "30"}, {"-pluck", "0.123"}, {"-r", "1,x"}} {
		if err := run(append(bad, "-out", dir), &w); err == nil {
			t.Errorf("%v is accepted", bad)
		}
	}
}
