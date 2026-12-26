// Package freefall finds the free fall in the readings of the accelerometer of a phone, for the lab of F5
// Chapter 1. A phone in free fall reads an acceleration near zero, since nothing but gravity acts on it.
package freefall

// region interval
// Interval returns the start and the end of the longest run of readings
// whose magnitude a is below thr. The run starts at its first reading and
// ends at the first reading after it, so end - start counts whole samples.
// A run still going at the last reading is not counted.
func Interval(t, a []float64, thr float64) (start, end float64) {
	best, first := -1.0, -1
	for i := range a {
		if a[i] < thr {
			if first < 0 {
				first = i
			}
			continue
		}
		if first >= 0 && t[i]-t[first] > best {
			best, start, end = t[i]-t[first], t[first], t[i]
		}
		first = -1
	}
	return start, end
}

// endregion
