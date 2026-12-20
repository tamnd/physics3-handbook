package main

import (
	"bytes"
	"encoding/json"
	"math"
	"os"
	"path/filepath"
	"testing"
)

// TestUniform checks that a pulse on one string moves one cell in each step with no change, that the energy stays
// constant, and the cell and the impedance.
func TestUniform(t *testing.T) {
	l := NewLine(4, 0.01, []Piece{{1, 100}})
	f := Gauss(40, 4)
	prev, cur := Start(len(l.X), f)
	k0, p0 := l.Energy(prev, cur, 0, 100)
	for st := 1; st < 20; st++ {
		prev, cur = cur, step(l, prev, cur)
	}
	for j := range cur {
		if math.Abs(cur[j]-f(float64(j-20))) > 1e-13 {
			t.Fatalf("node %d: %g against %g", j, cur[j], f(float64(j-20)))
		}
	}
	k1, p1 := l.Energy(prev, cur, 0, 100)
	if math.Abs((k1+p1)/(k0+p0)-1) > 1e-13 {
		t.Errorf("energy %g to %g", k0+p0, k1+p1)
	}
	// The cell is c k = 2 * 0.01, and the impedance sqrt(T mu) = 2.
	if math.Abs(l.X[100]-2) > 1e-12 || l.Z[0] != 2 {
		t.Errorf("length %g, impedance %g", l.X[100], l.Z[0])
	}
}

func step(l Line, prev, cur []float64) []float64 {
	next, _ := l.Step(prev, cur)
	return next
}

// TestJoin checks the reflected and the transmitted pulses at a join against the exact motion for several ratios
// of the impedances, and that their energies add up to the energy of the pulse.
func TestJoin(t *testing.T) {
	for _, q := range []float64{0.3, 1, 2, 7} {
		o := pulseRun(1, 0.01, 1, q*q, 0, 200, Gauss(100, 6), []int{200})
		r, tr := Reflect(1, q), Transmit(1, q)
		y := o.snaps[200]
		if math.Abs(y[100]-r) > 1e-12 || math.Abs(y[300]-tr) > 1e-12 {
			t.Errorf("Z2/Z1 = %g: R %g against %g, T %g against %g", q, y[100], r, y[300], tr)
		}
		k1, p1 := o.line.Energy(o.a, o.b, 0, 200)
		k2, p2 := o.line.Energy(o.a, o.b, 200, 400)
		if er, et := (k1+p1)/o.e0, (k2+p2)/o.e0; math.Abs(er-r*r) > 1e-9 || math.Abs(et-q*tr*tr) > 1e-9 {
			t.Errorf("Z2/Z1 = %g: energies %g and %g", q, er, et)
		}
		if o.drift > 1e-12 {
			t.Errorf("Z2/Z1 = %g: energy drift %g", q, o.drift)
		}
	}
}

// TestEnds checks the free end (the height 2 and R = 1), the fixed end (R = -1) and the dashpot, which reflects
// (Z - b)/(Z + b) and takes 1 - R^2 of the energy.
func TestEnds(t *testing.T) {
	f := Gauss(100, 6)
	fr := pulseRun(1, 0.01, 1, 0, 0, 200, f, []int{200})
	if math.Abs(fr.maxEndY-2) > 1e-12 || math.Abs(fr.snaps[200][100]-1) > 1e-12 {
		t.Errorf("free end: height %g, R %g", fr.maxEndY, fr.snaps[200][100])
	}
	fx := pulseRun(1, 0.01, 1, -1, 0, 200, f, []int{200})
	if math.Abs(fx.snaps[200][100]+1) > 1e-12 || fx.maxEndY != 0 {
		t.Errorf("fixed end: R %g", fx.snaps[200][100])
	}
	for _, b := range []float64{0.5, 1, 3} {
		o := pulseRun(1, 0.01, 1, 0, b, 200, f, []int{200})
		re := Reflect(1, b)
		if math.Abs(o.snaps[200][100]-re) > 1e-12 || math.Abs(o.lost/o.e0-(1-re*re)) > 1e-9 || o.drift > 1e-12 {
			t.Errorf("b = %g: R %g against %g, absorbed %g, drift %g", b, o.snaps[200][100], re, o.lost/o.e0,
				o.drift)
		}
	}
}

// TestLayer checks the reflection of a tone from a layer against the formula, and that a layer of a quarter
// wavelength with the impedance sqrt(Z1 Z3) reflects nothing.
func TestLayer(t *testing.T) {
	for _, m := range []int{0, 3, 5, 8} {
		r, drift := layerRun(1, 0.01, 1, 3, 9, 20, m)
		re := Layer(1, math.Sqrt(3), 3, 2*math.Pi*float64(m)/20)
		if math.Abs(r-re) > 1e-5 || drift > 1e-12 {
			t.Errorf("m = %d: %g against %g, drift %g", m, r, re, drift)
		}
	}
	if r := Layer(1, 2, 4, math.Pi/2); r > 1e-15 {
		t.Errorf("quarter wave: %g", r)
	}
	if r := Layer(1, 2, 4, 0); math.Abs(r-0.6) > 1e-15 {
		t.Errorf("no layer: %g", r)
	}
}

// TestAmplitude checks the projection on a sampled sine.
func TestAmplitude(t *testing.T) {
	y := make([]float64, 200)
	for j := range y {
		y[j] = 0.7 * math.Sin(2*math.Pi*float64(j)/20+0.4)
	}
	if a := Amplitude(y, 40, 20, 5); math.Abs(a-0.7) > 1e-14 {
		t.Errorf("amplitude %g", a)
	}
}

// TestRunWritesOut runs the command with a coarse grid and checks the files and the summary.
func TestRunWritesOut(t *testing.T) {
	dir := t.TempDir()
	var w bytes.Buffer
	if err := run([]string{"-n", "200", "-width", "0.05", "-period", "20", "-out", dir}, &w); err != nil {
		t.Fatal(err)
	}
	for _, f := range []string{"join.csv", "ratios.csv", "dashpot.csv", "layer.csv", "summary.json"} {
		if _, err := os.Stat(filepath.Join(dir, f)); err != nil {
			t.Error(err)
		}
	}
	b, err := os.ReadFile(filepath.Join(dir, "summary.json"))
	if err != nil {
		t.Fatal(err)
	}
	var s Summary
	if err := json.Unmarshal(b, &s); err != nil {
		t.Fatal(err)
	}
	if math.Abs(s.R+1.0/3) > 1e-12 || math.Abs(s.T-2.0/3) > 1e-12 || math.Abs(s.ER-1.0/9) > 1e-9 ||
		math.Abs(s.ET-8.0/9) > 1e-9 || s.JoinErr > 1e-12 || s.RatioErr > 1e-12 || s.DashErr > 1e-9 ||
		math.Abs(s.Matched) > 1e-12 || s.EnergyErr > 1e-12 || s.AtQuarter > 1e-5 || math.Abs(s.NoLayer-0.8) > 1e-5 {
		t.Errorf("summary %+v", s)
	}
	for _, bad := range [][]string{{"-n", "30"}, {"-period", "10"}, {"-ratios", "0,1"}, {"-width", "0.001"},
		{"-mu2", "-1"}} {
		if err := run(append(bad, "-out", dir), &w); err == nil {
			t.Errorf("%v is accepted", bad)
		}
	}
}
