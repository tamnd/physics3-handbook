// The clock of the lab of F5 Chapter 2, section 6: a count of tenths of a second turned into seconds in four ways.
package floats

// region clock
// Clock returns the time after n ticks of a tenth of a second, found
// in four ways: the count times 1/10 chopped after 23 binary digits,
// as in the Patriot; the count times the float32 nearest 1/10, with
// the product taken in float64; and the sum of 1/10 added once a tick
// in float32 and in float64.
func Clock(n int) (patriot, count32, sum32, sum64 float64) {
	v, _ := ChoppedTenth(23)
	var s32 float32
	var s64 float64
	for i := 0; i < n; i++ {
		s32 += 0.1
		s64 += 0.1
	}
	tenth32 := float64(float32(0.1)) // 0.100000001490116...
	return float64(n) * v, float64(n) * tenth32, float64(s32), s64
}

// endregion
