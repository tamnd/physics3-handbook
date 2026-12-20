package main

import (
	"bytes"
	"encoding/json"
	"math"
	"os"
	"path/filepath"
	"testing"
)

var example = Rod{M: 0.10, B: 0.50, L: 0.20, R: 0.50, Sign: 1}

// TestExact checks that the exact state solves the equations: the derivative of each part of it, by central
// differences, is the right-hand side of the equations at that state.
func TestExact(t *testing.T) {
	rods := []Rod{example, example, example, example}
	rods[1].Sign = -1
	rods[2].F = 0.04
	rods[3].E0, rods[3].F = 0.2, -0.01
	for j, rod := range rods {
		for _, tt := range []float64{0.3, 2, 7} {
			h := 1e-5
			a, b, s := rod.Exact(1.5, tt-h), rod.Exact(1.5, tt+h), rod.Exact(1.5, tt)
			d := rod.deriv(s)
			num := State{(b.X - a.X) / (2 * h), (b.V - a.V) / (2 * h), (b.Heat - a.Heat) / (2 * h),
				(b.Work - a.Work) / (2 * h), (b.Supplied - a.Supplied) / (2 * h), (b.Q - a.Q) / (2 * h)}
			for _, p := range [][2]float64{{num.X, d.X}, {num.V, d.V}, {num.Heat, d.Heat}, {num.Work, d.Work},
				{num.Supplied, d.Supplied}, {num.Q, d.Q}} {
				if math.Abs(p[0]-p[1]) > 1e-6*(1+math.Abs(p[1])) {
					t.Errorf("rod %d at t = %g: derivative %g against %g", j, tt, p[0], p[1])
				}
			}
		}
		z := rod.Exact(1.5, 0)
		if z.X != 0 || math.Abs(z.V-1.5) > 1e-15 || z.Heat != 0 || z.Q != 0 {
			t.Errorf("rod %d at t = 0: %+v", j, z)
		}
	}
}

// TestCoast checks the coasting rod against v0 e^{-t/tau}: tau = 5 s, the distance v0 tau, the heat K0, and the
// energy balance at each step.
func TestCoast(t *testing.T) {
	rod := example
	tau := rod.Tau()
	if math.Abs(tau-5) > 1e-12 {
		t.Fatalf("tau = %g", tau)
	}
	maxErr, maxImb := 0.0, 0.0
	last := rod.Run(2, 12*tau, 12000, false, func(tt float64, s State) {
		maxErr = math.Max(maxErr, math.Abs(s.V-2*math.Exp(-tt/tau)))
		maxImb = math.Max(maxImb, math.Abs(rod.Imbalance(2, s)))
	})
	if maxErr > 1e-12 || maxImb > 1e-12 {
		t.Errorf("speed error %.3e, imbalance %.3e", maxErr, maxImb)
	}
	if math.Abs(last.X/(2*tau)-1) > 1e-5 || math.Abs(last.Heat/0.2-1) > 1e-9 || last.Work != 0 || last.Supplied != 0 {
		t.Errorf("distance %g m, heat %g J", last.X, last.Heat)
	}
}

// TestWrongSign checks the rod with the other sign in Faraday's law: the speed grows as v0 e^{t/tau}, K - heat
// stays at K0, so the imbalance K + heat - K0 is twice the heat and grows with no source.
func TestWrongSign(t *testing.T) {
	rod := example
	rod.Sign = -1
	tau := rod.Tau()
	last := rod.Run(2, 2*tau, 2000, false, nil)
	if math.Abs(last.V/(2*math.E*math.E)-1) > 1e-11 {
		t.Errorf("v(10 s) = %g, want %g", last.V, 2*math.E*math.E)
	}
	k := rod.Kinetic(last.V)
	if math.Abs(k-last.Heat-0.2) > 1e-11 || math.Abs(rod.Imbalance(2, last)-2*last.Heat) > 1e-11 {
		t.Errorf("K %g, heat %g, imbalance %g", k, last.Heat, rod.Imbalance(2, last))
	}
}

