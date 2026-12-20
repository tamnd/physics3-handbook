package main

import (
	"math"
	"math/rand/v2"
)

// Trapezoid integrates the samples f, at the steps dt, from the value y0 by the trapezoid rule (M1, Chapter 1,
// eq:trapezoid): y[k+1] = y[k] + (f[k] + f[k+1]) dt / 2.
func Trapezoid(f []float64, dt, y0 float64) []float64 {
	if len(f) == 0 {
		return nil
	}
	y := make([]float64, len(f))
	y[0] = y0
	for k := 1; k < len(f); k++ {
		y[k] = y[k-1] + 0.5*(f[k-1]+f[k])*dt
	}
	return y
}

// Twice integrates an acceleration record to the velocity and the position, from v0 and x0.
func Twice(a []float64, dt, v0, x0 float64) (v, x []float64) {
	v = Trapezoid(a, dt, v0)
	return v, Trapezoid(v, dt, x0)
}

// Sample returns the times k dt and the samples f(k dt) for k = 0 to n.
func Sample(f func(float64) float64, dt float64, n int) (t, y []float64) {
	t, y = make([]float64, n+1), make([]float64, n+1)
	for k := range t {
		t[k] = float64(k) * dt
		y[k] = f(t[k])
	}
	return
}

// Sensor adds a constant offset and random noise of the standard deviation sigma, independent from sample to sample,
// to a record.
func Sensor(a []float64, offset, sigma float64, rng *rand.Rand) []float64 {
	r := make([]float64, len(a))
	for k := range a {
		r[k] = a[k] + offset
		if sigma > 0 {
			r[k] += sigma * rng.NormFloat64()
		}
	}
	return r
}

// Lift is the ride of the figure fig:lift-height-two-ways: at rest for 2 s, up at 1.0 m/s^2 for 2 s to 2.0 m/s, at
// 2.0 m/s until 17 s, and down at 1.0 m/s^2 until 19 s. It climbs 2 + 26 + 2 = 30 m.
type Lift struct{}

func (Lift) A(t float64) float64 {
	switch {
	case t >= 2 && t < 4:
		return 1
	case t >= 17 && t < 19:
		return -1
	}
	return 0
}

func (Lift) V(t float64) float64 {
	switch {
	case t < 2:
		return 0
	case t < 4:
		return t - 2
	case t < 17:
		return 2
	case t < 19:
		return 2 - (t - 17)
	}
	return 0
}

func (Lift) Y(t float64) float64 {
	switch {
	case t < 2:
		return 0
	case t < 4:
		return 0.5 * (t - 2) * (t - 2)
	case t < 17:
		return 2 + 2*(t-4)
	case t < 19:
		return 28 + 2*(t-17) - 0.5*(t-17)*(t-17)
	}
	return 30
}

// RestOffset is the mean of the samples in the first rest seconds of a record, at the step dt, without the sample at
// the time rest itself: the offset of a sensor that is at rest at the start.
func RestOffset(a []float64, dt, rest float64) float64 {
	n := int(math.Round(rest / dt))
	if n > len(a) {
		n = len(a)
	}
	s := 0.0
	for _, x := range a[:n] {
		s += x
	}
	return s / float64(n)
}

// EndCorrect is the cure of the lab of M1 Chapter 1 for a ride that ends at rest: the velocity v_end at the end is an
// error, so the offset is v_end / T, and the program takes delta_a t off each velocity.
func EndCorrect(v []float64, dt float64) (w []float64, offset float64) {
	T := dt * float64(len(v)-1)
	offset = (v[len(v)-1] - v[0]) / T
	w = make([]float64, len(v))
	for k := range v {
		w[k] = v[k] - offset*float64(k)*dt
	}
	return w, offset
}

// NoiseRMS is the root-mean-square position error from white noise of the standard deviation sigma at the step dt,
// after the time t: a random walk of the velocity, sigma^2 dt t^3 / 3 for t much longer than dt.
func NoiseRMS(sigma, dt, t float64) float64 { return sigma * math.Sqrt(dt*t*t*t/3) }
