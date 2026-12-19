// The model of the slip-roll simulation: a solid sphere (I = 2/5 m R^2) on a slope of angle theta. It starts with
// the speed v0 down the slope and no spin. While v > omega R the contact point slides down the slope, so kinetic
// friction mu_k m g cos(theta) acts up the slope:
//
//	dv/dt = g (sin(theta) - mu_k cos(theta))
//	d(omega)/dt = 5 mu_k g cos(theta) / (2R)
//
// The gap v - omega R shrinks at g (3.5 mu_k cos(theta) - sin(theta)), so the slip stops at
// t* = v0 / (g (3.5 mu_k cos(theta) - sin(theta))) when mu_k > (2/7) tan(theta). From then on the sphere rolls,
// with dv/dt = (5/7) g sin(theta), as long as mu_s >= (2/7) tan(theta).
package main

import "math"

// Ball is the sphere and the slope: the mass M (kg), the radius R (m), the angle Theta (rad), the coefficient of
// kinetic friction Mu, and g.
type Ball struct {
	M, R, Theta, Mu, G float64
}

// State is the state of the ball: the time, the distance of the centre down the slope, the speed, the spin, the
// distance that the contact point has slid, and whether the ball rolls.
type State struct {
	T, X, V, W, Slide float64
	Rolls             bool
}

// accel gives dv/dt and d(omega)/dt in the state s.
func (b Ball) accel(s State) (float64, float64) {
	sin, cos := math.Sin(b.Theta), math.Cos(b.Theta)
	if s.Rolls {
		a := 5.0 / 7 * b.G * sin
		return a, a / b.R
	}
	return b.G * (sin - b.Mu*cos), 2.5 * b.Mu * b.G * cos / b.R
}

// Energy gives the kinetic energy of translation, the kinetic energy of rotation and the potential energy, with
// the zero at the start.
func (b Ball) Energy(s State) (kt, kr, u float64) {
	I := 0.4 * b.M * b.R * b.R
	return 0.5 * b.M * s.V * s.V, 0.5 * I * s.W * s.W, b.M * b.G * math.Sin(b.Theta) * (0 - s.X) // 0 - x: no -0 at x = 0
}

// Loss is the work of kinetic friction, mu_k m g cos(theta) times the distance that the contact point slid.
func (b Ball) Loss(s State) float64 { return b.Mu * b.M * b.G * math.Cos(b.Theta) * s.Slide }

// Step moves the state by h. In each phase the accelerations are constant, so x += v h + a h^2/2 and v += a h are
// exact. When the gap v - omega R would change sign in the step, it stops the step there (by a linear
// interpolation of the gap, also exact here) and sets Rolls; the rest of the step is a step of rolling. In the step
// where the slip stops, it gives back the state at the end of the slip and true.
func (b Ball) Step(s *State, h float64) (State, bool) {
	if s.Rolls {
		b.move(s, h)
		return State{}, false
	}
	gap0 := s.V - s.W*b.R
	n := *s
	b.move(&n, h)
	gap1 := n.V - n.W*b.R
	if gap1 > 0 {
		*s = n
		return State{}, false
	}
	f := gap0 / (gap0 - gap1)
	b.move(s, f*h)
	s.W, s.Rolls = s.V/b.R, true
	at := *s
	b.move(s, (1-f)*h)
	return at, true
}

func (b Ball) move(s *State, h float64) {
	a, al := b.accel(*s)
	gap0 := s.V - s.W*b.R
	s.X += s.V*h + a*h*h/2
	s.V += a * h
	s.W += al * h
	if !s.Rolls {
		s.Slide += (gap0 + s.V - s.W*b.R) / 2 * h
	}
	s.T += h
}

// Exact is the time t*, the speed v*, the distance x* of the centre and the distance slid at the end of the slip.
func (b Ball) Exact(v0 float64) (ts, vs, xs, slide float64) {
	sin, cos := math.Sin(b.Theta), math.Cos(b.Theta)
	ts = v0 / (b.G * (3.5*b.Mu*cos - sin))
	a := b.G * (sin - b.Mu*cos)
	return ts, v0 + a*ts, v0*ts + a*ts*ts/2, v0 * ts / 2
}
