package heatcurve

import (
	"math"
	"testing"
)

// (b) With 2.0 kW the four stages end at 21, 188, 397.3 and 1525.3 s, so the steps of 1 s give 21, 188, 398 and 1526 s.
// (c) With 1.0 kW every stage takes twice as long.
func TestEnds(t *testing.T) {
	for _, c := range []struct {
		p    float64
		want [4]int
	}{
		{2000, [4]int{21, 188, 398, 1526}},
		{1000, [4]int{42, 376, 795, 3051}},
	} {
		if got := Ends(c.p); got != c.want {
			t.Errorf("Ends(%g) = %v, want %v", c.p, got, c.want)
		}
	}
}

// (a) Halfway through the melting the ice is at 0 °C and half melted; halfway through the boiling the water is at 100 °C
// and half boiled.
func TestState(t *testing.T) {
	for _, c := range []struct {
		e        float64
		stage    int
		temp, fr float64
	}{
		{21000, 0, -10, 0},
		{42000 + 167000, 1, 0, 0.5},
		{376000 + 209300, 2, 50, 1},
		{794600 + 1128000, 3, 100, 0.5},
	} {
		s, temp, fr := State(c.e)
		if s != c.stage || math.Abs(temp-c.temp) > 1e-9 || math.Abs(fr-c.fr) > 1e-9 {
			t.Errorf("State(%g) = %d, %g, %g, want %d, %g, %g", c.e, s, temp, fr, c.stage, c.temp, c.fr)
		}
	}
}
