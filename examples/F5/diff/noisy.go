package diff

// region lineslope

// LineSlope returns the slope of the least-squares straight line through the
// 2m+1 values y[j-m], ..., y[j+m], taken at the spacing h. The line's slope is
// the sum of k y[j+k] over k = -m, ..., m, divided by h times the sum of k².
// For m = 1 it is the central difference with the step h.
func LineSlope(y []float64, j, m int, h float64) float64 {
	s, q := 0.0, 0.0
	for k := -m; k <= m; k++ {
		s += float64(k) * y[j+k]
		q += float64(k * k)
	}
	return s / (q * h)
}

// endregion
