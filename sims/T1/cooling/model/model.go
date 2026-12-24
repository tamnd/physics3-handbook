// Package model is the model of the cooling simulation: a cup of hot water that loses heat by Newton's law of
// cooling and, if it is open, by radiation and by evaporation, and the least-squares fits of these models to a
// logged curve. The command in the folder above writes the data of the figures with it, and the WebAssembly bundle
// of T1 (sims/web/T1) runs it.
//
// Temperatures are in degrees Celsius, times in seconds, and all other quantities in SI units.
package model

import (
	"errors"
	"math"
	"math/rand/v2"
)

// Sigma is the Stefan-Boltzmann constant in W/(m^2 K^4), and Zero is 0 degrees Celsius in kelvins.
const (
	Sigma = 5.670374419e-8
	Zero  = 273.15
)

// Cup is a cup of water: its heat capacity C (J/K), the loss HA (W/K) by contact with the air, the temperature Ta of
// the room (C), the emissivity times the area EA (m^2) of the wall that radiates to the room, and the heat Ev (W/Pa)
// that the vapour takes for each pascal by which the vapour pressure of the water is above that of the air. RH is
// the relative humidity of the air, from 0 to 1.
type Cup struct {
	C, HA, Ta, EA, Ev, RH float64
}

// Vapour is the vapour pressure of water at t degrees Celsius, in pascals, by the formula of Magnus.
func Vapour(t float64) float64 { return 610.94 * math.Exp(17.625*t/(t+243.04)) }

// Loss gives the three parts of the heat flow rate out of the cup at the temperature t, in watts: contact with the
// air, radiation and evaporation.
func (c Cup) Loss(t float64) (air, rad, evap float64) {
	k, a := t+Zero, c.Ta+Zero
	air = c.HA * (t - c.Ta)
	rad = c.EA * Sigma * (k*k*k*k - a*a*a*a)
	evap = c.Ev * (Vapour(t) - c.RH*Vapour(c.Ta))
	return
}

func (c Cup) rate(t float64) float64 {
	a, r, e := c.Loss(t)
	return -(a + r + e) / c.C
}

// Curve gives the temperatures at the times 0, dt, 2 dt, ..., n dt, from t0 at the start, by RK4 with sub steps in
// each dt.
func (c Cup) Curve(t0, dt float64, n, sub int) []float64 {
	h, t := dt/float64(sub), t0
	out := append(make([]float64, 0, n+1), t)
	for range n {
		for range sub {
			k1 := c.rate(t)
			k2 := c.rate(t + h/2*k1)
			k3 := c.rate(t + h/2*k2)
			k4 := c.rate(t + h*k3)
			t += h / 6 * (k1 + 2*k2 + 2*k3 + k4)
		}
		out = append(out, t)
	}
	return out
}

// Newton is Newton's law of cooling, T = Ta + (T0 - Ta) e^(-t/tau).
func Newton(ta, t0, tau, t float64) float64 { return ta + (t0-ta)*math.Exp(-t/tau) }

// Fit is the result of a least-squares fit: the parameters, their standard uncertainties from the scatter of the
// readings, and the standard deviation S of the readings about the curve.
type Fit struct {
	P, U []float64
	S    float64
}

// ErrFit says that a fit has too few readings or did not settle.
var ErrFit = errors.New("the fit did not settle")

// FitNewton fits Newton's law to the readings y at the times ts, with the temperature ta of the room known. The
// parameters are T0 and tau.
func FitNewton(ts, y []float64, ta float64) (Fit, error) {
	if len(ts) != len(y) || len(y) < 3 || !(y[0] > ta) {
		return Fit{}, ErrFit
	}
	last := len(y) - 1
	r := (y[last] - ta) / (y[0] - ta)
	if !(r > 0 && r < 1) {
		return Fit{}, ErrFit
	}
	p := []float64{y[0], -(ts[last] - ts[0]) / math.Log(r)}
	return gauss(y, p, func(p []float64) [][]float64 {
		rows := make([][]float64, len(ts))
		for i, t := range ts {
			e := math.Exp(-t / p[1])
			rows[i] = []float64{ta + (p[0]-ta)*e, e, (p[0] - ta) * e * t / (p[1] * p[1])}
		}
		return rows
	})
}

