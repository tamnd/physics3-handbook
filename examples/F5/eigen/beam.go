package eigen

import "math"

// region beam

// BeamEnd integrates the equation of a beam vibrating in a mode, whose
// fourth derivative of y is b⁴ y, from the clamped end x = 0 to the free end
// x = 1, in n steps of RK4 for the vector of y and its first three
// derivatives. At the clamp y and y' are 0; the two missing starting values,
// the second and third derivatives, are taken as (1, 0) and as (0, 1). At the
// free end both must vanish, which the two starts can meet together only
// when the 2 × 2 determinant of their end values is 0. BeamEnd returns that
// determinant divided by cosh b, which keeps it between -1 and 1.
func BeamEnd(b float64, n int) float64 {
	b4 := b * b * b * b
	f := func(y, dy *[4]float64) { // y = (y, y', y'', y''')
		dy[0], dy[1], dy[2], dy[3] = y[1], y[2], y[3], b4*y[0]
	}
	end := func(u2, u3 float64) (float64, float64) {
		h := 1 / float64(n)
		y := [4]float64{0, 0, u2, u3}
		var k1, k2, k3, k4, t [4]float64
		for i := 0; i < n; i++ {
			f(&y, &k1)
			for j := range t {
				t[j] = y[j] + h/2*k1[j]
			}
			f(&t, &k2)
			for j := range t {
				t[j] = y[j] + h/2*k2[j]
			}
			f(&t, &k3)
			for j := range t {
				t[j] = y[j] + h*k3[j]
			}
			f(&t, &k4)
			for j := range y {
				y[j] += h / 6 * (k1[j] + 2*k2[j] + 2*k3[j] + k4[j])
			}
		}
		return y[2], y[3]
	}
	p2, p3 := end(1, 0)
	q2, q3 := end(0, 1)
	c := math.Cosh(b)
	return (p2*q3 - p3*q2) / c
}

// endregion
