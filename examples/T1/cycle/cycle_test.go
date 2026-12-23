package cycle

import (
	"math"
	"testing"
)

// The heats of the cycle are those of fig:eng-otto-pv.
func TestHeats(t *testing.T) {
	_, qh, qc := Otto(10)
	if math.Abs(qh-727.68) > 0.01 || math.Abs(qc-289.69) > 0.01 {
		t.Errorf("Q_h = %.3f J, Q_c = %.3f J, want 727.68 J and 289.69 J", qh, qc)
	}
}

// The first law closes round the cycle, W_out = Q_h - Q_c, as the steps get small,
// and the error of the trapezoid rule falls as 1/k^2.
func TestFirstLaw(t *testing.T) {
	w100, qh, qc := Otto(100)
	w1000, _, _ := Otto(1000)
	e100 := w100 - (qh - qc)
	e1000 := w1000 - (qh - qc)
	if math.Abs(e1000) > 1e-5*qh {
		t.Errorf("k = 1000: W_out - (Q_h - Q_c) = %.5f J", e1000)
	}
	if f := e100 / e1000; f < 95 || f > 105 {
		t.Errorf("the error falls by %.1f from k = 100 to 1000, want about 100", f)
	}
	if math.Abs(w100-438.26) > 0.005 || math.Abs(w1000-437.99) > 0.005 {
		t.Errorf("W_out = %.3f J and %.3f J, want 438.26 J and 437.99 J", w100, w1000)
	}
}

// The efficiency agrees with eq:eng-otto, 1 - r^(1 - gamma).
func TestEfficiency(t *testing.T) {
	w, qh, _ := Otto(1000)
	want := 1 - math.Pow(Ratio, 1-Gamma)
	if math.Abs(w/qh-want) > 1e-5 {
		t.Errorf("eta = %.6f, want %.6f", w/qh, want)
	}
}
