// The tests of the unit types of F5 Chapter 1, section 2.
package units

import (
	"math"
	"testing"
)

func TestFactor(t *testing.T) {
	if got := 0.45359237 * 9.80665; math.Abs(got-NewtonsPerPoundForce) > 1e-15 {
		t.Errorf("0.45359237 × 9.80665 = %.13f, want %.13f", got, NewtonsPerPoundForce)
	}
}

// region convert
func TestConvert(t *testing.T) {
	burn := PoundForceSecond(1)
	got := Total(NewtonSecond(1), burn.NewtonSeconds())
	if math.Abs(float64(got)-5.4482216152605) > 1e-12 {
		t.Errorf("1 N s + 1 lbf s = %.13f N s, want 5.4482216152605", got)
	}
}

// endregion
