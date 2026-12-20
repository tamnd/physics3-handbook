// Package holdforce finds the force that holds a ring at rest against pulls in a plane, an example of F3 Chapter 1
// (the problem exr:vec-go-forces).
package holdforce

import "math"

// Hold returns the size and the angle in degrees of the force
// that cancels the forces of sizes f at the angles deg.
func Hold(f, deg []float64) (float64, float64) {
	// region hold
	var x, y float64
	for k := range f {
		t := deg[k] * math.Pi / 180
		x += f[k] * math.Cos(t)
		y += f[k] * math.Sin(t)
	}
	a := math.Atan2(-y, -x) * 180 / math.Pi
	if a < 0 {
		a += 360
	}
	return math.Hypot(x, y), a
	// endregion
}

// Star returns n pulls of size 1 at the angles 360 k / n degrees, k = 0, 1, ..., n - 1.
func Star(n int) (f, deg []float64) {
	f, deg = make([]float64, n), make([]float64, n)
	for k := range n {
		f[k], deg[k] = 1, 360*float64(k)/float64(n)
	}
	return f, deg
}