// FitOpen fits the cup c to readings y taken each dt seconds. The parameters are T0, HA and Ev; the rest of c stays
// as it is. With open false, Ev stays at zero and the parameters are T0 and HA.
func FitOpen(y []float64, dt float64, c Cup, open bool) (Fit, error) {
	if len(y) < 5 || !(y[0] > c.Ta) {
		return Fit{}, ErrFit
	}
	const sub = 4
	p := []float64{y[0], c.HA}
	if open {
		p = append(p, c.Ev)
	}
	set := func(p []float64) (Cup, float64) {
		d := c
		d.HA, d.Ev = p[1], 0
		if open {
			d.Ev = p[2]
		}
		return d, p[0]
	}
	step := []float64{1e-3, 1e-4, 1e-7}
	return gauss(y, p, func(p []float64) [][]float64 {
		d, t0 := set(p)
		mid := d.Curve(t0, dt, len(y)-1, sub)
		rows := make([][]float64, len(y))
		for i := range rows {
			rows[i] = append(make([]float64, 0, len(p)+1), mid[i])
		}
		for j := range p {
			q := append([]float64(nil), p...)
			q[j] = p[j] + step[j]
			d, t0 = set(q)
			up := d.Curve(t0, dt, len(y)-1, sub)
			q[j] = p[j] - step[j]
			d, t0 = set(q)
			down := d.Curve(t0, dt, len(y)-1, sub)
			for i := range rows {
				rows[i] = append(rows[i], (up[i]-down[i])/(2*step[j]))
			}
		}
		return rows
	})
}

// gauss is the Gauss-Newton method: f gives, for each reading, the value of the model and its derivatives with
// respect to the parameters.
func gauss(y, p []float64, f func([]float64) [][]float64) (Fit, error) {
	m := len(p)
	for range 60 {
		rows := f(p)
		a := make([][]float64, m)
		var rss float64
		for j := range a {
			a[j] = make([]float64, m+1)
		}
		for i, r := range rows {
			d := y[i] - r[0]
			rss += d * d
			for j := range m {
				for k := range m {
					a[j][k] += r[j+1] * r[k+1]
				}
				a[j][m] += r[j+1] * d
			}
		}
		inv, ok := inverse(a, m)
		if !ok {
			return Fit{}, ErrFit
		}
		small := true
		next := make([]float64, m)
		for j := range m {
			var d float64
			for k := range m {
				d += inv[j][k] * a[k][m]
			}
			next[j] = p[j] + d
			if !(math.Abs(d) <= 1e-9*math.Abs(p[j])+1e-15) {
				small = false
			}
		}
		if small {
			s := math.Sqrt(rss / float64(len(y)-m))
			u := make([]float64, m)
			for j := range u {
				u[j] = s * math.Sqrt(inv[j][j])
			}
			return Fit{P: next, U: u, S: s}, nil
		}
		p = next
	}
	return Fit{}, ErrFit
}

// inverse is the inverse of the first m columns of a, by elimination with a scale of 1 on the diagonal.
func inverse(a [][]float64, m int) ([][]float64, bool) {
	d := make([]float64, m)
	b := make([][]float64, m)
	for i := range b {
		if !(a[i][i] > 0) {
			return nil, false
		}
		d[i] = 1 / math.Sqrt(a[i][i])
	}
	for i := range b {
		b[i] = make([]float64, 2*m)
		for j := range m {
			b[i][j] = a[i][j] * d[i] * d[j]
		}
		b[i][m+i] = 1
	}
	for i := range b {
		p := i
		for k := i + 1; k < m; k++ {
			if math.Abs(b[k][i]) > math.Abs(b[p][i]) {
				p = k
			}
		}
		b[i], b[p] = b[p], b[i]
		if !(math.Abs(b[i][i]) > 1e-14) {
			return nil, false
		}
		for k := range b {
			if k == i {
				continue
			}
			q := b[k][i] / b[i][i]
			for j := i; j < 2*m; j++ {
				b[k][j] -= q * b[i][j]
			}
		}
	}
	out := make([][]float64, m)
	for i := range out {
		out[i] = make([]float64, m)
		for j := range m {
			out[i][j] = b[i][m+j] / b[i][i] * d[i] * d[j]
		}
	}
	return out, true
}

// Log gives n+1 synthetic readings of Newton's law, one each dt seconds, with white noise of standard deviation
// noise.
func Log(rng *rand.Rand, ta, t0, tau, dt, noise float64, n int) (ts, y []float64) {
	for i := range n + 1 {
		t := float64(i) * dt
		ts = append(ts, t)
		y = append(y, Newton(ta, t0, tau, t)+noise*rng.NormFloat64())
	}
	return ts, y
}

// Coverage fits runs synthetic logs and gives the fraction of them whose fitted tau is within k standard
// uncertainties of the true one.
func Coverage(seed uint64, ta, t0, tau, dt, noise float64, n, runs int, k float64) (float64, error) {
	rng := rand.New(rand.NewPCG(seed, 5))
	in := 0
	for range runs {
		ts, y := Log(rng, ta, t0, tau, dt, noise, n)
		f, err := FitNewton(ts, y, ta)
		if err != nil {
			return 0, err
		}
		if math.Abs(f.P[1]-tau) <= k*f.U[1] {
			in++
		}
	}
	return float64(in) / float64(runs), nil
}
