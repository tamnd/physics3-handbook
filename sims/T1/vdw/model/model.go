// Package model is the model of the vdw simulation: the isotherms of the van der Waals gas, the Maxwell
// construction and the curve of coexistence. The command in the folder above writes the data of the figures with
// it, and the WebAssembly bundle of T1 (sims/web/T1) runs it.
//
// The work is done in reduced units: the pressure, the molar volume and the temperature over their values at the
// critical point. The functions of a Gas give SI units for one mole.
package model

import (
	"errors"
	"math"
)

// R is the gas constant in J/(mol K).
const R = 8.314462618

// Gas is the pair of van der Waals constants of a gas: A in Pa m^6/mol^2 and B in m^3/mol.
type Gas struct{ A, B float64 }

// FromCritical gives the constants from a measured critical temperature (K) and pressure (Pa).
func FromCritical(tc, pc float64) Gas {
	return Gas{27 * R * R * tc * tc / (64 * pc), R * tc / (8 * pc)}
}

// Pressure is the pressure of the van der Waals gas at the molar volume v and the temperature t.
func (g Gas) Pressure(v, t float64) float64 { return R*t/(v-g.B) - g.A/(v*v) }

// Slope and Bend are the first and the second derivative of the pressure with respect to the volume.
func (g Gas) Slope(v, t float64) float64 {
	return -R*t/((v-g.B)*(v-g.B)) + 2*g.A/(v*v*v)
}
func (g Gas) Bend(v, t float64) float64 {
	d := v - g.B
	return 2*R*t/(d*d*d) - 6*g.A/(v*v*v*v)
}

// Critical gives the critical pressure, molar volume and temperature by their formulas.
func (g Gas) Critical() (pc, vc, tc float64) {
	return g.A / (27 * g.B * g.B), 3 * g.B, 8 * g.A / (27 * R * g.B)
}

// FindCritical finds the critical point with no use of its formulas. The least temperature at which the isotherm has
// no loop is the largest value of t(v) = 2 A (v - B)^2 / (R v^3), the temperature at which the slope at v is zero.
// Newton's method finds its top.
func (g Gas) FindCritical() (pc, vc, tc float64) {
	x := 4.0 // v/B; the top of (x-1)^2/x^3 is where 2/(x-1) = 3/x
	for range 60 {
		f := 2/(x-1) - 3/x
		d := -2/((x-1)*(x-1)) + 3/(x*x)
		x -= f / d
		if x <= 1 {
			x = 1.5
		}
	}
	vc = x * g.B
	tc = 2 * g.A * (vc - g.B) * (vc - g.B) / (R * vc * vc * vc)
	return g.Pressure(vc, tc), vc, tc
}

// P is the reduced pressure at the reduced volume v and temperature t.
func P(v, t float64) float64 { return 8*t/(3*v-1) - 3/(v*v) }

// Area is the area under the reduced isotherm between v1 and v2.
func Area(v1, v2, t float64) float64 {
	return 8*t/3*math.Log((3*v2-1)/(3*v1-1)) + 3/v2 - 3/v1
}

// halve finds the zero of f between a and b, where f changes its sign.
func halve(f func(float64) float64, a, b float64) float64 {
	up := f(b) > 0
	for range 200 {
		m := a + (b-a)/2
		if m == a || m == b {
			break
		}
		if (f(m) > 0) == up {
			b = m
		} else {
			a = m
		}
	}
	return a + (b-a)/2
}

// Loop gives the reduced volumes of the minimum and the maximum of the isotherm, for t below 1.
func Loop(t float64) (vmin, vmax float64) {
	// the slope is zero where 4 t v^3 = (3v - 1)^2
	f := func(v float64) float64 { return (3*v-1)*(3*v-1)/(4*v*v*v) - t }
	vmin = halve(f, 1.0/3, 1)
	hi := 2.0
	for f(hi) > 0 {
		hi *= 2
	}
	return vmin, halve(f, 1, hi)
}

// Pair is the Maxwell construction at the reduced temperature T: the pressure P of the level line and the molar
// volumes VL of the liquid and VG of the gas at its two ends.
type Pair struct{ T, P, VL, VG float64 }

// ErrRange says that a temperature has no two phases, or that it is too low for the search.
var ErrRange = errors.New("the reduced temperature must be from 0.2 to below 1")

// Maxwell finds the level line that cuts off equal areas, by halving the pressures between the minimum (or zero) and
// the maximum of the loop.
func Maxwell(t float64) (Pair, error) {
	if !(t >= 0.2 && t < 1) {
		return Pair{}, ErrRange
	}
	vmin, vmax := Loop(t)
	ends := func(p float64) (vl, vg float64) {
		f := func(v float64) float64 { return p - P(v, t) }
		vl = halve(f, 1.0/3+1e-12, vmin)
		hi := 2 * vmax
		for P(hi, t) > p {
			hi *= 2
		}
		return vl, halve(f, vmax, hi)
	}
	// the area under the isotherm less that of the rectangle: positive when the line is too low
	extra := func(p float64) float64 {
		vl, vg := ends(p)
		return Area(vl, vg, t) - p*(vg-vl)
	}
	lo, hi := math.Max(P(vmin, t), 0), P(vmax, t)
	if lo == 0 {
		lo = hi * 1e-18
	}
	p := halve(func(p float64) float64 { return -extra(p) }, lo, hi)
	vl, vg := ends(p)
	return Pair{t, p, vl, vg}, nil
}

// Areas gives the area of the loop below the level line and the area above it, each from its formula.
func (q Pair) Areas() (below, above float64) {
	vmin, vmax := Loop(q.T)
	mid := halve(func(v float64) float64 { return P(v, q.T) - q.P }, vmin, vmax)
	return q.P*(mid-q.VL) - Area(q.VL, mid, q.T), Area(mid, q.VG, q.T) - q.P*(q.VG-mid)
}

// Exact is the Maxwell construction in closed form (Lekner 1982), with half the entropy of evaporation over R as the
// parameter y > 0. Every y gives one temperature; y tends to 0 at the critical point.
func Exact(y float64) Pair {
	c, s := math.Cosh(y), math.Sinh(y)
	f := (y*c - s) / (s*c - y)
	g := 1 + 2*f*c + f*f
	return Pair{
		T:  27 * f * (f + c) / (4 * g * g),
		P:  27 * f * f * (1 - f*f) / (g * g),
		VL: (1 + f*math.Exp(y)) / (3 * f * math.Exp(y)),
		VG: (1 + f*math.Exp(-y)) / (3 * f * math.Exp(-y)),
	}
}
