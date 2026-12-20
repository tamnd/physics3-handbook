package main

import "math"

// Circuit is a resistor R, an inductor L and a capacitor C in series.
type Circuit struct{ R, L, C float64 }

// Omega0 is the resonant angular frequency 1/sqrt(L C).
func (c Circuit) Omega0() float64 { return 1 / math.Sqrt(c.L*c.C) }

// Q is the quality factor (1/R) sqrt(L/C) = omega0 L/R.
func (c Circuit) Q() float64 { return math.Sqrt(c.L/c.C) / c.R }

// Gamma is the decay rate R/(2L) of the amplitude of the free circuit.
func (c Circuit) Gamma() float64 { return c.R / (2 * c.L) }

// X is the reactance omega L - 1/(omega C) at the angular frequency w.
func (c Circuit) X(w float64) float64 { return w*c.L - 1/(w*c.C) }

// Amp is the amplitude V0/|Z| of the steady current for the source V0 sin(w t).
func (c Circuit) Amp(v0, w float64) float64 { return v0 / math.Hypot(c.R, c.X(w)) }

// Phase is the angle by which the current lags the source, atan((omega L - 1/(omega C))/R).
func (c Circuit) Phase(w float64) float64 { return math.Atan2(c.X(w), c.R) }

// HalfPower gives the two angular frequencies at which the mean power is half its peak,
// sqrt(omega0^2 + gamma^2) -+ gamma. Their difference is R/L.
func (c Circuit) HalfPower() (float64, float64) {
	w0, g := c.Omega0(), c.Gamma()
	s := math.Sqrt(w0*w0 + g*g)
	return s - g, s + g
}

// State is the charge q on the capacitor and the current i.
type State struct{ Q, I float64 }

// deriv gives dq/dt = i and di/dt = (v - R i - q/C)/L for the source voltage v.
func (c Circuit) deriv(v float64, s State) State {
	return State{s.I, (v - c.R*s.I - s.Q/c.C) / c.L}
}

// RK4 takes one step h from the time t with the source v(t).
func (c Circuit) RK4(v func(float64) float64, t float64, s State, h float64) State {
	add := func(a, b State, k float64) State { return State{a.Q + k*b.Q, a.I + k*b.I} }
	vm := v(t + h/2)
	k1 := c.deriv(v(t), s)
	k2 := c.deriv(vm, add(s, k1, h/2))
	k3 := c.deriv(vm, add(s, k2, h/2))
	k4 := c.deriv(v(t+h), add(s, k3, h))
	return State{s.Q + h/6*(k1.Q+2*k2.Q+2*k3.Q+k4.Q), s.I + h/6*(k1.I+2*k2.I+2*k3.I+k4.I)}
}

// Energy is q^2/(2C) + L i^2/2.
func (c Circuit) Energy(s State) float64 { return s.Q*s.Q/(2*c.C) + c.L*s.I*s.I/2 }

// Steady drives the circuit from rest with v0 sin(w t), with at least steps steps in each period of the source and
// of the circuit, for at least 25 decay times 2L/R (a whole number of periods), then projects the current over two
// more periods on sin(w t) and cos(w t). It gives the amplitude and the phase lag of the current, and the amplitude
// of the capacitor voltage.
func (c Circuit) Steady(v0, w float64, steps int) (amp, lag, vc float64) {
	T := 2 * math.Pi / w
	spp := int(math.Ceil(float64(steps) * math.Max(1, c.Omega0()/w)))
	h := T / float64(spp)
	pre := int(math.Ceil(25 / c.Gamma() / T))
	src := func(t float64) float64 { return v0 * math.Sin(w*t) }
	var s State
	t := 0.0
	for k := range pre * spp {
		s = c.RK4(src, t, s, h)
		t = float64(k+1) * h
	}
	var a, b, qa, qb float64
	for k := range 2 * spp {
		sn, cs := math.Sincos(w * t)
		a, b = a+s.I*sn, b+s.I*cs
		qa, qb = qa+s.Q*sn, qb+s.Q*cs
		s = c.RK4(src, t, s, h)
		t = float64(pre*spp+k+1) * h
	}
	n := float64(spp)
	a, b, qa, qb = a/n, b/n, qa/n, qb/n
	// i = amp sin(w t - lag) = amp (cos(lag) sin(w t) - sin(lag) cos(w t))
	return math.Hypot(a, b), math.Atan2(-b, a), math.Hypot(qa, qb) / c.C
}

// Bisect finds the angular frequency between lo and hi at which f changes sign.
func Bisect(f func(float64) float64, lo, hi float64) float64 {
	flo := f(lo)
	for range 60 {
		m := math.Sqrt(lo * hi)
		if hi/lo-1 < 1e-14 {
			break
		}
		if fm := f(m); (fm < 0) == (flo < 0) {
			lo, flo = m, fm
		} else {
			hi = m
		}
	}
	return math.Sqrt(lo * hi)
}