// TestPushAndMotor checks the rod pushed from rest by F and the rod driven from rest by a battery: the terminal
// speeds F R/(B^2 L^2) and E0/(B L), the push power equal to I^2 R at the end, B L q = m v, the heat half of the
// energy from the battery at the end, and the energy balance.
func TestPushAndMotor(t *testing.T) {
	push := example
	push.F = 0.04
	tau := push.Tau()
	s := push.Run(0, 20*tau, 20000, false, nil)
	i := push.Current(s.V)
	if math.Abs(push.Terminal()-2) > 1e-12 || math.Abs(s.V-2) > 1e-8 || math.Abs(push.F*s.V-i*i*push.R) > 1e-9 ||
		math.Abs(push.Imbalance(0, s)) > 1e-11 {
		t.Errorf("push: terminal %g, v %g, power %g against %g, imbalance %g", push.Terminal(), s.V, push.F*s.V,
			i*i*push.R, push.Imbalance(0, s))
	}
	motor := example
	motor.E0 = 0.2
	s = motor.Run(0, 20*tau, 20000, false, nil)
	if math.Abs(motor.Terminal()-2) > 1e-12 || math.Abs(s.V-2) > 1e-8 ||
		math.Abs(motor.B*motor.L*s.Q-motor.M*s.V) > 1e-12 || math.Abs(s.Heat/s.Supplied-0.5) > 1e-8 ||
		math.Abs(motor.Imbalance(0, s)) > 1e-11 {
		t.Errorf("motor: terminal %g, v %g, B L q %g, m v %g, heat/battery %g, imbalance %g", motor.Terminal(), s.V,
			motor.B*motor.L*s.Q, motor.M*s.V, s.Heat/s.Supplied, motor.Imbalance(0, s))
	}
}

// TestOrder checks that the error of the speed falls as h^4 for RK4 and as h for Euler's method, and that the
// energy imbalance of Euler's method is much larger than that of RK4.
func TestOrder(t *testing.T) {
	rod := example
	tau := rod.Tau()
	ex := 2 * math.Exp(-2)
	err := func(n int, euler bool) float64 { return math.Abs(rod.Run(2, 2*tau, n, euler, nil).V - ex) }
	if p := math.Log2(err(80, false) / err(160, false)); math.Abs(p-4) > 0.1 {
		t.Errorf("RK4 order %g", p)
	}
	if p := math.Log2(err(320, true) / err(640, true)); math.Abs(p-1) > 0.05 {
		t.Errorf("Euler order %g", p)
	}
	ie := math.Abs(rod.Imbalance(2, rod.Run(2, 2*tau, 20, true, nil)))
	ir := math.Abs(rod.Imbalance(2, rod.Run(2, 2*tau, 20, false, nil)))
	if ie < 1e3*ir {
		t.Errorf("imbalance with 10 steps per tau: Euler %g, RK4 %g", ie, ir)
	}
}

// TestRunWritesOut runs the command with few steps and checks the files and the summary.
func TestRunWritesOut(t *testing.T) {
	dir := t.TempDir()
	var w bytes.Buffer
	if err := run([]string{"-steps", "200", "-out", dir}, &w); err != nil {
		t.Fatal(err)
	}
	for _, f := range []string{"coast.csv", "wrong.csv", "push.csv", "motor.csv", "steps.csv", "summary.json"} {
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
	if math.Abs(sum.Tau-5) > 1e-12 || math.Abs(sum.VAtTau-math.Exp(-1)) > 1e-9 || len(sum.Cases) != 4 ||
		math.Abs(sum.Terminal-2) > 1e-12 || math.Abs(sum.Momentum-1) > 1e-9 {
		t.Errorf("summary %+v", sum)
	}
	for _, c := range sum.Cases {
		if c.Name != "wrong" && c.MaxImb > 1e-9 {
			t.Errorf("%s: imbalance %g", c.Name, c.MaxImb)
		}
	}
	for _, bad := range [][]string{{"-r", "0"}, {"-steps", "5"}, {"-emf", "-1"}} {
		if err := run(append(bad, "-out", dir), &w); err == nil {
			t.Errorf("%v is accepted", bad)
		}
	}
}
