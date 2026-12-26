package freefall

import (
	"math"
	"testing"
)

// Readings at 400 Hz: the phone at rest for 0.5 s, then 162 samples of free fall, then the cushion. A short dip
// below the threshold at rest must not be taken for the fall.
func TestInterval(t *testing.T) {
	const n, dt = 600, 0.0025 // samples, s
	ts, a := make([]float64, n), make([]float64, n)
	for i := range ts {
		ts[i] = float64(i) * dt
		switch {
		case i == 50 || i == 51:
			a[i] = 2 // a knock at rest, two samples
		case i < 200:
			a[i] = 9.81
		case i < 362:
			a[i] = 0.2
		default:
			a[i] = 30
		}
	}
	start, end := Interval(ts, a, 3)
	if math.Abs(start-0.5) > 1e-9 || math.Abs(end-0.905) > 1e-9 {
		t.Errorf("Interval = [%g, %g] s, want [0.5, 0.905] s", start, end)
	}
}

// No reading below the threshold gives an empty interval.
func TestNoFall(t *testing.T) {
	start, end := Interval([]float64{0, 1, 2}, []float64{9.8, 9.8, 9.8}, 3)
	if start != 0 || end != 0 {
		t.Errorf("Interval = [%g, %g], want [0, 0]", start, end)
	}
}
