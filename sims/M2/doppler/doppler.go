package main

import "math"

// Vec is a point or a velocity in the plane, in the frame of the air.
type Vec struct{ X, Y float64 }

// Sub gives a - b.
func (a Vec) Sub(b Vec) Vec { return Vec{a.X - b.X, a.Y - b.Y} }

// Norm gives the length of a.
func (a Vec) Norm() float64 { return math.Hypot(a.X, a.Y) }

// Path gives the position of a body at the time t, in the frame of the air.
type Path func(t float64) Vec

// Straight is the path p0 + vel t.
func Straight(p0, vel Vec) Path {
	return func(t float64) Vec { return Vec{p0.X + vel.X*t, p0.Y + vel.Y*t} }
}

// Circle is the path c + r (cos(w t + phase), sin(w t + phase)).
func Circle(c Vec, r, w, phase float64) Path {
	return func(t float64) Vec { return Vec{c.X + r*math.Cos(w*t+phase), c.Y + r*math.Sin(w*t+phase)} }
}

// Doppler gives the frequency f (v + vobs)/(v - vsrc) that an observer measures (eq:wsp-doppler). Each speed is
// relative to the air and positive toward the other body.
func Doppler(f, v, vobs, vsrc float64) float64 { return f * (v + vobs) / (v - vsrc) }

// Arrival gives the time when the crest that the source sends at the time te meets the observer. The crest is a
// circle of radius v (t - te) round the point src(te). The observer must move slower than v. The time is found by
// bisection to the round-off of the time.
func Arrival(src, obs Path, v, te float64) float64 {
	s := src(te)
	g := func(t float64) float64 { return obs(t).Sub(s).Norm() - v*(t-te) }
	if g(te) <= 0 {
		return te
	}
	d := g(te) / v
	for g(te+d) > 0 {
		d *= 2
	}
	lo, hi := te, te+d
	for i := 0; i < 2000; i++ {
		m := lo + (hi-lo)/2
		if m <= lo || m >= hi {
			break
		}
		if g(m) > 0 {
			lo = m
		} else {
			hi = m
		}
	}
	return lo + (hi-lo)/2
}

// Heard counts crests. The source sends a crest at each time t0 + n/f, n = 0, 1, ..., count. Heard gives the
// arrival time of each crest at the observer, and the frequency 1/(t_{n+1} - t_n) that the observer measures
// between each crest and the next, with the middle of the two arrival times.
func Heard(src, obs Path, v, f, t0 float64, count int) (arrive, mid, freq []float64) {
	arrive = make([]float64, count+1)
	for n := range arrive {
		arrive[n] = Arrival(src, obs, v, t0+float64(n)/f)
	}
	for n := 0; n < count; n++ {
		mid = append(mid, (arrive[n]+arrive[n+1])/2)
		freq = append(freq, 1/(arrive[n+1]-arrive[n]))
	}
	return arrive, mid, freq
}

// CarAngle gives the frequency f v/(v - u cos(theta)) of eq:wsp-doppler-angle for a car that passes a listener on a
// straight road at the speed u and the closest distance d. The car is nearest at the time 0, and theta is the angle
// between its velocity and the line from the car to the listener at the time te when the sound leaves the car.
func CarAngle(f, v, u, d, te float64) float64 {
	x := u * te
	cos := -x / math.Hypot(x, d)
	return f * v / (v - u*cos)
}

// Reached tells whether a sound that the source sent at a time from tmin to now has reached the point p at the time
// now. For a source on a straight line the margin v (now - te) - |p - src(te)| is concave in te, so a ternary search
// finds its largest value.
func Reached(src Path, v, tmin, now float64, p Vec) bool {
	h := func(te float64) float64 { return v*(now-te) - p.Sub(src(te)).Norm() }
	lo, hi := tmin, now
	for i := 0; i < 300; i++ {
		a, b := lo+(hi-lo)/3, hi-(hi-lo)/3
		if h(a) < h(b) {
			lo = a
		} else {
			hi = b
		}
	}
	return h((lo+hi)/2) >= 0
}

// MachAngle finds the half angle of the cone of a source that moves along x at the speed u > v, from the field of
// the crests: a point at the distance ell behind the source, at the angle alpha from the line of the path, has
// heard the source when alpha is smaller than the half angle. The source has moved for the time span before now.
func MachAngle(v, u, ell, span float64) float64 {
	src := Straight(Vec{}, Vec{u, 0})
	now := 0.0
	lo, hi := 1e-6, math.Pi/2-1e-6
	for i := 0; i < 80; i++ {
		a := (lo + hi) / 2
		p := Vec{-ell * math.Cos(a), ell * math.Sin(a)}
		if Reached(src, v, now-span, now, p) {
			lo = a
		} else {
			hi = a
		}
	}
	return (lo + hi) / 2
}

// Droop gives the angle of the cord below the horizontal, sin(theta_c) = g T^2/(4 pi^2 ell) (eq:wsp-lab-circle).
func Droop(g, T, ell float64) float64 { return math.Asin(g * T * T / (4 * math.Pi * math.Pi * ell)) }

// CircleSpeed gives the radius ell cos(theta_c) of the circle of the phone and its speed 2 pi r/T.
func CircleSpeed(g, T, ell float64) (r, u float64) {
	r = ell * math.Cos(Droop(g, T, ell))
	return r, 2 * math.Pi * r / T
}

// LabSpeed gives the speed v (fmax - fmin)/(fmax + fmin) and the tone 2 fmax fmin/(fmax + fmin) of
// eq:wsp-lab-speed.
func LabSpeed(v, fmax, fmin float64) (u, f float64) {
	return v * (fmax - fmin) / (fmax + fmin), 2 * fmax * fmin / (fmax + fmin)
}

// MeanSE gives the mean of xs and its standard error, the sample standard deviation divided by sqrt(n).
func MeanSE(xs []float64) (m, se float64) {
	for _, x := range xs {
		m += x
	}
	n := float64(len(xs))
	m /= n
	s := 0.0
	for _, x := range xs {
		s += (x - m) * (x - m)
	}
	return m, math.Sqrt(s/(n-1)) / math.Sqrt(n)
}
