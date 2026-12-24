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

// The integration agrees with the closed form of eq:phs-cc-linear, up and down in temperature.
func TestExact(t *testing.T) {
	for _, slope := range []float64{0, -2650, 1500} {
		l := Water(slope)
		for _, k := range []float64{274.15, 293.15, 330, 373.124, 393.15, 473.15} {
			near(t, "p over the closed form", l.Pressure(k)/l.Exact(k), 1, 1e-9)
		}
	}
}

// Half the step makes the error 16 times smaller: the method has the order 4.
func TestOrder(t *testing.T) {
	l := Water(-2650)
	e := func(n int) float64 { return math.Abs(Integrate(l.Rate, l.T0, l.P0, 280, n)/l.Exact(280) - 1) }
	near(t, "the ratio of the errors", e(4)/e(8), 16, 3)
}

// The boiling point on Everest at 33.7 kPa (ex:phs-everest): 71.51 C, and 71.06 C with a fixed latent heat.
func TestBoil(t *testing.T) {
	for _, c := range []struct{ slope, p, want float64 }{{-2650, 33700, 71.51}, {0, 33700, 71.06}, {-2650, 101325, 99.974}} {
		k, err := Water(c.slope).Boil(c.p)
		if err != nil {
			t.Fatal(err)
		}
		near(t, "the boiling point", k-273.15, c.want, 0.006)
		near(t, "the pressure there", Water(c.slope).Exact(k)/c.p, 1, 1e-8)
	}
	for _, p := range []float64{0, -1, math.NaN()} {
		if _, err := Water(0).Boil(p); err == nil {
			t.Errorf("Boil(%g) gave no error", p)
		}
	}
}

// A table made from an ideal vapour and a fixed latent heat gives back the closed form.
func TestTable(t *testing.T) {
	l := Water(0)
	var b Table
	for k := 300.0; k <= 372; k += 2 {
		b.T, b.L = append(b.T, k), append(b.L, l.L0)
		b.DV = append(b.DV, R*k/(M*l.Exact(k)))
	}
	near(t, "p at 370 K", Integrate(b.Rate, 300, l.Exact(300), 370, 70)/l.Exact(370), 1, 1e-4)
}
