// Package hyptest tests the hypothesis of the background only against background and signal, for F6 Chapter 7:
// the count in a window as the test statistic, its likelihood ratio, the p-value by the sum and by toys, the
// significance Z, the errors of the two kinds and the power. The counts come from the package counts of Chapter 1,
// and the window is the one of its CMS events: 12 events from 121 to 130 GeV, where the sidebands give the
// background 4.2.
package hyptest

import (
	"math"
	"math/rand/v2"

	"github.com/tamnd/physics3-handbook/examples/F6/counts"
)

// region ratio
// LogRatio returns ln of the likelihood ratio P(n | b + s)/P(n | b) of n
// counts, for the signal s on the background b: n ln(1 + s/b) - s. It
// grows with n for every s > 0.
func LogRatio(n int, b, s float64) float64 {
	return float64(n)*math.Log1p(s/b) - s
}

// endregion

// region pvalue
// PValue returns the probability of n or more counts on the background b
// only: the p-value of the count n.
func PValue(n int, b float64) float64 {
	return counts.Tail(n, b)
}

// Z returns the significance of the p-value p: the number of standard
// deviations beyond which a Gaussian has the area p on one side.
func Z(p float64) float64 {
	return math.Sqrt2 * math.Erfcinv(2*p)
}

// P returns the one-sided p-value of the significance z, 1 - Phi(z).
func P(z float64) float64 {
	return 0.5 * math.Erfc(z/math.Sqrt2)
}

// endregion

// region toys
// Toys draws k counts on the background b and returns the fraction of
// them that reach n, the p-value of n by toys, with its standard error.
func Toys(n int, b float64, k int, r *rand.Rand) (p, u float64) {
	hits := 0
	for range k {
		if counts.Draw(b, r) >= n {
			hits++
		}
	}
	p = float64(hits) / float64(k)
	return p, math.Sqrt(p * (1 - p) / float64(k))
}

// endregion

// region power
// Critical returns the smallest count c whose p-value on the background b
// is at most alpha. The test rejects the background only when n >= c.
func Critical(b, alpha float64) int {
	c := int(b)
	for PValue(c, b) > alpha {
		c++
	}
	return c
}

// Power returns the probability that a count on b + s reaches c: the power
// of the test with the critical count c against the signal s.
func Power(c int, b, s float64) float64 {
	return counts.Tail(c, b+s)
}

// GaussPower returns the power of the one-sided test at the level alpha of
// a Gaussian measurement of standard deviation 1, when its true mean is
// mu: 1 - Phi(z_alpha - mu).
func GaussPower(mu, alpha float64) float64 {
	return P(Z(alpha) - mu)
}

// endregion

// region scan
// Point is the test of one window of a scan: its centre M, its count N,
// the count Nsb of its two sidebands, the background B from them, and the
// p-value of N on B.
type Point struct {
	M      float64
	N, Nsb int
	B, P   float64
}

// Scan slides a window of 9 GeV from the centre lo to hi in steps of
// step, with the sidebands of Chapter 1 from 7.5 to 22.5 GeV on each
// side, and tests the count of each window on its own background.
func Scan(ev []counts.Event, lo, hi, step float64) []Point {
	var pts []Point
	for i := 0; lo+float64(i)*step <= hi+1e-9; i++ {
		m := lo + float64(i)*step
		n := counts.Count(ev, m-4.5, m+4.5)
		nsb := counts.Count(ev, m-22.5, m-7.5) + counts.Count(ev, m+7.5, m+22.5)
		b, _ := counts.Sideband(nsb, 30, 9)
		pts = append(pts, Point{m, n, nsb, b, PValue(n, b)})
	}
	return pts
}

// endregion
