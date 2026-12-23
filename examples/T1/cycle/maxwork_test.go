package cycle

import (
	"math"
	"testing"
)

// The closed form gives the 7.56 kJ of ex:sdl-max-work.
func TestMaxWork(t *testing.T) {
	if w := MaxWork(); math.Abs(w-7563.4) > 0.1 {
		t.Errorf("W_max = %.2f J, want 7563.4 J", w)
	}
}

// The chain never beats the limit, it tends to the limit, and its shortfall
// falls as 1/n.
func TestChain(t *testing.T) {
	w := MaxWork()
	for _, n := range []int{1, 10, 100, 1000} {
		if c := Chain(n); c > w {
			t.Errorf("n = %d: the chain gives %.2f J, more than %.2f J", n, c, w)
		}
	}
	if c := Chain(1000); math.Abs(c-7556.35) > 0.01 {
		t.Errorf("n = 1000: the chain gives %.2f J, want 7556.35 J", c)
	}
	if f := (w - Chain(100)) / (w - Chain(1000)); f < 9.5 || f > 10.5 {
		t.Errorf("the shortfall falls by %.2f from n = 100 to 1000, want about 10", f)
	}
}
