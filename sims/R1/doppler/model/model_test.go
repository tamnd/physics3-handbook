package model

import (
	"math"
	"testing"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s is %.15g, want %.15g within %g", what, got, want, tol)
	}
}

var speeds = []float64{1e-4, 0.01, 0.1, 0.338, 0.6, 0.9, 0.99, 0.999}

func deg(x float64) float64 { return x * math.Pi / 180 }

// At 90 degrees in the frame of the receiver the factor is 1/gamma, and at 90 degrees in the frame of the source it
// is gamma.
func TestTransverse(t *testing.T) {
	for _, b := range speeds {
		near(t, "the factor at 90 degrees in S", Factor(b, math.Pi/2)*Gamma(b), 1, 1e-12)
		near(t, "the factor at 90 degrees in S'", FactorSource(b, math.Pi/2)/Gamma(b), 1, 1e-12)
	}
}

// The forward and backward factors multiply to 1, and each is that of the line, eq:dop-factor.
func TestForwardBackward(t *testing.T) {
	for _, b := range speeds {
		near(t, "forward times backward", Factor(b, 0)*Factor(b, math.Pi), 1, 1e-12)
		near(t, "the factor forward", Factor(b, 0)/Line(b), 1, 1e-12)
		near(t, "the factor backward", Factor(b, math.Pi)/Line(-b), 1, 1e-12)
		near(t, "the mean of the two wavelengths", IvesMean(b)/Gamma(b), 1, 1e-12)
	}
}

// The formulas agree with a boost of the four-momentum of the photon: its energy, its angle and its zero mass.
func TestBoost(t *testing.T) {
	for _, b := range speeds {
		for a := 0.0; a <= 180; a += 7.5 {
			th := deg(a)
			p := NewPhoton(1, th)
			q := p.Boost(b) // the photon in S', the frame of the source
			near(t, "f/f0 from the boost", 1/q[0], Factor(b, th), 1e-12*Factor(b, th))
			near(t, "the angle in S' from the boost", q.Angle(), Unaberrate(b, th), 1e-9)
			near(t, "the mass of the boosted photon", q.Mass2()/(q[0]*q[0]), 0, 1e-12)
			// the same photon seen from S': its factor and its angle give back those in S
			ts := Unaberrate(b, th)
			near(t, "the factor from the view of the source", FactorSource(b, ts)/Factor(b, th), 1, 1e-12)
			near(t, "the angle there and back", Aberrate(b, ts), th, 1e-9)
		}
	}
}

// A ray sent at right angles in S' leans forward to cos theta = beta, the edge of the headlight cone, and there
// the factor is gamma.
func TestHeadlight(t *testing.T) {
	for _, b := range speeds {
		near(t, "cos theta of the ray sent at 90 degrees", math.Cos(Aberrate(b, math.Pi/2)), b, 1e-12)
		near(t, "the headlight angle", Headlight(b), Aberrate(b, math.Pi/2), 1e-12)
		near(t, "the factor at the edge of the cone", Factor(b, Headlight(b))/Gamma(b), 1, 1e-12)
	}
	near(t, "the cone at 0.9c in degrees", Headlight(0.9)*180/math.Pi, 25.84, 0.01)
}

// At 0.6c the angle with no shift is 70.5 degrees (Section 10.2), the factor there is 1, and at low speeds the angle
// lies just before 90 degrees, with cos theta_0 near beta/2.
func TestNoShift(t *testing.T) {
	near(t, "cos theta_0 at 0.6c", math.Cos(NoShift(0.6)), 1.0/3, 1e-12)
	near(t, "theta_0 at 0.6c in degrees", NoShift(0.6)*180/math.Pi, 70.53, 0.01)
	for _, b := range speeds {
		near(t, "the factor at theta_0", Factor(b, NoShift(b)), 1, 1e-12)
	}
	near(t, "cos theta_0 at 1e-4", math.Cos(NoShift(1e-4))/5e-5, 1, 1e-4)
	near(t, "theta_0 at rest", NoShift(0), math.Pi/2, 0)
}

// To second order the factor is 1 + beta cos theta + beta^2 (cos^2 theta - 1/2) (eq:dop-angle-series): the error
// falls as beta^3.
func TestSeries(t *testing.T) {
	for _, a := range []float64{0, 40, 90, 135, 180} {
		th := deg(a)
		var last float64
		for i, b := range []float64{1e-2, 1e-3} {
			c := math.Cos(th)
			err := math.Abs(Factor(b, th) - (1 + b*c + b*b*(c*c-0.5)))
			if err > 2*b*b*b {
				t.Errorf("at %g degrees and beta %g the series misses by %.3g", a, b, err)
			}
			if i == 1 && err > last/500 && err > 1e-14 {
				t.Errorf("at %g degrees the error falls from %.3g to %.3g, not as beta^3", a, last, err)
			}
			last = err
		}
	}
}

// The apparent speed of a jet is largest, gamma beta, at cos theta = beta: 3.04 at 18.2 degrees for 0.95c, and
// 7.02 at 8.1 degrees for 0.99c (Section 10.5). Below 1/sqrt(2) it never passes c.
func TestApparent(t *testing.T) {
	for _, c := range []struct{ b, v, a float64 }{{0.7, 0.980, 45.57}, {0.95, 3.042, 18.19}, {0.99, 7.018, 8.11}} {
		v, th := MostApparent(c.b)
		near(t, "the largest apparent speed", v, c.v, 0.001)
		near(t, "its angle in degrees", th*180/math.Pi, c.a, 0.01)
		near(t, "the apparent speed there", Apparent(c.b, th), v, 1e-12)
		for _, d := range []float64{-0.01, 0.01} {
			if Apparent(c.b, th+d) >= v {
				t.Errorf("at %g the apparent speed beside the top is not smaller", c.b)
			}
		}
	}
	near(t, "the apparent speed at 0.95c and 18 degrees", Apparent(0.95, deg(18)), 3.04, 0.005)
	if v, _ := MostApparent(1 / math.Sqrt2); math.Abs(v-1) > 1e-12 {
		t.Errorf("at 1/sqrt 2 the largest apparent speed is %g, want 1", v)
	}
}
