// Package floats shows how a computer stores numbers, for F5 Chapter 2: the wrap of an integer, a checked
// conversion to 16 bits, the bits of a float64, the gap to its neighbour, and the tenth of a second chopped to
// a few binary digits, as in the clock of the Patriot battery at Dhahran.
package floats

import (
	"errors"
	"math"
)

// region toint16
// ErrRange reports a value that does not fit the target type.
var ErrRange = errors.New("floats: value out of range")

// ToInt16 converts x to an int16, dropping the fraction, and refuses
// a value that int16 cannot hold.
func ToInt16(x float64) (int16, error) {
	if math.IsNaN(x) || x <= math.MinInt16-1 || x >= math.MaxInt16+1 {
		return 0, ErrRange
	}
	return int16(x), nil
}

// endregion

// region parts
// Parts splits x into its sign bit, its biased exponent (11 bits)
// and its fraction (52 bits).
func Parts(x float64) (sign, exp, frac uint64) {
	b := math.Float64bits(x)
	return b >> 63, b >> 52 & 0x7ff, b & (1<<52 - 1)
}

// endregion

// Value rebuilds a normal float64 from its parts: (-1)^sign (1 + frac/2^52) 2^(exp-1023).
func Value(sign, exp, frac uint64) float64 {
	v := math.Ldexp(1+float64(frac)/(1<<52), int(exp)-1023)
	if sign == 1 {
		return -v
	}
	return v
}

// region spacing
// Spacing returns the gap from |x| to the next float64 above it.
func Spacing(x float64) float64 {
	x = math.Abs(x)
	return math.Nextafter(x, math.Inf(1)) - x
}

// endregion

// region chop
// ChoppedTenth returns 1/10 chopped after n binary digits, v, and
// what the chopping drops, e = 1/10 - v, for n up to 60.
func ChoppedTenth(n uint) (v, e float64) {
	p := uint64(1) << n
	m, r := p/10, p%10 // 2^n/10 = m + r/10
	return float64(m) / float64(p), float64(r) / 10 / float64(p)
}

// endregion

// region drift
// Drift returns the error, in seconds, of a clock that counts tenths
// of a second for the given hours and multiplies the count by 1/10
// chopped after n binary digits.
func Drift(hours float64, n uint) float64 {
	_, e := ChoppedTenth(n)
	return hours * 36000 * e
}

// endregion
