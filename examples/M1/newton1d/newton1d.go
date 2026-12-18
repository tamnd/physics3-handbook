// Package newton1d steps Newton's second law along one axis, an example of M1 Chapter 3.
package newton1d

// Force gives the force on the body, in newtons, at the time t, the position x and the velocity v.
type Force func(t, x, v float64) float64

// State is the time, the position and the velocity of the body.
type State struct {
	T, X, V float64
}

// Euler makes one step of length h with Euler's method for m dv/dt = F and dx/dt = v.
// It uses the force and the velocity at the start of the step for the whole step.
func Euler(f Force, m float64, s State, h float64) State {
	// region euler
	a := f(s.T, s.X, s.V) / m // acceleration at the start of the step
	return State{
		T: s.T + h,
		X: s.X + s.V*h,
		V: s.V + a*h,
	}
	// endregion
}

// Midpoint makes one step of length h with the midpoint method. It takes a half
// step with Euler's method and uses the velocity and the acceleration there.
func Midpoint(f Force, m float64, s State, h float64) State {
	// region midpoint
	a := f(s.T, s.X, s.V) / m
	tm := s.T + h/2 // the middle of the step
	xm := s.X + s.V*h/2
	vm := s.V + a*h/2
	am := f(tm, xm, vm) / m // acceleration at the middle
	return State{
		T: s.T + h,
		X: s.X + vm*h,
		V: s.V + am*h,
	}
	// endregion
}

// Run makes n steps of length h from s with the step function step and returns
// the n+1 states, the first of which is s.
func Run(step func(Force, float64, State, float64) State, f Force, m float64, s State, h float64, n int) []State {
	out := make([]State, 0, n+1)
	out = append(out, s)
	for k := 0; k < n; k++ {
		s = step(f, m, s, h)
		out = append(out, s)
	}
	return out
}
