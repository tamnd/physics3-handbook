// Package model is the model of the clapeyron simulation: the curve of the vapour pressure from the
// Clausius-Clapeyron equation dp/dT = L/(T dv), integrated step by step. The command in the folder above writes the
// data of the figures with it, and the WebAssembly bundle of T1 (sims/web/T1) runs it.
//
// Pressures are in Pa, temperatures in K, latent heats in J/kg and volumes in m^3/kg.
package model

import (
	"errors"
	"math"
)

// R is the gas constant in J/(mol K) and M the molar mass of water in kg/mol.
const (
	R = 8.314462618
	M = 0.018015268
)

// Line is a line between a liquid or a solid and its vapour that starts at the point T0, P0. The latent heat is
// L0 + Slope (T - T0), and the vapour is an ideal gas of the molar mass M that takes up all of dv.
type Line struct{ T0, P0, L0, Slope, M float64 }

// Water is water from its normal boiling point, with the numbers of Chapter 12: a latent heat that falls along a
// line, or with Slope at 0 one that stays the same.
func Water(slope float64) Line { return Line{373.124, 101325, 2256.4e3, slope, M} }

// Heat is the latent heat at t.
func (l Line) Heat(t float64) float64 { return l.L0 + l.Slope*(t-l.T0) }

// Exact is the integral of the equation in closed form.
func (l Line) Exact(t float64) float64 {
	return l.P0 * math.Exp(l.M/R*((l.L0-l.Slope*l.T0)*(1/l.T0-1/t)+l.Slope*math.Log(t/l.T0)))
}

// Rate is dp/dT of a line at the temperature t and the pressure p.
type Rate func(t, p float64) float64

// Rate is the slope of the line with its ideal vapour, whose volume is R T/(M p).
func (l Line) Rate(t, p float64) float64 { return l.Heat(t) * l.M * p / (R * t * t) }

// Integrate takes p from t0 to t1 by RK4 with n steps on ln p. The steps go up or down in T.
func Integrate(f Rate, t0, p0, t1 float64, n int) float64 {
	h, t, y := (t1-t0)/float64(n), t0, math.Log(p0)
	g := func(t, y float64) float64 { p := math.Exp(y); return f(t, p) / p }
	for i := range n {
		t = t0 + float64(i)*h
		k1 := g(t, y)
		k2 := g(t+h/2, y+h/2*k1)
		k3 := g(t+h/2, y+h/2*k2)
		k4 := g(t+h, y+h*k3)
		y += h / 6 * (k1 + 2*k2 + 2*k3 + k4)
	}
	return math.Exp(y)
}

// Pressure is the pressure of the line at t, with steps of at most 1 K.
func (l Line) Pressure(t float64) float64 {
	n := int(math.Ceil(math.Abs(t-l.T0))) + 1
	return Integrate(l.Rate, l.T0, l.P0, t, n)
}

// ErrBoil says that no boiling point was found.
var ErrBoil = errors.New("no boiling point in the range")

// Boil finds the temperature at which the line has the pressure p, by Newton's method on ln p.
func (l Line) Boil(p float64) (float64, error) {
	if !(p > 0) {
		return 0, ErrBoil
	}
	t := l.T0
	for range 100 {
		q := l.Pressure(t)
		d := math.Log(p/q) / (l.Rate(t, q) / q)
		if math.Abs(d) > 40 {
			d = math.Copysign(40, d)
		}
		t += d
		if !(t > l.T0/3 && t < 3*l.T0) {
			return 0, ErrBoil
		}
		if math.Abs(d) < 1e-10*t {
			return t, nil
		}
	}
	return 0, ErrBoil
}

// Table is a table of the latent heat L and of the change DV of the volume at the temperatures T, which go up.
type Table struct{ T, L, DV []float64 }

// Rate is the slope of the line with the latent heat and the volumes of the table, and with no model of the vapour.
// Between the rows, L runs along a line, and ln DV along a line in 1/T.
func (b Table) Rate(t, _ float64) float64 {
	i, j := 0, len(b.T)-1
	for j-i > 1 {
		if m := (i + j) / 2; b.T[m] <= t {
			i = m
		} else {
			j = m
		}
	}
	x := (t - b.T[i]) / (b.T[j] - b.T[i])
	z := (1/t - 1/b.T[i]) / (1/b.T[j] - 1/b.T[i])
	return (b.L[i] + x*(b.L[j]-b.L[i])) / (t * b.DV[i] * math.Pow(b.DV[j]/b.DV[i], z))
}
