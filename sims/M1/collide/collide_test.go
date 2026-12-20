package main

import (
	"encoding/json"
	"io"
	"math"
	"os"
	"path/filepath"
	"testing"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.10g, want %.10g (tolerance %g)", what, got, want, tol)
	}
}

// TestLine checks the collisions on a line against the formulas of M1 Chapter 7 and the examples.
func TestLine(t *testing.T) {
	for _, c := range []struct{ m1, m2, u1, u2 float64 }{{2, 1, 3, 0}, {1, 3, 2, -1}, {5, 5, 1, -1}, {0.1, 7, -2, 0.5}} {
		for _, e := range []float64{0, 0.3, 0.6, 1} {
			v1, v2 := Collide1D(c.m1, c.m2, c.u1, c.u2, e)
			near(t, "momentum", c.m1*v1+c.m2*v2, c.m1*c.u1+c.m2*c.u2, 1e-12)
			near(t, "restitution", v2-v1, -e*(c.u2-c.u1), 1e-12)
			vcm, mu := CM(c.m1, c.m2, c.u1, c.u2)
			vr := c.u2 - c.u1
			lost := 0.5*c.m1*(c.u1*c.u1-v1*v1) + 0.5*c.m2*(c.u2*c.u2-v2*v2)
			near(t, "energy lost", lost, (1-e*e)*0.5*mu*vr*vr, 1e-12)
			// K = K_cm + K_rel before the collision.
			k := 0.5*c.m1*c.u1*c.u1 + 0.5*c.m2*c.u2*c.u2
			near(t, "K split", k, 0.5*(c.m1+c.m2)*vcm*vcm+0.5*mu*vr*vr, 1e-12)
			if e == 1 {
				near(t, "elastic v1", v1, ((c.m1-c.m2)*c.u1+2*c.m2*c.u2)/(c.m1+c.m2), 1e-12)
				near(t, "elastic cm", v1, 2*vcm-c.u1, 1e-12)
			}
			if e == 0 {
				near(t, "sticky", v1, vcm, 1e-12)
				near(t, "sticky", v2, vcm, 1e-12)
			}
		}
	}
	// Body 2 at rest: (1 - q)/(1 + q) and 2/(1 + q).
	for _, q := range []float64{0.01, 0.5, 1, 2, 100} {
		v1, v2 := Collide1D(1, q, 1, 0, 1)
		near(t, "v1/v", v1, (1-q)/(1+q), 1e-12)
		near(t, "v2/v", v2, 2/(1+q), 1e-12)
	}
}

// TestPlane checks the smooth discs: the conservation laws, the right angle of equal masses, the angles of the
// centre-of-mass frame and the largest lab angle.
func TestPlane(t *testing.T) {
	for _, r := range []float64{0.3, 1, 2.5} {
		for i := 0; i <= 20; i++ {
			bd := float64(i) / 20
			for _, e := range []float64{0.5, 1} {
				f1, f2 := Hit(r, 1, 2, bd, e)
				p := f1.Scale(r).Add(f2)
				near(t, "px", p.X, 2*r, 1e-12)
				near(t, "py", p.Y, 0, 1e-12)
				if e == 1 {
					near(t, "energy", kinetic(r, f1)+kinetic(1, f2), kinetic(r, Vec{2, 0}), 1e-12)
					// The lab angle of body 1 from the angle in the centre-of-mass frame.
					if f1.Norm() > 1e-9 {
						vcm := Vec{2 * r / (r + 1), 0}
						cm := f1.Sub(vcm)
						near(t, "cm speed", cm.Norm(), 2/(r+1), 1e-12)
						if bd > 0 && bd < 1 {
							near(t, "cm angle", math.Abs(cm.Angle()), CMAngle(bd), 1e-9)
							near(t, "lab angle", f1.Angle(), LabAngle(CMAngle(bd), r, 1), 1e-9)
						}
					}
				}
				// Body 2 leaves along the line of centres, at alpha below the first direction.
				if f2.Norm() > 1e-12 {
					near(t, "theta2", -f2.Angle(), math.Asin(bd)*180/math.Pi, 1e-9)
				}
			}
			if r == 1 {
				f1, f2 := Hit(1, 1, 2, bd, 1)
				near(t, "right angle", f1.Dot(f2), 0, 1e-12)
			}
		}
	}
	// ex:half-ball-hit.
	f1, f2 := Hit(1, 1, 2, 0.5, 1)
	near(t, "theta1", f1.Angle(), 60, 1e-9)
	near(t, "theta2", f2.Angle(), -30, 1e-9)
	near(t, "v1f", f1.Norm(), 1, 1e-12)
	near(t, "v2f", f2.Norm(), math.Sqrt(3), 1e-12)
	// The largest lab angle of a heavy body is asin(m2/m1), and a light body can turn by any angle.
	for _, r := range []float64{1.5, 4, 20} {
		best := 0.0
		for i := 0; i <= 100000; i++ {
			f, _ := Hit(r, 1, 1, float64(i)/100000, 1)
			best = math.Max(best, f.Angle())
		}
		near(t, "largest angle", best, math.Asin(1/r)*180/math.Pi, 1e-3)
	}
	f, _ := Hit(0.5, 1, 1, 0, 1)
	near(t, "light body bounces back", math.Abs(f.Angle()), 180, 1e-9)
}

