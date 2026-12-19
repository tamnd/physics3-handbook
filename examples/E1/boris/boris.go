// Package boris follows a charge in uniform electric and magnetic fields with the Boris method, an example of
// E1 Chapter 7 (the problem exr:mag-boris).
package boris

import "math"

// Vec is a vector in three dimensions.
type Vec [3]float64

// Add returns a + b.
func (a Vec) Add(b Vec) Vec { return Vec{a[0] + b[0], a[1] + b[1], a[2] + b[2]} }

// Scale returns k a.
func (a Vec) Scale(k float64) Vec { return Vec{k * a[0], k * a[1], k * a[2]} }

// Cross returns the cross product a x b.
func (a Vec) Cross(b Vec) Vec {
	return Vec{a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0]}
}

// Norm returns the length of a.
func (a Vec) Norm() float64 { return math.Sqrt(a[0]*a[0] + a[1]*a[1] + a[2]*a[2]) }

// Step makes one Boris step of length dt for a charge with the ratio qm = q/m in the fields e and b. It returns the
// new position and the new velocity.
func Step(x, v, e, b Vec, qm, dt float64) (Vec, Vec) {
	// region step
	vm := v.Add(e.Scale(qm * dt / 2)) // the first half of the electric kick
	t := b.Scale(qm * dt / 2)
	s := t.Scale(2 / (1 + t.Norm()*t.Norm()))
	vp := vm.Add(vm.Cross(t))
	v = vm.Add(vp.Cross(s))         // the turn about b, which keeps the speed
	v = v.Add(e.Scale(qm * dt / 2)) // the second half of the electric kick
	return x.Add(v.Scale(dt)), v
	// endregion
}

// Circle follows a charge with the speed 1 at a right angle to b = z, with q/m = 1 and no electric field, for 1000
// turns with the step dt. It returns the smallest and the largest distance from the mean position, and the largest
// change of the speed.
func Circle(dt float64) (lo, hi, dv float64) {
	n := int(math.Round(1000 * math.Pi / math.Atan(dt/2))) // the Boris step turns v by 2 atan(dt/2)
	x, v := Vec{}, Vec{1, 0, 0}
	xs := make([]Vec, n)
	var c Vec
	for i := range xs {
		x, v = Step(x, v, Vec{}, Vec{0, 0, 1}, 1, dt)
		xs[i], c = x, c.Add(x.Scale(1/float64(n)))
		dv = math.Max(dv, math.Abs(v.Norm()-1))
	}
	lo, hi = math.Inf(1), 0
	for _, p := range xs {
		r := p.Add(c.Scale(-1)).Norm()
		lo, hi = math.Min(lo, r), math.Max(hi, r)
	}
	return lo, hi, dv
}

// Drift starts a charge with the ratio qm = q/m at rest in e = y and b = z and follows it for two periods with the
// step dt. It returns the mean velocity along x and the largest distance from the x axis.
func Drift(qm, dt float64) (vx, height float64) {
	n := int(4 * math.Pi / dt)
	var x, v Vec
	for i := 0; i < n; i++ {
		x, v = Step(x, v, Vec{0, 1, 0}, Vec{0, 0, 1}, qm, dt)
		height = math.Max(height, math.Abs(x[1]))
	}
	return x[0] / (float64(n) * dt), height
}
