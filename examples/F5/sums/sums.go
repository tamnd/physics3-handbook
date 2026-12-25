// Package sums adds many floating-point numbers, for F5 Chapter 2: in order, with the compensation of Kahan, and
// the sum of 1/k² forward and backward in float32. A small generator, SplitMix64, gives the same random numbers
// on any machine, so that the figures of the chapter can repeat the runs.
package sums

// region plain
// Plain adds the numbers in order.
func Plain(xs []float64) float64 {
	s := 0.0
	for _, x := range xs {
		s += x
	}
	return s
}

// endregion

// region kahan
// Kahan adds the numbers in order and carries in c the part of each
// term that the addition to s lost.
func Kahan(xs []float64) float64 {
	s, c := 0.0, 0.0
	for _, x := range xs {
		y := x - c      // the term with the last loss put back
		t := s + y      // the low digits of y are lost here
		c = (t - s) - y // the part of y that did not reach t, negated
		s = t
	}
	return s
}

// endregion

// region basel
// Basel32 adds 1/k² for k = 1 to n in float32, from k = 1 up if
// forward is true and from k = n down if it is false.
func Basel32(n int, forward bool) float32 {
	var s float32
	for i := 1; i <= n; i++ {
		k := i
		if !forward {
			k = n + 1 - i
		}
		s += 1 / float32(k*k)
	}
	return s
}

// endregion

// SplitMix is the state of the generator SplitMix64 of Steele, Lea and Flood.
type SplitMix uint64

// Next returns the next 64 random bits.
func (s *SplitMix) Next() uint64 {
	*s += 0x9e3779b97f4a7c15
	z := uint64(*s)
	z = (z ^ z>>30) * 0xbf58476d1ce4e5b9
	z = (z ^ z>>27) * 0x94d049bb133111eb
	return z ^ z>>31
}

// Uniform returns m/2^53 with m the top 53 bits of Next, a number in [0, 1).
func (s *SplitMix) Uniform() float64 {
	return float64(s.Next()>>11) / (1 << 53)
}