// TestGas checks the gas of discs: momentum to rounding error, energy for e = 1, the energy balance for e < 1, and
// no overlap.
func TestGas(t *testing.T) {
	for _, e := range []float64{1, 0.9, 0.5} {
		b, err := NewBox(30, 0.04, e, 1, 1, 6)
		if err != nil {
			t.Fatal(err)
		}
		p0, k0 := b.Momentum(), b.Kinetic()
		lost, last := 0.0, k0
		for range 400 {
			_, _, dk, err := b.Step()
			if err != nil {
				t.Fatal(err)
			}
			lost += dk
			if d := b.Momentum().Sub(p0).Norm(); d > 1e-12 {
				t.Fatalf("e = %g: the momentum changed by %g", e, d)
			}
			if c := b.Closest(); c < 2*b.R*(1-1e-9) {
				t.Fatalf("e = %g: two discs overlap, distance %g", e, c)
			}
			k := b.Kinetic()
			if e == 1 {
				near(t, "K", k, k0, 1e-12)
			} else if k > last*(1+1e-13) {
				t.Fatalf("e = %g: the energy grew at collision %d", e, b.N)
			}
			last = k
		}
		near(t, "energy balance", k0-lost, b.Kinetic(), 1e-12)
		if e < 1 && b.Kinetic() > 0.6*k0 {
			t.Errorf("e = %g: K/K0 = %.3f after 400 collisions", e, b.Kinetic()/k0)
		}
	}
	// One collision of the box: the pair touches, and its relative normal velocity reverses times e.
	b, _ := NewBox(10, 0.05, 0.7, 1, 1, 3)
	old := append([]Vec(nil), b.V...)
	i, j, _, _ := b.Step()
	n := b.sep(b.X[i], b.X[j])
	near(t, "contact", n.Norm(), 2*b.R, 1e-12)
	n = n.Unit()
	near(t, "normal", b.V[j].Sub(b.V[i]).Dot(n), -0.7*old[j].Sub(old[i]).Dot(n), 1e-12)
	near(t, "tangent", b.V[j].Sub(b.V[i]).Cross(n), old[j].Sub(old[i]).Cross(n), 1e-12)
	if _, err := NewBox(100, 0.1, 1, 1, 1, 1); err == nil {
		t.Error("100 discs of radius 0.1 fit in the box")
	}
}

// TestRunWritesOut runs the command and checks the examples of the text.
func TestRunWritesOut(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	for _, f := range []string{"line.csv", "frames.csv", "discs2.csv", "gas.csv", "snapshots.csv", "summary.json"} {
		if _, err := os.Stat(filepath.Join(dir, f)); err != nil {
			t.Error(err)
		}
	}
	raw, err := os.ReadFile(filepath.Join(dir, "summary.json"))
	if err != nil {
		t.Fatal(err)
	}
	var s Summary
	if err := json.Unmarshal(raw, &s); err != nil {
		t.Fatal(err)
	}
	if s.MomentumError > 1e-12 || s.ElasticEnergy > 1e-12 || s.EnergyBalance > 1e-12 || s.ClosestOverDiam < 1-1e-9 {
		t.Errorf("errors: momentum %g, elastic energy %g, balance %g, closest %g", s.MomentumError, s.ElasticEnergy,
			s.EnergyBalance, s.ClosestOverDiam)
	}
	if s.EnergyRatio >= 1 || s.HalfTime <= 0 || s.HalfTime >= s.Time || s.ElasticTime > s.Time {
		t.Errorf("energy ratio %g, half time %g, time %g, elastic time %g", s.EnergyRatio, s.HalfTime, s.Time,
			s.ElasticTime)
	}
	ex := map[string]map[string]float64{}
	for _, e := range s.Examples {
		ex[e.Name] = e.Values
	}
	want := []struct {
		name, key string
		v, tol    float64
	}{
		{"sticky cars", "v_f", 6.67, 0.005}, {"sticky cars", "k_before_kJ", 135, 1e-9},
		{"sticky cars", "k_after_kJ", 60.0, 1e-9}, {"sticky cars", "lost_kJ", 75.0, 1e-9},
		{"sticky cars", "lost_fraction", 5.0 / 9, 1e-12},
		{"elastic carts", "v1f", 1.0, 1e-12}, {"elastic carts", "v2f", 4.0, 1e-12},
		{"head on", "k_rel_per_car", 1, 1e-12}, {"head on", "wall_at_2v", 4, 1e-12},
		{"two balls e 0.6", "lost_J", 11.52, 1e-9},
		{"half-ball hit", "theta1_deg", 60, 1e-9}, {"half-ball hit", "v2f", 1.73, 0.005},
		{"half-ball hit", "right_angle_deg", 90, 1e-9},
		{"alpha on electron", "theta_max_rad", 1.371e-4, 5e-8}, {"alpha on electron", "theta_max_deg", 0.0079, 5e-5},
		{"ball stack", "tennis_speed", 2.65, 0.005}, {"ball stack", "height_ratio", 7.0, 0.05},
		{"carts of chapter 5", "v_after", 0.405, 0.001},
	}
	for _, c := range want {
		near(t, c.name+" "+c.key, ex[c.name][c.key], c.v, c.tol)
	}
	a := ex["alpha on electron"]
	near(t, "alpha search", a["theta_max_rad"], a["asin_ratio_rad"], 1e-10)
	b := ex["two balls e 0.6"]
	near(t, "two balls formula", b["lost_J"], b["lost_formula_J"], 1e-12)
	for _, bad := range [][]string{{"-n", "1"}, {"-e", "1.5"}, {"-radius", "0.3"}, {"-collisions", "0"}} {
		if err := run(append(bad, "-out", dir), io.Discard); err == nil {
			t.Errorf("%v: no error", bad)
		}
	}
}
