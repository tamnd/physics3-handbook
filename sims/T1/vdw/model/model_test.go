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

var co2 = FromCritical(304.128, 7.3773e6)

// The search for the critical point gives the formulas pc = a/27b^2, Vc = 3b and Tc = 8a/27Rb to 1e-9, and there
// the isotherm is level and does not bend.
func TestCritical(t *testing.T) {
	for _, g := range []Gas{co2, {0.137, 38.6e-6}, {0.00345, 23.6e-6}, {2, 1e-4}} {
		p, v, k := g.FindCritical()
		p0, v0, k0 := g.Critical()
		near(t, "pc", p/p0, 1, 1e-9)
		near(t, "Vc", v/v0, 1, 1e-9)
		near(t, "Tc", k/k0, 1, 1e-9)
		near(t, "the slope", g.Slope(v0, k0)*v0/p0, 0, 1e-9)
		near(t, "the bend", g.Bend(v0, k0)*v0*v0/p0, 0, 1e-9)
		near(t, "Z", p0*v0/(R*k0), 0.375, 1e-12)
		near(t, "the reduced pressure", g.Pressure(1.7*v0, 0.9*k0)/p0, P(1.7, 0.9), 1e-12)
	}
}

// The constants of tbl:rgs-ab, and the bottle of ex:rgs-bottle at about 70 bar.
func TestGases(t *testing.T) {
	near(t, "a of carbon dioxide", co2.A, 0.366, 0.0005)
	near(t, "b of carbon dioxide", 1e6*co2.B, 42.8, 0.05)
	near(t, "the bottle in bar", Gas{0.366, 42.8e-6}.Pressure(1e-4, 300)/1e5, 70, 1)
}

// The two areas of the construction are equal to 1e-8 of the area under the isotherm, by the formula and by
// Simpson's rule, and the two ends have the pressure of the line.
func TestAreas(t *testing.T) {
	for _, k := range []float64{0.3, 0.5, 0.7, 0.85, 0.92, 0.98, 0.999} {
		q, err := Maxwell(k)
		if err != nil {
			t.Fatal(err)
		}
		under := Area(q.VL, q.VG, k)
		below, above := q.Areas()
		if below <= 0 || above <= 0 {
			t.Errorf("T = %g: the areas are %g and %g", k, below, above)
		}
		near(t, "the difference of the areas", below-above, 0, 1e-8*under)
		near(t, "the pressure of the liquid", P(q.VL, k), q.P, 1e-9)
		near(t, "the pressure of the gas", P(q.VG, k), q.P, 1e-9)
		const n = 20000 // in ln v
		h, s := math.Log(q.VG/q.VL)/n, 0.0
		for i := range n + 1 {
			v := q.VL * math.Exp(float64(i)*h)
			w := []float64{2, 4}[i%2]
			if i == 0 || i == n {
				w = 1
			}
			s += w * v * P(v, k)
		}
		near(t, "the area by Simpson's rule", s*h/3/under, 1, 1e-8)
	}
}

// The search agrees with the closed form of Lekner (1982).
func TestExact(t *testing.T) {
	for _, y := range []float64{0.2, 0.5, 1, 1.5, 2, 3, 4, 6} {
		e := Exact(y)
		q, err := Maxwell(e.T)
		if err != nil {
			t.Fatalf("y = %g, T = %g: %v", y, e.T, err)
		}
		near(t, "p", q.P/e.P, 1, 1e-9)
		near(t, "VL", q.VL/e.VL, 1, 1e-7)
		near(t, "VG", q.VG/e.VG, 1, 1e-7)
		// half the entropy of evaporation over R
		near(t, "the entropy", math.Log((3*q.VG-1)/(3*q.VL-1))/2, y, 1e-6)
	}
}

// Near the critical point the densities part as 4 (1 - T)^(1/2).
func TestNearCritical(t *testing.T) {
	q, err := Maxwell(0.9999)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "the gap of the densities over 4 sqrt(1 - T)", (1/q.VL-1/q.VG)/(4*math.Sqrt(1-0.9999)), 1, 0.002)
}

// Carbon dioxide at 280 K, as fig:rgs-maxwell prints it: 52.6 bar, 81.1 and 267.2 cm3/mol, and the loop from 41 bar
// near 96 to 57 bar near 186.
func TestFigure(t *testing.T) {
	pc, vc, tc := co2.Critical()
	q, err := Maxwell(280 / tc)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "the pressure in bar", q.P*pc/1e5, 52.6, 0.05)
	near(t, "the liquid", q.VL*vc*1e6, 81.1, 0.05)
	near(t, "the gas", q.VG*vc*1e6, 267.2, 0.05)
	a, b := Loop(280 / tc)
	near(t, "the minimum", a*vc*1e6, 96, 0.6)
	near(t, "the maximum", b*vc*1e6, 186, 0.6)
	near(t, "the pressure at the minimum", P(a, 280/tc)*pc/1e5, 41, 0.5)
	near(t, "the pressure at the maximum", P(b, 280/tc)*pc/1e5, 57, 0.5)
}

func TestRefuses(t *testing.T) {
	for _, k := range []float64{0, 0.1, 1, 1.2, math.NaN()} {
		if _, err := Maxwell(k); err == nil {
			t.Errorf("Maxwell(%g) gave no error", k)
		}
	}
}
