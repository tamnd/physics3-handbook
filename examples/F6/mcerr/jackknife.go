// The methods of part 2 of F6, Chapter 6: the jackknife of one and of two samples, the block bootstrap of a chain,
// and the crossings of a swing, from which the lab takes its periods.
package mcerr

import (
	"math"
	"math/rand/v2"
)

// region jackknife
// Jackknife returns the jackknife values of the statistic stat of x, its estimate corrected for bias, and its
// error. The value loo[i] leaves out point i. With tbar the mean of the n values, the bias of stat(x) is
// (n - 1)(tbar - stat(x)), and the error is the square root of (n - 1)/n times the sum of (loo[i] - tbar)^2.
func Jackknife(x []float64, stat func([]float64) float64) (loo []float64, est, err float64) {
	n := len(x)
	loo = make([]float64, n)
	y := make([]float64, n-1)
	for i := range x {
		copy(y, x[:i])
		copy(y[i:], x[i+1:])
		loo[i] = stat(y)
	}
	theta, tbar, s := stat(x), Mean(loo), 0.0
	for _, v := range loo {
		s += (v - tbar) * (v - tbar)
	}
	return loo, theta - float64(n-1)*(tbar-theta), math.Sqrt(float64(n-1) / float64(n) * s)
}

// endregion

// region jackpairs
// JackPairs is Jackknife for a statistic of two samples x and y measured apart. It leaves out each point of x with
// y whole, then each point of y with x whole. The two biases add, and the two errors add in quadrature.
func JackPairs(x, y []float64, stat func(x, y []float64) float64) (est, err float64) {
	theta := stat(x, y)
	_, ex, sx := Jackknife(x, func(a []float64) float64 { return stat(a, y) })
	_, ey, sy := Jackknife(y, func(b []float64) float64 { return stat(x, b) })
	return theta + (ex - theta) + (ey - theta), math.Hypot(sx, sy)
}

// endregion

// region blockboot
// BlockBoot is Bootstrap for a chain: it cuts x into len(x)/b blocks of b steps, draws that many blocks with
// replacement, and joins them into a new chain of the same length. Within a block the correlation survives.
func BlockBoot(x []float64, b int, stat func([]float64) float64, nb int, rng *rand.Rand) []float64 {
	m := len(x) / b
	vals := make([]float64, nb)
	y := make([]float64, m*b)
	for k := range vals {
		for j := 0; j < m; j++ {
			copy(y[j*b:(j+1)*b], x[rng.IntN(m)*b:])
		}
		vals[k] = stat(y)
	}
	return vals
}

// endregion

// Max returns the largest value of x.
func Max(x []float64) float64 {
	m := x[0]
	for _, v := range x[1:] {
		m = math.Max(m, v)
	}
	return m
}

// region crossings
// Crossings returns the times at which the readings w, taken at the times ts, cross their mean upward. It first
// subtracts the mean of w, which removes a constant offset of the sensor. Each crossing time is interpolated on the
// straight line between the two readings on either side. A crossing less than gap after the one before is noise,
// and is skipped.
func Crossings(ts, w []float64, gap float64) []float64 {
	m := Mean(w)
	var c []float64
	for i := 1; i < len(w); i++ {
		a, b := w[i-1]-m, w[i]-m
		if a < 0 && b >= 0 {
			t := ts[i-1] + (ts[i]-ts[i-1])*(-a)/(b-a)
			if len(c) == 0 || t-c[len(c)-1] > gap {
				c = append(c, t)
			}
		}
	}
	return c
}

// endregion

// Diffs returns the differences c[i+1] - c[i]: the periods between successive crossings.
func Diffs(c []float64) []float64 {
	d := make([]float64, len(c)-1)
	for i := range d {
		d[i] = c[i+1] - c[i]
	}
	return d
}
