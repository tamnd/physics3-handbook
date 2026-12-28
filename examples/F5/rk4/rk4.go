// Package rk4 integrates systems of ordinary differential equations y' = f(t, y): Euler's method, the midpoint
// method and the classical Runge-Kutta method of order 4 with a fixed step, the Runge-Kutta method with a step that
// adapts to an error estimate from step doubling, and the implicit Euler step for a linear system of two
// equations. It is the code of F5 Chapter 6.
package rk4

import "math"

// region types

// Func is the right side of the system y' = f(t, y). It writes f(t, y) into
// dy, which has the length of y.
type Func func(t float64, y, dy []float64)

// Method takes one step of the length h from (t, y) and returns the new state.
type Method func(f Func, t float64, y []float64, h float64) []float64

// endregion

// slope returns f(t, y) in a new slice.
func slope(f Func, t float64, y []float64) []float64 {
	dy := make([]float64, len(y))
	f(t, y, dy)
	return dy
}

// along returns y + a k in a new slice.
func along(y []float64, a float64, k []float64) []float64 {
	out := make([]float64, len(y))
	for i := range y {
		out[i] = y[i] + a*k[i]
	}
	return out
}

// region euler

// Euler follows the slope at the start for the whole step: y + h k1, with
// k1 = f(t, y).
func Euler(f Func, t float64, y []float64, h float64) []float64 {
	return along(y, h, slope(f, t, y))
}

// endregion

// region rk

// Midpoint takes half an Euler step to find the slope at the middle,
// k2 = f(t + h/2, y + h k1/2), and follows that slope for the whole step.
func Midpoint(f Func, t float64, y []float64, h float64) []float64 {
	k1 := slope(f, t, y)
	k2 := slope(f, t+h/2, along(y, h/2, k1))
	return along(y, h, k2)
}

// Step is the classical Runge-Kutta step of order 4. It takes four slopes:
// one at the start, two at the middle and one at the end. It follows their
// mean with the weights 1, 2, 2, 1.
func Step(f Func, t float64, y []float64, h float64) []float64 {
	k1 := slope(f, t, y)
	k2 := slope(f, t+h/2, along(y, h/2, k1))
	k3 := slope(f, t+h/2, along(y, h/2, k2))
	k4 := slope(f, t+h, along(y, h, k3))
	out := make([]float64, len(y))
	for i := range y {
		out[i] = y[i] + h*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6
	}
	return out
}

// endregion

// region fixed

// Fixed takes n steps of the method m with the step h from (t0, y0) and
// returns the state at t0 + n h.
func Fixed(m Method, f Func, t0 float64, y0 []float64, h float64, n int) []float64 {
	y := y0
	for i := range n {
		y = m(f, t0+float64(i)*h, y, h)
	}
	return y
}

// endregion

// region double

// Double takes one RK4 step of the length h and two of the length h/2 from
// (t, y). The error of one step goes as h^5, so the difference of the two
// results is about 15 times the error of the second. Double returns the
// second result with that error taken off, and the estimate of the error,
// as a length relative to the length of the state.
func Double(f Func, t float64, y []float64, h float64) ([]float64, float64) {
	one := Step(f, t, y, h)
	two := Step(f, t+h/2, Step(f, t, y, h/2), h/2)
	out := make([]float64, len(y))
	var e2, y2 float64
	for i := range y {
		d := (two[i] - one[i]) / 15
		out[i] = two[i] + d
		e2 += d * d
		y2 += two[i] * two[i]
	}
	return out, math.Sqrt(e2 / y2)
}

// endregion

// region solver

// Solver integrates y' = f(t, y) with an adaptive step. Each step is a
// doubled RK4 step. The step is kept when its error estimate is at most Tol;
// either way the next step is h times 0.9 (Tol/err)^(1/5), kept between h/4
// and 4h.
type Solver struct {
	F     Func
	T     float64
	Y     []float64
	H     float64 // the length of the next step
	Tol   float64 // the largest error of one step, relative to the length of the state
	Steps int     // the steps kept
	Lost  int     // the steps tried and thrown away
}

// Advance takes one step that is kept, cut short if it would pass t1, and
// returns its length.
func (s *Solver) Advance(t1 float64) float64 {
	for {
		h, last := s.H, false
		if s.T+h >= t1 {
			h, last = t1-s.T, true
		}
		y, err := Double(s.F, s.T, s.Y, h)
		grow := 4.0
		if err > 0 {
			grow = min(4, max(0.25, 0.9*math.Pow(s.Tol/err, 0.2)))
		}
		if err > s.Tol {
			s.Lost++
			s.H = h * grow
			continue
		}
		s.Steps++
		s.Y = y
		if last {
			s.T = t1
		} else {
			s.T += h
		}
		if !last || grow < 1 {
			s.H = h * grow
		}
		return h
	}
}

// To advances the solver to the time t1 and returns the state there.
func (s *Solver) To(t1 float64) []float64 {
	for s.T < t1 {
		s.Advance(t1)
	}
	return s.Y
}

// endregion

// region implicit

// Implicit takes one implicit Euler step of the length h for the linear
// system y' = A y of two equations. The step uses the slope at its end, so it
// solves (I - h A) y_new = y, here by Cramer's rule.
func Implicit(a [2][2]float64, y [2]float64, h float64) [2]float64 {
	m00, m01 := 1-h*a[0][0], -h*a[0][1]
	m10, m11 := -h*a[1][0], 1-h*a[1][1]
	det := m00*m11 - m01*m10
	return [2]float64{(m11*y[0] - m01*y[1]) / det, (m00*y[1] - m10*y[0]) / det}
}

// endregion
