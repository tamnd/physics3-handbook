package pendperiod

import (
	"math"
	"testing"
)

func rad(deg float64) float64 { return deg * math.Pi / 180 }

// (a) The exact ratios of the table of the section on the pendulum.
func TestRatio(t *testing.T) {
	for _, c := range []struct{ deg, want float64 }{
		{10, 1.001907}, {30, 1.017409}, {60, 1.073182}, {90, 1.180341},
		{120, 1.372881}, {150, 1.762204}, {170, 2.439363},
	} {
		if got := Ratio(rad(c.deg)); math.Abs(got-c.want) > 6e-7 {
			t.Errorf("Ratio(%g degrees) = %.7f, want %g", c.deg, got, c.want)
		}
	}
}

// (a) At 30 degrees the series give 1.017135 and 1.017404.
func TestSeries(t *testing.T) {
	th := rad(30)
	if got := Series2(th); math.Abs(got-1.017135) > 6e-7 {
		t.Errorf("Series2(30 degrees) = %.7f, want 1.017135", got)
	}
	if got := Series4(th); math.Abs(got-1.017404) > 6e-7 {
		t.Errorf("Series4(30 degrees) = %.7f, want 1.017404", got)
	}
}

// (b) The midpoint rule with 8 points agrees with the AGM to 1e-12 at 90 degrees.
func TestMidpoint(t *testing.T) {
	th := rad(90)
	if d := math.Abs(Midpoint(th, 8) - Ratio(th)); d > 1e-12 {
		t.Errorf("Midpoint(90 degrees, 8) is %g from the AGM, want below 1e-12", d)
	}
}

// (c) The series are 1 percent short at 73.9 and 106.0 degrees.
func TestLimit(t *testing.T) {
	if got := Limit(Series2, 0.01); math.Abs(got-73.9) > 0.05 {
		t.Errorf("Limit(Series2) = %.2f degrees, want 73.9", got)
	}
	if got := Limit(Series4, 0.01); math.Abs(got-106.0) > 0.05 {
		t.Errorf("Limit(Series4) = %.2f degrees, want 106.0", got)
	}
}
