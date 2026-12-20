package main

import (
	"bytes"
	"encoding/json"
	"math"
	"os"
	"path/filepath"
	"testing"
)

const w0 = 2 * math.Pi

// TestExact checks that the exact motion starts at x0, v0 and solves x” + gamma x' + w0^2 x = 0 in the three
// regimes, and that it is continuous through critical damping.
func TestExact(t *testing.T) {
	for _, g := range []float64{0, 0.3, 1.9, 2, 2.1, 4} {
		o := Osc{W0: w0, Gamma: g * w0}
		x, v := o.Exact(0.7, -1.3, 0)
		if math.Abs(x-0.7) > 1e-14 || math.Abs(v+1.3) > 1e-13 {
			t.Errorf("gamma/w0 = %g: start (%g, %g)", g, x, v)
		}
		for _, tt := range []float64{0.1, 0.37, 1.2} {
			d := 1e-4
			xm, _ := o.Exact(0.7, -1.3, tt-d)
			x0, v0 := o.Exact(0.7, -1.3, tt)
			xp, _ := o.Exact(0.7, -1.3, tt+d)
			if r := (xp-2*x0+xm)/(d*d) + o.Gamma*v0 + w0*w0*x0; math.Abs(r) > 1e-4 {
				t.Errorf("gamma/w0 = %g, t = %g: residual %g", g, tt, r)
			}
			if dv := (xp-xm)/(2*d) - v0; math.Abs(dv) > 1e-6 {
				t.Errorf("gamma/w0 = %g, t = %g: v differs from dx/dt by %g", g, tt, dv)
			}
		}
	}
	for _, e := range []float64{1e-7, -1e-7} {
		xa, _ := Osc{W0: w0, Gamma: 2 * w0 * (1 + e)}.Exact(1, 0, 0.5)
		xc, _ := Osc{W0: w0, Gamma: 2 * w0}.Exact(1, 0, 0.5)
		if math.Abs(xa-xc) > 1e-6 {
			t.Errorf("not continuous at critical damping: %g against %g", xa, xc)
		}
	}
}

// TestRK4 checks the run against the exact motion and the energy balance E + W = E0.
func TestRK4(t *testing.T) {
	h := 1.0 / 1000
	for _, g := range []float64{0.05, 0.5, 2, 4} {
		o := Osc{W0: w0, Gamma: g * w0}
		m := Model{W0: w0, Drag: Linear(o.Gamma)}
		st, _ := m.Run(State{X: 1}, h, 5000)
		e0 := m.Energy(st[0])
		for k, s := range st {
			x, v := o.Exact(1, 0, float64(k)*h)
			if math.Abs(s.X-x) > 1e-9 || math.Abs(s.V-v) > 1e-8 {
				t.Fatalf("gamma/w0 = %g, step %d: (%g, %g) against (%g, %g)", g, k, s.X, s.V, x, v)
			}
			if b := math.Abs(m.Energy(s) + s.W - e0); b > 1e-9*e0 {
				t.Fatalf("gamma/w0 = %g, step %d: energy balance off by %g", g, k, b)
			}
		}
	}
}

// TestDecrement checks the log decrement pi gamma/omega_d, the cycles sqrt(Q^2 - 1/4) to fall by e^{-pi} and the
// period 2 pi/omega_d through run.
func TestDecrement(t *testing.T) {
	dir := t.TempDir()
	var w bytes.Buffer
	if err := run([]string{"-qtable", "1,5,20", "-q", "5", "-out", dir}, &w); err != nil {
		t.Fatal(err)
	}
	sum := readSummary(t, dir)
	for _, d := range sum.Decays {
		if math.Abs(d.Delta/d.DeltaF-1) > 1e-8 || math.Abs(d.Cycles/d.CyclesF-1) > 1e-8 ||
			math.Abs(d.Td/d.TdF-1) > 1e-10 || math.Abs(d.ELoss/d.ELossF-1) > 1e-8 {
			t.Errorf("Q = %g: delta %g (%g), cycles %g (%g), period %g (%g), 2 pi E/dE %g (%g)", d.Q, d.Delta, d.DeltaF,
				d.Cycles, d.CyclesF, d.Td, d.TdF, d.ELoss, d.ELossF)
		}
		if d.Balance > 1e-9 {
			t.Errorf("Q = %g: energy balance %g", d.Q, d.Balance)
		}
	}
	if q := sum.Decays[2]; math.Abs(q.Cycles-20) > 0.01 {
		t.Errorf("Q = 20: %g cycles to fall by e^-pi, want about 20", q.Cycles)
	}
}

