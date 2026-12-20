package main

import (
	"math"
	"math/cmplx"
)

// Osc is the driven oscillator x” + gamma x' + w0^2 x = Fc cos(w t) + Fs sin(w t), per unit mass.
type Osc struct{ W0, Gamma float64 }

// Q is the quality factor w0/gamma.
func (o Osc) Q() float64 { return o.W0 / o.Gamma }

// Wd is the angular frequency of the free motion, sqrt(w0^2 - gamma^2/4).
func (o Osc) Wd() float64 { return math.Sqrt(o.W0*o.W0 - o.Gamma*o.Gamma/4) }

// Response is the complex amplitude 1/(w0^2 - w^2 + i gamma w): the steady x is Re(F e^{i w t} Response(w)) for the
// force Re(F e^{i w t}).
func (o Osc) Response(w float64) complex128 {
	return 1 / complex(o.W0*o.W0-w*w, o.Gamma*w)
}

// Amp is the steady amplitude for the force F0 cos(w t), F0/sqrt((w0^2 - w^2)^2 + gamma^2 w^2).
func (o Osc) Amp(f0, w float64) float64 { return f0 * cmplx.Abs(o.Response(w)) }

// Lag is the angle delta by which x lags the force F0 cos(w t), from 0 to pi: tan(delta) = gamma w/(w0^2 - w^2).
func (o Osc) Lag(w float64) float64 { return math.Atan2(o.Gamma*w, o.W0*o.W0-w*w) }

// Peak gives the angular frequency w0 sqrt(1 - 1/(2 Q^2)) of the largest amplitude and that amplitude over F0/w0^2,
// Q/sqrt(1 - 1/(4 Q^2)), for Q > 1/sqrt(2).
func (o Osc) Peak() (w, a float64) {
	q := o.Q()
	return o.W0 * math.Sqrt(1-1/(2*q*q)), q / math.Sqrt(1-1/(4*q*q))
}

// HalfPower gives the two angular frequencies at which the mean power gamma <v^2> is half its peak,
// sqrt(w0^2 + gamma^2/4) -+ gamma/2. Their difference is gamma = w0/Q.
func (o Osc) HalfPower() (float64, float64) {
	s := math.Sqrt(o.W0*o.W0 + o.Gamma*o.Gamma/4)
	return s - o.Gamma/2, s + o.Gamma/2
}

// State is the position and the velocity.
type State struct{ X, V float64 }

// Drive is the force Fc cos(W t) + Fs sin(W t), per unit mass.
type Drive struct{ Fc, Fs, W float64 }

func (d Drive) at(t float64) float64 {
	s, c := math.Sincos(d.W * t)
	return d.Fc*c + d.Fs*s
}

func (o Osc) deriv(s State, f float64) State {
	return State{s.V, f - o.Gamma*s.V - o.W0*o.W0*s.X}
}

// RK4 takes one step h from the time t.
func (o Osc) RK4(d Drive, t float64, s State, h float64) State {
	add := func(a, b State, k float64) State { return State{a.X + k*b.X, a.V + k*b.V} }
	fm := d.at(t + h/2)
	k1 := o.deriv(s, d.at(t))
	k2 := o.deriv(add(s, k1, h/2), fm)
	k3 := o.deriv(add(s, k2, h/2), fm)
	k4 := o.deriv(add(s, k3, h), d.at(t+h))
	return State{s.X + h/6*(k1.X+2*k2.X+2*k3.X+k4.X), s.V + h/6*(k1.V+2*k2.V+2*k3.V+k4.V)}
}

// Run moves the oscillator from s at t = 0 for n steps of the size h and gives the n + 1 states.
func (o Osc) Run(d Drive, s State, h float64, n int) []State {
	out := make([]State, n+1)
	out[0] = s
	for k := range n {
		s = o.RK4(d, float64(k)*h, s, h)
		out[k+1] = s
	}
	return out
}

// Steady drives the oscillator from rest with at least steps steps in each period of the drive and of the free
// motion, for at least 50/gamma (the transient falls by e^{-25}, a whole number of periods of the drive), then
// projects x over two more periods on cos(w t) and sin(w t). It gives the amplitude A and the lag delta of
// x = A cos(w t - delta), and the mean power gamma <v^2>.
func (o Osc) Steady(d Drive, steps int) (amp, lag, power float64) {
	T := 2 * math.Pi / d.W
	spp := int(math.Ceil(float64(steps) * math.Max(1, o.W0/d.W)))
	h := T / float64(spp)
	pre := int(math.Ceil(50 / o.Gamma / T))
	var s State
	for k := range pre * spp {
		s = o.RK4(d, float64(k)*h, s, h)
	}
	var a, b, p float64
	for k := range 2 * spp {
		t := float64(pre*spp+k) * h
		sn, cs := math.Sincos(d.W * t)
		a, b, p = a+s.X*cs, b+s.X*sn, p+s.V*s.V
		s = o.RK4(d, t, s, h)
	}
	n := float64(spp)
	a, b = a/n, b/n
	// x = A cos(w t - delta) = A cos(delta) cos(w t) + A sin(delta) sin(w t)
	return math.Hypot(a, b), math.Atan2(b, a), o.Gamma * p / (2 * n)
}

// Exact gives x and v at the time t for the drive d and the start x0, v0, for weak damping: the steady motion plus
// the free motion that makes up the start.
func (o Osc) Exact(d Drive, x0, v0, t float64) (x, v float64) {
	r := complex(d.Fc, -d.Fs) * o.Response(d.W) // x_p = Re(r e^{i w t})
	e := cmplx.Exp(complex(0, d.W*t))
	xp := real(r * e)
	vp := real(complex(0, d.W) * r * e)
	// the free part starts at x0 - x_p(0), v0 - v_p(0)
	a := x0 - real(r)
	b0 := v0 - real(complex(0, d.W)*r)
	g, wd := o.Gamma, o.Wd()
	bb := (b0 + g*a/2) / wd
	ex := math.Exp(-g * t / 2)
	sn, cs := math.Sincos(wd * t)
	u := a*cs + bb*sn
	return xp + ex*u, vp + ex*(-g/2*u+wd*(-a*sn+bb*cs))
}

// Golden finds the maximum of f between lo and hi by golden-section search.
func Golden(f func(float64) float64, lo, hi float64, iter int) float64 {
	r := (math.Sqrt(5) - 1) / 2
	c, d := hi-r*(hi-lo), lo+r*(hi-lo)
	fc, fd := f(c), f(d)
	for range iter {
		if fc > fd {
			hi, d, fd = d, c, fc
			c = hi - r*(hi-lo)
			fc = f(c)
		} else {
			lo, c, fc = c, d, fd
			d = lo + r*(hi-lo)
			fd = f(d)
		}
	}
	return (lo + hi) / 2
}

// Bisect finds the point between lo and hi at which f changes sign.
func Bisect(f func(float64) float64, lo, hi float64) float64 {
	flo := f(lo)
	for range 100 {
		m := (lo + hi) / 2
		if hi-lo < 1e-11*math.Abs(hi) {
			break
		}
		if fm := f(m); (fm < 0) == (flo < 0) {
			lo, flo = m, fm
		} else {
			hi = m
		}
	}
	return (lo + hi) / 2
}
