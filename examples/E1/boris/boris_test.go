package boris

import (
	"math"
	"testing"
)

// With no electric field the speed stays 1 to the rounding of the computer, for any step, and the points lie on a
// circle of radius sqrt(1 + (dt/2)^2), which tends to the exact radius 1 as dt goes to 0.
func TestCircle(t *testing.T) {
	for _, dt := range []float64{0.5, 0.01} {
		lo, hi, dv := Circle(dt)
		want := math.Sqrt(1 + dt*dt/4)
		if math.Abs(lo-want) > 1e-4 || math.Abs(hi-want) > 1e-4 {
			t.Errorf("dt = %g: radius %g to %g, want %g", dt, lo, hi, want)
		}
		if dv > 1e-12 {
			t.Errorf("dt = %g: the speed changed by %g", dt, dv)
		}
	}
}

// In crossed fields with q/m = 1, E = 1 and B = 1, a charge that starts at rest drifts along E x B with the mean
// speed E/B = 1, on arches of height 2mE/(qB^2) = 2, for either sign of the charge.
func TestDrift(t *testing.T) {
	for _, qm := range []float64{1, -1} {
		vx, h := Drift(qm, 0.001)
		if math.Abs(vx-1) > 1e-3 || math.Abs(h-2) > 1e-3 {
			t.Errorf("q/m = %g: drift %g, height %g, want 1 and 2", qm, vx, h)
		}
	}
}
