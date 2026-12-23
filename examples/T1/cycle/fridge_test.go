package cycle

import (
	"math"
	"testing"
)

func pair(t *testing.T, tc, th float64) (Sat, Sat) {
	c, ok := At(tc)
	h, ok2 := At(th)
	if !ok || !ok2 {
		t.Fatalf("no rows at %.2f K and %.2f K", tc, th)
	}
	return c, h
}

// The ideal cycles of ex:frg-isobutane and exr:frg-cycle-30.
func TestCycle(t *testing.T) {
	for _, d := range []struct{ tc, th, qc, w, k float64 }{
		{248.15, 313.15, 224.71, 81.71, 2.750},
		{263.15, 303.15, 269.69, 49.15, 5.487},
	} {
		c, h := pair(t, d.tc, d.th)
		qc, w, k := Cycle(c, h)
		if math.Abs(qc-d.qc) > 0.01 || math.Abs(w-d.w) > 0.01 || math.Abs(k-d.k) > 0.001 {
			t.Errorf("%.2f K to %.2f K: q_c = %.2f, w = %.2f, K = %.3f; want %.2f, %.2f, %.3f",
				d.tc, d.th, qc, w, k, d.qc, d.w, d.k)
		}
	}
}

// Every ideal cycle stays below the Carnot limit, and the first law holds.
func TestBelowCarnot(t *testing.T) {
	h, _ := At(313.15)
	for _, c := range Isobutane[:7] {
		qc, w, k := Cycle(c, h)
		if limit := c.T / (h.T - c.T); k >= limit {
			t.Errorf("%.2f K: K = %.3f is not below the limit %.3f", c.T, k, limit)
		}
		x2 := (c.Sv - h.Sl) / (h.Sv - h.Sl)
		qh := h.Hl + x2*(h.Hv-h.Hl) - h.Hl
		if math.Abs(qh-(qc+w)) > 1e-9 {
			t.Errorf("%.2f K: q_h = %.4f, but q_c + w = %.4f", c.T, qh, qc+w)
		}
	}
}

// The throttle makes 0.0730 kJ/(kg K) and costs 18.1 kJ/kg in ex:frg-isobutane.
func TestThrottle(t *testing.T) {
	c, h := pair(t, 248.15, 313.15)
	ds, lost := Throttle(c, h)
	if math.Abs(ds-0.0730) > 0.0001 || math.Abs(lost-18.11) > 0.01 {
		t.Errorf("ds = %.5f, lost = %.3f; want 0.0730 and 18.11", ds, lost)
	}
}