// TestReturn checks that the decay rate of the slowest part is largest, w0, at critical damping, the time to settle
// at critical damping, and that a damping a little below critical settles sooner from rest.
func TestReturn(t *testing.T) {
	crit := Osc{W0: w0, Gamma: 2 * w0}
	if math.Abs(crit.SlowRate()-w0) > 1e-12 {
		t.Errorf("rate at critical damping %g, want w0", crit.SlowRate())
	}
	for _, g := range []float64{0.5, 1.5, 1.99, 2.01, 3, 6} {
		if r := (Osc{W0: w0, Gamma: g * w0}).SlowRate(); r >= w0 {
			t.Errorf("gamma/w0 = %g: rate %g, not below w0", g, r)
		}
	}
	ts := crit.Settle(1, 0, 0.01)
	if u := w0 * ts; math.Abs((1+u)*math.Exp(-u)-0.01) > 1e-12 {
		t.Errorf("settle at critical damping: (1 + u) e^-u = %g at u = %g", (1+u)*math.Exp(-u), u)
	}
	under := Osc{W0: w0, Gamma: 1.6 * w0}.Settle(1, 0, 0.01)
	if under >= ts {
		t.Errorf("gamma/w0 = 1.6 settles in %g s, not sooner than %g s", under, ts)
	}
}

// TestCoulomb checks dry friction: the turning points are x0 - 2 n a, with a = mu/w0^2, half a period T0 apart,
// and the mass stops at the first turning point inside |x| <= a.
func TestCoulomb(t *testing.T) {
	a := 0.03
	m := Model{W0: w0, Mu: a * w0 * w0}
	_, turns := m.Run(State{X: 1}, 1.0/1000, 20000)
	want := int(math.Ceil((1-a)/(2*a) - 1e-12))
	if len(turns) != want {
		t.Fatalf("%d turning points, want %d", len(turns), want)
	}
	for j, tp := range turns {
		n := float64(j + 1)
		if xm := math.Pow(-1, n) * (1 - 2*n*a); math.Abs(tp.X-xm) > 1e-9 || math.Abs(tp.T-n/2) > 1e-9 {
			t.Errorf("turn %d at t = %.12f, x = %.12f; want t = %g, x = %g", j+1, tp.T, tp.X, n/2, xm)
		}
	}
	if last := turns[len(turns)-1].X; math.Abs(last) > a {
		t.Errorf("stops at %g, outside |x| <= %g", last, a)
	}
}

// TestQuadratic checks that with the drag -c v|v| the inverse of the swing grows by about 4c/3 each half period,
// for small c x0.
func TestQuadratic(t *testing.T) {
	c := 0.01
	_, turns := Model{W0: w0, Drag: Quadratic(c)}.Run(State{X: 1}, 1.0/1000, 10000)
	var n, inv []float64
	for j, tp := range turns {
		n, inv = append(n, float64(j+1)), append(inv, 1/math.Abs(tp.X))
	}
	if s := slope(n, inv); math.Abs(s/(4*c/3)-1) > 0.01 {
		t.Errorf("slope of 1/|x_n| %g, want about %g", s, 4*c/3)
	}
}

func readSummary(t *testing.T, dir string) Summary {
	t.Helper()
	data, err := os.ReadFile(filepath.Join(dir, "summary.json"))
	if err != nil {
		t.Fatal(err)
	}
	var s Summary
	if err := json.Unmarshal(data, &s); err != nil {
		t.Fatal(err)
	}
	return s
}

func TestRunWritesOut(t *testing.T) {
	dir := t.TempDir()
	var w bytes.Buffer
	if err := run([]string{"-steps", "100", "-out", dir}, &w); err != nil {
		t.Fatal(err)
	}
	for _, f := range []string{"regimes.csv", "decays.csv", "energy.csv", "roots.csv", "return.csv", "friction.csv",
		"turns.csv", "summary.json"} {
		if _, err := os.Stat(filepath.Join(dir, f)); err != nil {
			t.Error(err)
		}
	}
	if err := run([]string{"-regimes", "0.5,2", "-out", dir}, &w); err == nil {
		t.Error("two regimes: want an error")
	}
	if err := run([]string{"-qtable", "0.5", "-out", dir}, &w); err == nil {
		t.Error("Q below 1 in the table: want an error")
	}
}
